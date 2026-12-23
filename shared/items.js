// Items: consumables, materials, seven tiers of gear per weapon type and armour weight, boss relics, one card per monster.
import { MOBS } from './monsters.js';
import { LINES } from './classes.js';

export const TIER_LV = [1, 8, 16, 26, 36, 46, 55];
export const TIER_COST = [120, 700, 2600, 8000, 20000, 46000, 95000];
export const TIER_COLOR = ['#c9d2de', '#8fe08a', '#6cc3ff', '#b78bff', '#ffb14d', '#ff6f91', '#fff08a'];
export const SLOTS = ['weapon', 'offhand', 'head', 'armor', 'cloak', 'boots', 'acc1', 'acc2'];
export const SLOT_NAME = { weapon: 'Weapon', offhand: 'Off hand', head: 'Head', armor: 'Body', cloak: 'Cloak', boots: 'Boots', acc1: 'Relic I', acc2: 'Relic II' };

export const ITEMS = {};
const add = (id, o) => { ITEMS[id] = { id, ...o }; };

// ---- consumables
const use = (id, name, price, lvl, effect, desc, icon) => add(id, { name, kind: 'use', price, lvl, effect, desc, icon });
use('potion_s', 'Red Vial', 20, 1, { hp: 70, hpp: 4 }, 'Restores a little HP.', 'potion:rose');
use('potion_m', 'Amber Vial', 90, 12, { hp: 260, hpp: 6 }, 'Restores HP.', 'potion:amber');
use('potion_l', 'White Vial', 320, 28, { hp: 750, hpp: 8 }, 'Restores a lot of HP.', 'potion:white');
use('potion_x', 'Hull Sealant', 900, 45, { hp: 1700, hpp: 12 }, 'Restores a huge amount of HP.', 'potion:lime');
use('ether_s', 'Blue Cell', 60, 1, { sp: 30, spp: 6 }, 'Restores some SP.', 'cell:cyan');
use('ether_m', 'Violet Cell', 240, 20, { sp: 90, spp: 10 }, 'Restores SP.', 'cell:violet');
use('ether_l', 'Star Cell', 800, 42, { sp: 200, spp: 16 }, 'Restores a lot of SP.', 'cell:amber');
use('scrubber', 'Nano Scrubber', 80, 1, { cleanse: true }, 'Cures every harmful status.', 'cell:lime');
use('blinkchip', 'Blink Chip', 60, 1, { blink: true }, 'Teleports you somewhere on this map.', 'chip:violet');
use('beacon', 'Homing Beacon', 120, 1, { home: true }, 'Returns you to your save point.', 'chip:cyan');
use('stim', 'Reflex Stim', 600, 20, { buff: 'stim', dur: 180, mods: { aspdp: 15 } }, '+15% attack speed for 3 minutes.', 'potion:violet');
use('ration', 'Star Ration', 400, 15, { buff: 'ration', dur: 300, mods: { atkp: 8, matkp: 8 } }, '+8% ATK and MATK for 5 minutes.', 'ration:amber');

