// Items: consumables, materials, eight tiers of gear per weapon type and armour weight, boss relics, one card per monster.
import { RELICS, growth, talkMods } from './relics.js';
import { MOBS } from './monsters.js';
import { LINES } from './classes.js';
import { UNIQUES } from './uniques.js';
import { ONE } from './talk/one.js';
import { TWO } from './talk/two.js';

export const TIER_LV = [1, 8, 16, 26, 36, 46, 55, 64];
const tierOf = (l) => { let t = 0; TIER_LV.forEach((x, i) => { if (l >= x) t = i; }); return t; };
export const TIER_COST = [120, 700, 2600, 8000, 20000, 46000, 95000, 190000];
export const TIER_COLOR = ['#c9d2de', '#8fe08a', '#6cc3ff', '#b78bff', '#ffb14d', '#ff6f91', '#fff08a', '#8ffbe6'];
export const SLOTS = ['weapon', 'offhand', 'head', 'armor', 'cloak', 'boots', 'acc1', 'acc2', 'costume'];
export const SLOT_NAME = { weapon: 'Weapon', offhand: 'Off hand', head: 'Head', armor: 'Body', cloak: 'Cloak', boots: 'Boots', acc1: 'Relic I', acc2: 'Relic II', costume: 'Costume' };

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
add('chart', { name: 'Torn Chart', kind: 'use', price: 2400, lvl: 5, effect: { chart: true }, desc: 'Part of a map, with a cross on it. Use it to unroll it, then find the place and dig.', icon: 'chart:amber' });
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
mat('runeshard', 'Rune Shard', 40, 'Hums near the Core. It is not doing it for you.', 'shard:cyan');
mat('starcore', 'Star Core', 200, 'A sliver of the Hollowstar\'s engine. It still thinks that it is flying.', 'shard:amber');
export const RACE_MAT = { slime: 'm_slime', beast: 'm_beast', machine: 'm_machine', plant: 'm_plant', spirit: 'm_spirit', golem: 'm_golem', humanoid: 'm_humanoid', undead: 'm_undead', dragon: 'm_dragon', alien: 'm_alien' };

// gathered with a pick, a knife or a rod
mat('mt_amber', 'Emberite Ore', 60, 'Keeps a little of the sun it was buried with.', 'rock:amber');
mat('mt_lime', 'Verdant Ore', 45, 'Stone that has decided to be a plant.', 'rock:lime2');
mat('mt_cyan', 'Azurite Ore', 110, 'Cold hull metal, folded by the crash.', 'rock:cyan2');
mat('mt_violet', 'Umbral Ore', 240, 'Heavier at night.', 'rock:violet');
mat('hb_sun', 'Sunpetal', 40, 'Opens for anyone who whistles.', 'herb:amber');
mat('hb_glow', 'Glowmint', 80, 'Chew it and you can read in the dark.', 'herb:cyan');
mat('hb_dream', 'Dreamcap', 200, 'Do not sleep near it. Do not not sleep near it.', 'herb:violet');
mat('fs_minnow', 'Silver Minnow', 35, 'Small, quick, delicious.', 'fish:white');
mat('fs_koi', 'Lantern Koi', 75, 'Its belly light still works.', 'fish:amber');
mat('fs_eel', 'Capacitor Eel', 130, 'Hold it by the rubber glove.', 'fish:cyan');
mat('fs_moon', 'Moonfish', 260, 'Only bites when it is feeling sentimental.', 'fish:violet');
mat('pearl', 'Tide Pearl', 900, 'A small moon that lost its way.', 'orb:white');
mat('clockwork', 'Brass Clockwork', 180, 'Still keeping perfect time for nobody.', 'cog:amber');
mat('dreamsilk', 'Dream Silk', 420, 'Woven while everyone was asleep.', 'silk:violet');
// tokens
mat('banner', 'Torn Banner', 0, 'Taken in battle at Starfall Keep. The Warmaster trades for them.', 'badge:rose');
mat('rind', 'Cheese Rind', 0, 'Legal tender in both Nettles. It keeps for ever, and it proves it.', 'cheese:amber');
mat('seal', 'Harbor Seal', 0, 'Vael pays its contractors in these.', 'badge:cyan');
mat('sigil', 'Spire Sigil', 0, 'Proof of a climb. The Spirekeeper trades for them.', 'badge:violet');
mat('glass', 'Starglass', 0, 'Four hundred years of minutes that nobody used, gone hard. If you hold it up to your ear, somebody is just about to say something.', 'shard:cyan');
mat('lampoil', 'Flask of Lamp Oil', 0, 'Enough for one window. Wilhelmina, in Haven, knows which one.', 'potion:gold');
mat('timber', 'Good Timber', 0, 'Straight, dry, and not yet anything. Somebody on an island could do with it.', 'plank:amber');
mat('riftshard', 'Rift Shard', 0, 'The edge of somewhere else. Artificers can use it.', 'shard:violet');
export const FISH = ['fs_minnow', 'fs_koi', 'fs_eel', 'fs_moon'];
// node sprite -> [what it gives, trade, trade level needed, xp]
export const NODES = {
  ore_b: ['mt_lime', 'mine', 1, 14], ore_a: ['mt_amber', 'mine', 5, 22], ore_c: ['mt_cyan', 'mine', 12, 36], ore_d: ['mt_violet', 'mine', 22, 60],
  herb_a: ['hb_sun', 'herb', 1, 14], herb_b: ['hb_glow', 'herb', 10, 32], herb_c: ['hb_dream', 'herb', 22, 60], fish: [null, 'fish', 1, 30],
};
export const TRADES = { mine: 'Mining', herb: 'Herbalism', fish: 'Fishing', craft: 'Crafting' };
export const TRADE_CAP = 40;
export const tradeNeed = (l) => Math.round(40 + l * 22 + l * l * 2.2);

