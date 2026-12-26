import { spellOf } from './words.js';
import { MORE } from './skills2.js';
import { EXTRA, FULL } from './skills3.js';
// Per class line: 6 skills for the first form, and 5 for every later form on either road. The first of them are here; the ones that came later are in skills2.js and skills3.js. Values are [at level 1, per extra level].
// type: passive | hit | field | heal | buff | dash | summon | taunt | res | cleanse
// aim:  enemy | self | ally | ground | none
const P = (mods, desc, max = 5) => ({ type: 'passive', mods, desc, max });

const T = {
  vanguard: [
    // tier 1
    ['bash', 'Pulse Bash', { type: 'hit', aim: 'enemy', max: 10, sp: [6, 0.8], cd: 1.2, mult: [1.5, 0.2], status: ['stun', [0.08, 0.02], 1.5], desc: 'A heavy strike that can stun.' }],
    ['guardmastery', 'Shield Training', P({ def: [6, 4], hpp: [2, 2] }, 'More DEF and max HP.')],
    ['provoke', 'War Beacon', { type: 'taunt', aim: 'self', max: 5, sp: [10, 1], cd: 9, r: [4, 0.4], desc: 'Forces nearby enemies to attack you.' }],
    ['sweep', 'Arc Sweep', { type: 'hit', aim: 'self', max: 5, sp: [12, 2], cd: 4, mult: [1.4, 0.18], aoe: 2.4, kb: 1, req: { bash: 3 }, desc: 'Cuts everything around you and pushes it back.' }],
    // tier 2
    ['runeblade', 'Rune Edge', { v: 'rune!:cyan rise!:cyan slash!:cyan', type: 'buff', aim: 'self', max: 5, sp: [22, 3], cd: 20, dur: [60, 20], mods: { atkp: [6, 4], endow: 'light' }, req: { bash: 5 }, desc: 'Light-infused blade with more ATK.' }],
    ['charge', 'Ion Charge', { type: 'dash', aim: 'enemy', max: 5, sp: [15, 1], cd: 8, range: 7, mult: [1.8, 0.25], status: ['stun', [0.3, 0.1], 1.2], desc: 'Rush an enemy and stun it.' }],
    ['ironwill', 'Iron Will', P({ dmgred: [2, 2], mdef: [4, 3] }, 'Takes less damage from everything.')],
    ['spiral', 'Spiral Pierce', { type: 'hit', aim: 'enemy', max: 5, sp: [18, 2], cd: 3, mult: [0.9, 0.12], hits: 4, req: { sweep: 2 }, desc: 'Four spinning cuts on one target.' }],
    // tier 3
    ['aegis', 'Aegis Field', { v: 'rune!:cyan spikes12!:cyan ring2!:light', type: 'buff', aim: 'party', max: 5, sp: [45, 5], cd: 45, dur: [15, 3], mods: { dmgred: [15, 4] }, req: { ironwill: 3 }, desc: 'Shields the whole party.' }],
    ['starfall', 'Starfall Cleave', { type: 'hit', aim: 'ground', max: 5, sp: [40, 5], cd: 7, cast: 0.4, range: 5, mult: [3.2, 0.6], aoe: 3, el: 'light', status: ['stun', [0.2, 0.06], 1.5], req: { spiral: 3 }, desc: 'Calls a falling blade of light.' }],
    ['reprisal', 'Reprisal', P({ reflect: [6, 4], hpp: [4, 3] }, 'Returns part of the melee damage you take.')],
    ['paragon', 'Paragon Oath', { v: 'beam!:gold rune!:light spikes12!:gold ring3!:gold jolt', type: 'buff', aim: 'self', max: 5, sp: [50, 5], cd: 90, dur: [25, 5], mods: { atkp: [20, 6], aspdp: [15, 4], hpp: [10, 5] }, req: { runeblade: 3 }, desc: 'Turns you into a one-person siege.' }],
  ],
  arcanist: [
    ['firebolt', 'Fire Bolt', { type: 'hit', aim: 'enemy', dmg: 'mag', max: 10, sp: [8, 1.6], cd: 0.6, cast: 0.8, range: 7, mult: [1.3, 0.22], el: 'fire', status: ['burn', [0.1, 0.02], 4], proj: true, desc: 'A bolt of plasma fire.' }],
    ['frostlance', 'Frost Lance', { type: 'hit', aim: 'enemy', dmg: 'mag', max: 10, sp: [8, 1.5], cd: 0.8, cast: 0.8, range: 7, mult: [1.2, 0.2], el: 'frost', status: ['freeze', [0.12, 0.025], 2], proj: true, desc: 'Ice that can freeze the target.' }],
    ['focus', 'Mind Lattice', P({ spp: [4, 4], spregen: [10, 10] }, 'More max SP and SP recovery.')],
    ['fireball', 'Nova Orb', { type: 'hit', aim: 'enemy', dmg: 'mag', max: 5, sp: [18, 3], cd: 2, cast: 1.1, range: 7, mult: [1.6, 0.3], el: 'fire', aoe: 2, proj: true, req: { firebolt: 4 }, desc: 'An orb that explodes on impact.' }],
    ['thunder', 'Volt Storm', { type: 'field', aim: 'ground', dmg: 'mag', max: 5, sp: [32, 4], cd: 5, cast: 1.6, range: 8, mult: [0.75, 0.12], r: 3, dur: [3, 0.4], tick: 0.5, el: 'volt', status: ['stun', [0.04, 0.01], 1], req: { frostlance: 4 }, desc: 'Lightning strikes an area again and again.' }],
    ['blink', 'Blink', { type: 'dash', aim: 'ground', max: 5, sp: [22, -2], cd: 7, cdl: -0.8, range: 7, blink: true, desc: 'Step through folded space.' }],
    ['voidrift', 'Void Rift', { type: 'hit', aim: 'enemy', dmg: 'mag', max: 5, sp: [20, 2.5], cd: 1.5, cast: 1, range: 7, mult: [2.2, 0.35], el: 'void', status: ['silence', [0.2, 0.05], 3], req: { fireball: 2 }, desc: 'Tears the target open from within.' }],
    ['amplify', 'Amplify', P({ matkp: [4, 3] }, 'Raises MATK.')],
    ['blackhole', 'Black Hole', { type: 'field', aim: 'ground', dmg: 'mag', max: 5, sp: [60, 6], cd: 16, cast: 1.5, range: 8, mult: [0.9, 0.16], r: 3.4, dur: [4, 0.4], tick: 0.5, el: 'void', pull: 1.6, req: { voidrift: 3 }, desc: 'Drags enemies in and crushes them.' }],
    ['meteor', 'Orbital Meteor', { type: 'field', aim: 'ground', dmg: 'mag', max: 5, sp: [70, 7], cd: 12, cast: 2.4, range: 9, mult: [1.7, 0.28], r: 3.8, dur: [3, 0.4], tick: 0.8, el: 'fire', status: ['burn', [0.4, 0.1], 4], req: { thunder: 3 }, desc: 'Drops pieces of the old fleet from orbit.' }],
    ['timewarp', 'Time Warp', { v: 'rune!:void spin!:void ring3!:light rise!:void', type: 'buff', aim: 'party', max: 5, sp: [55, 5], cd: 60, dur: [20, 4], mods: { castp: [20, 6], aspdp: [8, 3], movep: [15, 4] }, desc: 'The party moves and casts faster.' }],
    ['eventhorizon', 'Event Horizon', P({ matkp: [5, 4], castp: [4, 3] }, 'More MATK, shorter casts.')],
  ],
  strider: [
    ['doubleshot', 'Twin Shot', { type: 'hit', aim: 'enemy', max: 10, sp: [8, 0.6], cd: 0.9, range: 8, mult: [0.8, 0.09], hits: 2, proj: true, desc: 'Two arrows at once.' }],
    ['eagleeye', 'Eagle Optics', P({ dex: [2, 2], hit: [4, 3], range: [0.3, 0.2] }, 'More DEX, HIT and range.')],
    ['arrowrain', 'Arrow Rain', { type: 'hit', aim: 'ground', max: 5, sp: [16, 2], cd: 3.5, range: 8, mult: [1.2, 0.2], aoe: 2.5, req: { doubleshot: 3 }, desc: 'A volley over an area.' }],
    ['snare', 'Arc Snare', { type: 'field', aim: 'ground', max: 5, sp: [14, 1], cd: 6, range: 5, mult: [1.6, 0.3], r: 1.4, dur: [25, 5], tick: 0, trap: true, el: 'volt', status: ['root', [1, 0], 2.5], desc: 'A trap that shocks and holds the first enemy on it.' }],
    ['railshot', 'Rail Shot', { type: 'hit', aim: 'enemy', max: 5, sp: [24, 2], cd: 4, cast: 0.6, range: 10, mult: [2.6, 0.45], pierce: true, el: 'volt', proj: true, req: { doubleshot: 5 }, desc: 'Pierces every enemy in a line.' }],
    ['windstep', 'Slipstream', { v: 'waves!:cyan feathers! rise!:cyan', type: 'buff', aim: 'self', max: 5, sp: [20, 2], cd: 15, dur: [45, 15], mods: { aspdp: [8, 4], movep: [10, 3], flee: [8, 4] }, desc: 'Faster feet, faster bow.' }],
    ['weakspot', 'Weak Spot', P({ crit: [4, 3], critdmg: [6, 5] }, 'More critical hits that hurt more.')],
    ['backstep', 'Recoil Leap', { type: 'dash', aim: 'enemy', max: 3, sp: [12, 0], cd: 7, cdl: -1, range: 6, mult: [1.2, 0.3], back: 4, desc: 'Shoot and leap away.' }],
    ['photonvolley', 'Photon Volley', { type: 'hit', aim: 'enemy', max: 5, sp: [38, 4], cd: 5, range: 9, mult: [0.85, 0.12], hits: 7, el: 'light', proj: true, req: { railshot: 3 }, desc: 'Seven guided light arrows.' }],
    ['orbital', 'Orbital Strike', { type: 'field', aim: 'ground', max: 5, sp: [55, 5], cd: 14, cast: 1, range: 10, mult: [1.5, 0.25], r: 3, dur: [3, 0.3], tick: 0.5, el: 'light', req: { arrowrain: 3 }, desc: 'Marks a spot for a beam from above.' }],
    ['starsight', 'Starsight', P({ atkp: [4, 3], range: [0.5, 0.3] }, 'More ATK and range.')],
    ['hunterspact', 'Hunter\'s Pact', { v: 'rune!:heal feathers! rise!:gold ring2!:heal', type: 'buff', aim: 'party', max: 5, sp: [45, 4], cd: 60, dur: [30, 6], mods: { crit: [10, 3], hit: [15, 5], critdmg: [15, 5] }, desc: 'The party aims at the same heart.' }],
  ],
  shade: [
    ['doublestab', 'Twin Fang', { type: 'hit', aim: 'enemy', max: 10, sp: [7, 0.6], cd: 0.8, mult: [0.85, 0.1], hits: 2, desc: 'Two quick stabs.' }],
    ['evasion', 'Afterimage', P({ flee: [6, 4], agi: [1, 1] }, 'More FLEE and AGI.')],
    ['venom', 'Venom Edge', { type: 'hit', aim: 'enemy', max: 5, sp: [10, 1], cd: 4, mult: [1.3, 0.15], el: 'terra', status: ['poison', [0.5, 0.1], 8], desc: 'A poisoned cut.' }],
    ['cloak', 'Cloak', { v: 'smoke!:void rise!:void', type: 'buff', aim: 'self', max: 5, sp: [18, 0], cd: 20, cdl: -1.5, dur: [8, 3], mods: { movep: [-10, 5] }, stealth: true, req: { evasion: 2 }, desc: 'Vanish. The next hit is a critical.' }],
    ['phasestep', 'Phase Step', { type: 'dash', aim: 'enemy', max: 5, sp: [16, 1], cd: 6, range: 7, mult: [1.9, 0.3], behind: true, crit: 30, desc: 'Appear behind the target.' }],
    ['bladedance', 'Blade Dance', { type: 'hit', aim: 'self', max: 5, sp: [22, 2], cd: 4, mult: [0.8, 0.12], hits: 3, aoe: 2.3, req: { doublestab: 5 }, desc: 'Spins through everything nearby.' }],
    ['bloodedge', 'Blood Edge', P({ lifesteal: [1, 1], crit: [3, 2] }, 'Hits restore HP. More criticals.')],
    ['shadowbind', 'Shadow Bind', { type: 'hit', aim: 'enemy', max: 5, sp: [18, 1], cd: 10, range: 5, mult: [1, 0.2], el: 'void', status: ['root', [0.7, 0.07], 3], desc: 'Pins a target by its shadow.' }],
    ['eclipse', 'Total Eclipse', { type: 'field', aim: 'self', max: 5, sp: [50, 5], cd: 18, mult: [0.8, 0.12], r: 3.4, dur: [4, 0.4], tick: 0.4, el: 'void', follow: true, req: { bladedance: 3 }, desc: 'A storm of scythes follows you.' }],
    ['assassinate', 'Assassinate', { type: 'hit', aim: 'enemy', max: 5, sp: [40, 4], cd: 8, mult: [4.5, 0.8], crit: 50, execute: 0.5, req: { phasestep: 3 }, desc: 'Huge damage, more against wounded targets.' }],
    ['deathmark', 'Reaper\'s Instinct', P({ atkp: [4, 3], critdmg: [10, 6] }, 'More ATK and critical damage.')],
    ['umbral', 'Umbral Form', { v: 'beam!:void rune!:void smoke!:void ring2!:blood', type: 'buff', aim: 'self', max: 5, sp: [45, 4], cd: 70, dur: [20, 4], mods: { aspdp: [25, 6], flee: [30, 8], endow: 'void' }, req: { cloak: 3 }, desc: 'Become the shadow itself.' }],
  ],
  acolyte: [
    ['mend', 'Mend', { type: 'heal', aim: 'ally', max: 10, sp: [12, 3], cd: 0.8, cast: 0.4, range: 8, mult: [1.2, 0.3], desc: 'Restores HP to you or an ally.' }],
    ['smite', 'Smite', { type: 'hit', aim: 'enemy', dmg: 'mag', max: 10, sp: [8, 1.2], cd: 0.7, cast: 0.6, range: 7, mult: [1.25, 0.18], el: 'light', desc: 'A lance of holy light.' }],
    ['blessing', 'Blessing', { v: 'rune!:light rise!:gold ring!:light', type: 'buff', aim: 'ally', max: 5, sp: [20, 3], cd: 2, range: 8, dur: [90, 30], mods: { str: [2, 2], int: [2, 2], dex: [2, 2] }, desc: 'Raises STR, INT and DEX.' }],
    ['faith', 'Quiet Faith', P({ healp: [4, 4], spregen: [8, 8] }, 'Stronger heals, more SP recovery.')],
    ['sanctuary', 'Sanctuary', { type: 'field', aim: 'ground', max: 5, sp: [35, 5], cd: 12, cast: 1, range: 7, mult: [0.5, 0.1], r: 3, dur: [6, 1], tick: 1, heals: true, el: 'light', req: { mend: 4 }, desc: 'Holy ground: heals allies, burns the void.' }],
    ['haste', 'Quicken', { v: 'waves!:light feathers! rise!:light', type: 'buff', aim: 'ally', max: 5, sp: [22, 3], cd: 2, range: 8, dur: [90, 30], mods: { agi: [3, 2], movep: [12, 4] }, req: { blessing: 2 }, desc: 'Raises AGI and move speed.' }],
    ['revive', 'Reboot Soul', { type: 'res', aim: 'corpse', max: 3, sp: [60, -5], cd: 10, cast: 3, castl: -0.8, range: 6, pct: [0.3, 0.25], desc: 'Brings a fallen ally back.' }],
    ['purge', 'Purge', { type: 'cleanse', aim: 'ally', max: 3, sp: [15, 0], cd: 5, cdl: -1, range: 8, desc: 'Removes every harmful status.' }],
    ['judgement', 'Judgement', { type: 'field', aim: 'ground', dmg: 'mag', max: 5, sp: [55, 6], cd: 9, cast: 1.4, range: 8, mult: [1.1, 0.2], r: 3.4, dur: [2.4, 0.3], tick: 0.6, el: 'light', status: ['blind', [0.2, 0.06], 4], req: { smite: 5 }, desc: 'Pillars of light fall on an area.' }],
    ['choir', 'Choir of Halos', { type: 'heal', aim: 'party', max: 5, sp: [50, 7], cd: 6, cast: 0.8, mult: [1.8, 0.4], req: { sanctuary: 2 }, desc: 'Heals the whole party.' }],
    ['wings', 'Seraph Wings', P({ matkp: [5, 4], healp: [6, 5], mdef: [5, 4] }, 'Stronger light in every form.')],
    ['ascension', 'Ascension', { v: 'beam!:light feathers! rune!:gold ring3!:light', type: 'buff', aim: 'party', max: 5, sp: [70, 6], cd: 90, dur: [20, 4], mods: { atkp: [12, 4], matkp: [12, 4], dmgred: [8, 2], hpregen: [2, 0.5] }, req: { blessing: 4 }, desc: 'The party fights above itself.' }],
  ],
  tinker: [
    ['wallop', 'Wallop', { type: 'hit', aim: 'enemy', max: 10, sp: [7, 0.8], cd: 1.3, mult: [1.6, 0.22], kb: 1, desc: 'A big swing that knocks back.' }],
    ['toughhide', 'Work Hardened', P({ vit: [2, 1], hpp: [3, 2] }, 'More VIT and max HP.')],
    ['bomb', 'Scrap Bomb', { type: 'hit', aim: 'ground', max: 5, sp: [15, 2], cd: 4, range: 6, mult: [1.5, 0.25], aoe: 2.2, el: 'fire', status: ['burn', [0.2, 0.08], 4], proj: true, req: { wallop: 3 }, desc: 'Lob an explosive.' }],
    ['turret', 'Deploy Turret', { type: 'summon', aim: 'ground', max: 5, sp: [26, 3], cd: 12, range: 4, dur: [25, 4], mult: [0.55, 0.09], desc: 'A turret that shoots on its own. Up to two.' }],
    ['overclock', 'Overclock', { v: 'steam! rise!:volt ring2!:gold', type: 'buff', aim: 'self', max: 5, sp: [24, 3], cd: 20, dur: [50, 15], mods: { atkp: [8, 4], aspdp: [8, 4] }, desc: 'More ATK and attack speed.' }],
    ['magfield', 'Magnet Field', { type: 'field', aim: 'self', max: 5, sp: [25, 3], cd: 12, mult: [0.6, 0.1], r: 3.6, dur: [3, 0.4], tick: 0.5, pull: 1.5, el: 'volt', status: ['slow', [0.5, 0.1], 3], req: { bomb: 2 }, desc: 'Pulls enemies in and shocks them.' }],
    ['plating', 'Hull Plating', P({ def: [8, 5], dmgred: [1, 1] }, 'Armour made of ship.')],
    ['repair', 'Field Repair', { type: 'heal', aim: 'self', max: 5, sp: [28, 3], cd: 14, pct: [0.15, 0.05], desc: 'Bolts yourself back together.' }],
    ['quake', 'Titan Quake', { type: 'hit', aim: 'self', max: 5, sp: [42, 4], cd: 7, cast: 0.5, mult: [3, 0.55], aoe: 3.6, el: 'terra', status: ['stun', [0.3, 0.08], 1.8], req: { wallop: 5 }, desc: 'Breaks the ground around you.' }],
    ['megaturret', 'Siege Turret', { type: 'summon', aim: 'ground', max: 5, sp: [60, 5], cd: 25, range: 4, dur: [25, 5], mult: [1.3, 0.22], mega: true, aoe: 1.8, req: { turret: 4 }, desc: 'A heavy turret with explosive shells.' }],
    ['exoframe', 'Exo-Frame', { v: 'beam!:volt spikes10!:gold steam! ring2!:gold jolt', type: 'buff', aim: 'self', max: 5, sp: [50, 5], cd: 80, dur: [30, 6], mods: { hpp: [20, 5], atkp: [15, 5], def: [30, 10] }, req: { overclock: 3 }, desc: 'Full power to the frame.' }],
    ['reactor', 'Core Reactor', P({ atkp: [4, 3], spregen: [15, 12], hpregen: [0.4, 0.2] }, 'A reactor for a heart.')],
  ],
  minstrel: [
    ['chord', 'Power Chord', { type: 'hit', aim: 'enemy', max: 10, sp: [7, 0.8], cd: 0.9, range: 7, mult: [1.45, 0.19], proj: true, desc: 'One loud note, aimed.' }],
    ['pitch', 'Perfect Pitch', P({ dex: [2, 1], spregen: [8, 8], healp: [3, 3] }, 'More DEX, SP recovery and healing.')],
    ['marchsong', 'Marching Song', { type: 'buff', aim: 'party', max: 5, sp: [20, 2], cd: 6, dur: [60, 20], mods: { movep: [8, 3], aspdp: [6, 3] }, desc: 'The party walks and strikes in time.' }],
    ['discord', 'Discord', { type: 'hit', aim: 'self', max: 5, sp: [15, 2], cd: 5, mult: [1.3, 0.2], aoe: 3, status: ['slow', [0.6, 0.1], 4], req: { chord: 3 }, desc: 'A wrong note that hurts and slows everything near you.' }],
    ['battlehymn', 'Battle Hymn', { type: 'buff', aim: 'party', max: 5, sp: [30, 3], cd: 6, dur: [60, 20], mods: { atkp: [6, 3], matkp: [6, 3] }, req: { marchsong: 2 }, desc: 'The party hits harder, whatever it hits with.' }],
    ['lullaby', 'Lullaby', { type: 'hit', aim: 'ground', max: 5, sp: [26, 2], cd: 12, cast: 0.7, range: 7, mult: [0.5, 0.08], aoe: 2.6, status: ['sleep', [0.6, 0.08], 6], req: { discord: 2 }, desc: 'Puts an area to sleep. The next hit wakes them.' }],
    ['refrain', 'Healing Refrain', { type: 'field', aim: 'self', max: 5, sp: [36, 4], cd: 16, mult: [0.8, 0.2], r: 4.5, dur: [8, 1], tick: 1, heals: true, follow: true, el: 'light', desc: 'A chorus that follows you and heals allies who can hear it.' }],
    ['resonance', 'Resonance', P({ atkp: [5, 3], range: [0.3, 0.2] }, 'More ATK, and a longer reach.')],
    ['crescendo', 'Crescendo', { type: 'hit', aim: 'enemy', max: 5, sp: [36, 4], cd: 5, range: 8, mult: [0.95, 0.15], hits: 6, el: 'light', proj: true, req: { chord: 5 }, desc: 'Six notes, each louder than the last.' }],
    ['feedback', 'Feedback Loop', { type: 'field', aim: 'self', max: 5, sp: [48, 5], cd: 16, mult: [0.75, 0.12], r: 3.6, dur: [5, 0.5], tick: 0.5, el: 'volt', follow: true, status: ['silence', [0.15, 0.05], 3], req: { discord: 3 }, desc: 'A howl of sound follows you, shocking and silencing.' }],
    ['ovation', 'Standing Ovation', { type: 'buff', aim: 'party', max: 5, sp: [60, 5], cd: 90, dur: [25, 5], mods: { crit: [8, 3], dmgred: [8, 2], hpregen: [2, 0.5], spregen: [40, 15] }, req: { battlehymn: 3 }, desc: 'The party refuses to lie down.' }],
    ['starsong', 'Starsong', P({ atkp: [4, 3], aspdp: [3, 2], healp: [6, 5] }, 'The stars join in.')],
  ],
  caller: [
    ['spiritdart', 'Spirit Dart', { type: 'hit', aim: 'enemy', dmg: 'mag', max: 10, sp: [8, 1.3], cd: 0.7, cast: 0.6, range: 7, mult: [1.25, 0.18], el: 'terra', proj: true, desc: 'A small angry spirit, thrown.' }],
    ['kinship', 'Kinship', P({ sump: [6, 3], spregen: [6, 6] }, 'Spirits hit harder. More SP recovery.')],
    ['callwolf', 'Call Wolf', { type: 'summon', aim: 'self', dmg: 'mag', max: 5, sp: [24, 3], cd: 8, dur: [90, 20], mult: [0.44, 0.04], spirit: 'spiritwolf', walk: 5.6, rate: 1, count: [1, 0.25], hpk: 0.7, el: 'terra', desc: 'A spirit wolf fights beside you. Two at level 5.' }],
    ['bramblegrip', 'Bramble Grip', { type: 'hit', aim: 'enemy', dmg: 'mag', max: 5, sp: [14, 1.5], cd: 7, cast: 0.3, range: 7, mult: [1.1, 0.2], el: 'terra', status: ['root', [0.6, 0.1], 3], req: { spiritdart: 2 }, desc: 'Roots hold a target still.' }],
    ['callmoth', 'Call Moth', { type: 'summon', aim: 'self', dmg: 'mag', max: 5, sp: [34, 3], cd: 12, dur: [90, 20], mult: [0.9, 0.2], spirit: 'spiritmoth', walk: 5.2, rate: 2.5, mends: true, hpk: 0.5, desc: 'A lamp moth that heals whoever needs it most.' }],
    ['packhowl', 'Pack Howl', { type: 'buff', aim: 'party', max: 5, sp: [28, 3], cd: 8, dur: [60, 20], mods: { atkp: [4, 2], matkp: [4, 2], movep: [6, 2], sump: [8, 2] }, req: { callwolf: 2 }, desc: 'Party and spirits run and bite harder.' }],
    ['sporecloud', 'Spore Cloud', { type: 'field', aim: 'ground', dmg: 'mag', max: 5, sp: [32, 3], cd: 8, cast: 1, range: 8, mult: [0.6, 0.1], r: 3, dur: [5, 0.6], tick: 0.6, el: 'terra', status: ['poison', [0.25, 0.08], 6], req: { bramblegrip: 2 }, desc: 'A drifting cloud that poisons.' }],
    ['soulbond', 'Soul Bond', P({ matkp: [4, 3], hpp: [3, 2], sump: [4, 2] }, 'You and your spirits share strength.')],
    ['callbear', 'Call Great Bear', { type: 'summon', aim: 'self', dmg: 'mag', max: 5, sp: [64, 5], cd: 30, dur: [75, 15], mult: [0.85, 0.1], mega: true, spirit: 'spiritbear', walk: 5, rate: 2, aoe: 1.9, guards: true, hpk: 2.2, el: 'frost', req: { callwolf: 4 }, desc: 'A bear made of night sky. It steps between you and harm.' }],
    ['wildhunt', 'Wild Hunt', { type: 'field', aim: 'ground', dmg: 'mag', max: 5, sp: [60, 6], cd: 12, cast: 1.4, range: 9, mult: [1.0, 0.17], r: 3.6, dur: [3.6, 0.4], tick: 0.6, el: 'light', status: ['slow', [0.4, 0.1], 3], req: { sporecloud: 3 }, desc: 'Every spirit you ever met runs through at once.' }],
    ['communion', 'Communion', { type: 'heal', aim: 'party', max: 5, sp: [52, 6], cd: 9, cast: 0.8, mult: [1.5, 0.34], req: { callmoth: 3 }, desc: 'The wild gives back: heals the party and your spirits.' }],
    ['astralform', 'Astral Form', { type: 'buff', aim: 'self', max: 5, sp: [55, 5], cd: 80, dur: [25, 5], mods: { matkp: [14, 5], castp: [15, 5], sump: [16, 5], endow: 'light' }, req: { packhowl: 3 }, desc: 'Walk with the herd between the stars.' }],
  ],
};

