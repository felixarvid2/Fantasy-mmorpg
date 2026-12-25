// Simple adventurers that play through the same messages as a client. Used to populate quiet worlds and for soak tests.
import { newChar } from './world.js';
import { LINE_IDS, CALL, EVOLVE_BASE, TIERS, HAIR_COLORS, DYE_COLORS } from './classes.js';
import { SKILLS, skillsFor } from './skills.js';
import { ITEMS, COSTUMES, PETS, canWear } from './items.js';
import { ext } from './systems.js';
import { MOBS } from './monsters.js';
import { statPointsAt } from './formulas.js';
import { duelThink } from './duel.js';
import { cupIdle } from './cup.js';
import { warThink } from './cheese.js';

const NAMES = ['Mira', 'Tovo', 'Ashka', 'Pell', 'Runa', 'Dax', 'Ilse', 'Korin', 'Vesh', 'Lumi', 'Orrin', 'Sable', 'Quill', 'Bex', 'Yara', 'Fenn', 'Zuri', 'Halden', 'Nim', 'Cass', 'Ezri', 'Wren', 'Toma', 'Isk'];
const LINESAY = ['Anyone up for Elder Bramble later?', 'These slimes have antennas. Why do they have antennas.', 'Refined my weapon to +5. I am never touching it again.', 'Watch out near the pond.', 'Ship lights are bright tonight.', 'Oracle says I am almost ready to evolve.', 'LF party, any level!', 'I heard the Warden dropped a card.', 'Sitting down heals you faster, by the way.'];