// ---- food and draughts from the workbench
use('f_minnow', 'Grilled Minnow', 90, 1, { buff: 'food', dur: 600, mods: { hpregen: 0.6, vit: 2 } }, '10 minutes: +2 VIT and faster HP recovery.', 'dish:amber');
use('nd_miso', 'Undercity Miso', 480, 30, { buff: 'food', dur: 900, mods: { hpp: 8, hpregen: 0.4 } }, '15 minutes: +8% max HP, faster recovery.', 'dish:amber');
use('nd_volt', 'Volt Ramen', 620, 40, { buff: 'food', dur: 900, mods: { aspdp: 9, castp: 6 } }, '15 minutes: +9% attack speed, -6% cast time.', 'dish:cyan');
use('nd_void', 'Midnight Tonkotsu', 760, 45, { buff: 'food', dur: 900, mods: { atkp: 7, matkp: 7, crit: 4 } }, '15 minutes: +7% ATK and MATK, +4% critical.', 'dish:violet');
use('f_koi', 'Lantern Skewers', 220, 12, { buff: 'food', dur: 600, mods: { aspdp: 7, agi: 4 } }, '10 minutes: +4 AGI, +7% attack speed.', 'dish:rose');
use('f_eel', 'Eel Stew', 420, 25, { buff: 'food', dur: 600, mods: { atkp: 7, str: 5, dex: 5 } }, '10 minutes: +5 STR, +5 DEX, +7% ATK.', 'dish:lime');
use('f_moon', 'Moonfish Broth', 800, 38, { buff: 'food', dur: 600, mods: { matkp: 9, int: 6, spregen: 25 } }, '10 minutes: +6 INT, +9% MATK, SP recovery.', 'dish:cyan');
use('f_dream', 'Dreamcap Cake', 1600, 55, { buff: 'food', dur: 900, mods: { atkp: 8, matkp: 8, hpp: 6, movep: 5 } }, '15 minutes: +8% ATK and MATK, +6% HP, +5% speed.', 'dish:violet');
use('elixir', 'Phoenix Elixir', 2400, 30, { hp: 1, hpp: 100, sp: 1, spp: 100 }, 'Fully restores HP and SP.', 'potion:fire');
use('tonic', 'Scholar\'s Tonic', 1500, 10, { buff: 'tonic', dur: 900, mods: { xpp: 25 } }, '15 minutes: +25% experience.', 'potion:cyan');
use('clover', 'Clover Draught', 1500, 10, { buff: 'clover', dur: 900, mods: { dropp: 30 } }, '15 minutes: +30% drop chance.', 'potion:gold');