// a spell that a hero has written is not in the book: it is read out of its own name when somebody asks for it (see words.js)
export const SKILLS = Object.create(new Proxy({}, { get: (_, k) => (typeof k === 'string' && k.startsWith('own.') ? spellOf(k) : Reflect.get(Object.prototype, k)) }));
export const LINE_SKILLS = {};
const COST = [[8, 1], [20, 2], [34, 3], [46, 4], [60, 5]]; // SP by form, for rows that do not say
const THRIFT = { arcanist: [1, 1], acolyte: [1, 0.6], caller: [1, 1], summoner: [1, 1], changer: [0.45, 0.45], minstrel: [0.65, 0.65], novice: [0.55] }, cost = (line, br, t) => COST[t - 1].map((n) => Math.round(n * (THRIFT[line] || [0.5, 0.5])[br] * 10) / 10); // those who fight with their hands have a far smaller pool
const add = (line, rows, tier, br, per = 4) => rows.forEach(([id, name, def], i) => {
  if (SKILLS[id]) throw new Error(`Two skills are called ${id}.`);
  SKILLS[id] = { id, name, line, tier: tier + Math.floor(i / per), br, req: {}, dmg: 'phys', aim: 'none', ...(def.type === 'passive' || def.sp ? {} : { sp: cost(line, br, tier + Math.floor(i / per)) }), ...def }; (LINE_SKILLS[line] = LINE_SKILLS[line] || []).push(id);
});
for (const [line, rows] of Object.entries(T)) { add(line, rows, 1, 0); add(line, MORE[line][0], 4, 0); add(line, MORE[line][1], 2, 1); }
add('novice', MORE.novice, 1, 0);
for (const [line, L] of Object.entries(EXTRA)) { if (line === 'novice') add(line, L, 1, 0, 2); else { add(line, L[0], 1, 0, 2); add(line, L[1], 2, 0, 1); add(line, L[2], 2, 1, 1); } }
for (const [line, L] of Object.entries(FULL)) { add(line, L[0], 1, 0, 6); add(line, L[1], 2, 0, 5); add(line, L[2], 2, 1, 5); }
// whoever holds the shield, or the lamp, has to be able to walk alone as well: their own roads hit harder than the rows say
for (const [line, own, first] of [['acolyte', 1.75, { smite: 1.3, smallcandle: 1.3 }], ['vanguard', 1.6, {}]]) for (const id of LINE_SKILLS[line]) { const s = SKILLS[id], k = first[id] || (s.tier > 1 && s.br === 0 && s.type !== 'heal' ? own : 1); if (s.mult && k > 1) s.mult = s.mult.map((v) => +(v * k).toFixed(2)); }
// first forms are shared by both roads; from the second form on, a skill belongs to one of them. Whoever stayed without a calling may also borrow every first-form skill, once they have evolved
export const canLearn = (s, c) => (s.line === c.line ? s.tier <= c.tier && (s.tier === 1 || s.br === (c.br || 0)) : c.line === 'novice' && c.tier > 1 && s.tier === 1);
export const roadSkills = (line, tier, br = 0) => LINE_SKILLS[line].filter((k) => SKILLS[k].tier === tier && (tier === 1 || SKILLS[k].br === br));
export const skillsFor = (c) => Object.keys(SKILLS).filter((k) => canLearn(SKILLS[k], c));
export const lv = (pair, level) => (Array.isArray(pair) ? pair[0] + pair[1] * (level - 1) : pair);
export const skillSp = (s, l) => Math.max(1, Math.round(lv(s.sp || 0, l)));
export const skillCd = (s, l) => Math.max(0.3, (s.cd || 0) + (s.cdl || 0) * (l - 1));
export const skillCast = (s, l) => Math.max(0, (s.cast || 0) + (s.castl || 0) * (l - 1));

export const STATUS = {
  stun: { name: 'Stunned', bad: true, stop: true }, freeze: { name: 'Frozen', bad: true, stop: true, el: 'frost' },
  sleep: { name: 'Asleep', bad: true, stop: true },
  root: { name: 'Rooted', bad: true, root: true }, slow: { name: 'Slowed', bad: true }, burn: { name: 'Burning', bad: true, dot: 0.012 },
  poison: { name: 'Poisoned', bad: true, dot: 0.01 }, bleed: { name: 'Bleeding', bad: true, dot: 0.012 }, mark: { name: 'Marked', bad: true }, silence: { name: 'Silenced', bad: true, mute: true }, blind: { name: 'Blinded', bad: true },
};
