// Eight places for eight errands: a dark nave, three jars, a floor with two colours, a dry bed, a pair of scales, an island on a nail, a page, and a great deal of nothing.
import { isle, strip } from '../craft/sets.js';
strip('rg_nave', 'Under the Choir', 15, 6, 'keepstone', 'mosaic', { sea: 'void', dim: 0.6, ambient: [0.44, 0.56, 0.86], more: [...[-12, -7, 7, 12].flatMap((x) => [['pew', x, -5.2], ['pew', x, 5.2]]), ['brazier_v', -14.4, -3], ['brazier_v', 14.4, -3], ['kelp', -3, -5.4], ['kelp_b', 2, 5.4]] });
isle('rg_jars', 'Behind the Third Stalagmite', 8, 7, 'cave', 'moss', { sea: 'void', dim: 0.4, ambient: [0.5, 0.7, 0.9], more: [['stalag', -6, -4], ['stalag_g', 6, -3.6], ['shroom_b', -6.4, 2.4], ['shroom_a', 6.4, 3]] });
strip('rg_plates', 'Magnet Storage, Deck Nine', 11, 6, 'deck', 'deckrust', { sea: 'void', ambient: [0.7, 0.8, 0.96], more: [['crate', -10.4, -5], ['barrel', -9.4, -5.2], ['console', 10, -5], ['crate', 10.4, 4.8], ['lamp', -10.6, 4.6], ['lamp', 10.6, -2.6]] });
isle('rg_bed', 'The Dry Bed', 11, 9, 'dirt', 'litter', { sea: 'void', ambient: [1.04, 0.98, 0.8], more: [['tree_a', -8, -5], ['vd_tree', 8, -5], ['reed', -9, 3.4], ['tree_a', 8.6, 4]] });
isle('rg_scales', 'The Room of Small Differences', 10, 8, 'marble', 'tilework', { sea: 'void', ambient: [0.98, 0.86, 0.7], more: [['brazier', -7, -4.6], ['brazier', 7, -4.6], ['statue', 0, -6.6], ['rack', -8.4, 1], ['gears', 8.4, 1]] });
isle('rg_nail', 'The Island on One Nail', 9, 9, 'skygrass', 'skystone', { sea: 'clouds', ambient: [1.04, 1.02, 1] });
strip('rg_page', 'Page Sixty-One', 12, 7, 'page', 'inked', { f: () => '.', sea: 'void', ambient: [1.02, 1, 0.96], more: [['ik_stack', -11, -6], ['ik_ball', 11, -6], ['ik_well', -11, 5.6], ['ik_tree', 11, 5.4], ['ik_ball', 6, -6.4]] });
isle('rg_void', 'A Great Deal of Nothing', 14, 11, 'voidf', 'crystalf', { sea: 'void', ambient: [0.62, 0.64, 1], air: 'dust' });