// ---- gear
const NAMES = {
  sword: ['Militia Blade', 'Pulse Sabre', 'Rune Falchion', 'Ion Longsword', 'Dragonbreaker', 'Aurora Edge', 'Starsunder', 'Lucid Edge'],
  staff: ['Ash Rod', 'Prism Wand', 'Circuit Staff', 'Void Sceptre', 'Tesla Crook', 'Glacier Spire', 'Collapsar', 'Dreamcatcher'],
  bow: ['Hunting Bow', 'Recurve Mk II', 'Coil Bow', 'Railbow', 'Mirage Longbow', 'Frostline', 'Lightyear', 'Last Constellation'],
  dagger: ['Paring Knives', 'Shock Fangs', 'Venom Pair', 'Phase Knives', 'Widowmakers', 'Icepick Twins', 'Eclipse Pair', 'Sleep and Death'],
  mace: ['Pilgrim Staff', 'Halo Rod', 'Chime of Dawn', 'Sunlit Crosier', 'Beacon Staff', 'Aurora Crosier', 'Seraph Relay', 'Morningbringer'],
  hammer: ['Pipe Wrench', 'Piston Maul', 'Steam Hammer', 'Magnet Maul', 'Warhead', 'Permafrost Ram', 'Worldforge', 'Waking Hammer'],
  lute: ['Fireside Lute', 'Plugged Mandolin', 'Runestring', 'Coil Guitar', 'Tesla Six-String', 'Icicle Harp', 'Moonlyre', 'Lullaby Engine'],
  bell: ['Shepherd\'s Bell', 'Glass Chime', 'Rune Bell', 'Dune Crook', 'Static Bell', 'Winterbell', 'Astral Crook', 'Last Alarm'],
  gun: ['Rusty Peacemaker', 'Copper Repeater', 'Rune Revolver', 'Glassroad Carbine', 'Coil Longarm', 'Frostbite Special', 'Nova Repeater', 'Six Good Dreams'],
  tome: ['Exercise Book', 'Inkstained Primer', 'Bound Contracts', 'Sandpaper Codex', 'Humming Ledger', 'Winter Almanac', 'Atlas of Elsewhere', 'Book of the Sleeper'],
  claw: ['Garden Mittens', 'Brass Talons', 'Rune Claws', 'Sandglass Hooks', 'Static Paws', 'Icicle Claws', 'Comet Nails', 'Paws of the Sleeper'],
  plate: ['Watch Cuirass', 'Riveted Plate', 'Rune Plate', 'Chrome Harness', 'Bulkhead Armour', 'Frostforged Plate', 'Aegis Shell', 'Mirrorplate'],
  leather: ['Trail Jacket', 'Wolfhide Vest', 'Mire Leathers', 'Dune Duster', 'Phase Suit', 'Stalker Coat', 'Orbit Skinsuit', 'Nightmare Hide'],
  robe: ['Novice Robe', 'Prism Robe', 'Mirelight Robe', 'Mirage Vestment', 'Circuit Mantle', 'Aurora Robe', 'Nebula Raiment', 'Cloth of Slumber'],
};
const W_ATK = [18, 36, 58, 84, 114, 150, 196, 246];
const D_BODY = [10, 18, 28, 40, 53, 67, 84, 103];
const lineOf = (k, v) => Object.keys(LINES).filter((l) => LINES[l][k] === v);
for (const w of ['sword', 'staff', 'bow', 'dagger', 'mace', 'hammer', 'lute', 'bell', 'gun', 'tome', 'claw']) {
  NAMES[w].forEach((name, t) => {
    const mag = w === 'staff' || w === 'mace' || w === 'bell' || w === 'tome', a = W_ATK[t], x = { sword: 1, staff: 0.4, bow: 1, dagger: 0.86, mace: 0.55, hammer: 1.14, lute: 0.94, bell: 0.45, gun: 0.96, tome: 0.4, claw: 0.9 }[w];
    const mods = { atk: Math.round(a * x) };
    if (mag) mods.matk = Math.round(a * { staff: 1.02, mace: 0.9, bell: 0.94, tome: 0.96 }[w]);
    if (w === 'dagger') mods.crit = 2 + t;
    if (w === 'bow') mods.hit = 2 + t * 2;
    if (w === 'mace') mods.healp = 3 + t * 3;
    if (w === 'lute') Object.assign(mods, { spregen: 4 + t * 3, healp: 2 + t * 2 });
    if (w === 'bell') mods.sump = 3 + t * 3;
    if (w === 'gun') Object.assign(mods, { crit: 1 + t, hit: 2 + t });
    if (w === 'claw') Object.assign(mods, { aspdp: 1 + Math.floor(t / 2), crit: 1 + t });
    if (w === 'tome') Object.assign(mods, { sump: 2 + t * 2, spp: 1 + t });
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
const pre = ['Worn', 'Riveted', 'Runed', 'Chrome', 'Void-lined', 'Aurora', 'Starforged', 'Oneiric'];
pre.forEach((p, t) => {
  const d = [3, 6, 9, 13, 18, 23, 30, 37][t], c = Math.round(TIER_COST[t] * 0.55);
  const base = { kind: 'gear', tier: t, lvl: TIER_LV[t], price: c, cards: 1 };
  add(`h_${t + 1}`, { ...base, name: `${p} Circlet`, slot: 'head', mods: { def: d, mdef: 1 + t * 2 }, icon: `helm:${t}` });
  add(`b_${t + 1}`, { ...base, name: `${p} Boots`, slot: 'boots', mods: { def: d, movep: 2 + t }, icon: `boots:${t}` });
  add(`c_${t + 1}`, { ...base, name: `${p} Cloak`, slot: 'cloak', mods: { def: Math.round(d * 0.7), flee: 2 + t, mdef: 2 + t }, icon: `cloak:${t}` });
  add(`s_shield_${t + 1}`, { ...base, name: `${p} Bulwark`, slot: 'offhand', lines: ['vanguard'], mods: { def: Math.round(d * 1.7), dmgred: 1 + Math.floor(t / 2) }, icon: `shield:${t}` });
  add(`s_focus_${t + 1}`, { ...base, name: `${p} Focus`, slot: 'offhand', lines: ['arcanist', 'acolyte', 'caller', 'summoner'], mods: { matk: 5 + t * 7, sp: 8 + t * 12 }, icon: `book:${t}` });
  add(`s_bracer_${t + 1}`, { ...base, name: `${p} Bracer`, slot: 'offhand', lines: ['strider', 'shade', 'minstrel', 'gunner', 'changer'], mods: { atk: 4 + t * 5, crit: 1 + t }, icon: `bracer:${t}` });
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
relic('r_tide', 'Tidemaw Whisker', 'acc', 18, { agi: 3, vit: 3, res: { frost: 10 } }, 'ring:1', 'It twitches before rain.');
relic('r_lumora', 'Lamp of the Deep', 'offhand', 24, { matk: 14, atk: 14, sp: 60, mdef: 8 }, 'cell:cyan', 'Moths follow you now.');
relic('r_basso', 'Pipe of the Low Note', 'offhand', 30, { atk: 18, matk: 18, hpp: 4, res: { frost: 15 } }, 'gear:3', 'You feel it in your ribs.');
relic('r_maneki', 'Beckoning Paw', 'acc', 52, { luk: 14, dropp: 10, crit: 5 }, 'ring:5', 'It waves at people with money.');
relic('r_orrery', 'Escapement Heart', 'acc', 36, { aspdp: 6, castp: 6, dex: 5 }, 'gear:4', 'Tick. Tick. Tick.');
relic('r_root', 'Rootfather\'s Mask', 'head', 45, { def: 28, hpp: 8, hpregen: 0.5, vit: 5 }, 'helm:1', 'Smells like rain on warm soil.');
relic('r_dream', 'Sleeping Sky', 'cloak', 66, { def: 34, flee: 18, mdef: 34, atkp: 6, matkp: 6 }, 'cloak:7', 'Stars move in the folds.');
relic('r_spire1', 'Climber\'s Knot', 'acc', 30, { hpp: 5, movep: 4, dmgred: 2 }, 'ring:7', 'Never comes undone.');
relic('r_spire2', 'Spire Signet', 'acc', 50, { atkp: 6, matkp: 6, crit: 6 }, 'ring:4', 'Points up, always.');
relic('r_spire3', 'Crown of the Hundredth Floor', 'head', 60, { def: 34, atkp: 6, matkp: 6, hpp: 8 }, 'helm:7', 'Nobody has asked what is on floor one hundred and one.');
relic('r_rift', 'Riftwalker Treads', 'boots', 48, { def: 26, movep: 12, flee: 10, aspdp: 4 }, 'boots:7', 'One step here, one step elsewhere.');
relic('r_hollow', 'Eye of the Hollow Star', 'acc', 60, { atkp: 10, matkp: 10, critdmg: 15, castp: 8 }, 'ring:6', 'It looks back.');
for (const [id, R] of Object.entries(RELICS)) add(id, { name: R.name, kind: 'gear', slot: 'weapon', wtype: LINES[R.line].weapon, tier: 7, lvl: 46, lines: [R.line], price: 0, mods: growth({ wtype: LINES[R.line].weapon }, 46), cards: 2, icon: `relic:${LINES[R.line].weapon}`, desc: R.desc, unique: true, bound: true, grow: true, proc: R.proc, says: R.says });
for (const [l, W] of Object.entries({ ...ONE, ...TWO })) { const wtype = LINES[l].weapon; add(`tk_${l}`, { name: W.full, kind: 'gear', slot: 'weapon', wtype, tier: 4, lvl: 15, lines: [l], price: 0, mods: talkMods({ wtype }, 15), cards: 2, icon: `talk:${l}`, desc: W.desc, unique: true, bound: true, grow: true, tk: l }); }
for (const [id, U] of Object.entries(UNIQUES)) add(id, { name: U.name, kind: 'gear', slot: U.slot, ...(U.wtype ? { wtype: U.wtype } : {}), tier: tierOf(U.lvl), lvl: U.lvl, lines: U.lines || (U.wtype ? lineOf('weapon', U.wtype) : U.weight ? lineOf('armor', U.weight) : undefined), price: 4000 + U.lvl * U.lvl * 22, mods: U.mods, cards: U.cards, icon: `u:${id}`, desc: U.desc, unique: true, uq: true, fx: U.fx, set: U.set, glow: U.glow });
relic('r_regent', 'Regent\'s Crown of Thorns', 'head', 60, { def: 26, mdef: 20, atkp: 6, matkp: 6, hpp: 5, res: { fire: 12 } }, 'helm:7', 'It fits everybody. That is the worrying part.');
relic('r_grimbuck', 'The Other List', 'acc', 40, { atkp: 4, matkp: 4, critdmg: 10, luk: 5 }, 'book:5', 'Nobody has ever been crossed off it. Your name is written very neatly.');
relic('r_windrose', 'Coat With Its Own Weather', 'cloak', 52, { def: 24, mdef: 20, movep: 6, flee: 16, hpp: 5 }, 'cloak:5', 'It billows. There does not have to be a wind.');
relic('r_nineforty', 'Whistle of the Nine Forty', 'acc', 40, { atkp: 5, matkp: 5, movep: 5, aspdp: 3 }, 'ring:2', 'Blow it, and somewhere, something that has been waiting begins to move.');
relic('r_crown', 'Somebody\'s Weather Vane', 'head', 13, { def: 8, atk: 9, matk: 9, luk: 2, res: { volt: 8 } }, 'helm:4', 'It points at whoever is about to be interesting.');
relic('r_tenpast', 'Ticket to Somewhere', 'acc', 22, { movep: 6, agi: 3, vit: 3, hp: 120 }, 'ring:1', 'One way. The date is today. The date is always today.');
relic('r_queen', 'Amber Coronet', 'head', 34, { def: 20, hpp: 6, matk: 20, atk: 20, res: { light: 12 } }, 'helm:4', 'It hums when you are about to be late.');
relic('r_moon', 'The Other Moon', 'offhand', 44, { matk: 30, atk: 24, mdef: 16, spp: 6, res: { frost: 14 } }, 'cell:cyan', 'Quite small, close to. It is sorry about all of that.');
relic('r_stop', 'Last Word', 'acc', 52, { critdmg: 16, atkp: 5, matkp: 5 }, 'ring:6', 'You get it. Every time. People have begun to complain.');
relic('r_exmachina', 'The Rope That Lowers It', 'cloak', 74, { def: 40, mdef: 40, hpp: 9, atkp: 5, matkp: 5, movep: 4 }, 'cloak:5', 'Pull it when nobody can think of anything else.');
relic('r_fathom', 'The Plug, on Its Chain', 'acc', 57, { hpp: 7, atkp: 4, matkp: 4, spp: 5, res: { frost: 20 } }, 'gear:5', 'As long as you have got this, it cannot all run out.');
relic('r_forbest', 'The Lid of the Good Tureen', 'head', 68, { def: 36, mdef: 30, hpp: 6, atkp: 5, matkp: 5, dmgred: 3, res: { light: 20 } }, 'helm:6', 'It has been worn once now. It turns out that this is allowed.');
relic('r_coil', 'Feathers of the Live Wire', 'cloak', 64, { def: 32, mdef: 26, aspdp: 7, castp: 7, res: { volt: 25 } }, 'cloak:6', 'Do not wear it in the bath.');
relic('r_autopilot', 'Captain\'s Second Hat', 'head', 70, { def: 40, mdef: 26, atkp: 8, matkp: 8, hpp: 8 }, 'helm:7', 'It knows the way. This time, it will ask you first.');
relic('r_birthday', 'The Hat That Was Kept for You', 'head', 72, { def: 44, mdef: 30, hpp: 9, luk: 10, atkp: 6, matkp: 6 }, 'helm:5', 'Paper, with an elastic. It has survived four hundred years, which is more than most elastics do.');
relic('r_undertow', 'Wrecker\'s Oilskin', 'cloak', 74, { def: 38, mdef: 38, dmgred: 5, movep: 5, res: { frost: 28 } }, 'cloak:2', 'It is still wet. It was never dry to begin with.');
relic('r_shush', 'The Last Word but One', 'acc', 76, { matkp: 11, atkp: 11, castp: 8, critdmg: 12 }, 'ring:0', 'You could say it. But then there would only be one left.');
relic('r_doorman', 'The Right Shoes', 'boots', 74, { def: 36, movep: 13, flee: 14, hpp: 6 }, 'boots:3', 'He let them go in the end. He said that they had never really been his.');
relic('r_twelve', 'The Second Hand', 'acc', 75, { aspdp: 10, castp: 10, cdp: 6, dex: 6 }, 'gear:5', 'It goes round quicker than the others, and it gets just as far.');
relic('r_monday', 'A Clean Shirt', 'armor', 74, { def: 62, mdef: 40, hpp: 10, dmgred: 4 }, 'plate:4', 'Ironed. It will not last, but nobody will be able to say that you did not try.');
relic('r_nevermind', 'Her Blanket', 'cloak', 78, { def: 46, mdef: 46, hpp: 10, atkp: 8, matkp: 8, hpregen: 1 }, 'cloak:0', 'She said that you might need it. She said that she was not cold any more.');
export const BOSS_RELIC = { thunderhead: 'r_crown', birthday: 'r_birthday', undertow: 'r_undertow', shush: 'r_shush', doorman: 'r_doorman', twelve: 'r_twelve', monday: 'r_monday', nevermind: 'r_nevermind',  tenpastnine: 'r_tenpast', queenbee: 'r_queen', drownedmoon: 'r_moon', fullstop: 'r_stop', quetzalcoil: 'r_coil', fathom: 'r_fathom', exmachina: 'r_exmachina', forbest: 'r_forbest', autopilot: 'r_autopilot', nineforty: 'r_nineforty', bramble: 'r_bramble', mothergulp: 'r_gulp', sandmaw: 'r_sandmaw', warden: 'r_warden', aurorawyrm: 'r_aurora', vulkar: 'r_vulkar', nhalzur: 'r_hollow', tidemaw: 'r_tide', lumora: 'r_lumora', orrery: 'r_orrery', rootfather: 'r_root', oneiros: 'r_dream', basso: 'r_basso', manekitron: 'r_maneki', pumpkinregent: 'r_regent', grimbuck: 'r_grimbuck', windrose: 'r_windrose' };

// ---- costumes: headgear worn over your own hair. Tiny bonuses, big opinions.
export const COSTUMES = {
  cat: ['Cat Ears', 4000, { agi: 1 }, 'tailor'], bunny: ['Bunny Ears', 4000, { luk: 1 }, 'tailor'], straw: ['Straw Hat', 2500, { vit: 1 }, 'tailor'], beanie: ['Propeller Beanie', 6000, { movep: 1 }, 'tailor'],
  tophat: ['Gentle Top Hat', 9000, { dex: 1 }, 'tailor'], pirate: ['Wrecker\'s Tricorne', 12000, { str: 1 }, 'tailor'], wreath: ['Flower Wreath', 5000, { spregen: 3 }, 'tailor'], phones: ['Relay Headphones', 15000, { hit: 3 }, 'tailor'],
  chef: ['Chef\'s Hat', 0, { hpregen: 0.1 }, 'craft'], miner: ['Miner\'s Lamp', 0, { def: 2 }, 'craft'], fishhat: ['Fish Hat', 0, { luk: 2 }, 'craft'], cogs: ['Clockwork Topper', 0, { aspdp: 1 }, 'craft'],
  shroom: ['Glowcap Hood', 0, { matk: 4 }, 'craft'], frog: ['Frog Hood', 0, { flee: 3 }, 'craft'], sprout: ['Sprout', 0, { hp: 60 }, 'craft'], slime: ['Glimmop on Head', 0, { hp: 40, luk: 1 }, 'craft'],
  devil: ['Imp Horns', 0, { atk: 5 }, 'spire'], halo: ['Borrowed Halo', 0, { mdef: 4 }, 'spire'], crown: ['Paper Crown', 0, { hpp: 1 }, 'spire'], starhat: ['Star Tiara', 0, { matkp: 1, atkp: 1 }, 'spire'], visor: ['Void Diver Helm', 0, { def: 4, mdef: 4 }, 'spire'],
  jester: ['Jester\'s Bells', 0, { crit: 2 }, 'boss'], ram: ['Lull Horns', 0, { hp: 150 }, 'boss'], moth: ['Lumora\'s Feelers', 0, { sp: 40 }, 'boss'], fin: ['Tidemaw Fin', 0, { agi: 2 }, 'boss'], antler: ['Rootfather Antlers', 0, { vit: 2 }, 'boss'], moon: ['Pet Moon', 0, { castp: 2 }, 'boss'],
  mask: ['Chorister\'s Veil', 0, { sp: 40 }, 'boss'], neko: ['Lucky Cat Mask', 0, { luk: 3 }, 'boss'], pumpkin: ['Pumpkin Head', 0, { hp: 120, luk: 1 }, 'boss'], festive: ['Lanternfall Cap', 12000, { hp: 60, sp: 15 }, 'toymaker'], pudding: ['Steaming Pudding', 0, { hpp: 1, luk: 1 }, 'boss'], witch: ['Candler\'s Pointed Hat', 32000, { matkp: 1 }, 'candler'], neon: ['Neon Mohawk', 26000, { aspdp: 1 }, 'noodler'], crownk: ['Keepholder\'s Crown', 0, { hpp: 1, spp: 1 }, 'keep'],
  beacon: ['Tiny Lighthouse', 0, { hit: 4, hpp: 1 }, 'watch'], loco: ['Branch Line', 0, { movep: 1, hp: 60 }, 'boss'], press: ['Press Hat', 0, { luk: 2 }, 'press'], tinstar: ['Deputy\'s Hat', 0, { movep: 1, crit: 1 }, 'wanted'], railcap: ['Guard\'s Cap', 0, { hpp: 1 }, 'express'],
  whale: ['Very Small Sky Whale', 0, { hp: 80, flee: 3 }, 'boss'],
  goldbug: ['Gold Bug', 0, { dropp: 2 }, 'chart'], dawn: ['First Light', 0, { xpp: 5 }, 'rebirth'], jockey: ['Racing Silks Cap', 0, { movep: 2 }, 'derby'],
  laurel: ['Laurels of the First Hundred', 0, { luk: 2 }, 'feat'], plushie: ['Plush Passenger', 0, { hp: 100 }, 'feat'], cat2: ['Hollow Cat Ears', 0, { agi: 2 }, 'feat'],
  // from Cosimo Felt, who does not sell them: see hatter.js
  cloud: ['A Cloud of One\'s Own', 0, { spregen: 3 }, 'hatter'], tree: ['A Year in a Pot', 0, { vit: 1 }, 'hatter'], jack: ['Not Again', 0, { flee: 3 }, 'hatter'], pop: ['Something Worth Watching', 0, { luk: 2 }, 'hatter'], gramo: ['His Master\'s Hat', 0, { sp: 25 }, 'hatter'], kettle: ['Four O\'Clock', 0, { hpregen: 0.1 }, 'hatter'],
  bowl: ['A Gentleman, Swimming', 0, { sp: 30, mdef: 2 }, 'hatter'], camp: ['Bring Your Own Marshmallow', 0, { hp: 90 }, 'hatter'], mill: ['Do Not Tilt', 0, { movep: 1, str: 1 }, 'hatter'], hive: ['They Live Here', 0, { atk: 5 }, 'hatter'], nest: ['Land, Possibly', 0, { hit: 4 }, 'hatter'], brol: ['Better Safe', 0, { def: 3 }, 'hatter'],
  globe: ['Somebody Is Home', 0, { mdef: 5 }, 'hatter'], tub: ['The Duck Was Extra', 0, { hp: 120, spregen: 3 }, 'hatter'], boo: ['Do Not Look Now', 0, { flee: 4, sp: 30 }, 'hatter'], volc: ['Dormant, They Said', 0, { crit: 2 }, 'hatter'], orr: ['Everything Goes Round', 0, { castp: 2 }, 'hatter'], ufo: ['Take Me, Then', 0, { atkp: 1, matkp: 1 }, 'hatter'],
  felt: ['The One That Fits', 0, { str: 1, agi: 1, vit: 1, int: 1, dex: 1, luk: 1 }, 'hatter'],
  deer: ['The Assistant\'s Hat', 0, { hit: 3, dropp: 1 }, 'case'], moonmoth: ['Moonlit Feelers', 0, { sp: 60, mdef: 3 }, 'case'], twelve: ['A House of One\'s Own', 0, { hpp: 1, spregen: 4 }, 'house'], mayor: ['A Mayor\'s Hat', 0, { xpp: 1, dropp: 1 }, 'island'], nettle0: ['Upper Nettle Kerchief', 0, { hpregen: 0.1 }, 'war'], nettle1: ['Lower Nettle Kerchief', 0, { hpregen: 0.1 }, 'war'], curd: ['The Cheese, Smaller', 0, { hpp: 1, def: 3 }, 'war'], pail: ['Milk Pail', 0, { def: 4, mdef: 2 }, 'war'], broody: ['A Goose Who Lives Here Now', 0, { movep: 2, hit: 4 }, 'war'], delver: ['Surveyor\'s Helmet, With Candle', 0, { hpp: 1, mdef: 4 }, 'under'], carrier: ['Night Carrier\'s Cap', 0, { hp: 80, movep: 1 }, 'tale'], windup: ['Wound Up', 0, { hpp: 1, spregen: 4 }, 'under'], bedding: ['Everything That Came Up', 0, { hpregen: 0.1, luk: 2 }, 'garden'], skyrocket: ['Do Not Nod', 0, { crit: 2, movep: 1 }, 'rockets'],
};
for (const [k, [name, price, mods, from]] of Object.entries(COSTUMES)) add(`cos_${k}`, { name, kind: 'gear', slot: 'costume', look: k, tier: 0, lvl: 1, price: price || 8000, mods, cards: 0, unique: true, from, icon: `hat:${k}`, desc: 'A costume. It shows over whatever you wear.' });
export const BOSS_COSTUME = { nineforty: 'cos_loco', tidemaw: 'cos_fin', lumora: 'cos_moth', orrery: 'cos_cogs', rootfather: 'cos_antler', oneiros: 'cos_moon', nhalzur: 'cos_cat2', dreamjester: 'cos_jester', lullsheep: 'cos_ram', basso: 'cos_mask', manekitron: 'cos_neko', pumpkinregent: 'cos_pumpkin', grimbuck: 'cos_pudding', windrose: 'cos_whale' };

// ---- companions: a hatched egg follows its owner and shares a gift that grows with the bond
export const PETS = {
  glimmop: ['Glimmop', { hpp: 0.6 }, 3000], moonhare: ['Moonhare', { movep: 0.7 }, 5000], buzzbit: ['Buzzbit', { aspdp: 0.6 }, 5000], petalwing: ['Petalwing', { flee: 1.4 }, 0], shellmop: ['Shellmop', { def: 1.6 }, 0], pebblecrab: ['Pebble Crab', { dmgred: 0.35 }, 0],
  glowmoth: ['Glowmoth', { spregen: 3 }, 0], cogbeetle: ['Cogbeetle', { hit: 1.6 }, 0], tomeling: ['Biting Tome', { matkp: 0.55 }, 0], clockowl: ['Clockwork Owl', { castp: 0.7 }, 0], sparkwisp: ['Spark Wisp', { crit: 0.7 }, 0], glacierhare: ['Glacier Hare', { agi: 0.8 }, 0],
  magmop: ['Magmop', { atkp: 0.55 }, 0], starwing: ['Starwing', { dropp: 1.2 }, 0], dartfrog: ['Dart Frog', { luk: 1.2 }, 0], lullsheep: ['Lullsheep', { xpp: 0.8 }, 0], plushling: ['Plushling', { hpp: 0.7, vit: 0.4 }, 0], papercrane: ['Paper Crane', { atkp: 0.4, matkp: 0.4 }, 0],
  brineprancer: ['Brine Prancer', { sp: 12, spp: 0.4 }, 0], glitchcat: ['Glitchcat', { crit: 0.5, luk: 0.6 }, 0], spambot: ['Spambot', { dropp: 1, xpp: 0.3 }, 0], snowling: ['Snowling', { mdef: 2, spp: 0.4 }, 0], giftmimic: ['Unwrapped', { dropp: 1.2, luk: 0.4 }, 0], pumpling: ['Pumpling', { hpp: 0.4, luk: 0.8 }, 0], lampghost: ['Lamplight Ghost', { matkp: 0.35, spp: 0.5 }, 0],
  kiteling: ['Loose Kite', { movep: 0.5, flee: 0.8 }, 0], balloonsquid: ['Balloon Squid', { hpp: 0.5, sp: 8 }, 0],
  cloudlamb: ['Cloudlamb', { mdef: 2, hpp: 0.3 }, 0], puddling: ['Puddling', { hp: 30, movep: 0.4 }, 0], bowworm: ['Bowworm', { luk: 0.8, dropp: 0.6 }, 0],
  tumblebur: ['Tumblebur', { movep: 0.5, agi: 0.4 }, 0], royalgrub: ['Royal Grub', { hpp: 0.4, spp: 0.4 }, 0], quickhare: ['Quicksilver Hare', { agi: 0.6, crit: 0.4 }, 0], inkblot: ['Inkblot', { matkp: 0.4, sp: 8 }, 0], cymbalmonkey: ['Cymbal Monkey', { aspdp: 0.6, luk: 0.5 }, 0], polisher: ['Corridor Polisher', { def: 2, movep: 0.4 }, 0],
  goose: ['Goose', { atkp: 0.45, hpp: 0.3 }, 0], hen: ['Hen', { hpregen: 0.08, luk: 0.6 }, 0], cat: ['Cat', { flee: 1, crit: 0.4 }, 0], magpie: ['Magpie', { dropp: 1, luk: 0.6 }, 0],
};
// Mounts are learned from an item and ridden outside of combat.
export const MOUNTS = { leaf: ['Great Leaf', 24000, 10, 'tailor'], board: ['Hoverboard', 60000, 20, 'vael'], rug: ['Harbor Carpet', 0, 20, 'seal'], manta: ['Tame Skimray', 0, 15, 'boss'], tome: ['Overdue Folio', 0, 30, 'boss'], cloud: ['Pocket Cloud', 0, 30, 'spire'], comet: ['Comet Shard', 0, 40, 'craft'], sleigh: ['Express Sleigh', 48000, 30, 'toymaker'], basket: ['Retired Balloon Basket', 72000, 40, 'kitemaker'] };
export const MOUNT_SPEED = 45;
for (const [k, [name, price, lvl]] of Object.entries(MOUNTS)) add(`mnt_${k}`, { name, kind: 'mount', mount: k, lvl, price: price || 20000, icon: `mnt:${k}`, desc: `Ride it for +${MOUNT_SPEED}% speed. Fighting or being hit makes you hop off.` });
export const BOND_CAP = 10;
export const bondNeed = (b) => 40 + b * b * 25; // shared kills to the next bond level
for (const [k, [name, , price]] of Object.entries(PETS)) add(`egg_${k}`, { name: `${name} Egg`, kind: 'egg', pet: k, price: price || 4000, icon: `egg:${MOBS[k].el}`, desc: `Hatches a ${name} companion.` });
Object.assign(ITEMS.egg_cat, { name: 'Box With a Cat in It', desc: 'It was not in there when you put the box down. Opens into a Cat companion.' });
export const petMods = (p) => { const m = {}; for (const [k, v] of Object.entries(PETS[p.id][1])) m[k] = +(v * (2 + p.b)).toFixed(2); return m; };

// ---- cards
for (const m of Object.values(MOBS)) if (!m.hid) {
  const slot = m.card[0] === 'accessory' ? 'acc' : m.card[0];
  add(`card_${m.id}`, { name: `${m.name} Card`, kind: 'card', slot, mods: m.card[1], price: m.boss ? 50000 : 300 + m.level * 60, icon: m.boss ? 'card:boss' : 'card:mob', mob: m.id });
}

export const tierForLevel = (l) => { let t = 0; TIER_LV.forEach((x, i) => { if (l + 3 >= x) t = i; }); return t; };
const gearByTier = TIER_LV.map((_, t) => Object.values(ITEMS).filter((i) => i.kind === 'gear' && !i.unique && i.tier === t).map((i) => i.id));
// drop table for a monster: [item, chance, min, max]
export function dropsOf(m) {
  if (m.hid) return []; const d = [[RACE_MAT[m.race], 0.55, 1, m.size === 'L' ? 3 : 2]];
  const pot = m.level < 14 ? 'potion_s' : m.level < 30 ? 'potion_m' : m.level < 46 ? 'potion_l' : 'potion_x';
  d.push([pot, 0.09, 1, 1], [m.level < 22 ? 'ether_s' : m.level < 44 ? 'ether_m' : 'ether_l', 0.05, 1, 1]);
  if (m.level >= 5 && m.level <= 32) d.push(['runeshard', 0.14, 1, 1]);
  if (m.level >= 28) d.push(['starcore', 0.11, 1, 1]);
  if (m.level >= 8) d.push(['aetherore', 0.02, 1, 1], ['staralloy', 0.012, 1, 1]);
  d.push([`card_${m.id}`, m.boss ? 0.12 : 0.01, 1, 1]);
  if (PETS[m.id]) d.push([`egg_${m.id}`, 0.007, 1, 1]);
  if (m.race === 'machine' && m.level >= 28 && m.level < 54) d.push(['clockwork', 0.12, 1, 1]);
  if (m.level >= 60) d.push(['dreamsilk', 0.08, 1, 1]);
  if (BOSS_COSTUME[m.id]) d.push([BOSS_COSTUME[m.id], m.boss ? 0.15 : 0.004, 1, 1]);
  if (m.id === 'pearlmaw') d.push(['pearl', 0.06, 1, 1]); if (m.id === 'tidemaw') d.push(['mnt_manta', 0.12, 1, 1]); if (m.id === 'orrery') d.push(['mnt_tome', 0.12, 1, 1]);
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
  angler: ['chart', 'potion_s', 'potion_m', 'ether_s', 'blinkchip', 'beacon', 'f_minnow', ...upTo(2, (i) => i.tier === 1 || i.tier === 2 && i.slot === 'weapon')],
  tailor: Object.keys(COSTUMES).filter((k) => COSTUMES[k][3] === 'tailor').map((k) => `cos_${k}`).concat('mnt_leaf'),
  pets: ['egg_glimmop', 'egg_moonhare', 'egg_buzzbit', 'potion_l', 'beacon'],
  vael: ['potion_l', 'potion_x', 'ether_m', 'ether_l', 'scrubber', 'blinkchip', 'beacon', 'stim', 'ration', 'aetherore', 'staralloy', 'mnt_board', ...upTo(5, (i) => i.tier >= 4 || i.slot === 'acc')],
  toymaker: ['potion_m', 'potion_l', 'ether_m', 'tonic', 'scrubber', 'beacon', 'ration', 'aetherore', 'cos_festive', 'mnt_sleigh'],
  kitemaker: ['potion_l', 'potion_x', 'ether_m', 'ether_l', 'tonic', 'scrubber', 'blinkchip', 'beacon', 'stim', 'aetherore', 'staralloy', 'mnt_basket'],
  candler: ['potion_l', 'potion_x', 'ether_m', 'ether_l', 'tonic', 'scrubber', 'beacon', 'stim', 'aetherore', 'staralloy', 'cos_witch'],
  noodler: ['nd_miso', 'nd_volt', 'nd_void', 'potion_l', 'potion_x', 'ether_m', 'ether_l', 'stim', 'scrubber', 'beacon', 'cos_neon'],
  tacker: ['potion_x', 'potion_l', 'ether_l', 'tonic', 'beacon', 'blinkchip', ...upTo(6, (i) => i.tier >= 5)],
  limpet: ['potion_l', 'ether_l', 'tonic', 'beacon', 'blinkchip', ...upTo(5, (i) => i.tier >= 4)],
  steep: ['potion_l', 'ether_l', 'tonic', 'beacon', 'blinkchip', ...upTo(6, (i) => i.tier >= 5)],
  weatherman: ['potion_s', 'potion_m', 'ether_s', 'tonic', 'beacon', 'blinkchip', ...upTo(2, (i) => i.tier === 1 || i.tier === 2 && i.slot === 'weapon')],
  barkeep: ['potion_s', 'potion_m', 'ether_s', 'ether_m', 'tonic', 'stim', 'scrubber', 'blinkchip', 'beacon', 'ration', ...upTo(3, (i) => i.tier === 2 && i.slot === 'weapon')],
  veteran: ['potion_m', 'potion_l', 'ether_m', 'tonic', 'scrubber', 'blinkchip', 'beacon', 'stim', 'aetherore'],
  salter: ['potion_m', 'potion_l', 'ether_m', 'ether_l', 'tonic', 'scrubber', 'blinkchip', 'beacon', 'stim', 'aetherore', 'staralloy'],
  librarian: ['potion_l', 'potion_x', 'ether_m', 'ether_l', 'tonic', 'scrubber', 'blinkchip', 'beacon', 'stim', 'aetherore', 'staralloy'],
  explorer: ['potion_l', 'potion_x', 'ether_l', 'tonic', 'ration', 'scrubber', 'blinkchip', 'beacon', 'stim', 'aetherore', 'staralloy'],
  trolley: ['potion_x', 'ether_l', 'tonic', 'ration', 'scrubber', 'blinkchip', 'beacon', 'stim', 'aetherore', 'staralloy'],
  lastlight: ['potion_x', 'ether_l', 'tonic', 'elixir', 'ration', 'scrubber', 'blinkchip', 'beacon', 'stim', 'aetherore', 'staralloy'],
  umberto: ['potion_x', 'ether_l', 'tonic', 'clover', 'ration', 'scrubber', 'blinkchip', 'beacon', 'stim', 'staralloy'],
  stray: ['potion_x', 'ether_l', 'tonic', 'ration', 'scrubber', 'blinkchip', 'beacon', 'stim', 'aetherore', 'staralloy'],
  voice: ['potion_x', 'ether_l', 'tonic', 'elixir', 'ration', 'scrubber', 'blinkchip', 'beacon', 'stim', 'aetherore', 'staralloy'],
  spire: [],
};
// priced in tokens instead of credits: item -> [token, amount]
export const TOKEN_SHOP = {
  glass: { elixir: ['glass', 3], tonic: ['glass', 2], clover: ['glass', 4], staralloy: ['glass', 3], runeshard: ['glass', 2], starcore: ['glass', 4], dreamsilk: ['glass', 8], pearl: ['glass', 6], riftshard: ['glass', 4], cos_starhat: ['glass', 120] },
  banner: { cos_crownk: ['banner', 30], egg_spambot: ['banner', 40], elixir: ['banner', 4], staralloy: ['banner', 2], aetherore: ['banner', 1], tonic: ['banner', 2], riftshard: ['banner', 3] },
  spire: { r_spire1: ['sigil', 40], r_spire2: ['sigil', 160], r_spire3: ['sigil', 420], cos_devil: ['sigil', 60], cos_halo: ['sigil', 60], cos_crown: ['sigil', 45], cos_starhat: ['sigil', 120], cos_visor: ['sigil', 120], egg_papercrane: ['sigil', 150], mnt_cloud: ['sigil', 140], elixir: ['sigil', 6], staralloy: ['sigil', 3], aetherore: ['sigil', 2] },
  rind: { cos_nettle0: ['rind', 15], cos_nettle1: ['rind', 15], cos_pail: ['rind', 40], cos_curd: ['rind', 80], cos_broody: ['rind', 140], tonic: ['rind', 4], elixir: ['rind', 6], staralloy: ['rind', 4], aetherore: ['rind', 3], runeshard: ['rind', 2], starcore: ['rind', 5], dreamsilk: ['rind', 10] },
  seal: { tonic: ['seal', 3], clover: ['seal', 3], staralloy: ['seal', 3], aetherore: ['seal', 2], egg_petalwing: ['seal', 30], egg_cogbeetle: ['seal', 30], egg_starwing: ['seal', 60], cos_plushie: ['seal', 50], mnt_rug: ['seal', 45], starcore: ['seal', 1], runeshard: ['seal', 1] },
};
export const sellPrice = (it) => Math.max(1, Math.floor(it.price * (it.kind === 'gear' ? 0.25 : it.kind === 'mat' ? 1 : 0.4)));
export const canWear = (it, c) => it.kind === 'gear' && c.level >= it.lvl && (!it.lines || it.lines.includes(c.line) || (c.line === 'novice' && (!it.unique || it.uq))); // somebody without a calling tries everything on

export const MOD_NAME = {
  str: 'STR', agi: 'AGI', vit: 'VIT', int: 'INT', dex: 'DEX', luk: 'LUK', atk: 'ATK', matk: 'MATK', def: 'DEF', mdef: 'MDEF', hp: 'Max HP', sp: 'Max SP', hpp: 'Max HP %', spp: 'Max SP %', atkp: 'ATK %', matkp: 'MATK %',
  hit: 'HIT', flee: 'FLEE', crit: 'Critical %', critdmg: 'Critical damage %', aspdp: 'Attack speed %', movep: 'Move speed %', castp: 'Cast time -%', dmgred: 'Damage taken -%', xpp: 'Experience %', dropp: 'Drop chance %', reflect: 'Reflect %', lifesteal: 'Life steal %',
  hpregen: 'HP regen %', spregen: 'SP regen %', healp: 'Healing %', sump: 'Spirit power %', range: 'Range', defp: 'DEF %', cdp: 'Skill cooldowns -%', spc: 'SP costs -%', rage: 'Damage when badly hurt %', dbl: 'Chance to strike twice %', wall: 'Barrier, share of max HP %', shapep: 'Stronger shapes %', spare: 'The shape dies instead of you, HP left %', nott: 'Gets up again with HP %',
};
const cap = (s) => s[0].toUpperCase() + s.slice(1);
export function describeMods(mods) {
  const out = [];
  for (const [k, v] of Object.entries(mods)) {
    if (k === 'vs') for (const [r, n] of Object.entries(v)) out.push(`+${n}% damage to ${r === 'boss' ? 'bosses' : r}`);
    else if (k === 'res') for (const [e, n] of Object.entries(v)) out.push(`-${n}% ${e} damage taken`);
    else if (k === 'endow') out.push(`Attacks become ${v}`);
    else if (k === 'statusp') out.push(`${Math.round(v[1] * 100)}% chance to cause ${cap(v[0])}`);
    else { const n = MOD_NAME[k] || k, neg = n.endsWith(' -%'), p = neg || n.endsWith(' %'); out.push(`${p ? n.slice(0, neg ? -3 : -2) : n} ${neg ? (v > 0 ? '-' : '+') : v > 0 ? '+' : v < 0 ? '-' : ''}${Math.abs(v)}${p ? '%' : ''}`); }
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
