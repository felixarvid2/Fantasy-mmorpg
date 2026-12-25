// Three backs, long enough to walk on. Nobody down there knows that they are backs.
import { strip } from '../craft/sets.js';
const back = (w, h, neck) => (x, y) => { const e = h - (x < -w + 4 ? Math.ceil((-w + 4 - x) / 1.6) : 0) - (x > w - neck ? 2 : 0); return Math.abs(y) > e + (Math.sin(x * 1.7) > 0.4 ? 0 : -0) ? ' ' : Math.abs(y + Math.round(Math.sin(x / 4) * 1.4)) < 1 ? ',' : '.'; };
strip('gi_hill', 'A Hill, on Its Way', 27, 6, 'meadow', 'moss', { sea: 'clouds', deco: 'fern bush_a flower_c rock_a', p: 0.3, ambient: [1.02, 0.98, 0.94], air: 'pollen', f: back(27, 6, 6) });
strip('gi_sea', 'The Cape That Was Not There', 27, 6, 'reef', 'wetsand', { sea: 'sea', deco: 'coral_a shells rock_s coral_b', p: 0.3, ambient: [0.56, 0.62, 0.96], air: 'motes', f: back(27, 6, 6) });
strip('gi_old', 'The Eldest', 27, 6, 'snow', 'marble', { sea: 'clouds', deco: 'rock_i dead', p: 0.25, ambient: [1.0, 0.86, 0.86], air: 'snow', f: back(27, 6, 6) });
