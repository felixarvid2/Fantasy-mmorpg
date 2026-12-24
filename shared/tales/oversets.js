// Places for the tales beyond the edge of the map, each of them made for one scene.
import { isle, room, strip } from '../craft/sets.js';
const HUSH = [0.92, 0.92, 1.0], NIGHT = [0.56, 0.58, 0.92];
strip('o_queue', 'The Queue', 19, 5, 'skygrass', 'path', { sea: 'void', deco: 'll_lamp ll_heap flower_c', p: 0.3, ambient: [0.86, 0.72, 0.86], air: 'motes', f: (x, y) => (Math.abs(y) < 2 ? ',' : '.') });
room('o_party', 'A Hired Hall, at Three O\'Clock', 19, 13, 'partygrass', 'gingham', 'd', { deco: 'lo_ball2 lo_drift', p: 0.35, ambient: [1.04, 0.94, 0.96], air: 'petals' });
strip('o_sea', 'The Sea, Between Two Seconds', 20, 6, 'nightglass', 'glassrime', { sea: 'void', deco: 'ng_wave ng_wave2 ng_buoy', p: 0.35, ambient: NIGHT, air: 'stars', f: (x, y) => ((x + 40) % 5 === 0 ? ',' : '.') });
room('o_court', 'The Court of Common Sense', 17, 13, 'hushf', 'chalkf', 'b', { deco: 'hu_frame hu_block hu_sign', p: 0.4, ambient: HUSH, air: 'motes' });
isle('o_mouth', 'Open Wide', 11, 9, 'carpet', 'runner', { sea: 'void', dim: true, ambient: [0.94, 0.62, 0.68], air: 'motes', f: (x, y) => (Math.abs(x) < 0.2 ? ',' : '.') });
isle('o_bed', 'The Last Bedroom', 11, 10, 'boards', 'carpet', { sea: 'void', dim: true, deco: 'lo_candle2 hu_block fu_books', p: 0.3, ambient: [0.5, 0.48, 0.8], air: 'stars', f: (x, y) => (x * x + y * y < 0.3 ? ',' : '.') });
isle('o_never', 'One Minute To', 13, 11, 'nightglass', 'glassrime', { sea: 'void', dim: true, deco: 'lo_candle ll_heap hu_door2', p: 0.3, ambient: [0.62, 0.56, 0.9], air: 'stars', f: (x, y) => (Math.abs(x * x + y * y - 0.55) < 0.08 || x * x + y * y < 0.03 ? ',' : '.') });
strip('o_day', 'The Day After That', 20, 6, 'skygrass', 'path', { sea: 'clouds', deco: 'blossom_a flower_c flower_r bush_a', p: 0.4, ambient: [1.12, 1.0, 0.92], air: 'petals', f: (x, y) => (Math.abs(y) < 2 ? ',' : '.') });
// ---- the four that are only there because they are there
room('o_magic', 'The Umberto Theatre, Seats Four', 17, 12, 'boards', 'carpet', 'd', { deco: 'lo_ball2 fu_lamp', p: 0.4, ambient: [0.92, 0.72, 0.84], air: 'motes' });
strip('o_stairs', 'A Flight of Stairs, to Be Imagined', 20, 5, 'hushf', 'chalkf', { sea: 'void', deco: 'hu_tree hu_block hu_sign hu_frame', p: 0.3, ambient: HUSH, air: 'motes', f: (x, y) => ((x + 40) % 2 && Math.abs(y) < 3 ? ',' : '.') });
strip('o_supper', 'Round the Point', 20, 6, 'nightglass', 'glassrime', { sea: 'void', deco: 'ng_wave2 ng_bottle ng_buoy', p: 0.25, ambient: [0.7, 0.62, 0.84], air: 'stars' });
room('o_phone', 'The Exchange, Night Shift', 17, 12, 'boards', 'carpet', 'a', { deco: 'fu_lamp ll_cal ex_shelf', p: 0.4, ambient: [0.8, 0.7, 0.78], air: 'motes' });
