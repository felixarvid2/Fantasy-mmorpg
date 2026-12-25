// The rooms of the Sunday House, and how they lie on the map. Rooms are written as in duo.js. BOOK is the drawer full of rooms that he drew and never built: see tools/duo-rooms.js.
import { plan } from '../plans.js';
import { BOOK } from './book.js';
export { BOOK };
export const HOUSE = [
  { n: 'The First Sunday', by: 'O. and Dad: 2 turns', t: 2, hint: 'You are two in there. When one of you stands on the plate, the door opens for the other one.', map: ['###########', '#...#.....#', '#.L.1...a.#', '#...#.....#', '#####..l..#', '#.........#', '#..xx.....#', '###########'] },
  { n: 'After You', by: 'O. and Dad: 2 turns. Dad bowed', t: 2, hint: 'Each of you holds the door open for the other one. Whoever is in the next room can hold the one after that.', map: ['#############', '#..#.....#..#', '#L.1.a.b.2.c#', '#..#..l..#..#', '######3###..#', '#...........#', '#....xx.....#', '#############'] },
  { n: 'The Front Door', by: 'O. painted this one', t: 3, hint: 'The little door in the wall is a mouse hole. The big one will not fit, however politely he asks.', map: ['###########', '#....#....#', '#.L..#..a.#', '#....m....#', '#.l..#....#', '###1###2###', '#.........#', '#.b...xx..#', '###########'] },
  { n: 'Too Light', by: 'O. jumped on it for an hour', t: 3, hint: 'The big square plate with rivets does not notice the small one at all. It wants somebody heavy.', map: ['###########', '#.L..#....#', '#....m....#', '#.lA.#....#', '###2###1###', '#.........#', '#.b...xx..#', '###########'] },
  { n: 'Over You Go', by: '1100 throws. Mum counted', t: 4, hint: 'Stand next to the small one, in line, and throw. They fly three tiles, over anything that is not a wall.', map: ['###########', '#...~~....#', '#.L.~~..a.#', '#.l.~~....#', '#...~~....#', '##1#####2##', '#.........#', '#.b..xx...#', '###########'] },
  { n: 'The Railing', by: 'O. and Dad: 5 turns, and a plaster', t: 4, hint: 'Nobody can walk through a railing. But it is not very high, if somebody throws you.', map: ['#########', '#L..#...#', '#...#xx.#', '#l.=....#', '#..2....#', '#.#b....#', '#########'] },
  { n: 'The Good Rug', by: 'O. and Dad: 4 turns. Read as they went', t: 4, hint: 'He has washed the floor, and put newspaper down. The big one is not to walk on it with those shoes. The small one weighs nothing.', map: ['############', '#....:::::##', '#.L..::a::##', '#....:::::##', '#.l..:::::##', '###1####:###', '#...#x.::::#', '#...2x.::b:#', '#...#..::::#', '############'] },
  { n: 'One In, One Out', by: 'O. and Dad: 4 turns, after a quarrel', t: 4, hint: 'The iron doors are the wrong way round: they shut when somebody stands on the plate. So go in first, and let go of it afterwards.', map: ['#############', '#.....#.....#', '#.L.a.4...l.#', '#.....#.....#', '##1######2###', '#....#......#', '#.b..3..xx..#', '#....#....c.#', '#############'] },
  { n: 'O.', by: 'O. and Dad: 2 turns, and a splinter', t: 2, hint: 'A block stays where one has put it. That is more than one can say for people. The big one pushes; it does not come back.', map: ['#############', '#....#......#', '#.L..#..B...#', '#..O.1......#', '#....#......#', '#.a..###2####', '#....#......#', '#.l..m..xx..#', '#############'] },
  { n: 'The Floor He Forgot', by: 'O. and Dad: 2 turns. He had NOT forgotten it', t: 2, hint: 'Push a block over the edge, and it turns into floor. He was very proud of that.', map: ['###########', '#...~.....#', '#.L.~.....#', '#.O.~..A..#', '#...~.....#', '#.l.###1###', '#...#.....#', '#...2.b.xx#', '###########'] },
  { n: 'The Inspector', by: 'O. never got caught. Not once', t: 2, hint: 'The tin cat looks straight in front of it, and it only minds the small one. If the big one stands in the way, it does not see anything at all.', map: ['###########', '#..l......#', '####m######', '#.........#', '#>........#', '#.........#', '#.L....xx.#', '###########'] },
  { n: 'Hide Behind Something', by: 'O. and Dad: 3 turns', t: 3, hint: 'There and back again. The big one will not be there to hide behind on the way back. But a block has got all the time in the world.', map: ['###########', '#.....#...#', '#.l.L.1.x.#', '#..O..m.x.#', '#.....#...#', '#>....#...#', '####m######', '#........a#', '###########'] },
  { n: 'After Supper', by: 'O. and Dad: 6 turns. Up far too late', t: 6, hint: 'This is where one begins to need all of it. Which door has to be open last? Start with that one, and go backwards.', map: ['########', '#.#2xx.#', '#L#....#', '#2bO>..#', '##..#..#', '#..l.#.#', '########'] },
  { n: 'Two Inspectors', by: 'O. and Dad: 7 turns. Mum: 6, or so she says', t: 7, hint: 'He bought another cat. Nobody could stop him. Look at what each of them can see before you move at all.', map: ['###########', '#.<l.O.A..#', '#..L<.#...#', '#....1#.#.#', '#x.....#..#', '#x....#...#', '###########'] },
  { n: 'Next Sunday', by: 'Nobody has played this one', t: 9, hint: 'He never told me how this one goes. He said nearly all of it... There was something about letting the block wait.', map: ['###########', '#....#....#', '#.....#..l#', '###...#...#', '#..#...#3.#', '#..#.##..##', '#cOxx6.#6.#', '#L#.>6....#', '###########'] },
];
export const LAST = HOUSE.length - 1;

