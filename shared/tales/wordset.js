// A long corridor of a street where everything does what it says on the signs.
import { strip } from '../craft/sets.js';
strip('sw_coat', 'The Sleeve of the North', 21, 6, 'snow', 'ice', { sea: 'clouds', ambient: [0.84, 0.92, 1.08], air: 'snow', f: (x, y) => (Math.abs(x * 0.2 % 3) < 0.4 && Math.abs(y) < 4 ? ',' : '.'), more: [['pine_a', -19, -5], ['yl_snowman', -17.4, 5]] });
strip('wd_street', 'The Street That Says So', 25, 4, 'cobble', 'path', { sea: 'clouds', ambient: [0.98, 0.94, 1], air: 'motes', f: (x, y) => (Math.abs(y) < 2 ? ',' : '.'), more: [['fu_books', -24, -3.6], ['fu_books', -22.6, -3.6], ['planter', -17, -3.8], ['lamp', -6, -3.8], ['planter', 2.4, 3.8], ['lamp', 18.4, -3.8], ['bench', 21, -3.6], ['planter', -4, 3.8]] });
