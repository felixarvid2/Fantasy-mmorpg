// The Pell house, from one end to the other, with a wall through the middle of it.
import { strip } from '../craft/sets.js';
strip('lw_house', 'The Pell House', 20, 5, 'boards', 'carpet', { sea: 'void', ambient: [1.02, 0.95, 0.88], air: 'motes', f: (x, y) => (Math.abs(y) < 1 ? ',' : '.'), more: [['fu_books', -14, -4.4], ['lw_toast', -17, -4.2], ['fu_plant', -9, -4.4], ['lw_bath', -4, -4], ['lw_bed', 4, -4], ['fu_books', 9, -4.4], ['fu_plant', 14, -4.4], ['fu_lamp', 17, -4.2]] });
