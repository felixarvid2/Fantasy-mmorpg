// Presents Under the Ground: five small worlds that somebody built for a child. Every room is drawn by hand, one character a tile.
//   # wall   . , floor   ~ nothing at all   ^ > v < doors   P plate   B wooden block   M tin block   T lamp   t lamp that is always lit
//   L lever   X switch   r b bars, red and blue   A iron ring   1 2 3 4 a light that shines east, south, west, north   R what wants the light
//   / \ mirrors that turn   7 8 mirrors that do not   O o boards that come and go   G a board one has to light up to see   K k saws, along and across
//   C present   H present that turns up when the room is done   e somebody who lives here   S D furniture   N a note   Y looking glass   F the last present
import { plan } from '../plans.js';
export const STEP = 40, SIDE = { '^': [0, -1, 'v'], '>': [1, 0, '<'], v: [0, 1, '^'], '<': [-1, 0, '>'] };
export const TOOLS = { lamp: { n: 'The Night-Light', s: 'Lights lamps. Shows boards that are there after all.' }, magnet: { n: 'The Strong Hand', s: 'Pulls tin blocks to you, and you to iron rings.' }, mirror: { n: 'The Hand Mirror', s: 'Stands where you put it, and turns the light round a corner.' }, watch: { n: 'The Late Watch', s: 'Holds everything still for five seconds.' } };
export const VAULTS = {
  dark: {
    name: 'The Dark', n: 1, theme: 1, floor: 'boards', alt: 'carpet', start: 'a', tool: 'lamp', boss: 'coatstand', amb: [0.5, 0.47, 0.62], foes: ['windmouse'],
    rooms: {
      a: { at: [1, 2], map: ['#####^#####', '#.........#', '#.S.....S.#', '#....P....#', '<.........>', '#...B.....#', '#.........#', '#....N....#', '###########'], doors: { '^': 'shut', '>': 'key' },
        note: 'For O., seven years old. You said that there was something under the stairs. Go and see. Everything in here is afraid of YOU. Dad',
        hints: ['There is a plate on the floor. It wants something heavy.', 'You can push the wooden block. Stand on the side that you want to push from.', 'Push it one step to the right as seen from the note, and then away from the note, until it lies on the plate.'] },
      b: { at: [0, 2], map: ['####^####', '#.......#', '#..e....#', '#.....e.#', '#...H...>', '#..e....#', '#.......#', '#########'], clear: 1, doors: { '^': 'shut' }, H: 'key', hints: ['Somebody lives here. They would rather that you did not.', 'When they have gone, the door opens.'] },
      d: { at: [0, 1], dark: 1, map: ['##########', '#..#.....#', '#..#.##..#', '#....#...#', '#.##.#.#.>', '#..#...#.#', '#.t#.###C#', '####v#####'], C: ['tool'], hints: ['Yes. It is dark. Your feet know where the floor is, even if you do not.', 'Walk along the walls. There is something wrapped up in the far corner.'] },
      c: { at: [1, 1], dark: 1, map: ['######^######', '#..T.....T..#', '#...........#', '#~~~~~G~~~~~#', '#~~~~~GGG~~~#', '#~~~~~~~G~~~#', '<...........>', '#.....H.....#', '#..T.....T..#', '#...........#', '######v######'], doors: { '^': 'big', '>': 'key' }, H: 'key', hints: ['Four lamps. All of them want to be lit.', 'Hold up the Night-Light near the hole. It is not a hole everywhere.', 'The boards begin a little to the right of the middle, turn left, and end straight in front of the big door.'] },
      e: { at: [2, 1], time: 13, map: ['#############', '#T..#...#..T#', '#...#...#...#', '#...B...B...#', '<...#.H.#...#', '#...#...#...#', '#...#...#..T#', '#####...#####', '    #...#    ', '    #.T.#    ', '    #####    '], H: 'big', hints: ['These lamps go out by themselves.', 'Clear the way first: push both blocks right through, so that you can run.', 'Then begin at one end, and light all four without stopping.'] },
      h: { at: [2, 2], dark: 1, map: ['#########', '#.C~~~~~#', '#..G~GGG#', '#~~GGG~G#', '#~~~~~~G#', '<......G#', '#...N...#', '#########'], C: ['heart'], note: 'If you found this one, then you were not afraid. Turn the key once, O., and you will be a little stronger every time. Dad', hints: ['One of those holes is not a hole.', 'Walk along the far wall with the light on.'] },
      f: { at: [1, 0], arena: 1, map: ['###############', '#.............#', '#..T.......T..#', '#.............#', '#.............#', '#.............>', '#.T.........T.#', '#.............#', '#.............#', '#..T.......T..#', '#.............#', '#######v#######'], doors: { '>': 'shut' }, hints: ['It is only big in the dark.', 'Light a lamp close to it. Then hit it.'] },
      g: { at: [2, 0], end: 1, map: ['#########', '#.......#', '#.D...D.#', '#...F...#', '#.......#', '<.......#', '#.......#', '#########'] },
    },
    way: ['a', 'push 5 3', '<', 'b', 'kill', 'open H', '^', 'd', 'open C', 'v', 'b', '>', 'a', '^', 'c', 'light', 'open H', '>', 'e', 'shove 4 3 e 2', 'shove 8 3 e 2', 'light', 'open H', '<', 'c', '^', 'f', 'boss', '>', 'g', 'end'],
  },
  strong: {
    name: 'The Strong', n: 2, theme: 2, floor: 'gingham', alt: 'chrome', start: 'a', tool: 'magnet', boss: 'strongman', amb: [0.84, 0.76, 0.74], foes: ['tinsoldier', 'windmouse'],
    rooms: {
      a: { at: [1, 2], map: ['######^######', '#........~..#', '#....~~~.~..#', '#....~P~.~..#', '#....~~~.~..#', '#........~..#', '#..B..B..~..>', '#........~.A#', '#........~..#', '#.....N..~..#', '#############'], doors: { '^': 'shut' },
        note: 'For O., eight years old. You wanted to be strong, so that you could carry me up the stairs when I was tired. Here is something to practise on. Dad',
        hints: ['What falls into the hole becomes floor.', 'One block for the hole, and one for the plate.', 'Push the nearest block straight away from you into the hole. Then take the other one the same way.'] },
      h: { at: [2, 2], map: ['#########', '#AC~~~~~#', '#..~~~~~#', '#~~~~~~~#', '#~~~~~~~#', '#.......#', '<..e..e.#', '#....e..#', '#########'], C: ['heart'], hints: ['There is a ring on the wall. You need a strong hand.', 'Stand in line with the ring.'] },
      b: { at: [1, 1], map: ['######^######', '#...........#', '#.S.......S.#', '#...e...e...#', '#.........###', '<....H....M.>', '#.........###', '#...e...e...#', '#...........#', '######v######'], clear: 1, doors: { '^': 'key' }, H: 'key', hints: ['First the tin soldiers.', 'That tin block cannot be pushed. It is much too heavy. It can be asked to come, though, if one has the hand for it.', 'Stand in line with the tin block, a few steps away, and pull.'] },
      c: { at: [0, 1], map: ['#############', '#C..#A..b..C#', '#...#...b..A#', '##b##...#####', '#...r...r..X#', '#.X.r...r...>', '#...r...r...#', '#############'], C: ['tool', 'heart'], hints: ['The switch changes places on red and blue.', 'Go through red to the other switch. Then red is closed behind you, but blue is not.', 'The one to the right you cannot reach yet. Try again with the Strong Hand: iron rings pull you across the bars.'] },
      d: { at: [2, 1], map: ['#############', '#.....M.....#', '#...........#', '#.P...~...P.#', '<...........#', '#...........#', '#.....M.....#', '#.....H.....#', '#############'], H: 'big', hints: ['Two plates, two tin blocks. They come until they are right in front of you.', 'A tin block stops where you stand. So stand where it should turn.', 'Pull the far one into the corner, stand just past the plate, and pull again.'] },
      e: { at: [1, 0], map: ['#############', '#.A.~~~~~...#', '#...~~~~~.e.#', '#...~~~~~..A#', '#~~~~~~~~...>', '#~~~~~~~~.e.#', '#~~~~~~~~~~~#', '#...........#', '#...C.....A.#', '##v##########'], doors: { '>': 'big' }, C: ['cr'], hints: ['Iron rings.', 'Stand in line with a ring. It pulls you to it, right across the hole.'] },
      f: { at: [2, 0], arena: 1, map: ['###############', '#.............#', '#.............#', '#..S.......S..#', '#.............#', '<.............>', '#.............#', '#.............#', '#..S.......S..#', '#.............#', '#.............#', '###############'], doors: { '>': 'shut' }, hints: ['He hides behind his weights.', 'When he lifts them up over his head, pull them out of his hands.'] },
      g: { at: [3, 0], end: 1, map: ['#########', '#.......#', '#.D...D.#', '#...F...#', '#.......#', '<.......#', '#.......#', '#########'] },
    },
    way: ['a', 'shove 6 6 n 2', 'shove 3 6 e 3', 'shove 6 6 n 3', '^', 'b', 'kill', 'open H', '<', 'c', 'use 11 4', 'use 2 5', 'open C0', 'use 2 5', '>', 'b', 'stand 6 5', 'pull 10 5', '>', 'd', 'stand 11 1', 'pull 6 1', 'stand 10 4', 'pull 10 1', 'stand 1 6', 'pull 6 6', 'stand 2 2', 'pull 2 6', 'open H', '<', 'b', '^', 'e', 'stand 2 7', 'pull 2 1', 'stand 3 3', 'pull 11 3', 'kill', '>', 'f', 'boss', '>', 'g', 'end'],
  },
  faces: {
    name: 'The Faces', n: 3, theme: 3, floor: 'mosaic', alt: 'marble', start: 'a', tool: 'mirror', boss: 'misstaken', amb: [0.72, 0.68, 0.86], foes: ['jackbox', 'windmouse'],
    rooms: {
      a: { at: [1, 2], map: ['######^######', '#...........#', '#1......../.#', '#...........#', '#...........#', '<..S.....S..>', '#...........#', '#.R.......\\.#', '#.....N.....#', '#############'], doors: { '^': 'shut' },
        note: 'For O., nine years old. You have begun to walk past mirrors without looking. I have built you a house full of them. Not one of them will say anything unkind. Dad',
        hints: ['The light goes straight on until something is in its way.', 'The mirrors can be turned. Click them.', 'Turn both, so that the light goes down the far side and back along the near one.'] },
      e: { at: [2, 2], map: ['#############', '#...........#', '#.Y..Y..Y.Y.#', '#...........#', '#...........#', '<...........#', '#.....H.....#', '#...........#', '#############'], H: 'key', hints: ['Four looking glasses. Three of them show you.', 'Walk about, and look at which way they turn.', 'One of them always looks the other way. Click that one, three times in all.'] },
      h: { at: [0, 2], map: ['##########', '#R......2#', '#........#', '#8.......#', '#........>', '#..H.....#', '#........#', '##########'], H: 'heart', hints: ['There is a mirror too few in here.', 'You have got one yourself.'] },
      b: { at: [1, 1], map: ['######^######', '#...........#', '#..S.....S..#', '#...e...e...#', '#...........#', '<.....C.....>', '#...........#', '#...e...e...#', '#...........#', '######v######'], doors: { '^': 'big', '<': 'key' }, C: ['cr'], hints: ['The big door wants the big key. The small one wants a small one.'] },
      c: { at: [2, 1], map: ['#############', '#...........#', '#1..B...B./.#', '#...........#', '#...........#', '<.....P.....#', '#...........#', '#..H........#', '#R..B.....\\.#', '#...........#', '#############'], H: 'tool', hints: ['The blocks are in the way of the light. And one of them is needed somewhere.', 'Lay a block on the plate. Push the other two aside. Then turn the mirrors.'] },
      d: { at: [0, 1], map: ['###########', '#.2.....R.#', '#.........#', '#..~~~~~..#', '#.........#', '#.......7.>', '#..e...e..#', '#....H....#', '###########'], H: 'big', hints: ['The light only goes down. It would have to go to the side.', 'Put your Hand Mirror in the light. Click it to turn it.', 'It has to stand in line with the mirror that does not turn.'] },
      f: { at: [1, 0], arena: 1, map: ['###############', '#.............#', '#....Y...Y....#', '#.............#', '#.............#', '#1............>', '#.............#', '#.............#', '#....Y...Y....#', '#.............#', '#.............#', '#######v#######'], doors: { '>': 'shut' }, hints: ['She is only real in the light.', 'She stands in front of one of the four glasses. Put your mirror in the light, in line with her, and turn it.'] },
      g: { at: [2, 0], end: 1, map: ['#########', '#.......#', '#.D...D.#', '#...F...#', '#.......#', '<.......#', '#.......#', '#########'] },
    },
    way: ['a', 'use 10 2', 'use 10 7', '>', 'e', 'glass', 'glass', 'glass', 'open H', '<', 'a', '^', 'b', 'kill', '>', 'c', 'shove 4 2 s 3', 'shove 4 5 e 2', 'shove 8 2 n 1', 'shove 4 8 n 1', 'use 10 2', 'use 10 8', 'open H', '<', 'b', '<', 'd', 'kill', 'mirror 2 5 0', 'open H', '>', 'b', '^', 'f', 'boss', '>', 'g', 'end'],
  },
  late: {
    name: 'The Late', n: 4, theme: 4, floor: 'tilework', alt: 'oldcobble', start: 'a', tool: 'watch', boss: 'quarterpast', amb: [0.8, 0.74, 0.62], foes: ['tinsoldier', 'jackbox', 'windmouse'],
    rooms: {
      a: { at: [1, 2], beat: 2.1, map: ['#######^#######', '#.............#', '#~~~~~~O~~~~~~#', '#~~~~~~o~~~~~~#', '#~~~~~~O~~~~~~#', '#.............#', '#.S.........S.#', '<.............>', '#......N......#', '###############'], doors: { '>': 'key' },
        note: 'For O., ten years old. I am late again. I am always late. So I have made you a clock that waits for people. Dad',
        hints: ['The boards come and go. Listen: they do it in time.', 'Step out just as a board has come.'] },
      b: { at: [0, 2], timer: 5.5, map: ['####^####', '#.......#', '#K......#', '#.......#', '#......K#', '#.......>', '#.......#', '#...L...#', '#########'], doors: { '^': 'timer' }, hints: ['The lever opens the door. For a little while.', 'Wait until the saws have passed the middle. Then pull, and run.'] },
      c: { at: [0, 1], map: ['###########', '#.L.L.L.L.#', '#.........#', '#.........#', '#....H....#', '#....N....#', '#.........#', '#.........#', '####v######'], order: [['The clock at noon', 1], ['The clock at nine', 3], ['The clock at eight', 0], ['The clock at six', 2]], H: 'tool',
        note: 'O. eats her porridge at eight, and her sandwich at noon. At six there is soup. At nine I come home, and she is asleep. Dad', hints: ['Read the note.', 'Porridge, sandwich, soup, home.'] },
      d: { at: [1, 1], beat: 1.3, map: ['#######^#######', '#..C..........#', '#~~~~~~O~~~~~~#', '#~~~~~~O~~~~~~#', '#~~~~~~O~~~~~~#', '#~~~~~~O~~~~~~#', '#~~~~~~O~~~~~~#', '#~~~~~~O~~~~~~#', '#.............>', '#.............#', '#######v#######'], doors: { '^': 'big' }, C: ['key'], hints: ['Nobody can run that fast.', 'Hold the time still just when the boards have come.'] },
      e: { at: [2, 1], map: ['#############', '#K.........P#', '#...........#', '#K..........#', '#...........#', '#.B.......P.#', '<.....e.....#', '#.B...e.....#', '#...........#', '#.....H.....#', '#############'], H: 'big', hints: ['Two blocks, two plates, and saws that do not care.', 'The saws stop when the time does.', 'One plate is in the corner. Come at it along the wall.'] },
      h: { at: [2, 2], map: ['###########', '#C........#', '#K........#', '#........K#', '#K........#', '#........K#', '#K........#', '<.........#', '###########'], C: ['heart'], hints: ['Five saws. One watch.'] },
      f: { at: [1, 0], arena: 1, map: ['###############', '#.............#', '#.............#', '#..S.......S..#', '#.............#', '#.............>', '#.............#', '#.............#', '#..S.......S..#', '#.............#', '#.............#', '#######v#######'], doors: { '>': 'shut' }, hints: ['He is much too fast.', 'Every time the bird comes out, his door is open. Hold him still just then.'] },
      g: { at: [2, 0], end: 1, map: ['#########', '#.......#', '#.D...D.#', '#...F...#', '#.......#', '<.......#', '#.......#', '#########'] },
    },
    way: ['a', '<', 'b', 'use 4 7', '^', 'c', 'order', 'open H', 'v', 'b', '>', 'a', 'cross 7 5 7 1', '^', 'd', '>', 'e', 'kill', 'shove 2 5 e 8', 'shove 2 7 e 9', 'shove 11 7 n 6', 'open H', '<', 'd', 'cross 7 8 7 1', 'open C', '^', 'f', 'boss', '>', 'g', 'end'],
  },
  unfinished: {
    name: 'The Unfinished', n: 5, theme: 5, floor: 'boards', alt: 'litter', start: 'a', tool: '', boss: 'unfinished', amb: [0.74, 0.68, 0.6], foes: ['tinsoldier', 'jackbox', 'windmouse'], all: 1,
    rooms: {
      a: { at: [1, 2], map: ['######^######', '#...........#', '#.S.......S.#', '#....D......#', '#...........#', '#.......D...#', '#...........#', '#.....N.....#', '#############'],
        note: 'For O., eleven years old. This one is not finished. I am sorry. I will do the rest on Sunday. Dad', hints: ['Go on. There is nothing to solve here.'] },
      b: { at: [1, 1], map: ['######^######', '#...........#', '#..L..L..L..#', '#...........#', '#...........#', '<...........>', '#...........#', '#...........#', '#.S.......S.#', '######v######'], doors: { '^': 'gears' }, hints: ['Three axles, and no cogs on them.', 'The cogs lie wherever he put them down. Look left, look right.'] },
      c: { at: [0, 1], dark: 1, map: ['#############', '#T....#.A..T#', '#.....#.....#', '#~G~~~#~~~~~#', '#~G~~~#~~~~~#', '#~GG~~#~~~~~#', '#.....M.....#', '#.....#.....>', '#.....#...A.#', '#..T..#..H..#', '#############'], H: 'gear', hints: ['Dark, and tin, and holes. You know all of them.', 'Boards that are there after all lead to the far lamp on one side. On the other side you will need a ring.', 'Pull the tin block to you.'] },
      d: { at: [2, 1], beat: 1.4, map: ['##########^##', '#1..~~~~~...#', '#...~~~~~...#', '#...~~~~~...#', '#...~~~~~...#', '#...OOOOO..R#', '<...~~~~~...#', '#...~~~~~...#', '#.H.~~~~~...#', '#############'], H: 'gear', hints: ['The light has to come down on this side, and go across.', 'Put the mirror in the corner of its way.'] },
      e: { at: [2, 0], map: ['#############', '#K..........#', '#........PR.#', '#.........K.#', '#...........#', '#...........#', '#1..B.....7.#', '#...........#', '#..M........#', '#T.......H..#', '######v######'], H: 'gear', hints: ['One of everything.'] },
      f: { at: [1, 0], arena: 1, map: ['###############', '#.............#', '#..T.......T..#', '#.............#', '#.............#', '#.............#', '#1............#', '#.............#', '#..T.......T..#', '#.............#', '#.............#', '#######v#######'], hints: ['It does not want to hurt you. It hurts.', 'Look at what it needs: a light, a nail pulled out, to see itself, or a moment\'s peace.'] },
    },
    way: ['a', '^', 'b', '<', 'c', 'stand 10 6', 'pull 6 6', 'stand 8 6', 'pull 8 1', 'lamp 11 1', 'stand 10 2', 'pull 10 8', 'lamp 1 1', 'lamp 3 9', 'open H', '>', 'b', '>', 'd', 'cross 3 5 9 5', 'mirror 11 1 0', 'cross 9 5 3 5', 'open H', 'cross 3 5 9 5', '^', 'e', 'stand 10 8', 'pull 3 8', 'stand 9 1', 'pull 9 8', 'shove 4 6 n 1', 'lamp 1 9', 'open H', 'v', 'd', 'cross 9 5 3 5', '<', 'b', 'use 3 2', 'use 6 2', 'use 9 2', '^', 'f', 'boss', 'end'],
  },
};
export const VAULT_IDS = Object.keys(VAULTS);

