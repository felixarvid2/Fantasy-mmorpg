// Places for the weapons that talk: each of them made for one scene.
import { TALL, corner, isDoor, isWall, roomAt, wide } from '../burglars.js';
import { isle, room, strip } from '../craft/sets.js';
const NIGHT = [0.56, 0.58, 0.92], DUSK = [1.02, 0.78, 0.7];
room('lostprop', 'Lost Property', 17, 12, 'boards', 'carpet', 'a', { deco: 'ex_shelf fu_books barrel ex_heap', p: 0.6, ambient: [0.9, 0.78, 0.68], air: 'motes' });
strip('tkgate', 'A Road, and a Gate', 16, 6, 'snow', 'path', { sea: 'void', deco: 'pine_a rock_i dead', p: 0.4, ambient: DUSK, air: 'motes' });
room('tklecture', 'Lecture Hall Four', 18, 13, 'marble', 'carpet', 'b', { deco: 'fu_books st_lectern pillar gl_candle', p: 0.5, ambient: [0.8, 0.78, 0.96], air: 'motes' });
isle('tkhill', 'The Hill Where It Went Up', 12, 9, 'skygrass', 'meadow', { deco: 'flower_c flower_r rock_b', p: 0.35, ambient: [1.0, 0.96, 0.98], air: 'pollen', f: (x, y) => (x * x + y * y < 0.2 ? ',' : '.') });
room('tkbreakfast', 'A Dining Room, Just as It Was', 16, 12, 'boards', 'carpet', 'd', { deco: 'fu_books planter gl_candle', p: 0.5, ambient: [0.94, 0.84, 0.78], air: 'motes' });
strip('tkstreet', 'Candle Street, at Two in the Morning', 17, 6, 'cobble', 'path', { sea: 'void', deco: 'gl_lamp planter barrel', p: 0.35, ambient: NIGHT, air: 'motes' });
strip('tkworks', 'Outside the Works, Year Forty', 17, 6, 'basaltc', 'deckrust', { sea: 'void', deco: 'barrel crate brazier', p: 0.35, ambient: [0.92, 0.8, 0.74], air: 'embers' });
room('tkstage', 'The Grand, from the Stage', 18, 13, 'boards', 'carpet', 'a', { deco: 'gl_candle fu_plant tw_curtain', p: 0.4, ambient: [0.7, 0.6, 0.72], air: 'motes' });
isle('tkfield', 'The Top Field', 14, 10, 'meadow', 'field', { deco: 'flower_c bush_a gl_hay fence', p: 0.35, ambient: DUSK, air: 'pollen', f: (x, y) => (x > 0.35 ? ',' : '.') });
strip('tknoon', 'The Street Where It Did Not Happen', 16, 5, 'redsand', 'path', { sea: 'void', deco: 'barrel cp_cactus crate', p: 0.3, ambient: [1.12, 1.0, 0.82], air: 'sand', f: (x, y) => (Math.abs(y) < 2 ? ',' : '.') });
isle('tkmargin', 'Between Page 300 and Page 303', 13, 10, 'page', 'inked', { sea: 'void', deco: 'ik_type0 ik_type1 ik_ball ik_pencil2', p: 0.35, ambient: [1.0, 0.96, 0.92], air: 'motes', f: (x, y) => (Math.abs(x) < 0.12 ? ',' : '.') });
isle('tkfair', 'The Lost Children\'s Tent, at the Fair', 12, 9, 'meadow', 'path', { deco: 'tent yl_gift gl_lamp planter', p: 0.4, ambient: DUSK, air: 'petals', f: (x, y) => (Math.abs(y) < 0.1 ? ',' : '.') });
isle('tktree', 'The Tree on the Common', 12, 10, 'meadow', 'moss', { deco: 'flower_c flower_r fern bush_b', p: 0.35, ambient: [1.0, 0.98, 0.94], air: 'pollen', f: (x, y) => (x * x + (y + 0.3) * (y + 0.3) < 0.12 ? ',' : '.') });
// and three for the Rumpus League
strip('rpquay', 'Behind the Fish Market', 16, 7, 'boards', 'sand', { sea: 'water', deco: 'barrel crate planter', p: 0.35, ambient: [1.02, 0.98, 0.94], air: 'motes', f: (x, y) => (x * x * 0.3 + y * y < 9 ? ',' : '.') });
room('rpbarn', 'The Barn, with a Bed Sheet across It', 18, 13, 'boards', 'sand', 'a', { deco: 'gl_hay barrel fence', p: 0.45, ambient: [0.98, 0.86, 0.72], air: 'pollen' });
isle('rproof', 'The Roof, at Night', 13, 10, 'basaltc', 'cobble', { sea: 'clouds', deco: 'planter gl_lamp crate', p: 0.4, ambient: [0.92, 0.84, 1.02], air: 'motes', f: (x, y) => (x * x + y * y < 0.24 ? ',' : '.') });

