// Five more errands: a hill with ten beds, a floor that has not been painted, the inside of a knitting basket, a frozen lake with a concert on it, and the same eleven seconds three times over.
import { isle, room, strip } from '../craft/sets.js';
isle('fm_beds', 'The Hill of the Sleepers', 13, 11, 'snow', 'path', { sea: 'void', deco: 'pine_a yl_pine', p: 0.3, dim: true, ambient: [0.7, 0.76, 1.02], air: 'snow', f: (x, y) => (Math.hypot(x, y) < 0.3 ? ',' : '.') });
room('fm_floor', 'The Ballroom, before the Ball', 25, 21, 'boards', 'carpet', 'd', { deco: 'fu_plant fu_lamp', p: 0.3, ambient: [1.02, 0.98, 0.94], air: 'motes' });
isle('fm_sky', 'The Bottom of the Basket', 12, 11, 'nightglass', 'nightglass', { sea: 'void', dim: true, ambient: [0.62, 0.6, 0.92], air: 'stars', f: () => '.' });
strip('fm_lake', 'The Lake, with Chairs', 11, 9, 'glassrime', 'snow', { sea: 'void', ambient: [0.92, 0.98, 1.08], air: 'snow', f: (x, y) => (Math.abs(x) > 8.4 || Math.abs(y) > 6.4 ? ',' : '.') });
strip('fm_three', 'Eleven Seconds', 15, 6, 'hushf', 'mosaic', { sea: 'void', ambient: [0.84, 0.82, 0.94], air: 'motes', f: (x, y) => (Math.abs(y) < 1 ? ',' : '.') });