// ---- the drawing becomes a map: rooms far apart, with nothing at all between them
const solid = (c) => c === '#', bare = (c) => c === ' ' || c === '~' || c === 'G' || c === 'O' || c === 'o';
export const cellOf = (R, x, y) => (R.map[y] && R.map[y][x]) || ' ', org = (R) => [R.at[0] * STEP + 2, R.at[1] * STEP + 2]; // where a room begins, before the edge of the map is added
for (const [id, V] of Object.entries(VAULTS)) {
  const W = (Math.max(...Object.values(V.rooms).map((r) => r.at[0])) + 1) * STEP - 16, H = (Math.max(...Object.values(V.rooms).map((r) => r.at[1])) + 1) * STEP - 16, G = Array.from({ length: H }, () => Array(W).fill(' ')), t = V.theme;
  for (const [k, R] of Object.entries(V.rooms)) { R.id = k; const [ox, oy] = org(R); R.w = R.map[0].length; R.h = R.map.length; R.map.forEach((row, y) => [...row].forEach((c, x) => {
    let q = bare(c) ? ' ' : (x + y) % 2 && !R.arena ? ',' : '.'; if (solid(c)) { const near = [[1, 0], [0, 1], [1, 1]].some(([a, b]) => { const d = cellOf(R, x + a, y + b); return d !== '#' && d !== ' '; }), far = [[-1, 0], [0, -1], [-1, -1]].some(([a, b]) => { const d = cellOf(R, x + a, y + b); return d !== '#' && d !== ' '; }); q = near && far ? 'M' : near ? 'WXYZ'[(x * 7 + y * 5) % 4] : 'w'; } G[oy + y][ox + x] = q; })); }
  const S = V.rooms[V.start], [sx, sy] = org(S);
  plan(`vault_${id}`, { name: V.name, sea: 'void', base: V.floor, patch: V.alt, plan: G.map((r) => r.join('')), size: 2 * 10 + Math.max(W, H), apart: 1, spawn: [10 + sx + (S.w >> 1), 10 + sy + S.h - 3], ambient: V.amb, air: 'motes', dim: true, music: 'gloam', key: { W: [`v${t}_wall`, V.floor, 0], X: [`v${t}_wall`, V.floor, 0], Y: [`v${t}_wall2`, V.floor, 0], Z: [`v${t}_wall3`, V.floor, 0], w: [`v${t}_low`, V.floor, 0], M: [`v${t}_mid`, V.floor, 0] } });
}
