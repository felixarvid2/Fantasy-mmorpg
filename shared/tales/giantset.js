// Three backs, long enough to walk on. Nobody down there knows that they are backs.
import { room, strip } from '../craft/sets.js';
const back = (w, h, neck) => (x, y) => { const e = h - (x < -w + 4 ? Math.ceil((-w + 4 - x) / 1.6) : 0) - (x > w - neck ? 2 : 0); return Math.abs(y) > e + (Math.sin(x * 1.7) > 0.4 ? 0 : -0) ? ' ' : Math.abs(y + Math.round(Math.sin(x / 4) * 1.4)) < 1 ? ',' : '.'; };
strip('gi_hill', 'A Hill, on Its Way', 27, 6, 'meadow', 'moss', { sea: 'clouds', deco: 'fern bush_a flower_c rock_a', p: 0.3, ambient: [1.02, 0.98, 0.94], air: 'pollen', f: back(27, 6, 6) });
strip('gi_sea', 'The Cape That Was Not There', 27, 6, 'reef', 'wetsand', { sea: 'sea', deco: 'coral_a shells rock_s coral_b', p: 0.3, ambient: [0.56, 0.62, 0.96], air: 'motes', f: back(27, 6, 6) });
strip('gi_old', 'The Eldest', 27, 6, 'snow', 'marble', { sea: 'clouds', deco: 'rock_i dead', p: 0.25, ambient: [1.0, 0.86, 0.86], air: 'snow', f: back(27, 6, 6) });

// the far end of Candle Street, for the watch in minute.js
strip('rmin', 'Candle Street, the Far End', 19, 6, 'cobble', 'path', { sea: 'void', ambient: [0.84, 0.82, 1.04], air: 'motes', more: [[-17, -6, 'gl_lamp'], [-11, -6, 'planter'], [-4, -6, 'gl_lamp'], [3, -6, 'barrel'], [11, -6, 'gl_lamp'], [17, -6, 'planter'], [-14, 6, 'planter'], [4, 6, 'gl_lamp'], [12, 6, 'barrel']].map(([a, b, k]) => [k, a, b]) });

// the Long Square, at noon, for the gentleman in noon.js
strip('noon', 'The Long Square, at Noon', 27, 6, 'marble', 'path', { sea: 'water', ambient: [1.14, 1.08, 0.94], air: 'pollen', more: [[-24, -5, 'planter'], [-13, -6, 'gl_lamp'], [-4, -6, 'planter'], [3, 6, 'planter'], [12, -6, 'gl_lamp'], [17, 6, 'planter'], [-18, 6, 'barrel'], [-7, 6, 'gl_lamp'], [25, -4, 'planter'], [25, 4, 'planter']].map(([a, b, k]) => [k, a, b]) });

// the studio at the paper, for photo.js
room('photo', 'The Studio at the Paper', 17, 13, 'boards', 'carpet', 'b', { deco: 'fu_books planter gl_candle', p: 0.4, ambient: [1.02, 0.96, 0.9], air: 'motes' });