// ---- the Small Hours: a back kitchen with tiles, a counter down the middle and seven tables
room('nk', 'The Small Hours', 21, 17, 'boards', 'gingham', 'a', { ambient: [1.0, 0.88, 0.76], air: 'motes', deco: '', f: (i, j) => (j < 8 ? 'k' : i > 2 && j > 9 ? ',' : '.'), key: { k: ['', 'tilework'] } });
strip('nkwood', 'The Path Through the Woods, at Night', 20, 6, 'moss', 'path', { sea: 'void', deco: 'pine_a pine_b fern bush_a u_stump tree_a', p: 0.6, ambient: [0.62, 0.66, 1.0], air: 'fireflies', f: (x, y) => (Math.abs(y - Math.sin(x * 0.35) * 0.9) < 1.6 || Math.hypot(x - 15, y) < 3.8 ? ',' : '.') });

// ---- the Museum of Nearly Everything, by night, in three sizes. The rules know where the walls are
for (const n of [2, 3, 4]) room(`hb${n}`, 'The Museum of Nearly Everything', wide(n), TALL, 'marble', 'carpet', 'b', { deco: '', ambient: [0.66, 0.66, 0.96], air: 'motes', f: (i, j) => { if (isWall(n, i, j)) return j < 6 && i % 16 === 15 ? 'v' : 'w'; const r = roomAt(n, i, j); if (r === 'c' || isDoor(n, i, j)) return j === 8 ? ',' : '.'; const [a, b] = corner(n, r), x = i - a, y = j - b; return x > 0 && y > 0 && x < 6 && y < 5 ? (r % 3 === 0 ? ',' : r % 3 === 1 ? 'm' : 'p') : '.'; }, key: { w: ['hb_wall', 'marble'], v: ['hb_wall2', 'marble'], m: ['', 'mosaic'], p: ['', 'boards'] } });
room('hbgala', 'The Great Hall, at Noon', 17, 14, 'marble', 'carpet', 'b', { deco: '', ambient: [1.04, 1, 0.94], air: 'motes', f: (i, j) => (i > 6 && i < 10 ? ',' : j < 3 ? 'm' : '.'), key: { m: ['', 'mosaic'] } });

// ---- the Practice Yard. The grass has given up, in the middle
isle('yard', 'The Practice Yard', 12, 10, 'meadow', 'dirt', { sea: 'void', deco: 'gl_hay fence barrel bush_a', p: 0.3, ambient: [1.05, 1, 0.9], air: 'pollen', f: (x, y) => (x * x + y * y < 0.6 ? ',' : '.') });

// ---- the slope between Upper Street and Lower Street
isle('snow', 'Between the Streets', 13, 10, 'snow', 'path', { sea: 'void', deco: 'yl_pine yl_pine2 yl_gift yl_snowman2 lamp', p: 0.3, ambient: [0.96, 1, 1.12], air: 'snow', f: (x, y) => (Math.abs(x) > 0.66 ? ',' : '.') });