// ---- materials
const mat = (id, name, price, desc, icon) => add(id, { name, kind: 'mat', price, desc, icon });
mat('m_slime', 'Gel Core', 14, 'Still wobbling.', 'orb:lime');
mat('m_beast', 'Tough Hide', 18, 'Leatherworkers love it.', 'hide:amber');
mat('m_machine', 'Scrap Plate', 20, 'Older than the kingdom.', 'plate:white');
mat('m_plant', 'Living Fibre', 15, 'Grows if you forget it in a bag.', 'leaf:lime');
mat('m_spirit', 'Wisp Dust', 22, 'Glows when nobody is looking.', 'dust:violet');
mat('m_golem', 'Runestone Chip', 30, 'Half a word in a dead language.', 'rock:cyan');
mat('m_humanoid', 'Raider Emblem', 26, 'The watch pays for these.', 'badge:amber');
mat('m_undead', 'Husk Tag', 34, 'A crew member\'s name, scratched out.', 'badge:white');
mat('m_dragon', 'Drake Scale', 60, 'Warm to the touch.', 'scale:rose');
mat('m_alien', 'Void Tissue', 55, 'It is not dead. It is not alive.', 'orb:violet');
mat('aetherore', 'Aether Ore', 400, 'Refines armour.', 'rock:lime');
mat('staralloy', 'Star Alloy', 700, 'Refines weapons.', 'ingot:amber');
mat('runeshard', 'Rune Shard', 40, 'Hums near the Core. Needed for the first evolution.', 'shard:cyan');
mat('starcore', 'Star Core', 200, 'A sliver of the Hollowstar\'s engine. Needed for the second evolution.', 'shard:amber');
export const RACE_MAT = { slime: 'm_slime', beast: 'm_beast', machine: 'm_machine', plant: 'm_plant', spirit: 'm_spirit', golem: 'm_golem', humanoid: 'm_humanoid', undead: 'm_undead', dragon: 'm_dragon', alien: 'm_alien' };

