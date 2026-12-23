// 79 monsters. Sprite id = key (see art/monsters.py). Stats grow from the level curves in formulas.js.
// [name, level, race, element, size, options, card]
// options: hp/atk/def/spd/xp multipliers, ag (aggressive), as (assists), rg (attack range), mg (magic),
// st [status, chance, seconds], boss, fly, slam { every, r, mult, el } telegraphed area attack, adds [id, n]
const M = {
  // Glimmer Meadows
  glimmop: ['Glimmop', 1, 'slime', 'frost', 'S', { hp: 0.8, atk: 0.7, spd: 0.8 }, ['armor', { hp: 60 }]],
  moonhare: ['Moonhare', 2, 'beast', 'neutral', 'S', { hp: 0.9 }, ['boots', { agi: 2 }]],
  buzzbit: ['Buzzbit', 3, 'machine', 'volt', 'S', { hp: 0.8, fly: 1, spd: 1.1 }, ['weapon', { aspdp: 3 }]],
  sporeling: ['Sporeling', 5, 'plant', 'terra', 'S', { spd: 0.7, st: ['poison', 0.15, 6] }, ['armor', { hpregen: 0.3 }]],
  dewtoad: ['Dewtoad', 6, 'beast', 'frost', 'S', { hp: 1.1, rg: 2.4 }, ['head', { int: 2 }]],
  petalwing: ['Petalwing', 7, 'spirit', 'terra', 'S', { fly: 1, spd: 1.2, hp: 0.8 }, ['cloak', { flee: 6 }]],
  honeymop: ['Honeymop', 8, 'slime', 'terra', 'M', { hp: 1.7, spd: 0.7, xp: 1.5 }, ['armor', { hpp: 4 }]],
  puffcap: ['Puffcap', 10, 'plant', 'terra', 'M', { hp: 1.3, spd: 0.7, ag: 1, st: ['blind', 0.2, 4] }, ['weapon', { vs: { plant: 12 } }]],
  // Rustwood
  gloombat: ['Gloombat', 11, 'beast', 'void', 'S', { fly: 1, spd: 1.3, ag: 1, hp: 0.75 }, ['weapon', { lifesteal: 1 }]],
  rustwolf: ['Rust Wolf', 12, 'beast', 'neutral', 'M', { ag: 1, as: 1, spd: 1.3 }, ['weapon', { atk: 12 }]],
  thornling: ['Thornling', 13, 'plant', 'terra', 'M', { spd: 0.5, atk: 1.2, rg: 2 }, ['boots', { dex: 2 }]],
  cogbeetle: ['Cogbeetle', 14, 'machine', 'volt', 'M', { fly: 1, def: 2, hp: 1.1 }, ['armor', { def: 6 }]],
  raider: ['Wood Raider', 15, 'humanoid', 'neutral', 'M', { ag: 1, as: 1, spd: 1.1 }, ['weapon', { vs: { humanoid: 12 } }]],
  hollowhare: ['Hollowhare', 16, 'beast', 'void', 'M', { ag: 1, spd: 1.3, atk: 1.15 }, ['boots', { movep: 4 }]],
  timbermimic: ['Timber Mimic', 17, 'spirit', 'neutral', 'M', { ag: 1, atk: 1.3, hp: 1.2, xp: 1.4 }, ['accessory', { luk: 4 }]],
  mossgolem: ['Moss Golem', 19, 'golem', 'terra', 'L', { hp: 1.9, def: 2.4, spd: 0.6, atk: 1.2, xp: 1.6 }, ['armor', { vit: 3 }]],
  bramble: ['Elder Bramble', 22, 'plant', 'terra', 'L', { boss: 1, hp: 22, atk: 1.5, def: 2, spd: 0.7, xp: 30, slam: { every: 7, r: 3.4, mult: 1.9, el: 'terra' }, adds: ['thornling', 3] }, ['armor', { hpp: 10, res: { terra: 30 } }]],
  // Luminous Mire
  mirejelly: ['Mire Jelly', 18, 'slime', 'frost', 'M', { fly: 1, spd: 0.7, rg: 3, mg: 1 }, ['cloak', { mdef: 8 }]],
  bogtoad: ['Bog Toad', 20, 'beast', 'terra', 'M', { hp: 1.4, rg: 2.6, st: ['slow', 0.25, 3] }, ['head', { hp: 220 }]],
  leechworm: ['Leechworm', 20, 'beast', 'void', 'S', { ag: 1, as: 1, hp: 0.8 }, ['weapon', { lifesteal: 2 }]],
  venomcap: ['Venomcap', 21, 'plant', 'terra', 'M', { spd: 0.8, st: ['poison', 0.4, 8] }, ['weapon', { statusp: ['poison', 0.06, 6] }]],
  fenwisp: ['Fen Wisp', 22, 'spirit', 'void', 'S', { fly: 1, rg: 6, mg: 1, ag: 1, hp: 0.8 }, ['weapon', { matk: 16 }]],
  mirestalker: ['Mire Stalker', 23, 'beast', 'terra', 'M', { ag: 1, as: 1, spd: 1.35, atk: 1.1 }, ['boots', { agi: 4 }]],
  gulper: ['Gulper', 24, 'plant', 'terra', 'L', { spd: 0.5, hp: 1.6, atk: 1.35, rg: 2.4 }, ['weapon', { vs: { beast: 14 } }]],
  sporeacolyte: ['Spore Acolyte', 25, 'humanoid', 'terra', 'M', { ag: 1, rg: 6, mg: 1, st: ['silence', 0.15, 3] }, ['head', { int: 4 }]],
  mothergulp: ['Mother Gulp', 28, 'beast', 'frost', 'L', { boss: 1, hp: 24, atk: 1.5, def: 1.6, spd: 0.9, xp: 32, slam: { every: 6, r: 3.6, mult: 2, el: 'frost' }, adds: ['bogtoad', 3] }, ['head', { hpp: 8, healp: 10 }]],
  // Chrome Dunes
  wisp: ['Sand Wisp', 26, 'spirit', 'fire', 'S', { fly: 1, rg: 6, mg: 1, hp: 0.8 }, ['weapon', { endow: 'fire' }]],
  scorpion: ['Scrap Scorpion', 27, 'machine', 'volt', 'M', { ag: 1, def: 1.8, st: ['poison', 0.25, 6] }, ['weapon', { vs: { machine: 14 } }]],
  vulturebot: ['Vulturebot', 28, 'machine', 'neutral', 'M', { fly: 1, ag: 1, spd: 1.4 }, ['weapon', { hit: 14 }]],
  sandworm: ['Sandworm', 29, 'beast', 'terra', 'M', { ag: 1, hp: 1.3, atk: 1.1 }, ['boots', { vit: 4 }]],
  sunmantis: ['Sun Mantis', 30, 'beast', 'fire', 'M', { ag: 1, atk: 1.3, spd: 1.2, hp: 0.9 }, ['weapon', { crit: 6 }]],
  miragejelly: ['Mirage Jelly', 31, 'slime', 'light', 'M', { fly: 1, rg: 4, mg: 1, st: ['blind', 0.3, 4] }, ['cloak', { flee: 14 }]],
  saltgolem: ['Salt Golem', 33, 'golem', 'terra', 'L', { hp: 2, def: 2.6, spd: 0.6, atk: 1.2, xp: 1.7 }, ['armor', { dmgred: 3 }]],
  dunechief: ['Dune Chief', 34, 'humanoid', 'fire', 'M', { ag: 1, as: 1, hp: 1.5, atk: 1.25, xp: 1.5 }, ['weapon', { str: 5 }]],
  sandmaw: ['Sandmaw', 36, 'dragon', 'terra', 'L', { boss: 1, hp: 26, atk: 1.6, def: 2, spd: 1.1, xp: 34, slam: { every: 6, r: 4, mult: 2.1, el: 'terra' }, adds: ['sandworm', 4] }, ['weapon', { atkp: 7, vs: { boss: 10 } }]],
  // The Underhull
  drone: ['Sentry Drone', 34, 'machine', 'volt', 'S', { fly: 1, ag: 1, rg: 6, hp: 0.9 }, ['weapon', { dex: 5 }]],
  weldbug: ['Weldbug', 35, 'machine', 'fire', 'M', { fly: 1, ag: 1, as: 1, st: ['burn', 0.25, 4] }, ['armor', { res: { fire: 25 } }]],
  coolantmop: ['Coolant Mop', 35, 'slime', 'frost', 'M', { hp: 1.5, st: ['slow', 0.4, 3] }, ['armor', { res: { frost: 25 } }]],
  cableworm: ['Cableworm', 36, 'machine', 'volt', 'M', { ag: 1, st: ['stun', 0.1, 1.2] }, ['armor', { res: { volt: 25 } }]],
  crawler: ['Hull Crawler', 37, 'machine', 'void', 'M', { ag: 1, as: 1, spd: 1.3 }, ['boots', { flee: 10, movep: 3 }]],
  sparkwisp: ['Spark Wisp', 38, 'spirit', 'volt', 'S', { fly: 1, rg: 7, mg: 1, ag: 1, hp: 0.85 }, ['weapon', { endow: 'volt' }]],
  gunwalker: ['Gunwalker', 39, 'machine', 'neutral', 'M', { ag: 1, rg: 7, def: 1.6, atk: 1.1 }, ['accessory', { hit: 10, dex: 3 }]],
  cratemimic: ['Crate Mimic', 40, 'spirit', 'void', 'M', { ag: 1, atk: 1.4, hp: 1.3, xp: 1.5 }, ['accessory', { luk: 6, crit: 3 }]],
  trooper: ['Husk Trooper', 41, 'undead', 'void', 'M', { ag: 1, as: 1, hp: 1.4, atk: 1.15 }, ['weapon', { vs: { undead: 16 } }]],
  warden: ['Warden MK-IX', 44, 'machine', 'volt', 'L', { boss: 1, hp: 28, atk: 1.6, def: 3, spd: 0.8, rg: 2.4, xp: 36, slam: { every: 5.5, r: 4, mult: 2, el: 'volt' }, adds: ['drone', 4] }, ['armor', { dmgred: 7, def: 12 }]],
  // Frostglass Reach
  glacierhare: ['Glacier Hare', 42, 'beast', 'frost', 'M', { spd: 1.4, hp: 0.9 }, ['boots', { agi: 6 }]],
  icebat: ['Ice Bat', 43, 'beast', 'frost', 'M', { fly: 1, ag: 1, spd: 1.4 }, ['weapon', { endow: 'frost' }]],
  froststalker: ['Frost Stalker', 44, 'beast', 'frost', 'M', { ag: 1, as: 1, spd: 1.4, atk: 1.1 }, ['weapon', { atk: 26 }]],
  rimejelly: ['Rime Jelly', 45, 'slime', 'frost', 'M', { fly: 1, rg: 5, mg: 1, st: ['freeze', 0.12, 1.5] }, ['cloak', { mdef: 16 }]],
  icewraith: ['Ice Wraith', 46, 'undead', 'frost', 'M', { fly: 1, ag: 1, rg: 5, mg: 1, atk: 1.15 }, ['head', { int: 6, matk: 10 }]],
  frostdrake: ['Frost Drake', 48, 'dragon', 'frost', 'M', { ag: 1, hp: 1.6, atk: 1.25, rg: 4, xp: 1.5 }, ['weapon', { vs: { dragon: 18 } }]],
  crystalgolem: ['Crystal Golem', 48, 'golem', 'light', 'L', { hp: 2.2, def: 2.8, spd: 0.6, atk: 1.25, xp: 1.8 }, ['armor', { reflect: 8 }]],
  frostknight: ['Fallen Frostknight', 50, 'undead', 'frost', 'M', { ag: 1, as: 1, hp: 1.5, atk: 1.3, def: 1.8, xp: 1.5 }, ['weapon', { str: 7 }]],
  aurorawyrm: ['Aurora Wyrm', 52, 'dragon', 'light', 'L', { boss: 1, hp: 30, atk: 1.6, def: 2.2, spd: 1.1, rg: 4, xp: 38, slam: { every: 5.5, r: 4.4, mult: 2, el: 'frost' }, adds: ['frostdrake', 3] }, ['cloak', { mdef: 20, res: { frost: 40, void: 20 } }]],
  // Ember Foundry
  magmop: ['Magmop', 49, 'slime', 'fire', 'M', { hp: 1.4, st: ['burn', 0.3, 4] }, ['weapon', { statusp: ['burn', 0.08, 4] }]],
  cinderhound: ['Cinderhound', 50, 'beast', 'fire', 'M', { ag: 1, as: 1, spd: 1.45 }, ['weapon', { aspdp: 8 }]],
  firemantis: ['Fire Mantis', 51, 'beast', 'fire', 'M', { ag: 1, atk: 1.4, spd: 1.2 }, ['weapon', { crit: 10, critdmg: 10 }]],
  forgewalker: ['Forgewalker', 52, 'machine', 'fire', 'M', { ag: 1, rg: 7, def: 1.8, atk: 1.15 }, ['weapon', { vs: { golem: 18 } }]],
  ashwraith: ['Ash Wraith', 53, 'undead', 'fire', 'M', { fly: 1, ag: 1, rg: 5, mg: 1, atk: 1.15 }, ['weapon', { matk: 32 }]],
  pyromancer: ['Pyromancer', 54, 'humanoid', 'fire', 'M', { ag: 1, as: 1, rg: 7, mg: 1, atk: 1.25 }, ['head', { matkp: 6 }]],
  emberdrake: ['Ember Drake', 55, 'dragon', 'fire', 'M', { ag: 1, hp: 1.7, atk: 1.3, rg: 4, xp: 1.6 }, ['armor', { res: { fire: 40 }, hpp: 4 }]],
  slaggolem: ['Slag Golem', 55, 'golem', 'fire', 'L', { hp: 2.3, def: 3, spd: 0.6, atk: 1.3, xp: 1.8 }, ['armor', { def: 20 }]],
  vulkar: ['Vulkar, Furnace King', 57, 'golem', 'fire', 'L', { boss: 1, hp: 32, atk: 1.7, def: 3, spd: 0.7, xp: 40, slam: { every: 5, r: 4.4, mult: 2.1, el: 'fire' }, adds: ['magmop', 4] }, ['weapon', { atkp: 10, matkp: 10, endow: 'fire' }]],
  // Shattered Orbit
  comethare: ['Comet Hare', 53, 'beast', 'light', 'M', { spd: 1.6, xp: 1.2 }, ['boots', { movep: 8 }]],
  starwing: ['Starwing', 54, 'spirit', 'light', 'M', { fly: 1, ag: 1, spd: 1.4 }, ['weapon', { endow: 'light' }]],
  nebulajelly: ['Nebula Jelly', 55, 'slime', 'void', 'M', { fly: 1, rg: 5, mg: 1, hp: 1.3, st: ['silence', 0.2, 3] }, ['cloak', { spp: 10 }]],
  starspawn: ['Star Spawn', 56, 'alien', 'void', 'M', { fly: 1, ag: 1, rg: 3, atk: 1.2 }, ['weapon', { vs: { alien: 18 } }]],
  sentinel: ['Orbital Sentinel', 57, 'machine', 'light', 'M', { fly: 1, ag: 1, rg: 7, def: 1.8 }, ['weapon', { dex: 8, hit: 10 }]],
  lunarmantis: ['Lunar Mantis', 58, 'alien', 'light', 'M', { ag: 1, atk: 1.45, spd: 1.25 }, ['weapon', { critdmg: 25 }]],
  voidworm: ['Void Worm', 58, 'alien', 'void', 'M', { ag: 1, as: 1, hp: 1.5 }, ['armor', { res: { void: 35 } }]],
  prismite: ['Prismite', 59, 'golem', 'light', 'L', { hp: 2.2, def: 3, spd: 0.6, atk: 1.3, xp: 1.8 }, ['armor', { reflect: 12, def: 8 }]],
  starknight: ['Fallen Starknight', 60, 'undead', 'light', 'M', { ag: 1, as: 1, hp: 1.6, atk: 1.35, def: 2, xp: 1.6 }, ['weapon', { str: 9, atkp: 3 }]],
  // Core Sanctum
  voidacolyte: ['Void Acolyte', 58, 'humanoid', 'void', 'M', { ag: 1, as: 1, rg: 7, mg: 1, atk: 1.2 }, ['head', { int: 8, castp: 5 }]],
  eclipsehound: ['Eclipse Hound', 59, 'beast', 'void', 'M', { ag: 1, as: 1, spd: 1.5, atk: 1.2 }, ['weapon', { agi: 8 }]],
  voidwraith: ['Void Wraith', 60, 'undead', 'void', 'M', { fly: 1, ag: 1, rg: 5, mg: 1, atk: 1.25, hp: 1.2 }, ['weapon', { matk: 45 }]],
  watcher: ['The Watcher', 61, 'alien', 'void', 'L', { fly: 1, ag: 1, rg: 6, mg: 1, hp: 1.6, xp: 1.4 }, ['cloak', { dmgred: 4, mdef: 10 }]],
  abyssdrake: ['Abyss Drake', 62, 'dragon', 'void', 'L', { ag: 1, hp: 2, atk: 1.4, rg: 4, xp: 1.8 }, ['armor', { hpp: 10 }]],
  doomwalker: ['Doomwalker', 63, 'machine', 'void', 'L', { ag: 1, rg: 7, hp: 1.8, def: 2.4, atk: 1.3, xp: 1.8 }, ['weapon', { atk: 45 }]],
  nhalzur: ['Nhal\'Zur, the Hollow Star', 65, 'alien', 'void', 'L', { boss: 1, hp: 45, atk: 1.8, def: 3, spd: 0.9, rg: 5, mg: 1, fly: 1, xp: 60, slam: { every: 4.5, r: 5, mult: 2.1, el: 'void' }, adds: ['voidwraith', 4] }, ['accessory', { atkp: 8, matkp: 8, hpp: 8 }]],
};
// race -> common material, zone rank -> shared material
export const MOBS = {};
for (const [id, [name, level, race, el, size, o, card]] of Object.entries(M)) {
  MOBS[id] = { id, name, level, race, el, size, hp: 1, atk: 1, def: 1, spd: 1, xp: 1, ...o, card };
}
export const MOB_IDS = Object.keys(MOBS);
