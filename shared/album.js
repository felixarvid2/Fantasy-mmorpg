// The card album. A card pressed into the album is gone for good, but the hunter keeps what it taught them.
import { MAPS } from './maps.js';
import { MOBS } from './monsters.js';

export const PER_CARD = { hp: 8, sp: 1 };
// area -> [name of the finished page, what it gives for ever]
const PAGE = {
  meadow: ['Page of Glimmer', { hp: 120, luk: 1 }], coast: ['Page of Tides', { flee: 4, agi: 1 }], rustwood: ['Page of Rust', { atk: 8, str: 1 }], glowcap: ['Page of Spores', { matk: 8, int: 1 }], mire: ['Page of Lanterns', { hpregen: 0.2, vit: 1 }], choir: ['Page of Low Notes', { sp: 30, spregen: 3 }],
  dunes: ['Page of Chrome', { hit: 6, dex: 1 }], reliquary: ['Page of Hours', { aspdp: 1.5, castp: 1.5 }], underhull: ['Page of Sparks', { def: 8, hpp: 1 }], dome: ['Page of Green', { hpp: 1.5, vit: 1 }], frost: ['Page of Glass', { mdef: 8, res: { frost: 4 } }], warrens: ['Page of Neon', { crit: 2, dropp: 3 }],
  set_express: ['Page of Timetables', { movep: 1.5, aspdp: 1 }], yule: ['Page of Lights', { dropp: 2, luk: 2 }],
  orchard: ['Page of Showers', { hpregen: 0.1, spregen: 1 }], copper: ['Page of Departures', { movep: 1, dex: 1 }], comb: ['Page of Honey', { hpp: 1, hpregen: 0.3 }], salt: ['Page of Mirrors', { mdef: 8, agi: 1 }], inkwood: ['Blank Page', { castp: 1.5, int: 1 }], ebb: ['Page with a Tidemark', { hpp: 1.5, spp: 1.5, res: { frost: 4 } }], backstage: ['Page with Notes in the Margin', { atkp: 1, matkp: 1, movep: 1 }], willow: ['Page Kept for Best', { dmgred: 1, matkp: 1, atkp: 1 }], verdigris: ['Page of Patina', { def: 14, res: { volt: 4 } }], morrow: ['Page of Tomorrow', { hpp: 1.5, atkp: 1, matkp: 1 }],
  leftover: ['Page of Invitations', { luk: 4, dropp: 3 }], nightglass: ['Page of the Tide Table', { hpp: 2, res: { frost: 5 } }], hush: ['The Last Page', { atkp: 2, matkp: 2 }],
  tr_minute: ['Page of the Last Minute', { atkp: 1.5, matkp: 1.5, hpp: 2 }, ['doorman', 'twelve', 'monday', 'nevermind']],
  foundry: ['Page of Embers', { atkp: 1, res: { fire: 4 } }], orbit: ['Page of Orbits', { matkp: 1, movep: 2 }], isles: ['Page of Weather', { flee: 6, movep: 1.5 }], gloam: ['Page of Dusk', { luk: 3, xpp: 2 }], core: ['Page of the Hollow', { critdmg: 4, res: { void: 4 } }], dream: ['Page of Sleep', { atkp: 1.5, matkp: 1.5 }],
};
export const PAGES = Object.entries(PAGE).map(([map, [name, mods, own]]) => { const M = MAPS[map]; return { map, name, mods, mobs: own || [...Object.keys(M.mobs), ...[M.bossMob || (M.boss && M.boss[2])].filter(Boolean)].filter((k) => MOBS[k]) }; });
const KNOWN = new Set(PAGES.flatMap((p) => p.mobs));
export const pageDone = (alb, p) => p.mobs.every((k) => alb[k]);
export const albumMods = (alb) => { const n = Object.keys(alb || {}).length; return n ? [{ hp: PER_CARD.hp * n, sp: PER_CARD.sp * n }, ...PAGES.filter((p) => pageDone(alb, p)).map((p) => p.mods)] : []; };
// op: { t: 'album', i: monster id } or { t: 'album', all: 1 } for every spare card in the bag
export function press(p, m) {
  const alb = p.c.x2.alb, add = (m.all ? [...KNOWN] : [String(m.i)]).filter((k) => KNOWN.has(k) && !alb[k] && p.count(`card_${k}`) > 0); if (!add.length) return null; const before = PAGES.filter((q) => pageDone(alb, q));
  for (const k of add) { p.take(`card_${k}`, 1); alb[k] = 1; } return { n: add.length, pages: PAGES.filter((q) => pageDone(alb, q) && !before.includes(q)) };
}
