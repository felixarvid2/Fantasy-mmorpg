// Where the class quests are played: one small place for each of them, drawn by a rule and dressed along the edges.
import { plan, H, PAD } from '../plans.js';
export const AT = {}; // the middle of each place; every scene counts its steps from there
const hash = (i, j, s) => { let v = Math.imul(i + 11, 374761393) ^ Math.imul(j + 7, 668265263) ^ Math.imul(s + 3, 1274126177); v = Math.imul(v ^ (v >>> 13), 1274126177); return ((v ^ (v >>> 16)) >>> 0) / 4294967296; };
let seed = 0; const LET = 'abcdefghijklm';
// dress the edge of a place with things that stand in the way of nobody
function dress(rows, deco, p, floor, room) {
  const s = ++seed, G = rows.map((r) => [...r]), key = {}; if (!deco) return { rows, key }; const L = deco.split(' '); L.forEach((k, i) => { key[LET[i]] = [k, floor]; });
  const at = (i, j) => (G[j] && G[j][i]) || ' ', edge = (i, j) => [[1, 0], [-1, 0], [0, 1], [0, -1]].some(([a, b]) => ' #'.includes(at(i + a, j + b)));
  const put = []; G.forEach((r, j) => r.forEach((c, i) => { if (c === '.' && edge(i, j) && hash(i, j, s) < p && (!room || i < 2 || j < 2)) put.push([i, j]); })); for (const [i, j] of put) if (!put.some(([a, b]) => G[b][a] !== '.' && Math.abs(a - i) + Math.abs(b - j) < 2)) G[j][i] = LET[Math.floor(hash(j, i, s + 50) * L.length)];
  return { rows: G.map((r) => r.join('')), key };
}
function lay(id, name, rows, base, patch, at, { deco, p = 0.3, room, key, more, ...o }) { const q = dress(rows, deco, p, base, room); AT[id] = [PAD + at[0] + 0.5, PAD + at[1] + 0.5]; plan(id, { name, base, patch, spawn: [PAD + Math.floor(at[0]), PAD + Math.floor(at[1])], ambient: [0.92, 0.88, 0.94], plan: q.rows, key: { ...q.key, ...key }, more: (more || []).map(([k, a, b]) => ({ k, x: AT[id][0] + a, y: AT[id][1] + b })), ...o }); }
// an island: w and h are how far one can walk from the middle. f chooses the floor
export const isle = (id, name, w, h, base, patch, o = {}) => { const f = o.f || ((x, y) => (x * x + y * y < 0.16 ? ',' : '.')), rows = Array.from({ length: 2 * h + 1 }, (_, j) => Array.from({ length: 2 * w + 1 }, (_, i) => { const x = (i - w) / (w + 0.2), y = (j - h) / (h + 0.2); return x * x + y * y > 1 - 0.1 * hash(i, j, w) ? ' ' : f(x, y, i - w, j - h); }).join('')); const { f: _, ...q } = o; lay(`tr_${id}`, name, rows, base, patch, [w, h], { sea: 'clouds', ...q }); };
// a room: walls at the back, open towards the audience
export const room = (id, name, w, h, base, patch, walls, o = {}) => { const f = o.f || ((i, j) => (i > 2 && j > 2 && i < w - 3 && j < h - 3 ? ',' : '.')), rows = [`#${'#'.repeat(w)}`, ...Array.from({ length: h }, (_, j) => `#${Array.from({ length: w }, (_, i) => f(i, j)).join('')}`)]; const { f: _, ...q } = o; lay(`tr_${id}`, name, rows, base, patch, [Math.floor(w / 2) + 1, Math.floor(h / 2) + 1], { walls: typeof walls === 'string' ? H(walls) : walls, dim: true, room: true, ...q }); };
// a strip: long and thin, walked from one end to the other. The scene still counts from its middle
export const strip = (id, name, w, h, base, patch, o = {}) => { const f = o.f || ((x, y) => (Math.abs(y) < 1 ? ',' : '.')), rows = Array.from({ length: 2 * h + 1 }, (_, j) => Array.from({ length: 2 * w + 1 }, (_, i) => f(i - w, j - h)).join('')); const { f: _, ...q } = o; lay(`tr_${id}`, name, rows, base, patch, [w, h], { sea: 'clouds', ...q }); };
const BRICK = ['wall_g', 'wall_g', 'wall_g2', 'wall_g3'], STONE = ['wall_k', 'wall_k2', 'wall_k3'], RUSTY = ['wall_r', 'wall_r2', 'wall_r3'], NIGHT = [0.5, 0.52, 0.82], DUSK = [0.94, 0.72, 0.76], DAWN = [1.06, 0.92, 0.86], DAY = [1.02, 1, 0.98];

