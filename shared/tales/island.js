// The island that is not on the map. Twelve pieces of ground with string round them, and who would like to live where.
import { plan, PAD } from '../plans.js';
const hash = (i, j, s) => { let v = Math.imul(i + 91, 374761393) ^ Math.imul(j + 57, 668265263) ^ Math.imul(s + 3, 1274126177); v = Math.imul(v ^ (v >>> 13), 1274126177); return ((v ^ (v >>> 16)) >>> 0) / 4294967296; };
const HW = 25, HH = 22; export const MID = [PAD + HW, PAD + HH], SQUARE = [MID[0] + 0.5, MID[1] + 0.5]; // the middle of the square
// where one can live: [x, y counted from the square, what it is like there, what people call it]. Every house has its door towards +x
export const PLOTS = [
  [-17, -10, ['dark', 'quiet'], 'Under the Old Pines'], [-17, -3, ['quiet', 'sunny'], 'The Orchard'], [-17, 4, ['windy', 'quiet'], 'The Bare Hill'], [-17, 11, ['shore', 'dark'], 'The West Cove'],
  [-7, -14, ['windy', 'dark'], 'The North Point'], [-7, -7, ['square', 'sunny'], 'Above the Square'], [-7, 7, ['square', 'dark'], 'Below the Square'], [-7, 14, ['shore', 'sunny'], 'The Bathing Beach'],
  [10, -10, ['windy', 'shore'], 'The Cliff'], [10, -3, ['square', 'shore'], 'By the Jetty'], [10, 4, ['square', 'sunny'], 'The Corner'], [10, 11, ['shore', 'quiet'], 'The Last House'],
];
export const TRAITS = { dark: 'dark at night', quiet: 'quiet', sunny: 'sunny', windy: 'windy', shore: 'by the water', square: 'by the square' };
export const NAMES = ['Nowhere Much', 'Button Island', 'Later', 'Small Matter', 'Not Far', 'Goatsend', 'Thereabouts', 'Second Breakfast'];
export const RINGS = PLOTS.map(([a, b], i) => PLOTS.map((_, k) => k).filter((k) => k !== i && Math.hypot(PLOTS[k][0] - a, PLOTS[k][1] - b) < 11)); // who lives next to whom
// who has written, in the order that the letters came: name, sprite, house, level, what the place should be like, who should live next door, and who should not
export const FOLK = {
  baker: { n: 'Barley Crumb', s: 'vl_baker', house: 'vi_loaf', lv: 10, place: 'square', near: ['dollop', 'koll'], not: 'thrum', work: 'Baker', letter: 'I bake at night, because I cannot sleep. I have baked for a whole street for nine years, and I think that they would all like to sleep. Is there anybody on your island who gets up early?', want: 'The square, so that people walk past. And not next to anybody with a drum.' },
  corm: { n: 'Old Corm Tidewell', s: 'vl_corm', house: 'vi_boat', lv: 13, place: 'shore', near: ['marrow', 'brisk'], not: '', work: 'Fisherman, retired', letter: 'Have boat. Boat does not float. Want to live in it. Will need water to look at.', want: 'Water. That is all. If it is wet it will do.' },
  twins: { n: 'Thistle and Thorn', s: 'vl_thistle', s2: 'vl_thorn', n1: 'Thistle Vane', n2: 'Thorn Vane', house: 'vi_twin', lv: 16, place: 'sunny', near: ['nock', 'tansy'], not: '', work: 'Sisters', letter: 'We would like ONE house with TWO doors. (Tell her that I wrote this.) (Tell HER that I wrote it.) We have not spoken to each other for eleven years. It is going very well.', want: 'Sun, for two separate washing lines. As far from each other as one house allows.' },
  nock: { n: 'Nock', s: 'vl_nock', house: 'vi_nock', lv: 20, place: 'square', near: ['baker', 'twins'], not: 'marrow', work: 'Night watchman', letter: 'APPLICANT IS ONE (1) WATCHMAN, LARGE. FORTY YEARS OF SERVICE. REASON FOR LEAVING PREVIOUS POST: IT WAS DARK.', want: 'Lamps, and somebody who is up at night. Not next to a ghost. There is no reason. It is only a preference.' },
  thrum: { n: 'Philomena Thrum', s: 'vl_thrum', house: 'vi_drum', lv: 24, place: 'square', near: ['koll', 'dollop'], not: 'oren', work: 'Drummer', letter: 'I have been asked to leave seven towns. I left all seven of them at the head of a parade. What time do people get up with you? I can help with that.', want: 'The square, naturally. And somebody next door who hits things.' },
  quell: { n: 'Professor Quell', s: 'vl_quell', house: 'vi_star', lv: 28, place: 'dark', near: ['oren', 'tansy'], not: 'nock', work: 'Astronomer', letter: 'I have discovered a star. It is behind the street lamp outside my house. I have written to the council about the lamp. The council have put up another, so that I can see to write.', want: 'Dark. PROPERLY dark. Nobody with nine lamps next door.' },
  koll: { n: 'Hanna Koll', s: 'vl_koll', house: 'vi_forge', lv: 32, place: 'windy', near: ['thrum', 'baker'], not: 'oren', work: 'Smith (spoons only)', letter: 'I make spoons. I used to make other things. People keep coming to the door and asking for the other things. I would like a door that they do not know about.', want: 'Wind, for the fire. It will be noisy. I am sorry about that now, so that I do not have to be later.' },
  marrow: { n: 'The Widow Marrow', s: 'vl_marrow', house: 'vi_ghost', lv: 37, place: 'windy', near: ['corm', 'quell'], not: 'dollop', work: 'Ghost', letter: 'I am dead, but very tidy. My last house was pulled down round me, and I have been standing in a field. One feels so silly, haunting a field.', want: 'Draughts. I do not walk, dear, I am blown. And nobody whom I might fall into.' },
  tansy: { n: 'Tansy Underfoot', s: 'vl_tansy', house: 'vi_pot', lv: 42, place: 'sunny', near: ['quell', 'twins'], not: 'koll', work: 'Gardener, very small', letter: '(This letter is the size of a stamp. You have to borrow a magnifying glass.) I am NOT a gnome. I am a perfectly ordinary person, and I am eleven centimetres tall. Do you have a garden?', want: 'Sun. And nobody next door with a hammer. When she hits, I leave the ground.' },
  oren: { n: 'Oren Stack', s: 'vl_oren', house: 'vi_books', lv: 48, place: 'quiet', near: ['quell', 'marrow'], not: 'thrum', work: 'Librarian', letter: 'I have four thousand books, and nowhere to put them. It has been suggested that I should put them somewhere other than on top of each other. I have an idea about that, and it is a house.', want: 'Quiet. (This has been underlined four times, very softly.)' },
  dollop: { n: 'Mrs. Dollop', b: 'vl_dollop', house: 'vi_tea', lv: 54, place: 'sunny', near: ['baker', 'thrum'], not: 'marrow', work: 'Tea house', letter: 'blup. blup blup. (The rest is a stain. It is a warm and friendly stain, and it smells of tea with honey.)', want: 'Sun on the terrace, and cake from next door. blup.' },
  brisk: { n: 'Captain Odalys Brisk', s: 'vl_brisk', house: 'vi_air', lv: 60, place: 'windy', near: ['corm', 'marrow'], not: 'koll', work: 'Balloonist', letter: 'My house lands on Thursday. I should prefer it if it were on something. I have been up here since spring, and I have run out of jam.', want: 'Height, wind, and nobody next door who lets off sparks. The house is full of gas.' },
};
export const FOLK_IDS = Object.keys(FOLK);
export const yard = (i) => [SQUARE[0] + PLOTS[i][0] + 4, SQUARE[1] + PLOTS[i][1]]; // the open ground before the door
export const door = (i) => [SQUARE[0] + PLOTS[i][0] + 2.2, SQUARE[1] + PLOTS[i][1]];
export const settled = (v) => FOLK_IDS.filter((k) => v && v.h && v.h[k] != null && v.in && v.in[k]);
// how somebody likes it here: a roof is one heart, the right place is one, a good neighbour is one. The wrong neighbour costs one
export function hearts(v, id) {
  const F = FOLK[id], i = v && v.h ? v.h[id] : null; if (i == null) return { n: 0, place: 0, near: 0, not: 0 }; const next = FOLK_IDS.filter((k) => k !== id && v.h[k] != null && RINGS[i].includes(v.h[k])), place = PLOTS[i][2].includes(F.place) ? 1 : 0, near = F.near.some((k) => next.includes(k)) ? 1 : 0, not = F.not && next.includes(F.not) ? 1 : 0; return { n: Math.max(0, 1 + place + near - not), place, near, not };
}

