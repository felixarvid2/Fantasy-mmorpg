// Eight corners of the world where something is going on that is none of your business.
import { isle, room, strip } from '../craft/sets.js';
const STONE = ['wall_g', 'wall_g', 'wall_g2', 'wall_g3'];
isle('c_green', 'Founders\' Green', 15, 13, 'meadow', 'path', { deco: 'bush_a flower_r flower_c lamp bench barrel', p: 0.5, ambient: [1.04, 1, 0.92], air: 'petals', more: [['house_a', -9, -7], ['house_b', 0, -10], ['stall_a', 9, -5]] });
strip('c_queue', 'Main Street, Copper Halt', 13, 6, 'redsand', 'boards', { sea: 'void', deco: 'cp_cactus barrel crate cart', p: 0.4, ambient: [1.08, 0.94, 0.78], air: 'sand', more: [['cp_store', 10, -5], ['cp_saloon', -8, -6]] });
isle('c_camp', 'The Politest Camp in the Dunes', 14, 12, 'sand', 'carpet', { sea: 'void', deco: 'palm rock_s dry fu_lamp', p: 0.42, ambient: [1, 0.76, 0.64], air: 'sand', more: [['tent', -8, -5], ['tent', 8, -6], ['stall_b', 0, -9]] });
strip('c_snow', 'The Disputed Garden', 15, 8, 'snow', 'path', { deco: 'yl_pine yl_pine2 yl_gift yl_snowman2 lamp', p: 0.45, ambient: [0.92, 0.98, 1.12], air: 'snow', f: (x, y) => (Math.abs(x) < 1 ? ',' : '.') });
strip('c_points', 'Cinder Junction', 16, 9, 'basalt', 'grate', { sea: 'lava', deco: 'lamp crate barrel rock_v', p: 0.4, ambient: [0.96, 0.7, 0.62], air: 'embers', f: (x, y) => ((y === 0 && x < -1) || (x > 5 && Math.abs(y) % 5 === 0) || (x >= -1 && x <= 5 && [0, 1, -1].some((k) => Math.abs(y - (k * (x + 1) * 5) / 6) < 0.6)) ? ',' : '.') });
room('c_waltz', 'The Crossed Keys, Ballroom', 21, 17, 'marble', 'carpet', STONE, { deco: 'gl_candle pillar fu_chair hu_frame', p: 0.45, ambient: [0.62, 0.56, 0.84], air: 'motes', more: [['st_piano', -7, -6]] });
isle('c_sphinx', 'In Front of the Sphinx', 15, 13, 'marble', 'sand', { sea: 'void', deco: 'obelisk pillar_b brazier rock_s', p: 0.4, ambient: [0.92, 0.8, 0.98], air: 'motes', f: (x, y) => (Math.abs(x) < 0.05 ? ',' : '.') });
strip('c_tide', 'The End of the Rope', 15, 6, 'wetsand', 'boards', { sea: 'void', deco: 'coral_a coral_b lamp cry_v', p: 0.4, ambient: [0.7, 0.7, 1.08], air: 'stars' });
strip('c_quay', 'Quay Nine, Skyharbor Vael', 17, 7, 'marble', 'boards', { deco: 'lamp crate barrel is_flags', p: 0.36, ambient: [1.04, 1, 1.02], air: 'petals', more: [['stall_b', -13, -5], ['is_house2', 11, -5], ['rust_a', -8, -6], ['rust_b', -2, -6], ['rust_a', 4, -6], ['rust_b', -11, 6], ['rust_a', 1, 6], ['rust_b', 8, 6]] });
isle('c_choir', 'The Choir Stalls', 14, 12, 'mosaic', 'reef', { sea: 'void', deco: 'coral_a coral_b pillar_v kelp pew', p: 0.42, ambient: [0.66, 0.82, 1.02], air: 'bubbles' });
isle('c_buds', 'The Last Flower Bed', 15, 13, 'moss', 'litter', { sea: 'void', deco: 'jungle_a fern bigleaf planter bush_b', p: 0.5, ambient: [0.94, 1.02, 0.86], air: 'pollen', more: [['greenhouse', 0, -9]] });
isle('c_nine', 'Low Orbit, Very Low', 15, 13, 'crystalf', 'chrome', { sea: 'void', deco: 'asteroid antenna rock_v cry_v hull', p: 0.36, ambient: [0.78, 0.74, 1], air: 'stars' });
strip('c_jump', 'The Practice Ring', 17, 7, 'skygrass', 'path', { deco: 'dr_box1 dr_box3 barrel dr_post bush_a', p: 0.4, ambient: [1.05, 1.03, 1], air: 'petals', more: [['stall_a', -13, -5], ['dr_stand', 9, -6]] });