// ---- the Last Minute: four rooms in a row, with a door between each. The faces are drawn on the floor
strip('minute', 'The Last Minute', 50, 10, 'nightglass', 'glassrime', { acts: ['doorman', 'twelve', 'monday', 'nevermind'], sea: 'void', ambient: [0.62, 0.58, 0.88], air: 'stars', more: [[-46, -7, 'll_cal'], [-32, -7, 'lo_ball'], [-20, 7, 'lo_table'], [-6, -8, 'lo_cal'], [6, -8, 'hu_frame'], [20, -7, 'll_heap'], [32, -8, 'hu_stair'], [46, -7, 'll_lamp'], [32, 7, 'll_lamp'], [-46, 7, 'll_lamp'], [-32, 7, 'll_lamp'], [-6, 8, 'll_lamp'], [6, 7, 'll_lamp']].map(([a, b, k]) => [k, a, b]), f: (i, j) => { for (const a of [-39, -13, 13, 39]) { const d = Math.hypot(i - a, j); if (d < 10.3) return Math.abs(d - 9) < 0.7 || d < 1.6 || (d > 6.8 && d < 8.2 && Math.abs(Math.atan2(j, i - a) * 6 / Math.PI - Math.round(Math.atan2(j, i - a) * 6 / Math.PI)) < 0.16) ? ',' : '.'; } return Math.abs(j) < 2 && Math.abs(i) < 40 ? ',' : ' '; } });
// ---- Vanguard
strip('vanguard', 'The Small Gate', 11, 7, 'meadow', 'path', { sea: 'void', deco: 'bush_a tree_a rock_b fence', ambient: NIGHT, air: 'fireflies', more: [-6.5, -5.5, -4.5, -3.5, 3.5, 4.5, 5.5, 6.5].map((b) => ['wall_n', 0, b]), f: (x, y) => (Math.abs(y) < 2 ? ',' : '.') });
isle('vanguard2', 'The Tower of Four Doors', 9, 9, 'keepstone', 'flag', { sea: 'void', deco: 'brazier banner pillar_b', p: 0.4, ambient: [0.8, 0.8, 0.96], air: 'motes', f: (x, y, i, j) => (Math.abs(i) < 2 || Math.abs(j) < 2 ? ',' : '.') });
strip('vanguard3', 'The Bridge at Nobody\'s Ford', 15, 3, 'cobble', 'flag', { sea: 'water', deco: 'lamp banner crate', p: 0.25, ambient: DUSK, air: 'leaves' });
strip('vanguard4', 'The Long Field', 17, 5, 'mud', 'path', { sea: 'void', deco: 'dead wreck rock_a fence_x', p: 0.35, ambient: [0.8, 0.74, 0.72], air: 'leaves' });
isle('vanguard5', 'A Town, Asleep', 11, 9, 'cobble', 'plaza', { sea: 'void', deco: 'lamp planter bench barrel', p: 0.35, ambient: NIGHT, air: 'snow', more: [['house_a', -6, -5], ['house_c', 0, -6.5], ['house_b', 6, -4.5], ['house_e', -7.5, 1]] });
isle('vanguard2b', 'The Floating Quarry', 11, 9, 'skystone', 'dirt', { deco: 'rock_a rock_b rock_s is_crag', p: 0.4, ambient: DAWN, air: 'motes', f: (x, y, i, j) => ((i + j) % 5 === 0 ? ',' : '.') });
isle('vanguard3b', 'Thunder Heath', 11, 9, 'moss', 'mud', { sea: 'void', deco: 'dead rock_v bush_b', p: 0.4, ambient: [0.6, 0.6, 0.78], air: 'leaves', f: (x, y, i, j) => (hash(i, j, 4) < 0.2 ? ',' : '.') });
strip('vanguard4b', 'Between Three Mountains', 13, 6, 'snow', 'path', { deco: 'is_crag2 pine_a rock_i yl_pine', p: 0.5, ambient: [0.94, 0.96, 1.08], air: 'snow' });
isle('vanguard5b', 'Under the Cliff', 11, 8, 'redsand', 'path', { sea: 'void', deco: 'rock_s dry fence_x cart', p: 0.35, ambient: DUSK, air: 'sand', more: [['house_d', -8, 2], ['house_a', 8, 3]] });
// ---- Arcanist
room('arcanist', 'The Whispering Stacks', 17, 13, 'boards', 'carpet', 'a', { deco: 'fu_books ex_shelf gl_candle', p: 0.8, ambient: [0.78, 0.68, 0.66], air: 'motes' });
strip('arcanist2', 'The Folded Room', 11, 10, 'voidtile', 'crystalf', { sea: 'void', dim: true, ambient: [0.76, 0.66, 0.98], air: 'void', f: (i, j) => { const a = ((i + 12) % 8) - 4, b = ((j + 10) % 7) - 3; return Math.abs(a) > 3 || Math.abs(b) > 2 + (Math.abs(a) < 3) ? ' ' : (i + j) % 2 ? ',' : '.'; } }); // nine rooms with nothing between them
room('arcanist3', 'Doctor Abelard\'s Front Room', 15, 12, 'tilework', 'carpet', 'd', { deco: 'fu_plant fu_books fu_lamp', p: 0.6, ambient: [0.74, 0.62, 0.86], air: 'motes' });
isle('arcanist4', 'A Pawnshop Between Stars', 11, 10, 'voidf', 'voidtile', { sea: 'void', dim: true, deco: 'asteroid holo cry_v', p: 0.3, ambient: [0.68, 0.6, 0.96], air: 'stars' });
isle('arcanist5', 'The Empty Throne', 10, 10, 'voidtile', 'marble', { sea: 'void', dim: true, deco: 'pillar_v brazier_v obelisk_v', p: 0.5, ambient: [0.66, 0.54, 0.92], air: 'void', f: (x, y) => (x * x + y * y < 0.1 || Math.abs(x) < 0.08 ? ',' : '.') });
strip('arcanist2b', 'The Draughty Gallery', 15, 4, 'brickf', 'flag', { sea: 'void', dim: true, deco: 'pillar_b dead tomb', p: 0.35, ambient: [0.58, 0.56, 0.78], air: 'embers' });
isle('arcanist3b', 'Where the Weather Lives', 11, 10, 'azure', 'marble', { deco: 'obelisk bench is_sock is_flags', p: 0.4, ambient: DAY, air: 'petals' });
room('arcanist4b', 'The Seven-Coloured Room', 17, 13, 'marble', 'tilework', 'b', { deco: 'cry_big cry_c ped_a', p: 0.5, ambient: [0.84, 0.84, 0.98], air: 'motes' });
isle('arcanist5b', 'The Eye of the Old Storm', 10, 10, 'azure', 'crystalf', { deco: 'cry_a is_vane1 cablepole', p: 0.3, ambient: [0.62, 0.62, 0.84], air: 'stars', f: (x, y) => (Math.abs(x * x + y * y - 0.45) < 0.1 ? ',' : '.') });
// ---- Strider
isle('strider', 'The Tuesday Wood', 13, 10, 'moss', 'dirt', { sea: 'void', deco: 'tree_a tree_b tree_c bush_a rock_b', p: 0.8, ambient: [0.88, 0.96, 0.84], air: 'pollen' });
isle('strider2', 'The Shunting Yard', 13, 8, 'deckrust', 'grate', { sea: 'void', deco: 'crate barrel dumpster ex_stop', p: 0.4, ambient: DUSK, air: 'steam', f: (x, y, i, j) => (j === -5 || j === -3 ? ',' : '.') });
isle('strider3', 'The Observatory Roof', 9, 9, 'deck', 'chrome', { deco: 'antenna fu_scope st_beacon', p: 0.4, ambient: NIGHT, air: 'stars', more: [['observatory', -5, -5]] });
isle('strider4', 'A Map of the Glass Road', 13, 10, 'sand', 'redsand', { sea: 'void', deco: 'rock_s dry cry_a ribs', p: 0.3, ambient: [1.04, 0.94, 0.82], air: 'sand', f: (x, y, i, j) => (hash(i >> 1, j >> 1, 9) < 0.3 ? ',' : '.') });
isle('strider5', 'Tomorrow, Around Four', 11, 9, 'dreamf', 'skygrass', { deco: 'meltclock dream_a flower_v', p: 0.35, ambient: [0.96, 0.84, 0.94], air: 'dreams' });
isle('strider2b', 'The Falcon\'s Crag', 12, 9, 'skygrass', 'skystone', { deco: 'is_crag is_crag2 is_cairn is_tree2', p: 0.4, ambient: DAWN, air: 'petals' });
isle('strider3b', 'The Chime Cliffs', 11, 9, 'skygrass', 'dirt', { deco: 'is_vane0 is_vane2 is_vane4 is_sock', p: 0.4, ambient: DAY, air: 'leaves' });
isle('strider4b', 'Six Small Islands', 15, 11, 'skystone', 'skygrass', { deco: 'is_kite is_flags is_post', p: 0.25, ambient: DAY, air: 'petals', f: (x, y, i, j) => (hash(i, j, 21) < 0.25 ? ',' : '.') });
isle('strider5b', 'The Parliament of Birds', 11, 10, 'marble', 'skygrass', { deco: 'pillar is_tree statue is_wing1 is_wing5', p: 0.5, ambient: [1.05, 1.0, 0.9], air: 'petals' });
// ---- Shade
room('shade', 'The Museum After Hours', 19, 14, 'marble', 'mosaic', 'b', { deco: 'statue ped_a ped_c banner', p: 0.4, ambient: [0.52, 0.54, 0.84], air: 'motes' });
strip('shade2', 'The Beating House', 15, 4, 'voidtile', 'grate', { sea: 'void', dim: true, deco: 'pillar_v cry_r', p: 0.2, ambient: [0.66, 0.46, 0.62], air: 'void' });
isle('shade3', 'A Field, and No Moon', 12, 10, 'field', 'dirt', { sea: 'void', deco: 'gl_hay gl_fence dead', p: 0.35, ambient: [0.44, 0.44, 0.72], air: 'leaves' });
isle('shade4', 'Owing Street', 13, 8, 'oldcobble', 'path', { sea: 'void', deco: 'gl_lamp barrel fence crate', p: 0.35, ambient: NIGHT, air: 'leaves', more: [['gl_house', -7, -5], ['gl_house2', 0, -6], ['gl_house3', 7, -5]] });
isle('shade5', 'Behind the Clock Face', 9, 9, 'marble', 'brickf', { sea: 'void', dim: true, ambient: [0.62, 0.54, 0.76], air: 'steam', f: (x, y) => (Math.abs(x * x + y * y - 0.56) < 0.11 ? ',' : '.') });
room('shade2b', 'The Back Room at Faro\'s', 15, 11, 'carpet', 'boards', 'd', { deco: 'fu_juke fu_plant fu_lamp barrel', p: 0.6, ambient: [0.84, 0.62, 0.66], air: 'steam' });
isle('shade3b', 'The House with a Balcony', 12, 10, 'meadow', 'mosaic', { sea: 'void', deco: 'planter bush_a fountain gl_lamp', p: 0.4, ambient: NIGHT, air: 'fireflies' });
room('shade4b', 'Lord Pomfret\'s Long Gallery', 21, 12, 'boards', 'carpet', 'b', { deco: 'statue ped_b ped_d fu_lamp', p: 0.45, ambient: [0.68, 0.62, 0.8], air: 'motes' });
isle('shade5b', 'The Party Where Everyone Is You', 10, 9, 'marble', 'mosaic', { deco: 'brazier banner planter_v', p: 0.45, ambient: [0.88, 0.74, 0.92], air: 'petals' });
// ---- Acolyte
room('acolyte', 'The Night Ward', 17, 12, 'boards', 'tilework', 'a', { deco: 'gl_candle ex_shelf', p: 0.4, ambient: [0.68, 0.62, 0.74], air: 'motes' });
isle('acolyte2', 'Inside a Dream of the Ship', 11, 10, 'chrome', 'deck', { sea: 'void', dim: true, deco: 'console antenna holo', p: 0.4, ambient: [0.66, 0.74, 0.96], air: 'stars' });
strip('acolyte3', 'Nine Hundred Steps', 17, 3, 'marble', 'azure', { deco: 'pillar brazier', p: 0.3, ambient: [0.88, 0.84, 1.0], air: 'petals' });
isle('acolyte4', 'The Village That Overslept', 12, 9, 'meadow', 'path', { sea: 'void', deco: 'well fence flower_c bush_a', p: 0.35, ambient: NIGHT, air: 'fireflies', more: [['house_a', -8, -4], ['house_c', -1, -6.5], ['house_e', 7, -4.5]] });
isle('acolyte5', 'Below the Last Lamp', 12, 11, 'cave', 'gravesoil', { sea: 'void', dim: true, deco: 'stalag stalag_g rock_v', p: 0.4, ambient: [0.36, 0.36, 0.56], air: 'motes' });
strip('acolyte2b', 'The Temple of Knocking', 15, 4, 'keepstone', 'path', { sea: 'void', dim: true, deco: 'brazier pillar', p: 0.3, ambient: [0.92, 0.78, 0.7], air: 'embers' });
isle('acolyte3b', 'The Waterfall That Moved', 10, 9, 'wetsand', 'moss', { sea: 'water', deco: 'rock_b fern bush_a kelp', p: 0.45, ambient: [0.84, 0.94, 1.0], air: 'bubbles' });
isle('acolyte4b', 'The Breathing Courtyard', 10, 9, 'skystone', 'plaza', { deco: 'blossom_a blossom_b bench', p: 0.45, ambient: DAWN, air: 'petals' });
isle('acolyte5b', 'The Hill Before Sunrise', 10, 10, 'skygrass', 'path', { deco: 'blossom_a rock_a is_cairn', p: 0.35, ambient: [0.72, 0.66, 0.86], air: 'petals' });
// ---- Tinker
room('tinker', 'Boiler Room Four', 15, 12, 'grate', 'deckrust', 'c', { deco: 'pipes tank gears', p: 0.6, ambient: [0.9, 0.7, 0.6], air: 'steam' });
room('tinker2', 'The Workshop, Under Siege', 17, 13, 'deckrust', 'grate', RUSTY, { deco: 'workbench gears crate rack', p: 0.5, ambient: [0.88, 0.72, 0.64], air: 'sparks' });
isle('tinker3', 'The Freight Deck', 12, 9, 'deck', 'chrome', { deco: 'crate fu_tank cablepole', p: 0.3, ambient: DAY, air: 'steam', f: (x, y, i, j) => (i % 4 === 0 || j % 4 === 0 ? ',' : '.') });
isle('tinker4', 'On the Shoulders of Something Large', 9, 8, 'deckrust', 'grate', { deco: 'pipes antenna', p: 0.3, ambient: DUSK, air: 'steam', f: (x, y) => (x * x + y * y < 0.05 ? ',' : '.') });
strip('tinker5', 'Every House on Cinder Street', 17, 5, 'asphalt', 'path', { sea: 'void', deco: 'dumpster sign lamp_a planter', p: 0.3, ambient: DAY, air: 'steam', f: (x, y) => (Math.abs(y) < 2 ? ',' : '.') });
room('tinker2b', 'Professor Fizz, Her Kitchen', 15, 11, 'tilework', 'boards', 'a', { deco: 'fu_kitchen fu_tank tank_v ex_shelf', p: 0.6, ambient: [0.84, 0.88, 0.8], air: 'bubbles' });
isle('tinker3b', 'The Pantry of a Large House', 12, 9, 'boards', 'tilework', { sea: 'void', dim: true, deco: 'crate barrel ex_shelf fu_chest', p: 0.45, ambient: [0.8, 0.8, 0.74], air: 'motes' });
room('tinker4b', 'The Office of Patents and Days', 17, 12, 'marble', 'carpet', 'b', { deco: 'fu_books ex_clock pillar', p: 0.5, ambient: [0.86, 0.82, 0.84], air: 'motes' });
isle('tinker5b', 'The Field Kitchen', 12, 9, 'dirt', 'path', { sea: 'void', deco: 'tent crate barrel brazier', p: 0.4, ambient: DUSK, air: 'embers' });
// ---- Minstrel
room('minstrel', 'The Deaf Badger', 16, 12, 'boards', 'carpet', 'a', { deco: 'barrel fu_juke fu_plant ex_shelf', p: 0.5, ambient: [0.88, 0.7, 0.62], air: 'steam' });
isle('minstrel2', 'The Ship\'s Sounding Board', 11, 9, 'chrome', 'grate', { sea: 'void', dim: true, deco: 'fu_synth console cablepole', p: 0.4, ambient: [0.6, 0.7, 0.94], air: 'sparks' });
isle('minstrel3', 'Four Stars and a Balcony', 10, 9, 'voidtile', 'marble', { sea: 'void', deco: 'holo_a cry_c brazier_v', p: 0.35, ambient: [0.68, 0.64, 0.98], air: 'stars' });
isle('minstrel4', 'Outside the Nursery', 10, 9, 'carpet', 'boards', { sea: 'void', dim: true, deco: 'yl_gift fu_lamp fu_chest st_duck', p: 0.4, ambient: [0.68, 0.64, 0.86], air: 'dreams' });
isle('minstrel5', 'The Middle of Everything', 12, 12, 'voidf', 'crystalf', { sea: 'void', deco: 'asteroid cry_v', p: 0.25, ambient: [0.64, 0.6, 0.94], air: 'stars', f: (x, y) => { const d = Math.sqrt(x * x + y * y); return [0.3, 0.62, 0.92].some((r) => Math.abs(d - r) < 0.05) ? ',' : '.'; } });
room('minstrel2b', 'Madame Volante\'s Dancing Floor', 16, 13, 'boards', 'mosaic', 'd', { deco: 'st_mirror_a st_mirror_b fu_plant', p: 0.6, ambient: [0.96, 0.82, 0.8], air: 'petals' });
isle('minstrel3b', 'The Moon\'s Own Beach', 12, 9, 'wetsand', 'sand', { sea: 'sea', deco: 'shells kelp rock_a coral_a', p: 0.35, ambient: [0.6, 0.66, 0.96], air: 'bubbles' });
isle('minstrel4b', 'The Masquerade on the Water', 10, 9, 'mosaic', 'marble', { sea: 'sea', deco: 'brazier banner gl_lamp', p: 0.45, ambient: [0.78, 0.62, 0.8], air: 'petals' });
isle('minstrel5b', 'The Theatre at the End', 11, 9, 'boards', 'carpet', { sea: 'void', dim: true, deco: 'pillar gl_candle st_tophat', p: 0.4, ambient: [0.8, 0.66, 0.68], air: 'petals' });
// ---- Wildcaller
isle('caller', 'The Listening Grass', 13, 10, 'gloamgrass', 'moss', { sea: 'void', deco: 'bush_a bush_b tree_c rock_b', p: 0.55, ambient: [0.9, 0.86, 0.78], air: 'pollen' });
isle('caller2', 'A Fire in the Snow', 10, 9, 'snow', 'dirt', { sea: 'void', deco: 'yl_pine pine_a rock_i', p: 0.7, ambient: [0.54, 0.6, 0.92], air: 'snow' });
isle('caller3', 'The Pasture of Dead Stars', 13, 10, 'voidf', 'skygrass', { sea: 'void', deco: 'asteroid cry_a cry_c', p: 0.35, ambient: [0.62, 0.62, 0.96], air: 'stars', f: (x, y, i, j) => (hash(i, j, 77) < 0.35 ? ',' : '.') });
isle('caller4', 'The Counting Hill', 13, 10, 'skygrass', 'meadow', { deco: 'gl_fence gl_hay is_tree', p: 0.4, ambient: DUSK, air: 'pollen' });
isle('caller5', 'A Very Dark Piece of Sky', 12, 11, 'voidtile', 'voidf', { sea: 'void', dim: true, ambient: [0.46, 0.46, 0.8], air: 'stars', f: (x, y, i, j) => (hash(i, j, 5) < 0.12 ? ',' : '.') });
isle('caller2b', 'The Corner of the Churchyard', 11, 9, 'gravesoil', 'path', { sea: 'void', deco: 'tomb gl_cross gl_cross2 dead', p: 0.55, ambient: [0.56, 0.6, 0.8], air: 'fireflies' });
room('caller3b', 'Number Four, Hollow Lane', 17, 12, 'boards', 'carpet', BRICK, { deco: 'fu_books ex_clock fu_lamp fu_chest', p: 0.5, ambient: [0.6, 0.62, 0.78], air: 'motes' });
strip('caller4b', 'The Widow\'s Marsh', 17, 5, 'bog', 'mud', { sea: 'swamp', deco: 'shroom_a dead reed kelp', p: 0.35, ambient: [0.46, 0.56, 0.68], air: 'spores' });
isle('caller5b', 'The Boat, and Both Shores', 9, 6, 'boards', 'gravesoil', { sea: 'sea', dim: true, ambient: [0.46, 0.5, 0.72], air: 'motes', deco: 'crate barrel', p: 0.15 });
// ---- Wakeling
isle('novice2', 'Three Jobs, All at Once', 11, 9, 'cobble', 'path', { sea: 'void', deco: 'barrel crate fence planter', p: 0.35, ambient: DAY, air: 'motes', more: [['house_c', 0, -6.5]] });
isle('novice3', 'The Yard of Useful Things', 11, 9, 'dirt', 'cobble', { sea: 'void', deco: 'cart crate gears fence_x', p: 0.4, ambient: DUSK, air: 'motes' });
isle('novice4', 'The Hall, When All the Doors Are Shaking', 12, 12, 'marble', 'mosaic', { deco: 'brazier pillar', p: 0.3, ambient: [0.84, 0.74, 0.96], air: 'motes' });
isle('novice5', 'The Landing Field, One Sheep Away', 13, 10, 'meadow', 'path', { sea: 'void', deco: 'bush_a tree_b fence flower_r', p: 0.5, ambient: NIGHT, air: 'fireflies' });
// ---- Gunhand
isle('gunner', 'The Wrong Side of the Tracks', 12, 8, 'redsand', 'boards', { sea: 'void', deco: 'cp_cactus cp_cactus2 barrel crate cp_skull', p: 0.4, ambient: DUSK, air: 'sand', more: [['cp_saloon', -6, -5], ['cp_store', 3, -6.5], ['cp_tower', 9, -3.5]], f: (x, y) => (Math.abs(y) < 0.16 ? ',' : '.') });
strip('gunner2', 'On Top of the Ten Past Nine', 15, 3, 'grate', 'deckrust', { deco: 'pipes barrel', p: 0.12, ambient: DAY, air: 'sand', f: (x, y) => ((x + 60) % 8 === 0 ? ',' : '.') });
isle('gunner3', 'The Dance at Dry Gulch', 11, 9, 'boards', 'mosaic', { sea: 'void', deco: 'cp_cactus barrel bench lamp planter', p: 0.45, ambient: [1.02, 0.78, 0.7], air: 'fireflies', f: (x, y) => (x * x + y * y < 0.4 ? ',' : '.') });
room('gunner4', 'The Saloon, with the Door Locked', 17, 12, 'boards', 'carpet', 'a', { deco: 'barrel fu_juke fu_plant fu_lamp ex_shelf', p: 0.6, ambient: [0.84, 0.64, 0.56], air: 'motes' });
strip('gunner5', 'The Street at Twelve', 16, 5, 'redsand', 'path', { sea: 'void', deco: 'cp_cactus barrel crate cart', p: 0.3, ambient: [1.12, 1.0, 0.82], air: 'sand', more: [['cp_saloon', -9, -6], ['cp_store', 8, -6]], f: (x, y) => (Math.abs(y) < 2 ? ',' : '.') });
isle('gunner2b', 'A Hill, All Day', 11, 8, 'field', 'meadow', { deco: 'bush_a rock_b cp_cactus flower_c', p: 0.35, ambient: DAWN, air: 'pollen', f: (x, y, i, j) => (hash(i >> 1, j >> 1, 31) < 0.3 ? ',' : '.') });
strip('gunner3b', 'The Ridge Road at Midnight', 14, 6, 'gravesoil', 'path', { sea: 'void', deco: 'dead rock_v gl_fence', p: 0.35, ambient: [0.36, 0.44, 0.52], air: 'fireflies', f: (x, y) => (Math.abs(y + 2) < 1 ? ',' : '.') });
strip('gunner4b', 'Fort Obstinate', 13, 6, 'mud', 'cobble', { sea: 'void', deco: 'gg_bags wreck fence_x barrel', p: 0.35, ambient: [0.92, 0.84, 0.8], air: 'embers', more: [-6, -5, -4, -3, 1, 2, 3, 4, 5, 6].map((b) => ['wall_n', 6, b]), f: (x, y) => (x > 5 ? ',' : '.') });
strip('gunner5b', 'The Long Meadow, on Fair Day', 18, 5, 'meadow', 'path', { sea: 'void', deco: 'tent planter yl_gift bench tree_a', p: 0.4, ambient: DUSK, air: 'petals', f: (x, y) => (Math.abs(y) < 1 ? ',' : '.') });
// ---- Summoner
room('summoner', 'The Room with the Spare Chair', 15, 12, 'boards', 'carpet', 'a', { deco: 'fu_books gl_candle fu_plant', p: 0.55, ambient: [0.8, 0.68, 0.72], air: 'motes' });
room('summoner2', 'The Office of Small Print', 18, 13, 'marble', 'carpet', 'b', { deco: 'fu_books ex_shelf pillar', p: 0.55, ambient: [0.84, 0.8, 0.92], air: 'motes' });
isle('summoner3', 'The Nest on Page Forty', 11, 9, 'redsand', 'gravesoil', { deco: 'rock_v ribs brazier', p: 0.45, ambient: [1.0, 0.74, 0.62], air: 'embers', f: (x, y) => (x * x + y * y < 0.14 ? ',' : '.') });
isle('summoner4', 'The Court of a King of Somewhere', 12, 10, 'marble', 'carpet', { deco: 'pillar brazier_v banner', p: 0.5, ambient: [0.88, 0.76, 0.96], air: 'motes', f: (x, y) => (Math.abs(x) < 0.12 ? ',' : '.') });
isle('summoner5', 'The Doorstep', 10, 9, 'voidtile', 'marble', { sea: 'void', dim: true, deco: 'pillar_v holo cry_v', p: 0.4, ambient: [0.72, 0.62, 0.98], air: 'stars', f: (x, y) => (x * x + y * y < 0.2 ? ',' : '.') });
isle('summoner2b', 'A Desk, Seen from Very Low Down', 13, 9, 'page', 'inked', { sea: 'void', deco: 'ik_pencil ik_book ik_ball ik_stack', p: 0.4, ambient: [1.0, 0.96, 0.92], air: 'motes', f: (x, y, i, j) => (hash(i >> 1, j >> 1, 77) < 0.12 ? ',' : '.') });
strip('summoner3b', 'The Battle of the Bedroom Floor', 14, 6, 'carpet', 'boards', { sea: 'void', deco: 'yl_gift ik_book fu_chest', p: 0.35, ambient: [0.96, 0.86, 0.8], air: 'motes', f: (x) => (Math.abs(x) < 2 ? ',' : '.') });
isle('summoner4b', 'The Margins', 12, 10, 'page', 'verdgrass', { deco: 'ik_tree ik_tree2 ik_type0 ik_type1 ik_pencil2', p: 0.45, ambient: [0.98, 0.92, 0.94], air: 'petals', f: (x, y, i, j) => (j % 3 === 0 ? ',' : '.') });
isle('summoner5b', 'The Whole Library, at Closing Time', 13, 10, 'boards', 'carpet', { sea: 'void', dim: true, deco: 'fu_books ex_shelf ik_stack gl_candle', p: 0.7, ambient: [0.76, 0.66, 0.7], air: 'motes', f: (x, y) => (Math.abs(x) < 0.1 || Math.abs(y) < 0.1 ? ',' : '.') });
// ---- the changelings
room('changer', 'Lady Tansy\'s Drawing Room', 17, 13, 'carpet', 'mosaic', 'b', { deco: 'fu_sofa fu_plant fu_lamp hb_vase', p: 0.5, ambient: [0.92, 0.78, 0.68], air: 'motes' });
isle('changer2', 'The Farm at the Edge of the Wood', 13, 10, 'gloamgrass', 'path', { deco: 'tree_c gl_fence gl_hay bush_a', p: 0.45, ambient: [0.62, 0.64, 1.0], air: 'fireflies', f: (x, y) => (Math.abs(y) < 0.1 && x > 0.1 ? ',' : '.') });
room('changer3', 'A Cottage, with Three of Everything', 17, 13, 'boards', 'carpet', 'a', { deco: 'fu_plant fu_books fu_lamp barrel', p: 0.4, ambient: [0.98, 0.84, 0.7], air: 'motes' });
isle('changer4', 'The Hill Made of Cloud', 12, 10, 'skygrass', 'skystone', { sea: 'clouds', deco: 'wo_cloud wo_cloud2 is_crag', p: 0.35, ambient: [0.78, 0.86, 1.1], air: 'petals', f: (x, y, i, j) => (hash(i >> 1, j >> 1, 31) < 0.14 ? ',' : '.') });
isle('changer5', 'The Cave with the Wet Paint', 11, 9, 'cave', 'gravesoil', { sea: 'void', dim: true, deco: 'stalag stalag_g rock_b brazier', p: 0.55, ambient: [0.9, 0.7, 0.52], air: 'embers', f: (x, y) => (x * x + y * y < 0.2 ? ',' : '.') });
room('changer2b', 'Dinner at Eight', 17, 13, 'marble', 'carpet', 'b', { deco: 'fu_plant fu_lamp hb_vase statue', p: 0.5, ambient: [0.96, 0.84, 0.76], air: 'motes', more: [['fu_table', 0, -1], ['fu_table', 0, 1]] });
isle('changer3b', 'The Night Market of Faces', 12, 9, 'oldcobble', 'carpet', { sea: 'void', dim: true, deco: 'gl_lamp stall_a stall_b crate', p: 0.45, ambient: [0.68, 0.58, 0.82], air: 'fireflies', f: (x, y) => (Math.abs(x) < 0.16 ? ',' : '.') });
isle('changer4b', 'A Dance Hall, with You in It', 13, 10, 'mosaic', 'runner', { sea: 'void', deco: 'mo_palm lo_table lo_ball st_mirror_a', p: 0.4, ambient: [0.94, 0.78, 0.94], air: 'motes', f: (x, y) => (x * x + y * y < 0.42 ? ',' : '.') });
isle('changer5b', 'The Room with the Mirror', 11, 10, 'mirrorpan', 'marble', { sea: 'void', dim: true, deco: 'pillar st_mirror_a st_mirror_b gl_candle', p: 0.45, ambient: [0.74, 0.68, 0.92], air: 'stars', f: (x, y) => (Math.abs(x) < 0.12 || x * x + y * y < 0.12 ? ',' : '.') });
