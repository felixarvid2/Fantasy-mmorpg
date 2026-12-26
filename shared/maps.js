// World maps. Terrain is generated from a seed with integer hashing, so server and client build the exact same map.
import { PLANS, layPlan } from './plans.js';
import { layIsles, PERCH } from './isles.js'; import { laySky } from './helm.js';
import { EDITS } from './edits.js';
import { LANDS, LAND_GATES, LAND_WARP } from './lands.js';
import './tales/rooms.js';
import './downs.js';
import './tales/way.js';
import './craft/guilds.js';
import './craft/sets.js';
import './tales/farsets.js';
import './tales/oversets.js';
import './tales/fellowsets.js';
import './tales/cornersets.js';
import './tales/casesets.js';
import './tales/panesets.js';
import './tales/talksets.js';
import './tales/golfset.js';
import './tales/willowsets.js'; import './tales/backset.js'; import './tales/errset.js'; import './tales/ebbset.js'; import './tales/giantset.js';
import './tales/island.js';
import './cheesefield.js';
import './vault/rooms.js';
import './vault/playroom.js';
import './tales/doors.js';
import './tales/coach.js';
import './tales/isle.js';
import './tales/hotelset.js'; import './tales/wordset.js'; import './tales/lampset.js'; import './tales/digset.js'; import './tales/busset.js'; import './tales/longset.js'; import './tales/fiveset.js'; import './tales/courtset.js'; import './tales/gateset.js'; import './tales/hallset.js'; import './tales/regionset.js'; import './tales/wildset.js'; import './tales/clubset.js'; import './tales/faroffset.js'; import './tales/huntset.js';
export const TERRAIN = ['meadow', 'moss', 'rustgrass', 'bog', 'dirt', 'path', 'mud', 'sand', 'redsand', 'cobble', 'flag', 'plaza', 'deck', 'deckrust', 'chrome', 'grate', 'snow', 'ice', 'ash', 'basalt', 'basaltc', 'voidf', 'voidtile', 'crystalf', 'marble', 'brickf', 'cave', 'litter', 'boards', 'dreamf', 'wetsand', 'azure', 'asphalt', 'tilework', 'mosaic', 'reef', 'keepstone', 'gloamgrass', 'gravesoil', 'oldcobble', 'field', 'skygrass', 'skystone', 'carpet', 'coachroof', 'strata', 'ballast', 'comb', 'waxf', 'saltpan', 'mirrorpan', 'page', 'inked', 'verdgrass', 'patina', 'shipdeck', 'runner', 'partygrass', 'gingham', 'nightglass', 'glassrime', 'hushf', 'chalkf', 'dewgrass', 'rainsoil', 'crayboard', 'crayrug', 'craytile', 'craynight', 'drawing', 'felt', 'glaze', 'delft', 'kintsugi', 'biscuit', 'doily', 'stagef', 'lawncloth', 'skycloth'];
export const LIQUIDS = ['water', 'swamp', 'lava', 'coolant', 'void', 'sea', 'clouds', 'honey', 'ink', 'brine', 'tea'];
export const LIQ0 = 100;
const tid = (n) => { const i = TERRAIN.indexOf(n); return i >= 0 ? i : LIQ0 + LIQUIDS.indexOf(n); };