// ---- gear
const NAMES = {
  sword: ['Militia Blade', 'Pulse Sabre', 'Rune Falchion', 'Ion Longsword', 'Dragonbreaker', 'Aurora Edge', 'Starsunder'],
  staff: ['Ash Rod', 'Prism Wand', 'Circuit Staff', 'Void Sceptre', 'Tesla Crook', 'Glacier Spire', 'Collapsar'],
  bow: ['Hunting Bow', 'Recurve Mk II', 'Coil Bow', 'Railbow', 'Mirage Longbow', 'Frostline', 'Lightyear'],
  dagger: ['Paring Knives', 'Shock Fangs', 'Venom Pair', 'Phase Knives', 'Widowmakers', 'Icepick Twins', 'Eclipse Pair'],
  mace: ['Pilgrim Staff', 'Halo Rod', 'Chime of Dawn', 'Sunlit Crosier', 'Beacon Staff', 'Aurora Crosier', 'Seraph Relay'],
  hammer: ['Pipe Wrench', 'Piston Maul', 'Steam Hammer', 'Magnet Maul', 'Warhead', 'Permafrost Ram', 'Worldforge'],
  plate: ['Watch Cuirass', 'Riveted Plate', 'Rune Plate', 'Chrome Harness', 'Bulkhead Armour', 'Frostforged Plate', 'Aegis Shell'],
  leather: ['Trail Jacket', 'Wolfhide Vest', 'Mire Leathers', 'Dune Duster', 'Phase Suit', 'Stalker Coat', 'Orbit Skinsuit'],
  robe: ['Novice Robe', 'Prism Robe', 'Mirelight Robe', 'Mirage Vestment', 'Circuit Mantle', 'Aurora Robe', 'Nebula Raiment'],
};
const W_ATK = [18, 36, 58, 84, 114, 150, 196];
const D_BODY = [10, 18, 28, 40, 53, 67, 84];
const lineOf = (k, v) => Object.keys(LINES).filter((l) => LINES[l][k] === v);
for (const w of ['sword', 'staff', 'bow', 'dagger', 'mace', 'hammer']) {
  NAMES[w].forEach((name, t) => {
    const mag = w === 'staff' || w === 'mace', a = W_ATK[t], x = { sword: 1, staff: 0.4, bow: 1, dagger: 0.86, mace: 0.55, hammer: 1.14 }[w];
    const mods = { atk: Math.round(a * x) };
    if (mag) mods.matk = Math.round(a * (w === 'staff' ? 1.02 : 0.9));
    if (w === 'dagger') mods.crit = 2 + t;
    if (w === 'bow') mods.hit = 2 + t * 2;
    if (w === 'mace') mods.healp = 3 + t * 3;
    add(`w_${w}_${t + 1}`, { name, kind: 'gear', slot: 'weapon', wtype: w, tier: t, lvl: TIER_LV[t], lines: lineOf('weapon', w), price: TIER_COST[t], mods, cards: t < 2 ? 1 : 2, icon: `${w}:${t}` });
  });
}
for (const a of ['plate', 'leather', 'robe']) {
  NAMES[a].forEach((name, t) => {
    const k = { plate: 1, leather: 0.76, robe: 0.58 }[a], mods = { def: Math.round(D_BODY[t] * k) };
    if (a === 'leather') mods.flee = 2 + t * 2;
    if (a === 'robe') Object.assign(mods, { mdef: 3 + t * 4, sp: 10 + t * 18 });
    if (a === 'plate') mods.hp = 20 + t * t * 14;
    add(`a_${a}_${t + 1}`, { name, kind: 'gear', slot: 'armor', tier: t, lvl: TIER_LV[t], lines: lineOf('armor', a), price: Math.round(TIER_COST[t] * 0.9), mods, cards: 1, icon: `${a}:${t}` });
  });
}
const pre = ['Worn', 'Riveted', 'Runed', 'Chrome', 'Void-lined', 'Aurora', 'Starforged'];
pre.forEach((p, t) => {
  const d = [3, 6, 9, 13, 18, 23, 30][t], c = Math.round(TIER_COST[t] * 0.55);
  const base = { kind: 'gear', tier: t, lvl: TIER_LV[t], price: c, cards: 1 };
  add(`h_${t + 1}`, { ...base, name: `${p} Circlet`, slot: 'head', mods: { def: d, mdef: 1 + t * 2 }, icon: `helm:${t}` });
  add(`b_${t + 1}`, { ...base, name: `${p} Boots`, slot: 'boots', mods: { def: d, movep: 2 + t }, icon: `boots:${t}` });
  add(`c_${t + 1}`, { ...base, name: `${p} Cloak`, slot: 'cloak', mods: { def: Math.round(d * 0.7), flee: 2 + t, mdef: 2 + t }, icon: `cloak:${t}` });
  add(`s_shield_${t + 1}`, { ...base, name: `${p} Bulwark`, slot: 'offhand', lines: ['vanguard'], mods: { def: Math.round(d * 1.7), dmgred: 1 + Math.floor(t / 2) }, icon: `shield:${t}` });
  add(`s_focus_${t + 1}`, { ...base, name: `${p} Focus`, slot: 'offhand', lines: ['arcanist', 'acolyte'], mods: { matk: 5 + t * 7, sp: 8 + t * 12 }, icon: `book:${t}` });
  add(`s_bracer_${t + 1}`, { ...base, name: `${p} Bracer`, slot: 'offhand', lines: ['strider', 'shade'], mods: { atk: 4 + t * 5, crit: 1 + t }, icon: `bracer:${t}` });
  add(`s_reactor_${t + 1}`, { ...base, name: `${p} Reactor`, slot: 'offhand', lines: ['tinker'], mods: { atk: 3 + t * 4, hp: 20 + t * 55 }, icon: `gear:${t}` });
});
[['ring_str', 'Ring of Might', { str: 3 }], ['ring_agi', 'Ring of Haste', { agi: 3 }], ['ring_vit', 'Ring of Iron', { vit: 3 }], ['ring_int', 'Ring of Insight', { int: 3 }],
  ['ring_dex', 'Ring of Aim', { dex: 3 }], ['ring_luk', 'Ring of Chance', { luk: 5 }]].forEach(([id, name, mods]) => add(id, { name, kind: 'gear', slot: 'acc', tier: 2, lvl: 15, price: 6000, mods, cards: 1, icon: 'ring:2' }));
[['band_str', 'Titan Band', { str: 6, hp: 120 }], ['band_agi', 'Slipstream Band', { agi: 6, movep: 2 }], ['band_int', 'Lattice Band', { int: 6, sp: 60 }], ['band_dex', 'Optic Band', { dex: 6, hit: 6 }],
  ['band_vit', 'Bulkhead Band', { vit: 6, def: 6 }], ['band_luk', 'Fortune Band', { luk: 9, crit: 3 }]].forEach(([id, name, mods]) => add(id, { name, kind: 'gear', slot: 'acc', tier: 4, lvl: 38, price: 38000, mods, cards: 1, icon: 'ring:4' }));

