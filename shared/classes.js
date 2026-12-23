// Eight class lines. Every line evolves twice: form 1 -> form 2 (base 20) -> form 3 (base 40).
// The sprite id of a form is line + tier, e.g. "vanguard2" (see art/heroes.py).
export const EVOLVE_BASE = [0, 20, 40]; // base level needed to become tier index+1
export const JOB_CAP = 20;              // job level cap in every tier
export const BASE_CAP = 70;

export const LINES = {
  vanguard: {
    forms: ['Vanguard', 'Runeguard', 'Aegis Paragon'], weapon: 'sword', armor: 'plate', range: 1.6, color: '#4fc8ff',
    hp: 1.5, sp: 0.6, pow: 0.8, aspd: 1.15, start: { str: 9, agi: 5, vit: 8, int: 1, dex: 6, luk: 1 },
    blurb: 'Front line. Sword, energy shield and a very loud taunt.',
    lore: ['A shield-bearer of the Haven watch.', 'Runes cut into plate, each one a promise.', 'The last wall between Haven and the Hollow Star.'],
  },
  arcanist: {
    forms: ['Arcanist', 'Voidweaver', 'Singularity Sage'], weapon: 'staff', armor: 'robe', range: 5.5, color: '#c78bff',
    hp: 0.75, sp: 1.5, aspd: 0.8, magic: true, start: { str: 1, agi: 3, vit: 3, int: 10, dex: 9, luk: 4 },
    blurb: 'Area magic. Fire, frost, volt and, later, black holes.',
    lore: ['A student of the light inside crystals.', 'Folds space and does not always fold it back.', 'Carries a collapsed star on a stick.'],
  },
  strider: {
    forms: ['Strider', 'Railhunter', 'Starpiercer'], weapon: 'bow', armor: 'leather', range: 7.5, color: '#6df29a',
    hp: 0.95, sp: 0.9, aspd: 1.05, dexAtk: true, start: { str: 3, agi: 8, vit: 3, int: 2, dex: 10, luk: 4 },
    blurb: 'Long range. Fast shots, traps and piercing rail arrows.',
    lore: ['Knows every trail out of the meadows.', 'Bow limbs replaced with magnetic rails.', 'Shoots down things that are still in orbit.'],
  },
  shade: {
    forms: ['Shade', 'Phasewalker', 'Eclipse Reaper'], weapon: 'dagger', armor: 'leather', range: 1.5, color: '#ff6b7d',
    hp: 1.05, sp: 0.8, aspd: 1.4, pow: 0.2, start: { str: 7, agi: 10, vit: 3, int: 1, dex: 5, luk: 4 },
    blurb: 'Speed and criticals. Twin blades, stealth and phase steps.',
    lore: ['Was never here. Neither was your purse.', 'Steps through walls between heartbeats.', 'Where the light ends, the harvest starts.'],
  },
  acolyte: {
    forms: ['Acolyte', 'Luminary', 'Seraph Archon'], weapon: 'mace', armor: 'robe', range: 4.5, color: '#ffe07a',
    hp: 0.95, sp: 1.3, aspd: 0.9, magic: true, start: { str: 2, agi: 3, vit: 6, int: 9, dex: 7, luk: 3 },
    blurb: 'Healer. Keeps the party standing and burns the void.',
    lore: ['Tends the wounded under the old hull.', 'Speaks with the ship\'s sleeping mind.', 'The mind answered, and gave them wings.'],
  },
  tinker: {
    forms: ['Tinker', 'Machinist', 'Titan Architect'], weapon: 'hammer', armor: 'plate', range: 1.6, color: '#ffa94d',
    hp: 1.3, sp: 0.8, aspd: 0.95, pow: 0.55, start: { str: 9, agi: 3, vit: 7, int: 3, dex: 6, luk: 2 },
    blurb: 'Hammers and machines. Turrets, bombs and a walking exo-frame.',
    lore: ['If it moves, oil it. If it does not, hit it.', 'Runs a boiler where others wear a cape.', 'Rebuilt the ship\'s arms, then wore them.'],
  },
  minstrel: {
    forms: ['Minstrel', 'Resonator', 'Starsinger'], weapon: 'lute', armor: 'leather', range: 6, color: '#ff8fc7',
    hp: 1.0, sp: 1.1, aspd: 1, dexAtk: true, start: { str: 3, agi: 7, vit: 4, int: 4, dex: 9, luk: 3 },
    blurb: 'Songs for the whole party, and noise for everyone else.',
    lore: ['Knows one song. It is a good one.', 'Plugged a lute into a starship. No regrets.', 'The stars hum along, slightly behind the beat.'],
  },
  caller: {
    forms: ['Wildcaller', 'Beastbinder', 'Astral Shepherd'], weapon: 'bell', armor: 'robe', range: 5.5, color: '#5fe3b4',
    hp: 0.95, sp: 1.35, aspd: 0.85, magic: true, start: { str: 2, agi: 4, vit: 5, int: 9, dex: 7, luk: 3 },
    blurb: 'Rings a bell, and spirits answer: a wolf, a moth and a very large bear.',
    lore: ['Rings the bell. Something in the grass rings back.', 'Shares a fire, and a name, with the pack.', 'Leads what the dead stars left behind.'],
  },
};
export const LINE_IDS = Object.keys(LINES);
export const formId = (line, tier) => line + tier;
export const formName = (line, tier) => LINES[line].forms[tier - 1];
export const HAIR_COLORS = ['Chestnut', 'Gold', 'Raven', 'Crimson', 'Silver', 'Azure', 'Mint', 'Violet'];
export const DYE_COLORS = ['Class', 'Scarlet', 'Amber', 'Moss', 'Teal', 'Cobalt', 'Violet', 'Rose'];