export const MAPS = {
  haven: {
    name: 'Hollowstar Haven', kind: 'town', size: 58, seed: 7, base: 'meadow', safe: true, spawn: [30, 35], ambient: [0.92, 0.94, 1.0], music: 'town', air: 'motes',
    portals: [{ x: 50, y: 32, to: 'meadow' }, { x: 9, y: 34, to: 'crucible' }, { x: 20, y: 18, to: 'hall8' }],
    fix: [['gf_hut', 27.5, 46.5], ['gf_sign', 31.5, 46.5], ['gf_bag', 28.6, 48.4], ['sb_flag0', 20.3, 35.2], ['sb_wall3', 20, 36.6], ['sb_wall2', 16.2, 35.2], ['yd_board', 43.5, 12.5], ['gl_hay', 40.5, 12.5], ['hb_sign', 42.5, 18.5], ['hb_chair', 40.5, 18.5], ['nk_sign', 23.6, 24.4], ['nk_c_root', 20.8, 24.6], ['vi_office', 44.5, 43.5], ['rk_cart', 40.5, 29.5], ['rk_tube', 36.5, 29.5]],
    npcs: [
      { id: 'vl_penny', name: 'Clementine Halfpenny, Registrar', sprite: 'vl_penny', x: 43, y: 45, d: 1, role: 'registrar', late: 1 },
      { id: 'magda', name: 'Old Magda, Commentator', sprite: 'cw_magda', x: 31, y: 41, d: 1, late: 1 },
      { id: 'odile', name: 'Odile Underhay, Surveyor of Holes', sprite: 'va_odile', x: 21, y: 43, d: 1, late: 1 },
      { id: 'gull', name: 'Gull, Rope-Holder', sprite: 'va_gull', x: 23, y: 44, d: 5, late: 1 },
      { id: 'ambrose', name: 'Ambrose Holloway, Night Carrier', sprite: 'xm_ambrose', x: 37, y: 36, d: 1, late: 1 },
      { id: 'fuse', name: 'Fuse Wetherby, Maker of Rockets', sprite: 'rk_fuse', x: 38, y: 30, d: 1, role: 'rockets', late: 1 },
      { id: 'orla', name: 'Orla Tidewell, Harbour Clerk', sprite: 'sk_orla', x: 36, y: 45, d: 1, role: 'harbour', late: 1 },
      { id: 'lostprop', name: 'Leopold Umber, Lost Property', sprite: 'lp_clerk', x: 45, y: 31, d: 1, role: 'lostprop', late: 1 },
      { id: 'ottilie', name: 'General Ottilie Brack, Retired', sprite: 'tw_ottilie', x: 35, y: 25, d: 1, role: 'table' },
      { id: 'hob', name: 'Hob Tallow, Curiosities', sprite: 'cs_hob', x: 43, y: 36, d: 1, role: 'curios' }, { id: 'blott', name: 'Miss Inka Blott, Words by Weight', sprite: 'wd_blott', x: 35, y: 40, d: 1, role: 'words' }, { id: 'quarrel', name: 'Dame Ottoline Quarrel, Chair', sprite: 'ar_quarrel', x: 37, y: 21, d: 1, role: 'club' }, { id: 'quist', name: 'Cordelia Quist, Naturalist', sprite: 'sf_quist', x: 26, y: 44, d: 1, role: 'wild' }, { id: 'vane', name: 'Bartle Vane, the Palace of Nearly', sprite: 'mh_vane', x: 31, y: 44, d: 1, role: 'hall' }, { id: 'latch', name: 'Corporal Latch, West Gate', sprite: 'gt_latch', x: 19, y: 33, d: 1, role: 'gate' }, { id: 'writ', name: 'Beatrice Writ, Clerk of the Court', sprite: 'ct_clerk', x: 30, y: 36, d: 1, role: 'court' }, { id: 'hester', name: 'Miss Hester Pell', sprite: 'lw_hester', x: 22, y: 36, d: 1, role: 'marble' }, { id: 'tickett', name: 'Mr. Tickett, Number 0', sprite: 'nb_tick', x: 27, y: 40, d: 1, role: 'bus' }, { id: 'digby', name: 'Professor Digby-Downe', sprite: 'dg_prof', x: 48, y: 34, d: 1, role: 'dig' }, { id: 'wick', name: 'Old Wick, with a Ladder', sprite: 'lm_wick', x: 29, y: 23, d: 1, role: 'lamps' },
      { id: 'perpetua', name: 'Miss Bell, Lift Attendant', sprite: 'ht_bell', x: 18, y: 22, d: 1, role: 'hotel' },
      { id: 'halla', name: 'Halla of Lower Street', sprite: 'sb_halla', x: 18, y: 36, d: 7, role: 'snow' },
      { id: 'rough', name: 'Perpetua Rough, Greenkeeper', sprite: 'gf_rough', x: 30, y: 47, d: 1, role: 'golf' },
      { id: 'straw', name: 'Colonel Straw', sprite: 'b:colonel', x: 42, y: 14, d: 1, role: 'yard' },
      { id: 'magnus', name: 'Magnus Latch', sprite: 'hb_magnus', x: 41, y: 19, d: 3, role: 'burglar' },
      { id: 'crumb', name: 'Barnaby Crumb', sprite: 'nk_crumb', x: 22, y: 25, d: 1, role: 'kitchen' },
      { id: 'cosimo', name: 'Cosimo Felt, Hatter', sprite: 'ht_felt', x: 28, y: 33, d: 1, role: 'hatter', late: 1 },
      { id: 'steward', name: 'Steward Maren Holt', sprite: 'steward', x: 26, y: 21, d: 1, role: 'home' },
      { id: 'captain', name: 'Captain Halvard Rook', sprite: 'captain', x: 33, y: 29, d: 1, role: 'quest' },
      { id: 'oracle', name: 'Oracle Unit Seren', sprite: 'oracle', x: 26, y: 24, d: 2, role: 'evolve' },
      { id: 'scholar', name: 'Scholar Ozren', sprite: 'scholar', x: 22, y: 30, d: 1, role: 'reset' },
      { id: 'operator', name: 'Kestrel Operator Lune', sprite: 'operator', x: 34, y: 36, d: 2, role: 'operator' },
      { id: 'warmaster', name: 'Warmaster Sigrun Dahl', sprite: 'warmaster', x: 25, y: 35, d: 1, role: 'siege' },
      { id: 'smith', name: 'Smith Borun', sprite: 'smith', x: 40, y: 24, d: 1, role: 'shop', shop: 'smith', refine: true },
      { id: 'armorer', name: 'Armorer Tilda Voss', sprite: 'armorer', x: 40, y: 38, d: 3, role: 'shop', shop: 'armorer' },
      { id: 'alchemist', name: 'Alchemist Pip Quillon', sprite: 'alchemist', x: 26, y: 41, d: 1, role: 'shop', shop: 'alchemist' },
      { id: 'editor', name: 'Editor Quillfeather', sprite: 'editor', x: 38, y: 33, d: 2, role: 'press' },
      { id: 'lamplighter', name: 'Wilhelmina, Lamplighter', sprite: 'tw_wick', x: 33, y: 22, d: 1, role: 'panes' },
    ],
  },
  meadow: { name: 'Glimmer Meadows', kind: 'field', size: 84, seed: 11, lv: [1, 10], base: 'meadow', patch: ['moss', 'dirt'], liquid: ['water', 0.7], path: 'path', ambient: [1, 1, 0.98], music: 'field', air: 'motes', trees: [['tree_a', 5], ['tree_b', 4], ['tree_c', 5], ['shroom_a', 1]], solid: [['rock_a', 2], ['rock_b', 1], ['cry_c', 1], ['bush_a', 4]], clutter: [['grass_a', 9], ['flower_c', 2], ['flower_r', 1.5], ['flower_v', 1.5], ['reed', 1], ['u_poppy', 2], ['u_daisy', 2.5], ['u_blue', 1.5], ['u_clover', 2], ['u_puffs', 1], ['u_stump', 0.4], ['u_caps', 0.6]], wood: 0.5,
    portals: [{ x: 12, y: 42, to: 'haven' }, { x: 71, y: 40, to: 'rustwood' }, { x: 34, y: 71, to: 'coast' }], npcs: [{ id: 'potts', name: 'Mrs. Potts, Moonberry Jam', sprite: 'ca_potts', x: 24, y: 45, d: 1, role: 'quest' }], nodes: { herb_a: 7, ore_b: 3, fish: 4 }, decals: [['f_petals', 2], ['f_leaves', 2], ['f_stones', 1]], sets: [['well', 1], ['fence', 5], ['cart', 1], ['statue', 1]], mobs: { glimmop: 20, moonhare: 14, buzzbit: 12, sporeling: 12, dewtoad: 9, petalwing: 9, honeymop: 5, puffcap: 7 } },
  rustwood: { name: 'Rustwood Thicket', kind: 'field', size: 88, seed: 23, lv: [11, 19], base: 'rustgrass', patch: ['moss', 'mud'], liquid: ['water', 0.77], path: 'dirt', ambient: [0.86, 0.8, 0.78], music: 'wood', air: 'leaves', trees: [['rust_a', 6], ['rust_b', 5], ['dead', 2], ['tree_b', 1]], solid: [['wreck', 1.6], ['rock_b', 2], ['bush_b', 3], ['pillar_b', 0.7], ['barrel', 0.8]], clutter: [['grass_b', 8], ['grass_a', 3], ['flower_v', 1], ['u_fiddle', 2.5], ['u_caps', 1.6], ['u_leaves', 3], ['u_stump', 0.8], ['u_capsb', 1.2], ['u_cogs', 0.5], ['u_mossy', 0.8]], wood: 0.44, boss: [66, 66, 'bramble'],
    portals: [{ x: 13, y: 44, to: 'meadow' }, { x: 74, y: 26, to: 'mire' }, { x: 38, y: 74, to: 'glowcap' }], nodes: { herb_a: 5, ore_a: 6, fish: 3 }, decals: [['f_leaves', 5], ['f_oil', 1], ['f_stones2', 1]], sets: [['gears', 3], ['sign', 1], ['tank', 1], ['antenna', 1]], npcs: [{ id: 'alder', name: 'Warden Alder', sprite: 'ca_lind', x: 20, y: 46, d: 1, role: 'quest' }, { id: 'ranger', name: 'Ranger Ysolde', sprite: 'ranger', x: 20, y: 40, d: 1, role: 'quest' }], mobs: { gloombat: 10, rustwolf: 15, thornling: 11, cogbeetle: 11, raider: 11, hollowhare: 9, timbermimic: 6, mossgolem: 8 } },
  mire: { name: 'Luminous Mire', kind: 'field', size: 84, seed: 31, lv: [18, 25], base: 'bog', patch: ['moss', 'mud'], liquid: ['swamp', 0.58], path: 'mud', ambient: [0.64, 0.79, 0.83], music: 'mire', air: 'spores', trees: [['shroom_a', 5], ['shroom_b', 5], ['dead', 4]], solid: [['cry_v', 1], ['rock_b', 1.5], ['cry_c', 0.7]], clutter: [['reed', 7], ['grass_a', 3], ['flower_v', 1.5], ['flower_c', 1.5], ['u_capsc', 2.6], ['u_capsv', 2.2], ['u_bulbs', 2.4], ['u_bulbsv', 1.6], ['u_mossy', 1.2], ['u_fiddle', 1.4]], wood: 0.55, boss: [20, 66, 'mothergulp'],
    portals: [{ x: 12, y: 28, to: 'rustwood' }, { x: 71, y: 54, to: 'dunes' }], nodes: { herb_b: 8, ore_b: 4, fish: 5 }, decals: [['f_goo', 2], ['f_moss', 3], ['f_puddle', 2]], sets: [['shroomring', 3], ['obelisk', 2], ['tomb', 3], ['eggs', 2]], npcs: [{ id: 'marit', name: 'Marit, Ferry Tickets', sprite: 'ca_osk', x: 18, y: 31, d: 1, role: 'quest' }, { id: 'quill', name: 'Hesper Quill, Who Follows Them', sprite: 'fk_gardener', x: 24, y: 29, d: 1, role: 'quest' }], mobs: { mirejelly: 10, bogtoad: 11, leechworm: 12, venomcap: 10, fenwisp: 11, mirestalker: 11, gulper: 8, sporeacolyte: 8 } },
  dunes: { name: 'Chrome Dunes', kind: 'field', size: 92, seed: 43, lv: [26, 34], base: 'sand', patch: ['redsand', 'chrome'], liquid: ['coolant', 0.83], path: 'path', ambient: [1, 0.95, 0.85], music: 'dunes', air: 'sand', trees: [['cry_a', 3], ['dead', 1.5], ['rock_s', 5]], solid: [['ribs', 1], ['wreck', 0.8], ['pillar_b', 1.4], ['rock_s', 3]], clutter: [['dry', 4], ['u_agave', 2], ['u_cactusbloom', 1.4], ['u_tumble', 1], ['u_bones', 0.6], ['u_pale', 1.4], ['u_cogs', 0.4]], wood: 0.7, boss: [70, 20, 'sandmaw'],
    portals: [{ x: 13, y: 60, to: 'mire' }, { x: 46, y: 45, to: 'underhull' }, { x: 78, y: 70, to: 'frost' }, { x: 34, y: 16, to: 'vael' }], nodes: { ore_a: 9, ore_c: 4, herb_a: 2 }, decals: [['f_stones2', 3], ['f_crack', 3]], sets: [['obelisk', 3], ['antenna', 2], ['statue', 1], ['gears', 1], ['cart', 1]], npcs: [{ id: 'casimir', name: 'Casimir Swoop, Antiquities', sprite: 'ca_silas', x: 21, y: 61, d: 1, role: 'quest' }, { id: 'nomad', name: 'Kadir of the Glass Road', sprite: 'nomad', x: 21, y: 57, d: 1, role: 'shop', shop: 'nomad' }, { id: 'kestrel_dunes', name: 'Kestrel Unit K-3', sprite: 'robot', x: 19, y: 64, d: 1, role: 'operator' }],
    mobs: { wisp: 11, scorpion: 13, vulturebot: 11, sandworm: 11, sunmantis: 11, miragejelly: 9, saltgolem: 8, dunechief: 8 } },
  underhull: { name: 'The Underhull', kind: 'dungeon', size: 80, seed: 57, lv: [34, 41], base: 'deck', patch: ['deckrust', 'grate'], walls: ['wall_a', 'wall_b', 'wall_c'], liquid: ['coolant', 0.8], ambient: [0.42, 0.48, 0.62], music: 'underhull', air: 'sparks', props: [['console', 2], ['crate', 3], ['barrel', 3], ['lamp', 2]],
    portals: [{ x: 0, y: 0, to: 'dunes' }], npcs: [], mobs: { drone: 12, weldbug: 10, coolantmop: 10, cableworm: 10, crawler: 13, sparkwisp: 10, gunwalker: 9, cratemimic: 6, trooper: 13 }, bossMob: 'warden', nodes: { ore_c: 8 }, decals: [['f_oil', 3], ['f_crackv', 1], ['f_crack', 2]], sets: [['tank', 4], ['rack', 6], ['holo', 3]] },
  frost: { name: 'Frostglass Reach', kind: 'field', size: 90, seed: 61, lv: [42, 50], base: 'snow', patch: ['ice', 'ice'], liquid: ['water', 0.76], path: 'flag', ambient: [0.84, 0.92, 1.06], music: 'frost', air: 'snow', trees: [['pine_a', 7], ['pine_b', 2], ['cry_c', 1.5]], solid: [['rock_i', 4], ['cry_big', 1], ['cry_c', 1.5], ['pillar_b', 1]], clutter: [['dry', 1.4], ['u_mound', 2.4], ['u_berry', 1.6], ['u_snowdrop', 2.2], ['u_ice', 1.6], ['u_cobble', 0.8]], wood: 0.5, boss: [68, 68, 'aurorawyrm'],
    portals: [{ x: 14, y: 24, to: 'dunes' }, { x: 76, y: 40, to: 'foundry' }, { x: 46, y: 14, to: 'gloam' }], nodes: { ore_c: 9, herb_b: 4, fish: 4 }, decals: [['f_cracki', 5], ['f_stones', 1]], sets: [['tomb', 4], ['obelisk', 2], ['statue', 1], ['brazier', 3]], npcs: [{ id: 'tuva', name: 'Tuva, Innkeeper of the Thaw', sprite: 'ca_runa', x: 24, y: 28, d: 1, role: 'quest' }, { id: 'kestrel_frost', name: 'Kestrel Unit K-7', sprite: 'robot', x: 20, y: 28, d: 1, role: 'operator' }], mobs: { glacierhare: 9, icebat: 11, froststalker: 13, rimejelly: 10, icewraith: 11, frostdrake: 9, crystalgolem: 9, frostknight: 11 } },
  foundry: { name: 'Ember Foundry', kind: 'field', size: 88, seed: 71, lv: [49, 55], base: 'ash', patch: ['basaltc', 'basalt'], liquid: ['lava', 0.68], path: 'deckrust', ambient: [0.86, 0.68, 0.6], music: 'foundry', air: 'embers', trees: [['rock_v', 6], ['cry_a', 2], ['dead', 1.5]], solid: [['wreck', 1.5], ['barrel', 1.5], ['crate', 1], ['pillar', 1], ['wall_c', 1]], clutter: [['u_slag', 2.4], ['u_ember', 2.6], ['u_cogs', 1.8], ['u_pipe', 1], ['u_magma', 1.4], ['u_dark', 1.6], ['u_wires', 0.8]], wood: 0.62, boss: [20, 66, 'vulkar'],
    portals: [{ x: 13, y: 40, to: 'frost' }, { x: 74, y: 60, to: 'orbit' }], nodes: { ore_a: 9, ore_d: 3 }, decals: [['f_crackl', 6], ['f_oil', 2]], sets: [['forge', 3], ['gears', 4], ['brazier', 4], ['tank', 1]], npcs: [{ id: 'greta', name: 'Greta Klang, Bell Founder', sprite: 'ca_klang1', x: 24, y: 44, d: 1, role: 'quest' }, { id: 'kestrel_foundry', name: 'Kestrel Unit K-9', sprite: 'robot', x: 19, y: 44, d: 1, role: 'operator' }], mobs: { magmop: 11, cinderhound: 13, firemantis: 11, forgewalker: 9, ashwraith: 11, pyromancer: 10, emberdrake: 9, slaggolem: 9 } },
  orbit: { name: 'Shattered Orbit', kind: 'field', size: 90, seed: 83, lv: [53, 60], base: 'crystalf', patch: ['voidf', 'chrome'], liquid: ['void', 0.5], edge: 'void', path: 'chrome', ambient: [0.62, 0.58, 0.84], music: 'orbit', air: 'stars', trees: [['cry_v', 4], ['cry_c', 3], ['cry_r', 2]], solid: [['pillar', 2], ['cry_big', 1], ['console', 0.8]], clutter: [['flower_v', 1], ['flower_c', 1], ['u_quartz', 2], ['u_pale', 1], ['u_wires', 0.7]], wood: 0.68,
    portals: [{ x: 14, y: 50, to: 'foundry' }, { x: 74, y: 30, to: 'core' }], nodes: { ore_d: 9, herb_c: 5 }, decals: [['f_crackv', 4], ['f_circlec', 1]], sets: [['asteroid', 6], ['antenna', 3], ['holo', 2], ['tank_v', 1]], npcs: [{ id: 'stella', name: 'Stella Voss, Astronomer', sprite: 'ca_stella', x: 23, y: 49, d: 1, role: 'quest' }, { id: 'kestrel_orbit', name: 'Kestrel Unit K-12', sprite: 'robot', x: 20, y: 52, d: 1, role: 'operator' }], mobs: { comethare: 8, starwing: 11, nebulajelly: 11, starspawn: 12, sentinel: 10, lunarmantis: 11, voidworm: 11, prismite: 8, starknight: 11 } },
  core: { name: 'Core Sanctum', kind: 'field', size: 76, seed: 97, lv: [58, 63], base: 'voidf', patch: ['voidtile', 'basaltc'], liquid: ['void', 0.62], edge: 'void', path: 'voidtile', ambient: [0.46, 0.38, 0.62], music: 'core', air: 'void', trees: [['spire', 6], ['cry_v', 3]], solid: [['pillar_v', 2], ['rock_v', 2]], clutter: [['u_wires', 2], ['u_quartz', 2], ['u_dark', 1]], wood: 0.62, boss: [56, 36, 'nhalzur'],
    portals: [{ x: 13, y: 38, to: 'orbit' }, { x: 40, y: 13, to: 'dream' }], nodes: { ore_d: 6, herb_c: 5 }, decals: [['f_crackv', 5], ['f_circle', 2]], sets: [['monolith', 4], ['obelisk_v', 4], ['altar', 1], ['brazier_v', 4], ['eggs', 4]], npcs: [{ id: 'pennant', name: 'Mr. Pennant, Bureau of Fixed Stars', sprite: 'ca_clerk', x: 21, y: 40, d: 1, role: 'quest' }], mobs: { voidacolyte: 12, eclipsehound: 12, voidwraith: 11, watcher: 8, abyssdrake: 8, doomwalker: 8 } },
  coast: { name: 'Tidewreck Coast', kind: 'field', size: 86, seed: 131, lv: [9, 17], base: 'sand', patch: ['azure', 'wetsand'], liquid: ['sea', 0.66], sea: 'sea', edge: 'sea', path: 'path', pw: 0.6, ambient: [1.04, 1.0, 0.94], music: 'coast', air: 'pollen', rays: '#fff2c0', trees: [['palm', 6], ['palm_b', 4], ['coral_a', 1]], solid: [['rock_a', 2], ['rock_s', 2], ['driftwood', 2], ['crate', 1], ['barrel', 1]], clutter: [['shells', 4], ['dry', 2.5], ['grass_a', 2], ['flower_c', 1], ['u_thrift', 2.4], ['u_pale', 1.2]], wood: 0.6, boss: [66, 26, 'tidemaw'],
    portals: [{ x: 20, y: 14, to: 'meadow' }, { x: 58, y: 64, to: 'choir' }], nodes: { fish: 11, herb_a: 4, ore_c: 4 }, decals: [['f_shells', 4], ['f_stones', 1], ['f_dock', 0.4]], sets: [['shipwreck', 2], ['lighthouse', 1, 1], ['coral_a', 6], ['coral_b', 5], ['fence_x', 3]], npcs: [{ id: 'odda', name: 'Odda', sprite: 'lightkeeper', x: 46, y: 39, d: 1, role: 'watch' }, { id: 'angler', name: 'Old Angler Wim', sprite: 'angler', x: 25, y: 19, d: 1, role: 'shop', shop: 'angler' }],
    mobs: { shellmop: 13, pebblecrab: 14, driftjelly: 10, skimray: 11, coralling: 9, tidesnail: 8, reefraptor: 11, wrecker: 11 } },
  glowcap: { name: 'Glowcap Caverns', kind: 'dungeon', size: 82, seed: 149, lv: [17, 24], base: 'cave', patch: ['moss', 'cave'], alt: 'mud', cave: true, walls: ['wall_r', 'wall_r2', 'wall_r3'], ambient: [0.4, 0.46, 0.66], music: 'cavern', air: 'spores', fog: '#5ad8d0', props: [['stalag', 4], ['stalag_g', 3], ['shroom_a', 2], ['shroom_b', 2], ['cry_c', 1], ['fern_g', 3]],
    portals: [{ x: 0, y: 0, to: 'rustwood' }], nodes: { ore_b: 6, ore_c: 6, herb_b: 8, fish: 0 }, decals: [['f_moss', 4], ['f_puddle', 3], ['f_goo', 1], ['f_stones', 2]], sets: [['shroomring', 6], ['cry_big', 4], ['fern_g', 10], ['eggs', 2], ['cart', 1]], npcs: [{ id: 'agaric', name: 'Madame Agaric', sprite: 'ca_agaric', x: 12, y: 19, d: 1, role: 'quest' }], mobs: { glowmoth: 13, cavelizard: 13, gemsnail: 9, cavebat: 13, gemspider: 12, gloomminer: 12, capbrute: 9 }, bossMob: 'lumora' },
  reliquary: { name: 'The Brass Reliquary', kind: 'dungeon', size: 80, seed: 167, lv: [28, 35], base: 'marble', patch: ['brickf', 'brickf'], alt: 'boards', walls: ['wall_g', 'wall_g2', 'wall_g3'], ambient: [0.62, 0.52, 0.46], music: 'clockwork', air: 'steam', fog: '#ffcf90', props: [['gears', 3], ['rack', 1], ['chest', 1], ['brazier', 3], ['crate', 1], ['statue', 1]],
    portals: [{ x: 0, y: 0, to: 'vael' }], nodes: { ore_a: 11 }, decals: [['f_rug', 3], ['f_oil', 2], ['f_crack', 2]], sets: [['clock', 2, 1], ['gears', 8], ['statue', 4], ['holo_a', 4], ['brazier', 6]], npcs: [{ id: 'archkeeper', name: 'Archkeeper Ibsen', sprite: 'archkeeper', x: 0, y: 0, d: 1, role: 'quest', by: 1 }], mobs: { tomeling: 13, gearspin: 13, inkmop: 10, clockowl: 11, chestling: 7, brassraptor: 12, archivist: 10, clockguard: 13 }, bossMob: 'orrery' },
  choir: { name: 'The Sunken Choir', kind: 'dungeon', size: 82, seed: 233, lv: [22, 30], base: 'mosaic', patch: ['reef', 'wetsand'], alt: 'marble', walls: ['wall_c1', 'wall_c2', 'wall_c3'], under: true, ambient: [0.6, 0.78, 0.94], music: 'choir', air: 'bubbles', fog: '#5ad0f0', props: [['kelp', 4], ['kelp_b', 4], ['pew', 2], ['coral_a', 2], ['coral_b', 2], ['shell_a', 1], ['brazier_v', 0.7]],
    portals: [{ x: 0, y: 0, to: 'coast' }], nodes: { ore_c: 9, herb_b: 7 }, decals: [['f_shells', 4], ['f_moss', 3], ['f_crack', 2], ['f_circlec', 0.5]], sets: [['pipes', 3, 1], ['seaarch', 3, 1], ['bell', 4], ['pew', 10], ['shell_a', 5], ['kelp', 14], ['kelp_b', 12], ['obelisk', 2]], npcs: [{ id: 'cantor', name: 'Cantor Maris', sprite: 'cantor', x: 0, y: 0, d: 1, role: 'quest', by: 1 }], mobs: { lanternfish: 13, spinechant: 10, brineprancer: 11, pearlmaw: 9, inkscholar: 11, chorister: 12, voltaiceel: 10, tideguard: 11 }, bossMob: 'basso' },
  warrens: { name: 'The Neon Warrens', kind: 'city', size: 84, seed: 263, lv: [44, 52], base: 'asphalt', patch: ['tilework', 'grate'], walls: ['wall_n', 'wall_n2', 'wall_n3'], dim: true, ambient: [0.5, 0.46, 0.74], music: 'neon', air: 'motes', fog: '#c060ff', portals: [{ x: 0, y: 0, to: 'vael' }], nodes: { ore_c: 6, ore_d: 2 }, decals: [['f_puddle', 4], ['f_oil', 3], ['f_crack', 2], ['f_neon', 0.7], ['f_neonc', 0.7]],
    street: [['vend_a', 3], ['vend_b', 3], ['vend_c', 3], ['sign_r', 5], ['sign_c', 4], ['sign_l', 3], ['dumpster', 3], ['cablepole', 4], ['crate', 2], ['barrel', 1], ['rack', 1]], npcs: [{ id: 'fixer', name: 'Fixer Jun-9', sprite: 'fixer', x: 0, y: 0, d: 1, role: 'quest' }, { id: 'noodler', name: 'Noodle Master Hop', sprite: 'noodler', x: 0, y: 0, d: 1, role: 'shop', shop: 'noodler' }, { id: 'kestrel_warrens', name: 'Kestrel Unit K-10', sprite: 'robot', x: 0, y: 0, d: 1, role: 'operator' }],
    mobs: { spambot: 14, neonrat: 15, glitchcat: 13, roachnine: 12, holosiren: 11, chromepunk: 13, loadmaster: 9, streetronin: 13, riotunit: 9 }, bossMob: 'manekitron' },
  keep: { name: 'Starfall Keep', kind: 'keep', size: 58, seed: 281, pvp: 'guild', base: 'moss', patch: ['meadow', 'dirt'], liquid: ['water', 0.8], ambient: [0.94, 0.9, 0.96], music: 'siege', air: 'leaves', portals: [{ x: 29, y: 51, to: 'haven' }], npcs: [], mobs: {} },
  dome: { name: 'The Verdant Dome', kind: 'field', size: 90, seed: 181, lv: [37, 44], base: 'litter', patch: ['moss', 'mud'], liquid: ['water', 0.7], path: 'flag', ambient: [0.88, 0.98, 0.84], music: 'jungle', air: 'pollen', rays: '#e8ffb0', fog: '#c8ffb0', trees: [['jungle_a', 5], ['jungle_b', 5], ['bigleaf', 2]], solid: [['bigleaf', 3], ['rock_a', 1], ['fern', 3], ['pillar_b', 1]], clutter: [['fern', 5], ['grass_b', 3], ['flower_r', 1.5], ['fern_g', 1], ['flower_v', 1], ['u_fiddle', 2], ['u_bulbs', 1], ['u_gold', 1.5], ['u_pipe', 0.5]], wood: 0.42, dense: 0.2, boss: [68, 66, 'rootfather'],
    portals: [{ x: 14, y: 30, to: 'vael' }], nodes: { herb_a: 6, herb_b: 6, ore_b: 6, fish: 4 }, decals: [['f_leaves', 3], ['f_moss', 4], ['f_petals', 1], ['f_circlec', 0.3]], sets: [['greenhouse', 1, 1], ['obelisk', 3], ['statue', 2], ['arch', 2], ['tomb', 3], ['tank', 2]], npcs: [{ id: 'osric', name: 'Sir Osric Plume, Custodian of Monuments', sprite: 'se_osric', x: 22, y: 35, d: 1, role: 'quest' }, { id: 'keeper', name: 'Dome Keeper Ansa', sprite: 'keeper', x: 21, y: 32, d: 1, role: 'quest' }, { id: 'kestrel_dome', name: 'Kestrel Unit K-5', sprite: 'robot', x: 19, y: 27, d: 1, role: 'operator' }],
    mobs: { snapjaw: 10, dartfrog: 11, vinepanther: 13, pollenmoth: 11, orchidmantis: 11, canopyraptor: 12, domehunter: 12, domeape: 9 } },
  dream: { name: 'The Hollow Dream', kind: 'field', size: 92, seed: 199, lv: [61, 70], base: 'dreamf', patch: ['azure', 'marble'], liquid: ['clouds', 0.56], sea: 'clouds', edge: 'clouds', path: 'marble', pw: 0.6, ambient: [0.9, 0.8, 1.02], music: 'dream', air: 'dreams', rays: '#ffd8ff', fog: '#ffc8f8', trees: [['dream_a', 6], ['blossom_a', 2], ['meltclock', 1.5]], solid: [['meltclock', 1.5], ['cry_r', 1], ['cry_v', 1], ['door_a', 0.5], ['door_b', 0.5]], clutter: [['flower_v', 3], ['flower_c', 3], ['flower_r', 2]], wood: 0.6, boss: [68, 66, 'oneiros'],
    portals: [{ x: 15, y: 46, to: 'core' }], nodes: { ore_d: 7, herb_c: 9 }, decals: [['f_petals', 3], ['f_circle', 1.5], ['f_rug', 0.6]], sets: [['door_a', 3], ['door_b', 3], ['stairs', 3], ['clock', 1, 1], ['meltclock', 5], ['asteroid', 4], ['arch', 2]], npcs: [{ id: 'sleeper', name: 'The Sleeper', sprite: 'sleeper', x: 21, y: 43, d: 1, role: 'quest' }, { id: 'kestrel_dream', name: 'Kestrel Unit K-?', sprite: 'robot', x: 20, y: 50, d: 1, role: 'operator' }],
    mobs: { lullsheep: 9, papercrane: 12, plushling: 12, grinmask: 11, slumberray: 9, hourowl: 10, dreamjester: 11, nightmare: 11, dreamgolem: 8, bedlam: 9, mirrorknight: 11 } },
  yule: { name: 'Lanternfall', kind: 'field', size: 90, seed: 331, lv: [32, 40], base: 'snow', patch: ['snow', 'ice'], liquid: ['water', 0.8], path: 'path', hour: 0.86, ambient: [0.94, 0.98, 1.1], music: 'yule', air: 'snow', fog: '#a8c0f0', trees: [['pine_a', 7], ['yl_pine', 3], ['yl_pine2', 3]], solid: [['yl_gift', 2], ['yl_gift2', 2], ['yl_snowman', 1.5], ['yl_snowman2', 1.5], ['yl_balls', 2], ['yl_cane', 1.5], ['rock_i', 1.5]], clutter: [['yl_drift', 3], ['dry', 1], ['u_berry', 1.6], ['u_mound', 1.2], ['u_snowdrop', 1]], wood: 0.5, boss: [69, 69, 'grimbuck'],
    portals: [{ x: 15, y: 45, to: 'vael' }], nodes: { ore_b: 6, herb_b: 5, fish: 4 }, decals: [['f_stones', 1]], sets: [['yl_sleigh', 5], ['yl_house2', 3], ['brazier', 3]],
    hamlet: { r: 11, t: 'plaza', put: [['yl_tree', 45, 44, 1], ['yl_house', 37, 38, 1], ['yl_house2', 43, 35, 1], ['yl_house', 50, 36, 1], ['yl_house2', 54, 42, 1], ['yl_house', 36, 50, 1], ['yl_house2', 50, 54, 1], ['yl_cane', 41, 41], ['yl_cane', 49, 41], ['yl_cane', 41, 48], ['yl_cane', 49, 48], ['yl_sleigh', 53, 49], ['yl_snowman', 40, 53], ['yl_snowman2', 47, 39], ['yl_gift', 42, 44], ['yl_gift2', 47, 47], ['yl_balls', 48, 44], ['yl_pine', 40, 36], ['yl_pine2', 47, 34], ['yl_pine', 34, 44], ['yl_pine2', 55, 46], ['yl_pine', 44, 55], ['bench', 43, 49], ['stall_a', 39, 45]] },
    npcs: [{ id: 'nightly', name: 'Nurse Nightly', sprite: 'fm_nurse', x: 41, y: 45, d: 1, role: 'quest' }, { id: 'hollin', name: 'Hollin Hush, Who Does Not Raise Her Voice', sprite: 'se_whisper', x: 44, y: 51, d: 1, role: 'quest' }, { id: 'postmaster', name: 'Postmaster Klas Winterby', sprite: 'postmaster', x: 45, y: 48, d: 2, role: 'parcel' }, { id: 'toymaker', name: 'Toymaker Pia Tinsel', sprite: 'toymaker', x: 51, y: 45, d: 3, role: 'shop', shop: 'toymaker' }, { id: 'kestrel_yule', name: 'Kestrel Unit K-24', sprite: 'robot', x: 38, y: 42, d: 1, role: 'operator' }],
    mobs: { snowling: 13, bauble: 12, gingerling: 13, giftmimic: 11, tindeer: 11, coalimp: 11, nutcracker: 10 } },
  gloam: { name: 'Gloamwick', kind: 'field', size: 90, seed: 307, lv: [53, 60], base: 'gloamgrass', patch: ['gravesoil', 'moss'], liquid: ['swamp', 0.76], path: 'oldcobble', hour: 0.795, ambient: [0.98, 0.86, 0.98], music: 'gloam', air: 'fireflies', fog: '#b070d0', trees: [['gl_tree', 5], ['gl_tree2', 2], ['gl_tree3', 4], ['dead', 2]], solid: [['tomb', 2], ['gl_cross', 3], ['gl_cross2', 3], ['gl_hay', 1.5], ['gl_pump', 2], ['gl_pump2', 2], ['rock_b', 1]], clutter: [['dry', 3.5], ['grass_b', 2], ['flower_v', 1.5], ['gl_candle', 1], ['u_leaves', 2], ['u_capsv', 1], ['u_bones', 0.6], ['u_dark', 0.8]], wood: 0.5, boss: [70, 68, 'pumpkinregent'],
    portals: [{ x: 14, y: 44, to: 'frost' }], nodes: { herb_c: 8, ore_c: 4, herb_a: 4, fish: 3 }, decals: [['f_roots', 3], ['f_leaves', 4], ['f_salt', 0.8], ['f_crack', 1]], sets: [['gl_pump2', 5], ['gl_hay', 4], ['gl_chapel', 1, 1], ['gl_house3', 2, 1], ['gl_mill', 1, 1], ['gl_lamp', 7]],
    hamlet: { r: 10, t: 'oldcobble', put: [['well', 45, 45], ['gl_house', 38, 38, 1], ['gl_house2', 44, 35, 1], ['gl_house', 50, 36, 1], ['gl_mill', 55, 41, 1], ['gl_house3', 35, 51, 1], ['gl_lamp', 41, 42], ['gl_lamp', 49, 41], ['gl_lamp', 41, 49], ['gl_lamp', 49, 50], ['gl_pump2', 47, 38], ['gl_pump', 41, 37], ['gl_pump', 53, 46], ['cart', 39, 54], ['gl_hay', 36, 47], ['gl_fence', 50, 53], ['gl_fence', 50, 54], ['gl_fence', 50, 55], ['gl_cross', 52, 53], ['gl_cross2', 54, 53], ['gl_cross', 52, 55], ['tomb', 54, 55], ['gl_candle', 53, 54], ['bench', 43, 47]] },
    npcs: [{ id: 'gravekeeper', name: 'Sexton Bram Tolliver', sprite: 'gravekeeper', x: 48, y: 52, d: 1, role: 'quest' }, { id: 'candler', name: 'Candler Hesper Wick', sprite: 'candler', x: 43, y: 40, d: 1, role: 'shop', shop: 'candler' }, { id: 'kestrel_gloam', name: 'Kestrel Unit K-13', sprite: 'robot', x: 39, y: 45, d: 1, role: 'operator' }],
    mobs: { pumpling: 13, lampghost: 12, haycrow: 11, omencrow: 11, gravehound: 12, waxgolem: 9, coffinwalk: 10, mourner: 11, sexton: 10 } },
  isles: { name: 'Kitefall Isles', kind: 'isles', size: 92, seed: 331, lv: [46, 53], base: 'skygrass', patch: ['skystone', 'meadow'], sea: 'clouds', path: 'skystone', ambient: [1.04, 1.02, 1.0], music: 'isles', air: 'petals', rays: '#fff4d0', trees: [['is_tree', 6], ['is_tree2', 4], ['bush_a', 1.5]], solid: [['is_crag', 4], ['is_crag2', 1.5], ['is_cairn', 2], ['rock_a', 1.5], ['is_post', 0.7]], clutter: [['grass_a', 7], ['flower_c', 1.6], ['flower_r', 1], ['dry', 1.4], ['u_thrift', 1.6], ['u_blue', 1.6], ['u_pale', 1], ['u_puffs', 1]], wood: 0.52, boss: [78, 70, 'windrose'],
    portals: [{ x: 13, y: 48, to: 'vael' }], nodes: { ore_c: 6, herb_a: 6, ore_d: 3, herb_c: 3 }, decals: [['f_feather', 4], ['f_stones', 2], ['f_rope', 0.7], ['f_leaves', 1]],
    npcs: [{ id: 'kitemaker', name: 'Kitemaker Suri Fell', sprite: 'kitemaker', x: 24, y: 51, d: 1, role: 'shop', shop: 'kitemaker' }, { id: 'aeronaut', name: 'Captain Obed Larkin', sprite: 'aeronaut', x: 19, y: 43, d: 1, role: 'quest' }, { id: 'kestrel_isles', name: 'Kestrel Unit K-31', sprite: 'robot', x: 27, y: 43, d: 2, role: 'operator' }],
    mobs: { kiteling: 13, stormgoat: 12, bellowbird: 11, balloonsquid: 11, weathercock: 10, draganchor: 9, thunderdrum: 10, skycorsair: 12, skygunner: 11 } },
  vael: { name: 'Skyharbor Vael', kind: 'town', size: 64, seed: 211, base: 'azure', safe: true, spawn: [32, 36], ambient: [1.0, 0.98, 1.02], music: 'vael', air: 'petals', sea: 'clouds', rays: '#fff0d8', fix: [['rp_ring', 27.8, 40.3], ['ex_sign', 47.5, 32.5], ['ex_clock', 50.5, 34.5], ['ex_go', 46.5, 34.5], ['ex_case0', 49.5, 34.5], ['ex_seat', 45.5, 36.5]],
    portals: [{ x: 53, y: 32, to: 'dunes' }, { x: 32, y: 10, to: 'reliquary' }, { x: 11, y: 32, to: 'dome' }, { x: 30, y: 54, to: 'warrens' }, { x: 49, y: 13, to: 'yule' }, { x: 15, y: 13, to: 'isles' }, { x: 51, y: 41, to: 'derby' }],
    npcs: [
      { id: 'harbormaster', name: 'Harbormaster Isolde Crane', sprite: 'harbormaster', x: 35, y: 29, d: 1, role: 'quest' },
      { id: 'operator_vael', name: 'Kestrel Operator Brisk', sprite: 'operator', x: 29, y: 37, d: 1, role: 'operator' },
      { id: 'artificer', name: 'Artificer Nell Bramwick', sprite: 'artificer', x: 44, y: 25, d: 1, role: 'craft', refine: true },
      { id: 'tailor', name: 'Tailor Perrin Lisle', sprite: 'tailor', x: 22, y: 26, d: 1, role: 'shop', shop: 'tailor' },
      { id: 'towerkeeper', name: 'Spirekeeper Aurelie', sprite: 'towerkeeper', x: 32, y: 20, d: 1, role: 'spire', shop: 'spire' },
      { id: 'trader', name: 'Skytrader Odo', sprite: 'nomad', x: 42, y: 40, d: 3, role: 'shop', shop: 'vael' },
      { id: 'railguard', name: 'Guard Philippa', sprite: 'railguard', x: 48, y: 35, d: 1, role: 'train' },
      { id: 'relief', name: 'Ada Relief, Temporary Monsters', sprite: 'bs_ada', x: 38, y: 43, d: 1, role: 'stint' },
      { id: 'beastkeeper', name: 'Beastkeeper Junia', sprite: 'beastkeeper', x: 21, y: 40, d: 1, role: 'shop', shop: 'pets' },
      { id: 'rumpus', name: 'Dame Philomena Ruck', sprite: 'rp_dame', x: 30, y: 41, d: 3, role: 'rumpus' },
    ] },
  spire_a: { name: 'The Endless Spire', kind: 'spire', inst: true, size: 40, seed: 301, base: 'marble', patch: ['brickf'], wall: 'pillar', ring: 'brazier', sea: 'clouds', ambient: [0.92, 0.88, 0.96], music: 'spire', air: 'motes', portals: [], npcs: [] },
  spire_b: { name: 'The Endless Spire', kind: 'spire', inst: true, size: 40, seed: 302, base: 'voidtile', patch: ['voidf'], wall: 'pillar_v', ring: 'brazier_v', sea: 'void', ambient: [0.56, 0.48, 0.74], music: 'spire', air: 'void', portals: [], npcs: [] },
  spire_c: { name: 'The Endless Spire', kind: 'spire', inst: true, size: 40, seed: 303, base: 'basaltc', patch: ['basalt'], wall: 'rock_v', ring: 'brazier', sea: 'lava', ambient: [0.74, 0.54, 0.5], music: 'spire', air: 'embers', portals: [], npcs: [] },
  spire_d: { name: 'The Endless Spire', kind: 'spire', inst: true, size: 40, seed: 304, base: 'dreamf', patch: ['azure'], wall: 'dream_a', ring: 'holo', sea: 'clouds', ambient: [0.86, 0.76, 1], music: 'dream', air: 'dreams', portals: [], npcs: [] },
  sky: { name: 'The Open Sky', kind: 'sail', inst: true, size: 200, seed: 1206, base: 'skygrass', patch: ['skystone'], sea: 'clouds', safe: true, apart: true, spawn: [101, 113], ambient: [1.03, 1.02, 1.02], music: 'sail', air: 'petals', rays: '#fff4d0', portals: [], npcs: [] },
  cabin_a: { name: 'Private Cabin', kind: 'cabin', inst: true, size: 24, seed: 401, base: 'boards', wall: 'a', sea: 'void', safe: true, dim: true, spawn: [15, 7], ambient: [0.86, 0.8, 0.78], music: 'haven', portals: [], npcs: [] },
  cabin_b: { name: 'Private Cabin', kind: 'cabin', inst: true, size: 24, seed: 402, base: 'marble', wall: 'b', sea: 'void', safe: true, dim: true, spawn: [15, 7], ambient: [0.86, 0.88, 0.94], music: 'vael', portals: [], npcs: [] },
  cabin_c: { name: 'Private Cabin', kind: 'cabin', inst: true, size: 24, seed: 403, base: 'chrome', wall: 'c', sea: 'void', safe: true, dim: true, spawn: [15, 7], ambient: [0.78, 0.8, 0.88], music: 'underhull', portals: [], npcs: [] },
  cabin_d: { name: 'Private Cabin', kind: 'cabin', inst: true, size: 24, seed: 404, base: 'dreamf', wall: 'd', sea: 'void', safe: true, dim: true, spawn: [15, 7], ambient: [0.84, 0.76, 0.92], music: 'dream', portals: [], npcs: [] },
  crucible: { name: 'The Crucible', kind: 'arena', size: 44, seed: 5, base: 'cobble', pvp: true, ambient: [0.8, 0.76, 0.86], music: 'boss', air: 'embers', portals: [{ x: 22, y: 33, to: 'haven' }], npcs: [], mobs: {} },
};
for (const [map, id, name, x, y, d] of [['meadow', 'fl_bo', 'Osgood Thistlewood', 14, 51, 1], ['rustwood', 'fl_tilly', 'Ottilie Cogg', 23, 46, 1], ['mire', 'fl_amble', 'Brother Amble', 21, 33, 1], ['dunes', 'fl_vex', 'Vex Halloran', 17, 47, 1], ['underhull', 'fl_kaydee', 'KD-6', 21, 10, 1], ['frost', 'fl_ingrith', 'Ingrith Nine-Toes', 26, 33, 1], ['gloam', 'fl_morwen', 'Morwen Latch', 10, 33, 1], ['core', 'fl_solveig', 'Captain Solveig Starr', 22, 29, 1]]) MAPS[map].npcs.push({ id, name, sprite: id, x, y, d, role: 'quest', late: 1 }); // the eight who will come along (shared/fellows.js)
MAPS.underhull.npcs.push({ id: 'plumb', name: 'Ottoline Drain, Plumber', sprite: 'se_plumb', x: 24, y: 11, d: 1, role: 'quest' });
Object.assign(MAPS, PLANS);
Object.assign(MAPS, LANDS);
for (const [k, x, y, to] of LAND_GATES) MAPS[k].portals.push({ x, y, to });
export const MAP_IDS = Object.keys(MAPS).filter((k) => !MAPS[k].inst);
export const WARP_COST = { haven: 0, meadow: 50, rustwood: 200, mire: 400, dunes: 700, underhull: 1100, frost: 1600, foundry: 2200, orbit: 2800, core: 3600, crucible: 0, coast: 150, glowcap: 350, vael: 600, reliquary: 900, dome: 1300, dream: 4200, choir: 500, warrens: 1700, gloam: 2600, isles: 2000, derby: 700, yule: 1200, keep: 0, hall8: 0, ...LAND_WARP };