// ---- where they lie: the story in one house, the drawer in another, every room by itself
const STEP = 28, COLS = 4, WIDE = 8, EDGE = 10;
const solid = (c) => c === '#';
export function lay(id, list, cols, o) {
  const rows = Math.ceil(list.length / cols), W = cols * STEP, H = rows * STEP, G = Array.from({ length: H }, () => Array(W).fill(' '));
  list.forEach((map, k) => { const ox = 2 + (k % cols) * STEP, oy = 2 + ((k / cols) | 0) * STEP, w = map[0].length, h = map.length; map.forEach((row, y) => [...row].forEach((c, x) => {
    let q = c === '~' ? ' ' : (x + y) % 2 ? ',' : '.'; if (solid(c)) { const rim = !x || !y || x === w - 1 || y === h - 1; if (!rim) q = 'abcd'[(x * 5 + y * 3 + k) % 4]; else { const back = !x || !y, front = x === w - 1 || y === h - 1; q = back && front ? 'M' : back ? 'WXYZ'[(x * 7 + y * 5 + k) % 4] : 'w'; } } G[oy + y][ox + x] = q;
  })); });
  const f = o.floor, t = o.theme; plan(id, { name: o.name, sea: 'void', base: f, patch: o.alt, plan: G.map((r) => r.join('')), size: 2 * EDGE + Math.max(W, H), apart: 1, spawn: [EDGE + 5, EDGE + 5], ambient: o.amb, air: 'motes', dim: true, music: 'sunday', key: { W: [`v${t}_wall`, f, 0], X: [`v${t}_wall`, f, 0], Y: [`v${t}_wall2`, f, 0], Z: [`v${t}_wall3`, f, 0], w: [`v${t}_low`, f, 0], M: [`v${t}_mid`, f, 0], a: ['vdbrick0', f, 0], b: ['vdbrick1', f, 0], c: ['vdbrick2', f, 0], d: ['vdbrick3', f, 0] } });
}
lay('sunday', HOUSE.map((r) => r.map), COLS, { name: 'The Sunday House', floor: 'boards', alt: 'carpet', theme: 2, amb: [0.86, 0.78, 0.66] });
lay('sundays', BOOK, WIDE, { name: 'The Drawer', floor: 'boards', alt: 'carpet', theme: 4, amb: [0.72, 0.74, 0.8] });
// a room that somebody has drawn: a map of the same size as the empty one, made when it is wanted (see envelope.js)
export const PAPER = { name: 'The Back of an Envelope', floor: 'boards', alt: 'carpet', theme: 1, amb: [0.8, 0.76, 0.72] }; lay('envelope', [['#######', '#.....#', '#.L...#', '#.l.xx#', '#.....#', '#######']], 1, PAPER);
export const place = (k) => { if (k >= 1000) return [EDGE + 2, EDGE + 2]; const c = k >= 100 ? WIDE : COLS, i = k >= 100 ? k - 100 : k; return [EDGE + 2 + (i % c) * STEP, EDGE + 2 + ((i / c) | 0) * STEP]; };