// ---- boss relics
const relic = (id, name, slot, lvl, mods, icon, desc, extra = {}) => add(id, { name, kind: 'gear', slot, tier: 6, lvl, price: 60000, mods, cards: 1, icon, desc, unique: true, ...extra });
relic('r_bramble', 'Heartwood Crown', 'head', 20, { def: 14, hpp: 6, hpregen: 0.4 }, 'helm:1', 'It keeps growing leaves.');
relic('r_gulp', 'Gulper\'s Tongue Ring', 'acc', 26, { sp: 80, spregen: 30, int: 4 }, 'ring:5', 'Slightly damp. Forever.');
relic('r_sandmaw', 'Maw Greaves', 'boots', 34, { def: 20, movep: 9, vit: 4 }, 'boots:4', 'Teeth on the inside, for grip.');
relic('r_warden', 'Warden\'s Plate Core', 'offhand', 42, { def: 34, dmgred: 5, hp: 260 }, 'gear:6', 'Still following its last order.');
relic('r_aurora', 'Aurora Mantle', 'cloak', 50, { def: 20, flee: 12, mdef: 24, res: { frost: 25 } }, 'cloak:5', 'The northern sky, folded.');
relic('r_vulkar', 'Furnace Heart', 'acc', 55, { atkp: 7, matkp: 7, res: { fire: 25 } }, 'ring:3', 'Beats once a minute.');
relic('r_hollow', 'Eye of the Hollow Star', 'acc', 60, { atkp: 10, matkp: 10, critdmg: 15, castp: 8 }, 'ring:6', 'It looks back.');
export const BOSS_RELIC = { bramble: 'r_bramble', mothergulp: 'r_gulp', sandmaw: 'r_sandmaw', warden: 'r_warden', aurorawyrm: 'r_aurora', vulkar: 'r_vulkar', nhalzur: 'r_hollow' };

// ---- cards
for (const m of Object.values(MOBS)) {
  const slot = m.card[0] === 'accessory' ? 'acc' : m.card[0];
  add(`card_${m.id}`, { name: `${m.name} Card`, kind: 'card', slot, mods: m.card[1], price: m.boss ? 50000 : 300 + m.level * 60, icon: m.boss ? 'card:boss' : 'card:mob', mob: m.id });
}

export const tierForLevel = (l) => { let t = 0; TIER_LV.forEach((x, i) => { if (l + 3 >= x) t = i; }); return t; };
const gearByTier = TIER_LV.map((_, t) => Object.values(ITEMS).filter((i) => i.kind === 'gear' && !i.unique && i.tier === t).map((i) => i.id));
// drop table for a monster: [item, chance, min, max]
export function dropsOf(m) {
  const d = [[RACE_MAT[m.race], 0.55, 1, m.size === 'L' ? 3 : 2]];
  const pot = m.level < 14 ? 'potion_s' : m.level < 30 ? 'potion_m' : m.level < 46 ? 'potion_l' : 'potion_x';
  d.push([pot, 0.09, 1, 1], [m.level < 22 ? 'ether_s' : m.level < 44 ? 'ether_m' : 'ether_l', 0.05, 1, 1]);
  if (m.level >= 5 && m.level <= 32) d.push(['runeshard', 0.14, 1, 1]);
  if (m.level >= 28) d.push(['starcore', 0.11, 1, 1]);
  if (m.level >= 8) d.push(['aetherore', 0.02, 1, 1], ['staralloy', 0.012, 1, 1]);
  d.push([`card_${m.id}`, m.boss ? 0.12 : 0.006, 1, 1]);
  if (m.boss) d.push([BOSS_RELIC[m.id], 0.35, 1, 1], ['staralloy', 1, 2, 4], ['aetherore', 1, 2, 5], [pot, 1, 5, 9]);
  return d;
}
export const gearDropPool = (m) => gearByTier[tierForLevel(m.level)];
export const gearDropRate = (m) => (m.boss ? 3 : 0.022); // for a boss: number of rolls that always hit