// ---- integer hash noise
const h2 = (x, y, s) => { let h = Math.imul(x | 0, 374761393) ^ Math.imul(y | 0, 668265263) ^ Math.imul(s | 0, 1274126177); h = Math.imul(h ^ (h >>> 13), 1274126177); return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
export const hash = h2;
function noise(x, y, s) {
  const xi = Math.floor(x), yi = Math.floor(y), fx = x - xi, fy = y - yi, u = fx * fx * (3 - 2 * fx), v = fy * fy * (3 - 2 * fy);
  return (h2(xi, yi, s) * (1 - u) + h2(xi + 1, yi, s) * u) * (1 - v) + (h2(xi, yi + 1, s) * (1 - u) + h2(xi + 1, yi + 1, s) * u) * v;
}
const fbm = (x, y, s) => noise(x, y, s) * 0.6 + noise(x * 2.1, y * 2.1, s + 9) * 0.28 + noise(x * 4.3, y * 4.3, s + 21) * 0.12;
const pick = (list, r) => { let t = 0; for (const [, w] of list) t += w; r *= t; for (const [k, w] of list) { r -= w; if (r <= 0) return k; } return list[0][0]; };

// Skyharbor Vael: four floating districts around a white square, joined by plank bridges
function vael({ n, S, g, block, keep, props, at, inside, put, disc, decal }) {
  g.fill(tid('clouds')); block.fill(1); const c = 32, land = (x, y, r, t) => disc(x, y, r + 1.4, (k, X, Y) => { const d = Math.hypot(X - x, Y - y), e = r + (fbm(X / 3.2, Y / 3.2, S) - 0.5) * 3.2; if (d <= e) { g[k] = tid(t); block[k] = 0; } });
  land(c, c, 13, 'azure'); land(c, 14, 8.5, 'azure'); land(13, c, 8.5, 'azure'); land(51, c, 8.5, 'azure'); land(46, 46, 8, 'azure'); land(17, 47, 8, 'azure'); land(47, 18, 7.5, 'azure'); land(18, 18, 7, 'azure');
  const area = (x0, y0, x1, y1, t) => { for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) { g[at(x, y)] = tid(t); block[at(x, y)] = 0; keep[at(x, y)] = 1; } };
  area(10, 31, 54, 33, 'boards'); area(31, 9, 33, 46, 'boards'); area(20, 25, 44, 26, 'boards'); area(20, 39, 44, 40, 'boards'); area(43, 22, 44, 42, 'boards'); area(20, 22, 21, 44, 'boards'); area(31, 46, 33, 54, 'boards'); area(28, 52, 36, 56, 'boards');
  disc(c + 0.5, c + 0.5, 8.4, (k) => { g[k] = tid('marble'); block[k] = 0; keep[k] = 1; }); disc(c, 14, 4.5, (k) => { g[k] = tid('marble'); keep[k] = 1; }); disc(13, c, 3.6, (k) => { g[k] = tid('marble'); keep[k] = 1; }); disc(51, c, 3.6, (k) => { g[k] = tid('marble'); keep[k] = 1; });
  const big = (k, x, y, r) => { props.push({ k, x: x + 0.5, y: y + 0.5, ...(r ? { r } : {}) }); for (let j = y - r; j <= y + r; j++) for (let i = x - r; i <= x + r; i++) { block[at(i, j)] = 1; keep[at(i, j)] = 1; } };
  decal('f_medal2', 32, 32, 1); big('fountain', 32, 32, 1); big('airship', 40, 54, 2); big('observatory', 48, 17, 1); big('clock', 37, 13, 1); big('greenhouse', 16, 46, 1); big('tower_b', 27, 12, 1);
  for (const [k, x, y] of [['house_c', 25, 22], ['house_e', 39, 22], ['house_d', 47, 45], ['house_a', 43, 49], ['house_e', 13, 26], ['house_d', 51, 26], ['house_a', 25, 43], ['house_c', 39, 43], ['house_b', 17, 17], ['house_e', 51, 38], ['house_c', 13, 38], ['tower_a', 20, 50]]) if (inside(x, y, 4)) big(k, x, y, 1);
  for (const [k, x, y] of [['stall_a', 44, 38], ['stall_b', 23, 28], ['stall_a', 19, 38], ['workbench', 46, 24], ['forge', 42, 27], ['board', 37, 27], ['statue', 28, 28], ['statue', 36, 36]]) big(k, x, y, 0);
  for (const [k, x, y] of [['lamp', 27, 30], ['lamp', 37, 34], ['lamp_a', 30, 26], ['lamp_a', 34, 38], ['lamp', 30, 18], ['lamp', 34, 18], ['lamp_a', 17, 30], ['lamp_a', 47, 30], ['lamp_a', 17, 34], ['lamp_a', 47, 34], ['bench', 28, 35], ['bench', 36, 29], ['planter', 26, 27], ['planter_v', 38, 37], ['planter', 26, 36], ['planter_v', 38, 28], ['banner', 30, 11], ['banner', 34, 11], ['banner', 14, 29], ['banner', 14, 35], ['crate', 35, 54], ['crate', 36, 53], ['barrel', 29, 55], ['chest', 28, 53], ['sign', 34, 48], ['obelisk', 29, 14], ['obelisk', 35, 15], ['cart', 42, 42], ['fence_x', 23, 41], ['holo', 45, 20], ['arch', 36, 22]]) if (!block[at(x, y)]) put(k, x, y);
  for (const [k, x, y] of [['f_petals', 28, 30], ['f_petals', 36, 35], ['f_petals', 24, 32], ['f_petals', 41, 32], ['f_leaves', 32, 42], ['f_petals', 32, 24], ['f_rug', 32, 17], ['f_oil', 43, 25], ['f_petals', 16, 33], ['f_petals', 48, 32]]) decal(k, x, y);
  for (let y = 3; y < n - 3; y++) for (let x = 3; x < n - 3; x++) { const k = at(x, y), r = h2(x, y, S + 5); if (g[k] >= LIQ0) { if (h2(x, y, S + 40) > 0.9965) props.push({ k: 'asteroid', x: x + 0.5, y: y + 0.5 }); continue; } if (keep[k] || block[k]) continue; const near = [[1, 0], [-1, 0], [0, 1], [0, -1]].some(([a, b]) => keep[at(x + a, y + b)]); if (r < 0.1 && !near) put(pick([['blossom_a', 5], ['blossom_b', 4], ['bush_a', 2], ['tree_c', 1]], h2(x, y, S + 6)), x, y); else if (r > 0.7) put(pick([['grass_a', 6], ['flower_r', 3], ['flower_v', 3], ['flower_c', 1]], h2(x, y, S + 7)), x, y, false); }
}
const cache = {};
// the year turns in Haven: the server says which season it is and every client builds the same town
export let season = '';
export const setSeason = (s) => { if ((s || '') !== season) { season = s || ''; delete cache.haven; } };
// the festival runs from the tenth of December until the sixth of January
export const seasonOf = (d = new Date()) => ((d.getMonth() === 11 && d.getDate() >= 10) || (d.getMonth() === 0 && d.getDate() <= 6) ? 'winter' : '');
const WINTER = { tree_a: 'pine_a', tree_b: 'yl_pine', tree_c: 'yl_pine2', bush_a: 'yl_drift', bush_b: 'yl_drift', blossom_a: 'pine_a', blossom_b: 'yl_pine', grass_a: 0, grass_b: 0, flower_r: 0, flower_v: 0, flower_c: 0, fern: 0, f_petals: 0, f_leaves: 0, planter: 'yl_gift', planter_v: 'yl_gift2' };
export function buildMap(id, fresh = false) {
  if (cache[id] && !fresh) return cache[id];
  const M = MAPS[id], n = M.size, S = M.seed;
  const g = new Uint8Array(n * n).fill(tid(M.base)), block = new Uint8Array(n * n), keep = new Uint8Array(n * n), props = [];
  const at = (x, y) => y * n + x, inside = (x, y, m = 0) => x >= m && y >= m && x < n - m && y < n - m;
  const put = (k, x, y, solid = true) => { props.push({ k, x: x + 0.5, y: y + 0.5 }); if (solid) block[at(x, y)] = 1; };
  const disc = (cx, cy, r, f) => { for (let y = Math.floor(cy - r); y <= cy + r; y++) for (let x = Math.floor(cx - r); x <= cx + r; x++) if (inside(x, y) && (x - cx) ** 2 + (y - cy) ** 2 <= r * r + 0.3) f(at(x, y), x, y); };
  const road = (a, b, w, t) => {
    const L = Math.max(1, Math.ceil(Math.max(Math.abs(b[0] - a[0]), Math.abs(b[1] - a[1])) * 1.5));
    for (let i = 0; i <= L; i++) {
      const f = i / L, amp = 4 * f * (1 - f) * 7;
      const x = a[0] + (b[0] - a[0]) * f + (noise(f * 5, a[0] + b[1], S + 3) - 0.5) * amp, y = a[1] + (b[1] - a[1]) * f + (noise(f * 5, a[1] + b[0], S + 4) - 0.5) * amp;
      disc(x, y, w, (k) => { if (t != null) g[k] = t; keep[k] = 1; block[k] = 0; });
    }
  };
  const portals = M.portals.map((p) => ({ ...p })), npcs = M.npcs.filter((p) => !p.late).map((p) => ({ ...p }));
  // landmarks: each takes a clear footprint of its own beside the roads
  const setPieces = (mg) => {
    for (const [i, [k, cnt, r = 0]] of (M.sets || []).entries()) for (let j = 0, tries = 0; j < cnt && tries < 60; tries++) {
      const x = mg + r + Math.floor(h2(tries, i * 7 + 1, S + j) * (n - 2 * mg - 2 * r)), y = mg + r + Math.floor(h2(tries, i * 7 + 2, S + j) * (n - 2 * mg - 2 * r)); let ok = true;
      for (let b = -r - 1; b <= r + 1 && ok; b++) for (let a = -r - 1; a <= r + 1; a++) { const q = at(x + a, y + b); if (g[q] >= LIQ0 || block[q] || (keep[q] && Math.max(Math.abs(a), Math.abs(b)) <= r)) { ok = false; break; } }
      if (!ok || portals.some((p) => Math.hypot(p.x - x, p.y - y) < 6) || (bossAt && Math.hypot(bossAt.x - x, bossAt.y - y) < 7)) continue;
      props.push({ k, x: x + 0.5, y: y + 0.5, ...(r ? { r } : {}) }); for (let b = -r; b <= r; b++) for (let a = -r; a <= r; a++) block[at(x + a, y + b)] = 1; for (let b = -r - 1; b <= r + 1; b++) for (let a = -r - 1; a <= r + 1; a++) keep[at(x + a, y + b)] = 1; j++;
    }
  };
  const decal = (k, x, y, al) => props.push({ k, x: x + 0.5, y: y + 0.5, ...(al ? { al } : {}) });
  let bossAt = null, pads = null;

  if (M.kind === 'field') {
    const mg = 8;
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
      const k = at(x, y), p = fbm(x / 13, y / 13, S), q = fbm(x / 9 + 40, y / 9, S + 50), l = fbm(x / 10, y / 10 + 70, S + 100);
      if (p > 0.6) g[k] = tid(M.patch[0]); else if (q > 0.66) g[k] = tid(M.patch[1]);
      if (M.liquid && l > M.liquid[1]) { g[k] = tid(M.liquid[0]); block[k] = 1; }
      if (!inside(x, y, mg)) { block[k] = 1; if (M.edge && fbm(x / 5, y / 5, S + 8) > 0.24) g[k] = tid(M.edge); }
    }
    const c = [n / 2, n / 2], pts = portals.map((p) => [p.x, p.y]);
    for (const p of pts) road(p, c, 1.7 * (M.pw || 1), tid(M.path));
    for (let i = 0; i < 5; i++) { const a = [mg + 6 + h2(i, 1, S) * (n - 2 * mg - 12), mg + 6 + h2(i, 2, S) * (n - 2 * mg - 12)]; road(a, i ? c : pts[0], 1.3 * (M.pw || 1), i % 2 ? null : tid(M.path)); disc(a[0], a[1], 4.2, (k) => { if (g[k] >= LIQ0) g[k] = tid(M.base); block[k] = 0; if (h2(k, 3, S) > 0.3) keep[k] = 1; }); }
    if (M.boss) { const b = M.boss; road([b[0], b[1]], c, 1.6 * (M.pw || 1), tid(M.path)); disc(b[0], b[1], 6.5, (k) => { g[k] = tid(M.patch[0]); block[k] = 0; keep[k] = 1; }); bossAt = { x: b[0], y: b[1], mob: b[2] }; }
    for (const p of pts) disc(p[0], p[1], 3.4, (k) => { g[k] = tid(M.path); block[k] = 0; keep[k] = 1; });
    for (const [ax, c0, a, b] of M.tracks || []) for (let i = a; i <= b; i++) for (let w = -1; w <= 1; w++) { const x = ax === 'x' ? i : c0 + w, y = ax === 'x' ? c0 + w : i, k = at(x, y); if (g[k] >= LIQ0 || !w || h2(x, y, S + 72) > 0.4) g[k] = tid('ballast'); if (inside(x, y, mg)) { block[k] = 0; keep[k] = 1; } if (!w) decal(ax === 'x' ? 'f_track' : 'f_track2', x, y); }
    if (M.hamlet) { const H = M.hamlet; disc(c[0], c[1], H.r, (k, x, y) => { if (Math.hypot(x - c[0], y - c[1]) < H.r - 3 || h2(x, y, S + 71) > 0.45) g[k] = tid(H.t); else if (g[k] >= LIQ0) g[k] = tid(M.base); block[k] = 0; keep[k] = 1; }); for (const [k, x, y, r = 0] of H.put) { props.push({ k, x: x + 0.5, y: y + 0.5, ...(r ? { r } : {}) }); for (let b = -r; b <= r; b++) for (let a = -r; a <= r; a++) { const q = at(x + a, y + b); if (g[q] >= LIQ0) g[q] = tid(M.base); block[q] = 1; keep[q] = 1; } } }
    setPieces(mg + 3);
    for (const q of npcs) disc(q.x, q.y, 1.8, (k) => { if (g[k] >= LIQ0) g[k] = tid(M.path); block[k] = 0; keep[k] = 1; });
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
      const k = at(x, y), r = h2(x, y, S + 5), liquid = g[k] >= LIQ0;
      if (liquid) continue; if (M.decals && !block[k] && r > 0.4 && r < 0.4 + (M.dec || 0.022)) decal(pick(M.decals, h2(x, y, S + 14)), x, y);
      const border = !inside(x, y, mg);
      if (border) { if (inside(x, y, 1) && r < 0.3) put(pick(M.trees, h2(x, y, S + 6)), x, y); continue; }
      if (keep[k]) { if (r > 0.985 && M.clutter.length) put(pick(M.clutter, h2(x, y, S + 7)), x, y, false); continue; }
      const f = fbm(x / 8 + 20, y / 8 + 20, S + 30);
      if (f > M.wood && r < (M.dense || 0.26)) put(pick(M.trees, h2(x, y, S + 6)), x, y);
      else if (r < 0.025) put(pick(M.solid, h2(x, y, S + 6)), x, y);
      else if (r > 0.8 && M.clutter.length) put(pick(M.clutter, h2(x, y, S + 7)), x, y, false);
    }
  } else if (M.kind === 'dungeon') {
    block.fill(1);
    const rooms = [];
    for (let i = 0; i < 400 && rooms.length < 15; i++) {
      const w = 8 + Math.floor(h2(i, 1, S) * 7), h = 8 + Math.floor(h2(i, 2, S) * 7), x = 4 + Math.floor(h2(i, 3, S) * (n - w - 8)), y = 4 + Math.floor(h2(i, 4, S) * (n - h - 8));
      if (rooms.every((r) => x > r.x + r.w + 2 || r.x > x + w + 2 || y > r.y + r.h + 2 || r.y > y + h + 2)) rooms.push({ x, y, w, h, cx: x + (w >> 1), cy: y + (h >> 1) });
    }
    rooms.sort((a, b) => a.cx + a.cy - b.cx - b.cy);
    const fill = (x0, y0, w, h, t) => { for (let y = y0; y < y0 + h; y++) for (let x = x0; x < x0 + w; x++) if (inside(x, y, 2)) { block[at(x, y)] = 0; g[at(x, y)] = t; } };
    rooms.forEach((r, i) => fill(r.x, r.y, r.w, r.h, tid(i % 3 === 1 ? M.patch[0] : i % 4 === 3 ? M.alt || 'chrome' : M.base)));
    const hall = (a, b) => { const x0 = Math.min(a.cx, b.cx), x1 = Math.max(a.cx, b.cx), y0 = Math.min(a.cy, b.cy), y1 = Math.max(a.cy, b.cy); fill(x0 - 1, a.cy - 1, x1 - x0 + 3, 3, tid(M.patch[1])); fill(b.cx - 1, y0 - 1, 3, y1 - y0 + 3, tid(M.patch[1])); };
    for (let i = 1; i < rooms.length; i++) { hall(rooms[i - 1], rooms[i]); if (i > 2 && i % 3 === 0) hall(rooms[i - 3], rooms[i]); }
    const first = rooms[0], last = rooms[rooms.length - 1];
    portals[0].x = first.cx; portals[0].y = first.cy;
    bossAt = { x: last.cx, y: last.cy, mob: M.bossMob };
    if (M.cave) for (let y = 3; y < n - 3; y++) for (let x = 3; x < n - 3; x++) { const k = at(x, y); if (!block[k] && [k - 1, k + 1, k - n, k + n].some((q) => block[q]) && fbm(x / 4, y / 4, S + 60) > 0.6 && !rooms.some((r) => Math.abs(x - r.cx) < 3 || Math.abs(y - r.cy) < 3)) keep[k] = 2; } // ragged cave edges
    if (M.cave) for (let k = 0; k < n * n; k++) if (keep[k] === 2) { block[k] = 1; keep[k] = 0; }
    for (const q of npcs) if (q.by) { const [a, b] = [[3, 0], [-1, -3], [-3, 1]][q.by - 1]; q.x = first.cx + a; q.y = first.cy + b; }
    if (M.pools) for (const r of rooms) for (let y = r.y + 1; y < r.y + r.h - 1; y++) for (let x = r.x + 1; x < r.x + r.w - 1; x++) if (r !== first && r !== last && Math.abs(x - r.cx) > 2 && Math.abs(y - r.cy) > 2 && !block[at(x, y)] && fbm(x / 3.5, y / 3.5, S + 61) > M.pools[1] - 0.16) { g[at(x, y)] = tid(M.pools[0]); block[at(x, y)] = 2; } // something thick, standing in the corners
    for (const r of rooms) for (let d = -1; d <= 1; d++) { for (let x = r.x; x < r.x + r.w; x++) keep[at(x, r.cy + d)] = 1; for (let y = r.y; y < r.y + r.h; y++) keep[at(r.cx + d, y)] = 1; }
    if (M.decals) for (const r of rooms) for (let q = 0; q < 3; q++) { const x = r.x + 1 + Math.floor(h2(q, r.x, S + 15) * (r.w - 2)), y = r.y + 1 + Math.floor(h2(q, r.y, S + 16) * (r.h - 2)); if (!block[at(x, y)]) decal(pick(M.decals, h2(x, y, S + 14)), x, y); }
    setPieces(4);
    const door = (x, y) => rooms.some((r) => (Math.abs(x - r.cx) < 3 || Math.abs(y - r.cy) < 3));
    for (const r of rooms) for (let y = r.y; y < r.y + r.h; y++) for (let x = r.x; x < r.x + r.w; x++) {
      const e = x === r.x || y === r.y || x === r.x + r.w - 1 || y === r.y + r.h - 1;
      if (e && !door(x, y) && h2(x, y, S + 8) < 0.22 && !block[at(x, y)]) put(pick(M.props, h2(x, y, S + 9)), x, y);
    }
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (block[at(x, y)] && (!M.pools || g[at(x, y)] < LIQ0) && !props.some((p) => p.x === x + 0.5 && p.y === y + 0.5)) {
      let near = false;
      for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) if (inside(x + dx, y + dy) && !block[at(x + dx, y + dy)]) near = true;
      if (near) props.push({ k: M.walls[h2(x, y, S) < 0.16 ? 1 : h2(x, y, S) < 0.26 ? 2 : 0], x: x + 0.5, y: y + 0.5 });
      else g[at(x, y)] = LIQ0 + LIQUIDS.indexOf('void');
    }
  } else if (M.kind === 'city') { // streets between solid blocks, a few blocks left open as squares
    const cut = (salt) => { const out = [5]; for (let i = 0; out[out.length - 1] < n - 16; i++) out.push(out[out.length - 1] + 10 + Math.floor(h2(i, salt, S) * 4)); return out; }, X = cut(1), Y = cut(2), wide = 4, ex = X[X.length - 1] + wide, ey = Y[Y.length - 1] + wide; block.fill(1); const blocks = [], sq = [];
    for (const x0 of X) for (let y = Y[0]; y < ey; y++) for (let x = x0; x < x0 + wide; x++) block[at(x, y)] = 0; for (const y0 of Y) for (let x = X[0]; x < ex; x++) for (let y = y0; y < y0 + wide; y++) block[at(x, y)] = 0;
    for (let i = 0; i < X.length - 1; i++) for (let j = 0; j < Y.length - 1; j++) blocks.push({ i, j, x0: X[i] + wide, y0: Y[j] + wide, x1: X[i + 1] - 1, y1: Y[j + 1] - 1 }); const key = (b) => b.i * 31 + b.j, last = blocks[blocks.length - 1];
    for (const b of blocks) { b.open = b === last || b === blocks[0] || h2(key(b), 3, S) < 0.3; if (b.open) { for (let y = b.y0; y <= b.y1; y++) for (let x = b.x0; x <= b.x1; x++) { block[at(x, y)] = 0; g[at(x, y)] = tid(M.patch[0]); } sq.push(b); } else if (h2(key(b), 4, S) < 0.55) { const v = h2(key(b), 5, S) < 0.5, m = Math.floor(v ? (b.x0 + b.x1) / 2 : (b.y0 + b.y1) / 2); for (let y = b.y0; y <= b.y1; y++) for (let x = b.x0; x <= b.x1; x++) if ((v ? x : y) === m || (v ? x : y) === m + 1) { block[at(x, y)] = 0; g[at(x, y)] = tid(M.patch[1]); } } }
    const f = blocks[0]; portals[0].x = (f.x0 + f.x1) >> 1; portals[0].y = (f.y0 + f.y1) >> 1; npcs[0].x = f.x0 + 1; npcs[0].y = f.y1 - 1; npcs[1].x = f.x1 - 2; npcs[1].y = f.y0 + 1; npcs[2].x = f.x1 - 1; npcs[2].y = f.y1 - 1; bossAt = { x: (last.x0 + last.x1) >> 1, y: (last.y0 + last.y1) >> 1, mob: M.bossMob };
    const solid = (k, x, y, r = 0) => { for (let b = -r; b <= r; b++) for (let a = -r; a <= r; a++) if (block[at(x + a, y + b)] || keep[at(x + a, y + b)]) return; props.push({ k, x: x + 0.5, y: y + 0.5, ...(r ? { r } : {}) }); for (let b = -r; b <= r; b++) for (let a = -r; a <= r; a++) { block[at(x + a, y + b)] = 1; } }; disc(portals[0].x, portals[0].y, 2.4, (k) => { keep[k] = 1; }); for (const q of npcs) disc(q.x, q.y, 1.2, (k) => { keep[k] = 1; }); disc(bossAt.x, bossAt.y, 3.2, (k) => { keep[k] = 1; });
    solid('noodles', f.x1 - 4 > f.x0 ? f.x1 - 4 : f.x0 + 1, f.y0 + 1); decal('f_neonc', portals[0].x, portals[0].y); decal('f_neon', bossAt.x, bossAt.y);
    for (const b of sq) { if (b !== f) solid(h2(key(b), 6, S) < 0.6 ? 'noodles' : 'holo', b.x0 + 1, b.y0 + 2); solid('billboard', b.x0 + 1, b.y1 - 1); solid(h2(key(b), 7, S) < 0.5 ? 'sign_r' : 'sign_l', b.x1, b.y0); solid('sign_c', b.x1, b.y1); solid('planter_v', b.x0, b.y0); if (b !== last && b !== f) solid(h2(key(b), 8, S) < 0.5 ? 'tank_v' : 'fountain', (b.x0 + b.x1) >> 1, (b.y0 + b.y1) >> 1); }
    for (const x0 of X) for (const y0 of Y) if (h2(x0, y0, S + 12) < 0.7) decal('f_glyphs', x0 + 1.5, y0 + 1.5);
    for (let y = 1; y < n - 1; y++) for (let x = 1; x < n - 1; x++) { const k = at(x, y), r = h2(x, y, S + 5); if (block[k]) continue; const wall = block[k - 1] || block[k - n], face = block[k + 1] || block[k + n]; if ((wall || face) && g[k] !== tid(M.patch[1]) && r < 0.13 && !keep[k] && !(block[k - 1] && block[k + 1]) && !(block[k - n] && block[k + n])) solid(pick(M.street, h2(x, y, S + 6)), x, y); else if (r > 0.975) decal(pick(M.decals, h2(x, y, S + 14)), x, y); }
    for (let y = 1; y < n - 1; y++) for (let x = 1; x < n - 1; x++) if (block[at(x, y)] && !props.some((q) => Math.abs(q.x - x - 0.5) <= (q.r || 0) && Math.abs(q.y - y - 0.5) <= (q.r || 0) && q.k[1] !== '_')) { let far = true; for (let b = -2; b <= 2 && far; b++) for (let a = -2; a <= 2; a++) if (inside(x + a, y + b) && !block[at(x + a, y + b)]) { far = false; break; } if (far && (x < 5 || y < 5 || x > ex || y > ey)) { g[at(x, y)] = tid('void'); continue; } const bx = Math.floor(x / 5), by = Math.floor(y / 5), v = h2(bx, by, S + 70); props.push({ k: M.walls[h2(x, y, S) < 0.2 ? 2 : v < 0.5 ? 0 : 1], x: x + 0.5, y: y + 0.5 }); }
  } else if (M.kind === 'keep') { // a square keep inside a curtain wall, gates on every side, open ground around
    const c = 29, wall = (x, y) => { block[at(x, y)] = 1; keep[at(x, y)] = 1; const r = h2(x, y, S); props.push({ k: r < 0.16 ? 'wall_k2' : r < 0.34 ? 'wall_k3' : 'wall_k', x: x + 0.5, y: y + 0.5 }); };
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const k = at(x, y), q = fbm(x / 9, y / 9, S), d = Math.max(Math.abs(x - c), Math.abs(y - c)); if (q > 0.6) g[k] = tid(M.patch[0]); if (!inside(x, y, 5)) block[k] = 1; if (d <= 15) { g[k] = tid(d <= 14 ? 'keepstone' : M.patch[1]); keep[k] = 1; } if (d >= 17 && d <= 18 && Math.abs(x - c) > 2 && Math.abs(y - c) > 2) { g[k] = tid('water'); block[k] = 1; keep[k] = 1; } else if (d >= 17 && d <= 18) { g[k] = tid('boards'); keep[k] = 1; } }
    for (const [R, gate] of [[14, 2], [7, 1]]) for (let i = -R; i <= R; i++) for (const [x, y] of [[c + i, c - R], [c + i, c + R], [c - R, c + i], [c + R, c + i]]) if (Math.abs(i) > gate && !block[at(x, y)]) wall(x, y);
    disc(c, c, 5, (k) => { g[k] = tid('marble'); }); decal('f_medal', c - 0.5, c - 0.5, 1); road([c, 51], [c, c + 15], 1.6, tid(M.patch[1])); road([c - 22, c], [c - 15, c], 1.4, tid(M.patch[1])); road([c + 22, c], [c + 15, c], 1.4, tid(M.patch[1])); disc(c, 51, 3, (k) => { g[k] = tid('flag'); keep[k] = 1; block[k] = 0; });
    for (const [k, x, y] of [['brazier', -4, -4], ['brazier', 4, -4], ['brazier', -4, 4], ['brazier', 4, 4], ['statue', -10, -10], ['statue', 10, -10], ['well', -10, 10], ['workbench', 10, 10], ['crate', 11, 10], ['barrel', 11, 9], ['forge', 10, -5], ['banner', -3, 13], ['banner', 3, 13], ['banner', -3, -13], ['banner', 3, -13], ['cart', -11, 5], ['tomb', -11, -4], ['lamp', -3, 9], ['lamp', 3, 9], ['lamp', -3, -9], ['lamp', 3, -9], ['tent', -16, 21], ['tent', 14, 21], ['crate', 8, 21], ['cart', -9, 20], ['wreck', 20, 19], ['wreck', -21, -19]]) put(k, c + x, c + y);
    for (let y = 1; y < n - 1; y++) for (let x = 1; x < n - 1; x++) { const k = at(x, y), r = h2(x, y, S + 5); if (keep[k] || g[k] >= LIQ0) continue; if (!inside(x, y, 5)) { if (r < 0.34) put(pick([['tree_a', 4], ['tree_b', 4], ['pine_a', 2]], h2(x, y, S + 6)), x, y); } else if (r < 0.045) put(pick([['tree_a', 3], ['rock_a', 2], ['bush_a', 3]], h2(x, y, S + 6)), x, y); else if (r > 0.74) put(pick([['grass_a', 8], ['flower_r', 2], ['flower_c', 1]], h2(x, y, S + 7)), x, y, false); }
  } else if (M.kind === 'cabin') { // one room, eleven by eleven, two walls seen from inside and stars all around
    block.fill(1); g.fill(tid('void')); for (let y = 6; y <= 16; y++) for (let x = 6; x <= 16; x++) { block[at(x, y)] = 0; g[at(x, y)] = tid(M.base); }
    const wall = (x, y, k) => { g[at(x, y)] = tid(M.base); props.push({ k: `wall_h${k}${M.wall}`, x: x + 0.5, y: y + 0.5 }); }; wall(5, 5, 0); for (let i = 6; i <= 16; i++) { wall(i, 5, i === 15 ? 3 : i === 8 || i === 12 ? 1 : i === 10 ? 2 : 0); wall(5, i, i === 9 || i === 13 ? 1 : i === 11 ? 2 : 0); }
  } else if (M.kind === 'plan') { layPlan({ M, n, S, g, block, props, at, tid, h2 });
  } else if (M.kind === 'sail') { laySky({ M, g, block, props, at, disc, tid, h2, fbm, S });
  } else if (M.kind === 'spire') {
    const c = n / 2; for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const d = Math.hypot(x + 0.5 - c, y + 0.5 - c), k = at(x, y), R = 13.2 + (fbm(x / 3, y / 3, S) - 0.5) * 3; if (d > R) { block[k] = 1; g[k] = tid(M.sea); } else if (d > 11.4 || Math.abs(d - 6) < 0.9) g[k] = tid(M.patch[0]); }
    for (let i = 0; i < 12; i++) { const a = ((i + 0.5) / 12) * 6.2832, r = i % 3 === 1 ? 11.6 : 11.9; put(i % 3 === 1 ? M.ring : M.wall, Math.floor(c + r * Math.cos(a)), Math.floor(c + r * Math.sin(a))); }
    props.push({ k: M.sea === 'void' ? 'f_circle' : 'f_medal', x: c, y: c, al: 0.9 });
  } else if (M.kind === 'isles') { ({ bossAt, pads } = layIsles({ M, n, S, g, block, keep, props, at, inside, put, disc, decal, tid, pick, h2, fbm, LIQ0 }));
  } else if (id === 'vael') { vael({ M, n, S, g, block, keep, props, at, inside, put, disc, decal });
  } else if (M.kind === 'arena') {
    const c = n / 2;
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const d = Math.hypot(x - c, y - c), k = at(x, y); if (d > 14) { block[k] = 1; g[k] = d > 15.5 ? tid('lava') : tid('basaltc'); } else if (d < 5) g[k] = tid('voidtile'); }
    for (let i = 0; i < 16; i++) { const a = (i / 16) * 6.2832; put(i % 2 ? 'pillar_v' : 'banner', Math.round(c + 14.4 * Math.cos(a)), Math.round(c + 14.4 * Math.sin(a))); }
    for (const [x, y] of [[-6, -6], [6, 6], [-6, 6], [6, -6]]) put('rock_v', c + x, c + y);
  } else { // the town, laid out by hand
    const c = 30;
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const k = at(x, y); if (fbm(x / 9, y / 9, S) > 0.62) g[k] = tid('moss'); if (!inside(x, y, 6)) block[k] = 1; if (fbm(x / 10, y / 10 + 30, S + 2) > 0.74 && Math.hypot(x - c, y - c) > 17) { g[k] = tid('water'); block[k] = 1; } }
    const area = (x0, y0, x1, y1, t) => { for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) { g[at(x, y)] = tid(t); block[at(x, y)] = 0; keep[at(x, y)] = 1; } };
    area(8, 32, 51, 35, 'flag'); area(29, 18, 32, 48, 'flag'); area(20, 21, 42, 23, 'flag'); area(22, 42, 42, 44, 'flag'); area(21, 23, 23, 42, 'flag'); area(40, 23, 42, 42, 'flag');
    disc(c + 0.5, c + 1.5, 7.6, (k) => { g[k] = tid('cobble'); keep[k] = 1; block[k] = 0; });
    disc(c + 0.5, c + 1.5, 5, (k) => { g[k] = tid('plaza'); });
    area(19, 17, 33, 20, 'deck');
    const big = (k, x, y, r) => { props.push({ k, x: x + 0.5, y: y + 0.5, r }); for (let j = y - r; j <= y + r; j++) for (let i = x - r; i <= x + r; i++) { block[at(i, j)] = 1; keep[at(i, j)] = 1; } };
    props.push({ k: 'hull', x: 26, y: 14, r: 4 }); for (let y = 11; y <= 16; y++) for (let x = 21; x <= 31; x++) { block[at(x, y)] = 1; keep[at(x, y)] = 1; }
    big('core', 30, 30, 1); decal('f_medal', 30, 31, 1);
    for (const [k, x, y] of [['house_c', 37, 17], ['house_b', 45, 19], ['house_d', 16, 26], ['house_a', 15, 40], ['house_e', 46, 40], ['house_b', 37, 48], ['house_a', 24, 48], ['house_c', 46, 27], ['tower_a', 13, 20], ['house_a', 31, 50], ['tw_house0', 31, 20]]) big(k, x, y, 1);
    for (const [k, x, y] of [['stall_a', 38, 26], ['stall_b', 38, 40], ['stall_a', 24, 39], ['well', 18, 38], ['forge', 43, 22], ['workbench', 19, 28], ['board', 36, 27], ['statue', 26, 27], ['fountain', 35, 40]]) big(k, x, y, 0);
    for (const [k, x, y] of [['bench', 26, 36], ['bench', 34, 26], ['planter', 24, 33], ['planter', 37, 33], ['planter', 28, 41], ['planter_v', 34, 42], ['planter_v', 25, 24], ['cart', 44, 37], ['sign', 48, 30], ['sign', 12, 31], ['fence', 13, 37], ['fence', 14, 37], ['fence', 15, 37], ['fence', 16, 37], ['fence', 45, 43], ['fence', 46, 43], ['fence', 47, 43], ['chest', 43, 38], ['holo', 22, 18]]) if (!block[at(x, y)]) put(k, x, y);
    for (const [k, x, y] of [['f_leaves', 20, 36], ['f_petals', 34, 34], ['f_leaves', 40, 30], ['f_petals', 24, 26], ['f_stones', 45, 33], ['f_moss', 22, 41], ['f_moss', 41, 34], ['f_oil', 29, 19], ['f_oil', 42, 24], ['f_puddle', 31, 44], ['f_rug', 26, 26]]) decal(k, x, y);
    for (const [k, x, y] of [['lamp', 25, 31], ['lamp', 36, 31], ['lamp_a', 28, 25], ['lamp_a', 33, 37], ['lamp', 28, 37], ['lamp_a', 44, 31], ['lamp_a', 16, 31], ['lamp', 28, 45], ['lamp', 33, 45], ['banner', 47, 31], ['banner', 47, 36], ['crate', 39, 27], ['barrel', 41, 26], ['crate', 42, 26], ['crate', 39, 41], ['barrel', 23, 38], ['console', 24, 21], ['console', 28, 21]]) put(k, x, y);
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
      const k = at(x, y), r = h2(x, y, S + 5);
      if (g[k] >= LIQ0 || keep[k] || (block[k] && inside(x, y, 6))) continue;
      if (!inside(x, y, 6)) { if (inside(x, y, 1) && r < 0.34) put(pick([['tree_a', 4], ['tree_b', 4], ['tree_c', 3], ['cry_c', 0.4]], h2(x, y, S + 6)), x, y); } else if (r < 0.05) put(pick([['tree_a', 3], ['tree_c', 3], ['blossom_a', 2], ['bush_a', 4], ['cry_c', 1]], h2(x, y, S + 6)), x, y);
      else if (r > 0.72) put(pick([['grass_a', 7], ['flower_c', 2], ['flower_r', 2], ['flower_v', 2]], h2(x, y, S + 7)), x, y, false);
    }
  }
  if (EDITS[id]) { // changes made by hand in the Tiled editor
    const E = EDITS[id], foot = (x, y, r, v) => { for (let j = (y | 0) - r; j <= (y | 0) + r; j++) for (let i = (x | 0) - r; i <= (x | 0) + r; i++) if (inside(i, j)) block[at(i, j)] = v; };
    for (const [k, x, y] of E.del) { const i = props.findIndex((p) => p.k === k && Math.abs(p.x - x) < 0.03 && Math.abs(p.y - y) < 0.03); if (i < 0) continue; if (k[1] !== '_') foot(x, y, props[i].r || 0, 0); props.splice(i, 1); }
    for (const [i, t] of E.g) { if (g[i] >= LIQ0 && t < LIQ0) block[i] = 0; g[i] = t; if (t >= LIQ0) block[i] = 1; } for (const [k, x, y, solid, r] of E.add) { props.push({ k, x, y, ...(r ? { r } : {}) }); if (solid) foot(x, y, r || 0, 1); }
  }
  for (const p of portals) props.push({ k: 'gate', x: p.x + 0.5, y: p.y + 0.5, portal: p.to });
  for (const [k, x, y, soft] of M.fix || []) { for (let i = props.length - 1; i >= 0; i--) { const p = props[i]; if (!p.portal && Math.abs(p.x - x) < 0.9 && Math.abs(p.y - y) < 0.9) props.splice(i, 1); } props.push({ k, x, y }); if (!soft) block[at(x | 0, y | 0)] = 1; } // things with a place of their own
  for (const q of M.npcs) if (q.late) npcs.push({ ...q }); // the fellows came later, and find themselves a place in the country as it was
  for (const q of npcs) block[at(q.x, q.y)] = 1;
  // everything walkable must be reachable from the first portal
  const seen = new Uint8Array(n * n), st = [M.kind === 'spire' ? at(n / 2, n / 2 + 4) : M.kind === 'cabin' ? at(15, 7) : M.kind === 'plan' || M.kind === 'sail' ? at(M.spawn[0], M.spawn[1]) : at(portals[0].x, portals[0].y)]; for (const [x, y] of M.rooms || []) st.push(at(x, y)); // rooms that only a lift goes between
  seen[st[0]] = 1;
  while (st.length) { const k = st.pop(), x = k % n, y = (k / n) | 0; for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const q = at(x + dx, y + dy); if (inside(x + dx, y + dy) && !block[q] && !seen[q]) { seen[q] = 1; st.push(q); } } if (pads) for (const p of pads) if (at(p.x, p.y) === k) { const q = at(pads[p.to].x, pads[p.to].y); if (!seen[q]) { seen[q] = 1; st.push(q); } } }
  const free = [], perch = (k) => pads && PERCH.some(([x, y, r]) => Math.hypot((k % n) - x, ((k / n) | 0) - y) < r + 2); // nothing hunts on the small islands
  for (let k = 0; k < n * n; k++) { if (!seen[k] && !M.apart) block[k] = 1; else if (M.kind !== 'sail' && !perch(k)) free.push(k); }
  if (id === 'haven' && season === 'winter') { // the Festival of Lanterns
    for (let k = 0; k < n * n; k++) if (['meadow', 'moss', 'dirt'].includes(TERRAIN[g[k]])) g[k] = tid('snow');
    for (let i = props.length - 1; i >= 0; i--) { const w = WINTER[props[i].k]; if (w) props[i].k = w; else if (w === 0) props.splice(i, 1); }
    const open = (x, y) => !block[at(x, y)] && !npcs.some((q) => Math.abs(q.x - x) < 2 && Math.abs(q.y - y) < 2) && !portals.some((q) => Math.hypot(q.x - x, q.y - y) < 3);
    for (const [k, x, y] of [['yl_tree', 24, 38], ['yl_gift', 26, 38], ['yl_gift2', 24, 40], ['yl_snowman', 36, 24], ['yl_snowman2', 20, 34], ['yl_cane', 27, 33], ['yl_cane', 34, 33], ['yl_cane', 27, 28], ['yl_cane', 35, 40], ['yl_cane', 42, 32], ['yl_cane', 19, 32], ['yl_sleigh', 38, 34], ['yl_gift', 31, 25], ['yl_balls', 29, 38], ['yl_snowman', 45, 34], ['yl_gift2', 37, 30]]) for (const [a, b] of [[0, 0], [1, 0], [0, 1], [-1, 0], [0, -1], [1, 1], [2, 0], [0, 2]]) if (open(x + a, y + b)) { props.push({ k, x: x + a + 0.5, y: y + b + 0.5 }); block[at(x + a, y + b)] = 1; const i = free.indexOf(at(x + a, y + b)); if (i >= 0) free.splice(i, 1); break; }
  }
  const shore = []; if (M.liquid || M.sea) for (const k of free) { const x = k % n, y = (k / n) | 0; for (const [dx, dy] of [[1, 1], [2, 1], [1, 2]]) if (inside(x + dx, y + dy, 2) && g[at(x + dx, y + dy)] >= LIQ0) { shore.push([x + 0.5, y + 0.5, x + dx + 0.5, y + dy + 0.5]); break; } } // where a fishing line reaches water
  const made = { id, n, g, block, props, portals, npcs, bossAt, free, shore, ...(pads ? { pads } : {}), def: M }; return fresh ? made : (cache[id] = made);
}
// room for a scene: trees and rocks go, and where there was water or nothing at all there is ground
export function pave(m, list) {
  const g = m.g.slice(), block = new Uint8Array(m.block), floor = tid(m.def.base);
  for (const [x, y, r] of list || []) for (let b = Math.floor(y - r); b <= y + r; b++) for (let a = Math.floor(x - r); a <= x + r; a++) { const k = b * m.n + a; if (a > 1 && b > 1 && a < m.n - 2 && b < m.n - 2 && Math.hypot(a + 0.5 - x, b + 0.5 - y) <= r && g[k] < 250) { block[k] = 0; if (g[k] >= LIQ0) g[k] = floor; } }
  return { g, block };
}
export const walkable = (m, x, y) => x >= 0 && y >= 0 && x < m.n && y < m.n && !m.block[(y | 0) * m.n + (x | 0)];

