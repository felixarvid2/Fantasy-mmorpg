// Eight small errands: a street that must not wake, a city that drips, a table for a world, a garden with somebody shy in it, a home for retired monsters, two afternoons, a very long red bar, and a room full of sounds.
import { isle, room, strip } from '../craft/sets.js';
const hash = (i, j) => { const v = Math.sin(i * 12.9898 + j * 78.233) * 43758.5453; return v - Math.floor(v); };
strip('er_shelf', 'Whisper Street', 17, 5, 'snow', 'path', { sea: 'void', deco: 'pine_a yl_pine fence_x', p: 0.35, ambient: [0.86, 0.9, 1.08], air: 'snow', more: [['se_shelf', -10, -4.6], ['se_shelf', -3, -4.8], ['se_shelf', 4, -4.6], ['se_shelf', 11, -4.8]] });
isle('er_pipes', 'Where It All Joins Up', 11, 9, 'deckrust', 'flag', { sea: 'void', dim: true, deco: 'barrel crate dg_i_jar', p: 0.35, ambient: [0.62, 0.66, 0.84], air: 'motes', f: (x, y) => (x * x + y * y < 0.5 ? ',' : '.') });
isle('er_level', 'The Table in the Middle of the Flats', 10, 9, 'saltpan', 'boards', { sea: 'void', ambient: [1.04, 1.0, 0.98], air: 'motes', f: (x, y) => (x * x + y * y < 0.55 ? ',' : '.') });
strip('er_shy', 'The Long Garden', 18, 8, 'meadow', 'path', { sea: 'void', deco: 'bush_a fern planter flower_v', p: 0.5, ambient: [0.98, 1.0, 0.94], air: 'fireflies', f: (x, y) => { const m = Math.round(3 * Math.sin(x / 4)); return Math.abs(y - m) < 2 ? ',' : '.'; } });
room('er_home', 'The Day Room', 21, 15, 'tilework', 'carpet', 'd', { deco: 'fu_plant fu_books fu_lamp', p: 0.5, ambient: [1.0, 0.92, 0.9], air: 'motes' });
strip('er_three', 'Three O\'Clock', 12, 6, 'plaza', 'mosaic', { sea: 'void', ambient: [1.0, 0.94, 0.86], air: 'petals', f: (x, y) => ((x + 60) % 4 === 0 || (y + 62) % 4 === 0 ? ',' : '.') });
strip('er_bar', 'Ten Thousand out of Ten Thousand', 17, 3, 'nightglass', 'glassrime', { sea: 'void', ambient: [0.66, 0.62, 0.92], air: 'stars', f: (x, y) => (Math.abs(y) > 2 ? ',' : '.') });
isle('er_voice', 'The Lost Property of the Ear', 10, 9, 'hushf', 'hushf', { sea: 'void', dim: true, ambient: [0.6, 0.6, 0.74], air: 'motes', f: (x, y, i, j) => (hash(i, j) < 0.2 ? ',' : '.') });
