// The rooms of Willowware, where six tales are played: a hall one can hardly breathe in, a plate, a cracked floor, a shop, a cup of tea, and a table for forty.
import { isle, room, strip } from '../craft/sets.js';
strip('w_hall', 'The Long Hall, Which Is Full', 19, 5, 'glaze', 'runner', { sea: 'void', deco: 'wl_vase wl_vase2 wl_stack wl_stack2 wl_cloche', p: 0.75, ambient: [0.98, 0.94, 0.96], air: 'motes', f: (x, y) => (Math.abs(y) < 2 ? ',' : '.'), more: [[-17.5, -4.2, 'wl_cabinet'], [17.4, -4.2, 'wl_cabinet']].map(([a, b, k]) => [k, a, b]) });
isle('w_plate', 'The Plate', 12, 11, 'glaze', 'delft', { sea: 'void', ambient: [1.0, 1.02, 1.1], air: 'petals', f: (x, y) => { const r = x * x + y * y; return r > 0.8 && r < 0.95 ? ',' : Math.abs(y - 0.1 * Math.sin(x * 5)) < 0.07 ? ',' : '.'; } });
isle('w_seam', 'Somewhere That Broke', 13, 11, 'glaze', 'kintsugi', { sea: 'void', deco: 'wl_shard wl_vase3 wl_bush', p: 0.35, ambient: [0.96, 0.9, 0.92], air: 'motes', f: (x, y) => (x * x + y * y < 0.05 ? ',' : '.') });
room('w_china', 'Fine Things. Do Not Touch', 19, 15, 'doily', 'glaze', 'd', { deco: 'wl_stack wl_vase wl_stack2 wl_vase2 wl_cloche', p: 0.85, ambient: [1.0, 0.92, 0.86], air: 'motes' });
isle('w_cup', 'In the Cup', 11, 11, 'biscuit', 'doily', { sea: 'tea', ambient: [0.94, 0.82, 0.74], air: 'motes', f: (x, y) => (x * x + y * y < 0.1 ? ',' : '.') });
strip('w_dinner', 'The Dining Room, for Best', 16, 8, 'marble', 'runner', { sea: 'void', deco: 'wl_vase wl_cabinet wl_cloche', p: 0.3, ambient: [0.98, 0.9, 0.86], air: 'motes', f: (x, y) => (Math.abs(y) < 4 && Math.abs(x) < 13 ? ',' : '.') });
// and the long pier at Tidewreck, on a Tuesday (angler.js)
strip('w_pier', 'The Long Pier, on a Tuesday', 15, 3, 'boards', 'boards', { sea: 'sea', deco: 'barrel st_bucket crate', p: 0.22, ambient: [0.6, 0.66, 0.98], air: 'motes', more: [['lamp', -13, 2], ['lamp', -4, 2], ['lamp', 5, 2], ['lamp', 13.4, 2]].map(([k, a, b]) => [k, a, b]) });
// ---- where bosses live, for whoever is looking after the place (stint.js)
isle('bs_wood', 'The Old Wood, by Appointment', 13, 10, 'moss', 'path', { sea: 'void', deco: 'tree_a bush_b rock_a dead', p: 0.5, ambient: [0.86, 0.96, 0.86], air: 'pollen', f: (x, y) => (x * x + y * y < 0.4 ? ',' : '.') });
isle('bs_pond', 'The Deep End', 13, 10, 'reef', 'mosaic', { sea: 'water', deco: 'coral_a coral_b rock_b', p: 0.45, ambient: [0.72, 0.86, 1.05], air: 'motes', f: (x, y) => (x * x + y * y < 0.4 ? ',' : '.') });
isle('bs_hall', 'A Hall, with a Throne in It', 13, 10, 'flag', 'cobble', { sea: 'void', deco: 'brazier banner pillar_b', p: 0.4, ambient: [0.84, 0.78, 0.92], air: 'motes', f: (x, y) => (Math.abs(y) < 0.24 ? ',' : '.') });
isle('bs_gold', 'The Good Room', 13, 10, 'marble', 'plaza', { sea: 'void', deco: 'lamp planter pillar_b', p: 0.4, ambient: [1.06, 0.98, 0.84], air: 'motes', f: (x, y) => (Math.abs(y) < 0.24 ? ',' : '.') });
isle('bs_forge', 'Rather Warm', 13, 10, 'basalt', 'basaltc', { sea: 'lava', deco: 'rock_v brazier rock_s', p: 0.4, ambient: [0.94, 0.76, 0.72], air: 'embers', f: (x, y) => (x * x + y * y < 0.4 ? ',' : '.') });
isle('bs_star', 'The Hollow Star, Once a Year', 13, 10, 'voidtile', 'voidf', { sea: 'void', deco: 'brazier_v pillar_v cry_c', p: 0.4, ambient: [0.66, 0.58, 0.92], air: 'stars', f: (x, y) => (x * x + y * y < 0.4 ? ',' : '.') });
// ---- the Kitchen Table War: a kitchen, one evening after the other
room('tw_kitchen', 'A Kitchen on Mill Street, After Supper', 15, 12, 'boards', 'carpet', 'a', { deco: 'fu_plant barrel fu_books ex_shelf', p: 0.4, ambient: [0.96, 0.8, 0.68], air: 'motes', more: [['fu_kitchen', -3, -4], ['fu_fire', 3.5, -4], ['fu_lamp', 5, 3]] });
room('cs_shop', 'Tallow & Nobody, Curiosities', 15, 12, 'boards', 'carpet', 'b', { deco: 'crate barrel fu_books fu_plant', p: 0.3, ambient: [0.98, 0.86, 0.74], air: 'motes', more: [['cs_shelf', -4.6, -4.4], ['cs_shelf2', -1.6, -4.4], ['cs_window', 4.4, -4.2], ['fu_lamp', 6, 3], ['fu_lamp', -6, 3]] });