// straight line of sight between two points
export function sight(m, x0, y0, x1, y1) { // every tile the line passes through, so that no corner is clipped
  let x = Math.floor(x0), y = Math.floor(y0); const ex = Math.floor(x1), ey = Math.floor(y1), dx = x1 - x0, dy = y1 - y0, sx = Math.sign(dx), sy = Math.sign(dy), tx = sx ? Math.abs(1 / dx) : Infinity, ty = sy ? Math.abs(1 / dy) : Infinity;
  let ax = sx ? (sx > 0 ? x + 1 - x0 : x0 - x) * tx : Infinity, ay = sy ? (sy > 0 ? y + 1 - y0 : y0 - y) * ty : Infinity;
  for (let i = Math.abs(ex - x) + Math.abs(ey - y); i > 0; i--) { if (ax < ay) { ax += tx; x += sx; } else { ay += ty; y += sy; } if (!walkable(m, x + 0.5, y + 0.5)) return false; }
  return true;
}
// A* over tiles (8 directions, no corner cutting), then string-pulled. Returns [[x, y], ...] without the start.
const PF = { size: 0, id: 0 };
export function findPath(m, sx, sy, tx, ty, max = 1600) {
  const n = m.n, ox = sx, oy = sy; sx = Math.max(0, Math.min(n - 1, sx | 0)); sy = Math.max(0, Math.min(n - 1, sy | 0));
  const ex = tx, ey = ty; tx |= 0; ty |= 0;
  if (tx < 0 || ty < 0 || tx >= n || ty >= n) return [];
  if (!walkable(m, tx, ty)) { // aim for the nearest free tile
    let best = null, bd = 1e9;
    for (let r = 1; r <= 4 && !best; r++) for (let y = ty - r; y <= ty + r; y++) for (let x = tx - r; x <= tx + r; x++) if (walkable(m, x, y)) { const d = (x - ex) ** 2 + (y - ey) ** 2 + ((x - sx) ** 2 + (y - sy) ** 2) * 0.01; if (d < bd) { bd = d; best = [x, y]; } }
    if (!best) return [];
    [tx, ty] = best;
  }
  if (sx === tx && sy === ty) return [[walkable(m, ex, ey) ? ex : tx + 0.5, walkable(m, ex, ey) ? ey : ty + 0.5]];
  // the open list and the costs live in arrays that are used again for every search: a stamp says which search a value belongs to
  if (n * n > PF.size) { PF.size = n * n; PF.g = new Float32Array(PF.size); PF.from = new Int32Array(PF.size); PF.seen = new Uint32Array(PF.size); PF.shut = new Uint32Array(PF.size); PF.hk = new Int32Array(PF.size * 8 + 8); PF.hf = new Float32Array(PF.size * 8 + 8); PF.id = 0; } if (++PF.id > 4e9) { PF.seen.fill(0); PF.shut.fill(0); PF.id = 1; }
  const s = sy * n + sx, e = ty * n + tx, { g: G, from, seen, shut, id, hk, hf } = PF, B = m.block; let len = 1, it = 0, bestK = s;
  const H = (k) => { const dx = Math.abs((k % n) - tx), dy = Math.abs(((k / n) | 0) - ty); return dx > dy ? dx + 0.414 * dy : dy + 0.414 * dx; };
  let bestH = H(s); hk[0] = s; hf[0] = 0; G[s] = 0; seen[s] = id; from[s] = -1;
  while (len && it++ < max) {
    const k = hk[0]; if (--len) { const f = hf[len], v = hk[len]; let i = 0; for (;;) { let c = 2 * i + 1; if (c >= len) break; if (c + 1 < len && hf[c + 1] < hf[c]) c++; if (hf[c] >= f) break; hf[i] = hf[c]; hk[i] = hk[c]; i = c; } hf[i] = f; hk[i] = v; }
    if (shut[k] === id) continue; shut[k] = id; if (k === e) { bestK = e; break; }
    const hh = H(k); if (hh < bestH) { bestH = hh; bestK = k; }
    const x = k % n, y = (k / n) | 0, gk = G[k], W = x > 0 && !B[k - 1], E = x < n - 1 && !B[k + 1], N = y > 0 && !B[k - n], Z = y < n - 1 && !B[k + n];
    for (let a = 0; a < 8; a++) {
      const q = a === 0 ? (N && W && !B[k - n - 1] ? k - n - 1 : -1) : a === 1 ? (N ? k - n : -1) : a === 2 ? (N && E && !B[k - n + 1] ? k - n + 1 : -1) : a === 3 ? (W ? k - 1 : -1) : a === 4 ? (E ? k + 1 : -1) : a === 5 ? (Z && W && !B[k + n - 1] ? k + n - 1 : -1) : a === 6 ? (Z ? k + n : -1) : Z && E && !B[k + n + 1] ? k + n + 1 : -1; // no corner is cut
      if (q < 0 || shut[q] === id) continue; const c = gk + (a === 0 || a === 2 || a === 5 || a === 7 ? 1.414 : 1); if (seen[q] === id && c >= G[q]) continue;
      G[q] = c; seen[q] = id; from[q] = k; const f = c + H(q); let i = len++; while (i) { const p = (i - 1) >> 1; if (hf[p] <= f) break; hf[i] = hf[p]; hk[i] = hk[p]; i = p; } hf[i] = f; hk[i] = q;
    }
  }
  const pts = []; let k = bestK;
  while (k !== s && k >= 0) { pts.push([(k % n) + 0.5, ((k / n) | 0) + 0.5]); k = from[k]; }
  pts.reverse();
  if (bestK === e && pts.length && walkable(m, ex, ey) && (ex | 0) === tx && (ey | 0) === ty) pts[pts.length - 1] = [ex, ey];
  const out = []; let cx = sx + 0.5, cy = sy + 0.5, i = 0;
  while (i < pts.length) { let j = Math.min(pts.length - 1, i + 14); while (j > i && !wide(m, cx, cy, pts[j][0], pts[j][1])) j--; out.push(pts[j]); [cx, cy] = pts[j]; i = j + 1; }
  if (out.length && walkable(m, sx, sy) && !sight(m, ox, oy, out[0][0], out[0][1])) out.unshift([sx + 0.5, sy + 0.5]); // the way was worked out from the middle of the tile, so begin there if a corner is in between
  return out;
}
function wide(m, x0, y0, x1, y1) { // line of sight with a little shoulder room
  const dx = x1 - x0, dy = y1 - y0, L = Math.hypot(dx, dy) || 1, nx = (-dy / L) * 0.28, ny = (dx / L) * 0.28;
  return sight(m, x0 + nx, y0 + ny, x1 + nx, y1 + ny) && sight(m, x0 - nx, y0 - ny, x1 - nx, y1 - ny) && sight(m, x0, y0, x1, y1);
}