export function addBots(world, count, { map = null, level = null } = {}) {
  const bots = [];
  for (let i = 0; i < count; i++) {
    const home = map || ['meadow', 'meadow', 'haven', 'rustwood'][i % 4], lv = level || (home === 'rustwood' ? 12 + (i % 6) : i % 8 === 6 ? [74, 28, 57, 43][(i >> 3) % 4] : 4 + ((i * 3) % 8)), line = lv < CALL.lv ? 'novice' : LINE_IDS[(i + (i >> 3)) % LINE_IDS.length]; // the town has somebody to look up to
    const c = newChar({ name: `${NAMES[i % NAMES.length]}${i >= NAMES.length ? i : ''}`, line, sex: i % 2 ? 'f' : 'm', hair: (i * 5) % HAIR_COLORS.length, dye: (i * 3) % DYE_COLORS.length }); c.name = `⚙${c.name}`;
    c.level = lv; for (let l = 2; l <= lv; l++) c.pts += statPointsAt(l); c.job = Math.min(20, lv); while (c.tier < TIERS && lv >= EVOLVE_BASE[c.tier]) c.tier++; if (c.tier > 1) c.br = (i >> 3) % 2; c.skp = c.job + (c.tier - 1) * 20; c.map = home; c.save = { map: home === 'haven' ? 'haven' : home, x: 0, y: 0 }; c.inv.push({ id: 'potion_s', n: 60 }); c.x = 0; c.y = 0;
    for (const it of Object.values(ITEMS)) if (it.kind === 'gear' && !it.unique && it.slot !== 'acc' && canWear(it, c) && it.lvl <= lv) { const cur = c.equip[it.slot]; if (!cur || ITEMS[cur.id].tier < it.tier) c.equip[it.slot] = { id: it.id, u: `bot${i}${it.slot}`, r: 0, c: [] }; }
    if (i % 3 !== 1) { const k = Object.keys(COSTUMES)[(i * 7 + 2) % 28]; c.equip.costume = { id: `cos_${k}`, u: `b${i}`, r: 0 }; } if (i % 2) { const k = Object.keys(PETS)[(i * 5) % 18]; Object.assign(ext(c), { pets: [{ id: k, n: PETS[k][0], b: 2, x: 0 }], pet: 0 }); }
    const p = world.join(c, () => {}); const [x, y] = p.z.def.spawn && i % 2 ? p.z.freeSpot(30, 34, 7) : p.z.randomSpot(3); p.bot = true; p.homeMap = home; p.pedlar = home === 'haven' && i % 8 === 2; p.enter(home, x, y); bots.push({ p, next: Math.random() * 3, home, idle: home === 'haven' || home === 'vael', pedlar: home === 'haven' && i % 8 === 2 });
  }
  return () => { for (const b of bots) think(world, b); };
}
// A few townsfolk keep a stall instead: odds and ends, the occasional card, one piece of refined gear.
let bseat = 0;
const TITLES = ['Everything must go!', 'Fresh from the Mire', 'Cards! Cards! Cards!', 'Slightly used gear', 'Ores and oddities', 'Cheap. Suspiciously cheap.', 'Ask about my slime'], SPOTS = [[23, 34], [27, 27], [35, 27], [36, 34], [32, 38], [27, 37], [39, 31]];
function stock(w, b) {
  const p = b.p, one = (l) => l[Math.floor(Math.random() * l.length)]; p.c.inv = p.c.inv.filter((i) => !i.u).slice(0, 4); const items = [], mats = Object.values(ITEMS).filter((i) => i.kind === 'mat' && i.price > 0), cards = Object.values(ITEMS).filter((i) => i.kind === 'card' && MOBS[i.mob].level < 45 && !MOBS[i.mob].boss), gear = Object.values(ITEMS).filter((i) => i.kind === 'gear' && !i.unique && i.tier > 0 && i.tier < 5), eggs = Object.values(ITEMS).filter((i) => i.kind === 'egg');
  for (let i = 0; i < 3; i++) { const m = one(mats), n = 5 + Math.floor(Math.random() * 25); p.give({ id: m.id, n }); if (!items.some((q) => q.i === m.id)) items.push({ i: m.id, n, p: Math.ceil(m.price * (2 + Math.random() * 2)) + 5 }); } for (let i = 0; i < 2; i++) { const m = one(cards); p.give({ id: m.id, n: 1 }); if (!items.some((q) => q.i === m.id)) items.push({ i: m.id, n: 1, p: Math.ceil(m.price * (5 + Math.random() * 5)) }); } if (Math.random() < 0.3) { const m = one(eggs); p.give({ id: m.id, n: 1 }); items.push({ i: m.id, n: 1, p: Math.ceil(m.price * 4 + 8000) }); }
  for (let i = 0; i < 2; i++) { const G = one(gear), it = w.roll(G.id, 0); it.r = 2 + Math.floor(Math.random() * 5); p.give(it); items.push({ u: it.u, p: Math.ceil(G.price * (0.8 + it.r * 0.18)) }); } p.recv({ t: 'vend', a: 'open', title: one(TITLES), items });
}
export { SPOTS as STALL_SPOTS };
function cast(p, t) { const ks = Object.keys(p.c.skills).filter((k) => SKILLS[k].type !== 'passive' && !['dash', 'taunt', 'res', 'cleanse'].includes(SKILLS[k].type)); if (ks.length && Math.random() < 0.5) { const k = ks[Math.floor(Math.random() * ks.length)], at = SKILLS[k].aim === 'ally' ? p : t; if (SKILLS[k].type !== 'heal' || p.hp < p.hpMax * 0.7) p.recv({ t: 'skill', k, id: at.id, x: at.x, y: at.y }); } }
// somebody who is needed for one evening only: grown up, dressed, taught, and gone again afterwards. `z.crew` thinks for them
export function recruit(w, { name, line, level, z, at, hat }) {
  const c = newChar({ name: 'Villager', line, sex: Math.random() < 0.5 ? 'f' : 'm', hair: Math.floor(Math.random() * HAIR_COLORS.length), dye: Math.floor(Math.random() * DYE_COLORS.length) }); c.name = name; c.level = level; for (let l = 2; l <= level; l++) c.pts += statPointsAt(l); c.job = Math.min(20, level); while (c.tier < TIERS && level >= EVOLVE_BASE[c.tier]) c.tier++; if (c.tier > 1) c.br = Math.random() < 0.5 ? 0 : 1; c.skp = c.job + (c.tier - 1) * 20;
  for (const it of Object.values(ITEMS)) if (it.kind === 'gear' && !it.unique && it.slot !== 'acc' && canWear(it, c) && it.lvl <= level) { const cur = c.equip[it.slot]; if (!cur || ITEMS[cur.id].tier < it.tier) c.equip[it.slot] = { id: it.id, u: `r${name}${it.slot}`, r: 0, c: [] }; } if (hat) c.equip.costume = { id: hat, u: `rh${name}`, r: 0 };
  const p = w.join(c, () => {}, true); p.bot = p.guest = true; p.recv({ t: 'stat', auto: 1 }); for (let i = 0; i < 260 && c.skp > 0; i++) { const L = skillsFor(c); p.recv({ t: 'learn', k: L[Math.floor(Math.random() * L.length)] }); } p.enter(z, ...at); p.hp = p.hpMax; p.sp = p.D.spMax; (z.crew = z.crew || []).push({ p, next: 0 }); return p;
}
export const runCrew = (w, z) => { for (const b of z.crew) if (!b.p.gone && b.p.z === z && w.now >= b.next) warThink(w, b, b.p, cast); };
function think(w, b) {
  const p = b.p; if (p.gone || w.now < b.next) return; b.next = w.now + 0.5 + Math.random() * 0.5; const c = p.c;
  if (p.dead) { if (!b.dieAt) b.dieAt = w.now + 5; else if (w.now > b.dieAt) { b.dieAt = 0; p.rise(0.6); } return; }
  if (c.pts > 1) p.recv({ t: 'stat', auto: 1 }); if (c.skp > 0) { const L = skillsFor(c); p.recv({ t: 'learn', k: L[Math.floor(Math.random() * L.length)] }); } if (c.level > 24) c.xp = 0;
  if (Math.random() < 0.002) p.recv({ t: 'chat', c: Math.random() < 0.3 ? 'all' : 'say', m: LINESAY[Math.floor(Math.random() * LINESAY.length)] }); if (Math.random() < 0.004) p.recv({ t: 'emote', e: Math.floor(Math.random() * 12) });
  const foe = p.duel && duelThink(w, p); if (foe) { if (foe !== true) cast(p, foe); return; } if ((p.duelRest || 0) > w.now + 15 || p.dinv) { w.halt(p); return; }
  if (p.cup) { cupIdle(p); return; }
  if (b.pedlar) { if (p.z.id !== b.home) return p.enter(b.home, 30.5, 33.5); if (p.shop) { b.next = w.now + 3; if (w.now > b.until) { p.recv({ t: 'vend', a: 'close' }); b.next = w.now + 2; } return; } const s = SPOTS[(b.seat = b.seat ?? bseat++) % SPOTS.length]; if (Math.hypot(p.x - s[0] - 0.5, p.y - s[1] - 0.5) > 1) { if (!p.path) p.recv({ t: 'move', x: s[0] + 0.5, y: s[1] + 0.5 }); return; } b.until = w.now + 500 + Math.random() * 300; stock(w, b); if (!p.shop) b.seat = bseat++; return; }
  if (b.idle) { if (!p.path && Math.random() < 0.1) { if (Math.random() < 0.3) p.recv({ t: 'sit' }); else { const [x, y] = p.z.freeSpot(30, 34, 9); p.recv({ t: 'move', x, y }); } } return; }
  if (p.hp < p.hpMax * 0.45) p.recv({ t: 'use', i: 'potion_s' }); if (p.count('potion_s') < 10) p.give({ id: 'potion_s', n: 50 }); if (p.c.inv.length > 60) p.c.inv.splice(20);
  if (!p.tgt && p.hp < p.hpMax * 0.5 && w.now - p.lastHit > 4) { if (!p.sit) p.recv({ t: 'sit' }); return; }
  for (const d of p.z.drops) if (Math.hypot(d.x - p.x, d.y - p.y) < 2 && (!d.owner || d.owner === c.name)) { p.recv({ t: 'pick', id: d.id }); return; }
  if (p.tgt) return cast(p, p.tgt);
  let best = null, bd = 13; for (const m of p.z.mobs) { const d = Math.hypot(m.x - p.x, m.y - p.y); if (d < bd && m.level <= c.level + 3 && !m.boss && (!m.tgt || m.tgt === p)) { bd = d; best = m; } }
  if (best) p.recv({ t: 'atk', id: best.id }); else if (!p.path) { const [x, y] = p.z.randomSpot(4); p.recv({ t: 'move', x: p.x + (x - p.x) * 0.3, y: p.y + (y - p.y) * 0.3 }); }
}