// ---- shops: ids sold by each shopkeeper
const upTo = (t, f) => Object.values(ITEMS).filter((i) => i.kind === 'gear' && !i.unique && i.tier <= t && f(i)).map((i) => i.id);
export const SHOPS = {
  smith: upTo(4, (i) => i.slot === 'weapon'),
  armorer: upTo(4, (i) => i.slot !== 'weapon'),
  alchemist: ['potion_s', 'potion_m', 'potion_l', 'potion_x', 'ether_s', 'ether_m', 'ether_l', 'scrubber', 'blinkchip', 'beacon', 'ration', 'stim', 'aetherore', 'staralloy'],
  nomad: ['potion_m', 'potion_l', 'ether_m', 'scrubber', 'blinkchip', 'beacon', 'stim', ...upTo(4, (i) => i.tier >= 3 && i.slot === 'weapon')],
  field: ['potion_m', 'potion_l', 'potion_x', 'ether_m', 'ether_l', 'scrubber', 'blinkchip', 'beacon', 'stim', 'ration'],
};
export const sellPrice = (it) => Math.max(1, Math.floor(it.price * (it.kind === 'gear' ? 0.25 : it.kind === 'mat' ? 1 : 0.4)));
export const canWear = (it, c) => it.kind === 'gear' && c.level >= it.lvl && (!it.lines || it.lines.includes(c.line));

export const MOD_NAME = {
  str: 'STR', agi: 'AGI', vit: 'VIT', int: 'INT', dex: 'DEX', luk: 'LUK', atk: 'ATK', matk: 'MATK', def: 'DEF', mdef: 'MDEF', hp: 'Max HP', sp: 'Max SP', hpp: 'Max HP %', spp: 'Max SP %', atkp: 'ATK %', matkp: 'MATK %',
  hit: 'HIT', flee: 'FLEE', crit: 'Critical %', critdmg: 'Critical damage %', aspdp: 'Attack speed %', movep: 'Move speed %', castp: 'Cast time -%', dmgred: 'Damage taken -%', reflect: 'Reflect %', lifesteal: 'Life steal %',
  hpregen: 'HP regen %', spregen: 'SP regen %', healp: 'Healing %', range: 'Range', defp: 'DEF %',
};
const cap = (s) => s[0].toUpperCase() + s.slice(1);
export function describeMods(mods) {
  const out = [];
  for (const [k, v] of Object.entries(mods)) {
    if (k === 'vs') for (const [r, n] of Object.entries(v)) out.push(`+${n}% damage to ${r === 'boss' ? 'bosses' : r}`);
    else if (k === 'res') for (const [e, n] of Object.entries(v)) out.push(`-${n}% ${e} damage taken`);
    else if (k === 'endow') out.push(`Attacks become ${v}`);
    else if (k === 'statusp') out.push(`${Math.round(v[1] * 100)}% chance to cause ${cap(v[0])}`);
    else out.push(`${MOD_NAME[k] || k} ${v > 0 ? '+' : ''}${v}`);
  }
  return out;
}
// folds b into a (used for gear, cards, buffs and passives)
export function addMods(a, b, k = 1) {
  for (const [key, v] of Object.entries(b)) {
    if (key === 'vs' || key === 'res') { a[key] = { ...(a[key] || {}) }; for (const q in v) a[key][q] = (a[key][q] || 0) + v[q]; } else if (typeof v === 'number') a[key] = (a[key] || 0) + v * k;
    else if (key === 'statusp') (a.statusp = a.statusp || []).push(v);
    else a[key] = v;
  }
  return a;
}