// ---- the ground
const land = (a, b) => { const x = (a + 2) / 22.4, y = b / 20.6, t = Math.atan2(y, x), r = Math.hypot(x, y); return r / (1 + 0.05 * Math.sin(3 * t + 0.6) + 0.035 * Math.sin(7 * t + 1)); };
const near = (v, w, r = 0.95) => Math.abs(v - w) < r;
const road = (a, b) => Math.hypot(a, b) < 5.6 || (near(a, -12) && b > -13 && b < 14) || (near(a, -2) && b > -16 && b < 17) || (near(a, 13.5) && b > -12 && b < 13) || (near(b, 0) && a > -12 && a < 20) || (near(b, -10.5) && a > -12 && a < -2) || (near(b, 10.5) && a > -12 && a < -2) || (near(b, 7.5) && a > -2 && a < 13.5) || (near(b, -6.5) && a > -2 && a < 13.5);
const BEDS = (a, b) => a > -1 && a < 8 && b > 8 && b < 15, claimed = (a, b) => BEDS(a, b) || PLOTS.some(([x, y]) => a > x - 3 && a < x + 7 && b > y - 3.6 && b < y + 3.6), PINE = (a, b) => a < -9 && b < -5, more = [];
for (let b = -HH; b <= HH; b++) for (let a = -HW; a <= HW; a++) { const r = land(a, b); if (r > 0.9 || road(a, b) || claimed(a, b) || Math.hypot(a, b) < 7 || (a > 15 && Math.abs(b) < 5)) continue; const h = hash(a, b, 1); if (h < 0.16 && !more.some(([, x, y]) => Math.abs(x - a) + Math.abs(y - b) < 2)) more.push([PINE(a, b) ? (h < 0.1 ? 'pine_a' : 'tree_b') : a < -14 && b < 3 ? (h < 0.1 ? 'blossom_a' : 'blossom_b') : b > 9 ? (h < 0.08 ? 'rock_s' : 'bush_a') : h < 0.06 ? 'tree_a' : h < 0.11 ? 'tree_c' : 'bush_b', a, b]); }
plan('village', {
  name: 'An Island With No Name', base: 'meadow', patch: 'path', sea: 'water', safe: true, music: 'island', ambient: [1.02, 1, 0.98], spawn: [MID[0] + 18, MID[1]],
  plan: Array.from({ length: 2 * HH + 1 }, (_, j) => Array.from({ length: 2 * HW + 1 }, (_, i) => { const a = i - HW, b = j - HH, r = land(a, b), h = hash(a, b, 2); if (a > 16 && a <= 24 && Math.abs(b) < 1.5) return 'b'; if (r > 1) return ' '; if (r > 0.9) return 's'; if (road(a, b)) return Math.hypot(a, b) < 4.4 ? 'c' : ','; if (more.some(([, x, y]) => x === a && y === b)) return '.'; if (claimed(a, b)) return h < 0.06 ? 'G' : '.'; return h < 0.16 ? 'G' : h < 0.2 ? 'R' : h < 0.24 ? 'V' : '.'; }).join('')),
  key: { b: [null, 'boards'], s: [null, 'sand'], c: [null, 'cobble'], G: ['grass_a', 'meadow', 1], R: ['flower_r', 'meadow', 1], V: ['flower_v', 'meadow', 1] }, more: more.map(([k, a, b]) => ({ k, x: SQUARE[0] + a, y: SQUARE[1] + b })),
});
// ---- what has been put on it since. [picture, x, y, how far it reaches, may one walk through it]
export function dressing(v) {
  const n = settled(v).length, h = (v && v.h) || {}, L = [['vi_stone', 3.2, -3.2, 0], ['vi_office', 18, -3.2, 0], ['crate', 19.4, 2.6, 0], ['barrel', 18.4, 3.4, 0], ['vi_jetty', 23.4, 2.2, -1], ['gd_shed', 6.4, 11.4, 0], ['gd_can', 5.4, 9.4, -1]], put = (k, ...q) => { if (n >= k) L.push(...q); };
  PLOTS.forEach(([a, b], i) => { const id = FOLK_IDS.find((k) => h[k] === i); L.push(id ? [FOLK[id].house, a, b, 1] : ['vi_plot', a, b, -1]); });
  L.push([n > 11 ? 'vi_goat' : 'vi_stand', 0, 0, 0], ['lamp_a', 15.4, -2, 0]);
  put(1, ['lamp_a', -3.6, -4, 0]); put(2, ['well', 4, 3.6, 0]); put(3, ['bench', -4.6, -1.2, 0], ['lamp_a', 4.6, -0.8 - 1.4, 0], ['lamp_a', -12.2, -7, 0]); put(5, ['vi_flags', -2.4, 5.2, 0], ['planter', 6.2, 2.2, 0]); put(6, ['lamp_a', -10.6, 3, 0], ['lamp_a', -0.6, 11, 0], ['lamp_a', 15.2, 7.6, 0]); put(7, ['stall_a', 4.6, -5.4, 0], ['planter_v', -5.6, 1.4, 0]); put(8, ['vi_flags2', 5.6, -3.2, 0], ['bench', -10.4, -10.2, 0]); put(9, ['stall_b', -4.2, -5.6, 0], ['lamp_a', -0.4, -12, 0], ['lamp_a', 15.2, -7, 0]); put(10, ['sl_boat', 20.4, 4.4, -1], ['planter', 1.6, -5.6, 0]); put(12, ['vi_flags', 3.4, 4.8, 0], ['vi_flags2', -3.6, -3, 0]);
  return L.map(([k, a, b, r]) => [k, SQUARE[0] + a, SQUARE[1] + b, r]);
}
// the island as this hero has made it. The server walks on it, and the client draws it
export function islandMap(base, v, bare) { // `bare`: nobody is standing outside their door, because there is a play on
  const block = new Uint8Array(base.block), L = dressing(v), n = base.n; for (const [, x, y, r] of L) if (r >= 0) for (let j = -r; j <= r; j++) for (let i = -r; i <= r; i++) block[((y | 0) + j) * n + (x | 0) + i] = 1;
  if (bare) return { ...base, def: { ...base.def, name: NAMES[v.n] }, block, npcs: [], props: [...base.props, ...L.map(([k, x, y, r]) => ({ k, x, y, ...(r > 0 ? { r } : {}) }))], own: 1 };
  const npcs = [{ id: 'vl_penny', name: 'Clementine Halfpenny, Registrar', sprite: 'vl_penny', x: MID[0] + 17, y: MID[1] - 2, d: 1, role: 'registrar' }, { id: 'gd_loam', name: 'Wilbur Loam, Gardener', sprite: 'gd_loam', x: MID[0] + 6, y: MID[1] + 13, d: 1, role: 'gardener' }]; for (const k of settled(v)) { const F = FOLK[k], [a, b] = PLOTS[v.h[k]]; if (F.s) npcs.push({ id: `vl_${k}`, name: F.n1 || F.n, sprite: F.s, x: MID[0] + a + 2, y: MID[1] + b + 1, d: 1, role: 'villager', folk: k }); if (F.s2) npcs.push({ id: `vl_${k}2`, name: F.n2, sprite: F.s2, x: MID[0] + a + 2, y: MID[1] + b - 2, d: 1, role: 'villager', folk: k }); }
  for (const q of npcs) block[q.y * n + q.x] = 1; return { ...base, def: { ...base.def, name: NAMES[v.n] }, block, npcs, props: [...base.props, ...L.map(([k, x, y, r]) => ({ k, x, y, ...(r > 0 ? { r } : {}) }))], own: 1 };
}
// everybody here, each on the first piece of ground that suits: for the tests, and for the picture on the website
export const crowd = (n = 12) => { const h = {}, take = new Set(); for (const id of FOLK_IDS.slice(0, n)) { const i = PLOTS.findIndex((p, k) => !take.has(k) && p[2].includes(FOLK[id].place)), j = i < 0 ? PLOTS.findIndex((_, k) => !take.has(k)) : i; h[id] = j; take.add(j); } return { n: 0, h, in: Object.fromEntries(FOLK_IDS.slice(0, n).map((k) => [k, 1])) }; };
// two square metres of lawn, seen from below
const LAWN = [
  '....g..k...g....w...g..k....g.',
  '.k.....g..w...g....k...g..w...',
  'g..w.g...g......g....g....g..k',
  '..g....,,,,......w....,,,..g..',
  '.k...g.,,,,,,,,,,,,,,,,,,,....',
  'g..w...,,,,,,,,,,,,,,,,,,,,g..',
  '..g..,,,,,g..k..,,,,,..,,,,..k',
  '.g...,,,,...g..w...,,,,.,,,.g.',
  'k..g.,,,,.w...g..k..,,,,,,,...',
  '..w..,,,,,,.g......,,,,,,,..g.',
  'g....,,,,,,,,,,,,,,,,,,,,.w...',
  '..g..,,,,,,,,,,,,,,,,,,,..g..k',
  '.k..g..,,,,,,.....,,,,,.g.....',
  '..g..w...g...k.g....g....k..g.',
  'g....k..g..w....g.k....g...w..',
];
plan('set_lawn', { name: 'The Lawn, From Below', base: 'moss', patch: 'dirt', sea: 'water', spawn: [25, 20], ambient: [0.94, 1.04, 0.86], air: 'pollen', music: 'orchard', key: { g: ['vi_blade', 'moss'], k: ['vi_clover', 'moss'], w: ['vi_blade2', 'moss'] }, plan: LAWN });
