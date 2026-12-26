// Eight more places for eight more errands: a plinth, five clocks, a dance floor, both sides of a mirror, a rink, a very full nothing, a cold smithy and a lamp.
import { isle, strip } from '../craft/sets.js';
isle('ff_plinth', 'The Square of the General', 10, 8, 'verdgrass', 'patina', { sea: 'void', ambient: [0.96, 1.02, 0.94], more: [['vg_harp0', -7.6, -4], ['vg_horn0', 7.6, -4], ['bench', -6, 5], ['bench', 6, 5], ['vg_plinth', 0, -1.4]] });
isle('ff_six', 'The Clock Room', 9, 8, 'shipdeck', 'runner', { sea: 'void', ambient: [0.78, 0.82, 1], more: [['mo_col', -7, -4.4], ['mo_col', 7, -4.4], ['mo_palm', -7.4, 3.4], ['mo_palm', 7.4, 3.4]] });
isle('ff_hive', 'The Dancing Comb', 13, 12, 'waxf', 'waxf', { sea: 'void', ambient: [0.92, 0.78, 0.52], more: [['cb_pillar', -10.6, -5], ['cb_pillar', 10.6, -5], ['cb_pot', -10, 6], ['cb_pot2', 10, 6]] });
isle('ff_glass', 'Both Sides', 12, 10, 'dreamf', 'dreamf', { sea: 'clouds', ambient: [0.9, 0.8, 1.02], more: [['sl_mirror', 0, -9]] });
strip('ff_rink', 'The Long Rink', 14, 5, 'snow', 'ice', { f: (x, y) => (Math.abs(y) < 3 ? ',' : '.'), sea: 'void', ambient: [0.86, 0.94, 1.06], more: [['pine_a', -10, -4.6], ['pine_b', -3, -4.8], ['pine_a', 4, -4.6], ['yl_snowman', 12.6, -4.2], ['bench', -6, 4.5], ['bench', 6, 4.5]] });
isle('ff_nothing', 'A Very Full Nothing', 12, 10, 'voidf', 'voidtile', { sea: 'void', ambient: [0.6, 0.52, 0.86], air: 'dust' });
isle('ff_forge', 'The Cold Smithy', 11, 9, 'ash', 'basalt', { sea: 'void', ambient: [0.8, 0.72, 0.76], more: [['pipes', -9, -4.4], ['gears', 9, -4.2], ['ore_a', -9, 4], ['barrel', 9, 4.4]] });
isle('ff_lamp', 'The Outermost Rock', 8, 7, 'skystone', 'gloamgrass', { sea: 'clouds', ambient: [0.66, 0.68, 0.96], air: 'stars', more: [['ll_light', -4.6, -3.6], ['bench', 5, 3.4], ['ll_lamp', -5.4, 3]] });
strip('ff_fold', 'A Map, From the Inside', 11, 9, 'page', 'inked', { sea: 'void', ambient: [1.06, 1, 0.9], f: (x, y) => ((x + 30) % 5 === 0 || (y + 30) % 5 === 0 ? ',' : '.') });
strip('ff_odds', 'Behind the Betting Booth', 11, 7, 'meadow', 'path', { sea: 'void', ambient: [1.02, 1, 0.92], f: (x, y) => (x > 0 && [-3, 0, 3].some((q) => Math.abs(y - q) < 1) ? ',' : x <= 0 && Math.abs(y) < 1.2 ? ',' : '.'), more: [['bench', -9, 5], ['pine_a', 9.4, -6], ['pine_a', -9.4, -6]] });
