// Further Down: a hole behind the market in Haven. There is a town under the town, and another town under that, and everybody who lives in one of them thinks that it is the top one.
// Plain rules: what a layer looks like, what is in it, what the tools do and what is remembered. The play is in tales/dig.js, the window and the earth in client/js/dig.js.
const has = (o, k) => Object.prototype.hasOwnProperty.call(o, k), clampI = (v, a, b) => Math.max(a, Math.min(b, Math.floor(Number.isFinite(+v) ? +v : 0)));
export const mix = (l, rnd = Math.random) => { const a = [...l]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
export const N = 25; // a layer is so many steps each way, with rock all round it

// ---- the towns, from the top. soil: which earth (props dg_e<n>). kin: who is in the nests. w: water, g: gas, n: nests, s: stone
export const LAYERS = [
  { n: 'The Old Cellars', soil: 1, amb: [0.44, 0.38, 0.42], w: 5, g: 0, nests: 2, s: 3, rooms: 3, kin: ['diggle', 'loosebrick'], say: 'Everybody in Haven has a cellar. Nobody has ever asked what the cellar is standing on.' },
  { n: 'Haven-under-Water', soil: 3, amb: [0.34, 0.44, 0.5], w: 15, g: 0, nests: 2, s: 3, rooms: 3, kin: ['crockworm', 'diggle'], say: 'It has got a harbour. It has got no sea. The sea is in the walls.', tip: 'Drops on the floor: so many of the blocks round that step have water behind them.' },
  { n: 'The Town of Front Doors', soil: 2, amb: [0.5, 0.38, 0.36], w: 5, g: 8, nests: 3, s: 4, rooms: 5, kin: ['undertenant', 'loosebrick'], say: 'They had more doors than houses. Something smells. It smells of matches that have not been lit yet.', tip: 'Yellow wisps on the floor: so many of the blocks round that step are full of gas. It goes off.' },
  { n: 'Winter Haven', soil: 5, amb: [0.5, 0.56, 0.72], w: 13, g: 4, nests: 3, s: 2, rooms: 3, ice: 1, kin: ['draught', 'diggle'], say: 'It was a hard winter, and they went to bed early.', tip: 'It is all ice. It is hard to hit, but it melts by itself where you stand still with the lamp.' },
  { n: 'The Town That Glows', soil: 6, amb: [0.36, 0.3, 0.5], w: 7, g: 9, nests: 4, s: 4, rooms: 3, fung: 9, kin: ['crockworm', 'undertenant'], say: 'They never had a lamp down here. They never needed one.', tip: 'The mushrooms burn very well in a lamp. The worms think that they are theirs.' },
  { n: 'Quiet Haven', soil: 4, amb: [0.42, 0.4, 0.44], w: 7, g: 7, nests: 2, s: 5, rooms: 4, hush: 1, kin: ['draught', 'loosebrick'], say: 'There are carpets everywhere. There is a sign: "Mrs. Upton, Downstairs, Can Hear You."', tip: 'Every blow makes a noise, and the noise goes away when you stand still. If it gets too loud, somebody comes up with a broom.' },
  { n: 'The First Haven', soil: 7, amb: [0.62, 0.52, 0.4], w: 4, g: 4, nests: 0, s: 6, rooms: 1, first: 1, kin: ['diggle'], say: 'There are no cellars here. There are no streets. There is one light, a long way off.' },
];
export const LATER = { n: 'Haven, Not Yet', amb: [0.42, 0.44, 0.58], say: 'There is nothing here. It smells of new paint. Somebody has chalked on the floor where the houses will be.', kin: ['diggle', 'loosebrick', 'crockworm', 'draught', 'undertenant'] };
export const layerOf = (L) => { if (L <= LAYERS.length) return LAYERS[L - 1]; const k = L - LAYERS.length, s = [1, 3, 2, 5, 6, 4, 7][(k * 3) % 7]; return { ...LATER, soil: s, w: Math.min(16, 7 + k), g: Math.min(16, 7 + k), nests: Math.min(6, 3 + (k >> 1)), s: 5, rooms: 3 + (k % 2), ...(s === 5 ? { ice: 1 } : {}), ...(s === 6 ? { fung: 7 } : {}), ...(s === 4 ? { hush: 1 } : {}) }; };
export const depthName = (L) => (L > LAYERS.length ? `${LATER.n} ${L - LAYERS.length}` : LAYERS[L - 1].n);

// ---- nine animals, five bones each. from: the first layer where one can find a bit of it. gift: what it is good for when it stands up again
export const PARTS = ['the skull', 'the neck', 'the ribs', 'the legs', 'the tail'];
export const BEASTS = [
  { n: 'The Lamp-Necked Ambler', from: 1, text: 'It carried its own light, and it still walked into things. There is a dent in the skull. There is the same dent in all of them.', gift: 'Fifteen seconds more in every lamp', oil: 15 },
  { n: 'The Common Stairback', from: 1, text: 'Nobody could ever agree about whether it was an animal or a staircase. It seems to have let people use it.', gift: 'Ten seconds more for every layer you climb down', step: 10 },
  { n: 'The Umbrella Bat', from: 2, text: 'It opened when it rained, and it hung in the hall when it did not. It was the only animal that was always being left on trains.', gift: 'Water takes only half as much light', dry: 0.5 },
  { n: 'The Worm That Never Agreed', from: 2, text: 'It has got a head at both ends. The Professor thinks that it never went anywhere in its whole life, and that it was a very interesting conversation.', gift: 'One blow in eight goes straight through', luck: 0.125 },
  { n: 'The Sitting Hen', from: 3, text: 'It is four metres tall when it stands up. As far as anybody can tell, it only ever did so once, to see what the matter was. The egg is still warm.', gift: 'An egg in your pocket. Once, down there, it puts you on your feet', egg: 1 },
  { n: 'The Wheel', from: 4, text: 'It had one foot more than it needed, all the way round. It could only stop by falling over, and it has got very worn elbows.', gift: 'You walk a little faster down there', run: 8 },
  { n: 'The Cupboard Ape', from: 5, text: 'It kept things in there. When they opened it, they found eleven spoons, a hat, and a smaller Cupboard Ape.', gift: 'Room for two more things', bag: 2 },
  { n: 'The Harp Fish', from: 6, text: 'If there is a draught in the museum at night, it plays one note. It is always the same note. Mr. Loam says that it is a B, and that it is a very lonely one.', gift: 'Gas only hurts half as much', calm: 0.5 },
  { n: 'A Dog', from: 7, text: 'It is only a dog. It was not very big. It was lying in front of the first house, across the door, so that nobody should trip over anybody who was asleep. There is a collar. It says "HAVEN" on it. They must have called the town after the dog.', gift: 'It finds things. There is always an arrow to the nearest bone', nose: 1 },
];
export const partId = (b, p) => b * 5 + p;

// ---- what people left behind. Four for every town, and four that have not been made yet
export const CURIOS = {
  key: [1, 'A Key to the Cellar', 'It is a key to the cellar under this one. There is a note on it: "Do not lose it again, Harold."'], jam: [1, 'Jam, Unopened', 'The label says: "Plum. Good year." It does not say what year. It is still good.'], list: [1, 'A Shopping List', '"Candles. String. A smaller hat for Mother. Ask the neighbours about the banging."'], mouse: [1, 'A Very Small Ladder', 'It leads out of a mouse hole. There were eight steps. Somebody took the time to sand them.'],
  buoy: [2, 'A Bell for a Buoy', 'If you ring it, you can hear a boat answer. It is a long way off, and it is in the wall.'], sock: [2, 'One Wet Sock', 'It has been wet for nine hundred years. It does not seem to dry. The Professor has hung it over the stove, and the stove went out.'], chart: [2, 'A Chart of the Harbour', 'There is a cross on it, and "HERE IS WHERE WE KEEP THE SEA."'], duckpin: [2, 'A Cork, Large', 'On the underside it says "DO NOT". The rest has been under water.'],
  knob: [3, 'A Doorknob, Still Turning', 'It turns by itself, a little, at about six in the evening. Then it stops, as if somebody had thought better of it.'], mat: [3, 'A Doormat That Says "OH, IT IS YOU"', 'It is worn on one side only. They never got past it.'], bell3: [3, 'A Doorbell', 'If you press it, there is nothing. A little later, a long way down, somebody says: "Coming!"'], hinge: [3, 'The Left Half of a Hinge', 'The Professor has got the right half. It is from another town, on another layer. They fit. She has not slept since.'],
  mitt: [4, 'A Mitten on a String', 'The string goes through a coat, and comes out on the other side. There is no other mitten. There is a knot, and it has been tied by somebody who was crying.'], letter: [4, 'A Letter, Not Sent', '"Dear all. It is still snowing. We have decided to go down where it is warmer. The soup is on the stove. Come when you can."'], skate: [4, 'A Skate for a Horse', 'There ought to be four. The Professor has seen a drawing. She says that it was magnificent.'], snowman: [4, 'The Carrot', 'It is only the carrot. He was standing here, and he was waiting for somebody. He is all over the floor now.'],
  jar: [5, 'A Jar of Light', 'Phosphora says that it is from last summer, and that one can taste the difference.'], shade: [5, 'Dark Glasses', 'Everybody in the town had a pair. They called them "night".'], seed: [5, 'A Packet of Seeds', '"TREE. Plant it a long way up. It will know what to do."'], moth: [5, 'A Moth, Retired', 'It has seen everything. It is asleep. If you hold a lamp to it, it opens one eye, and closes it again.'],
  slip: [6, 'A Pair of Slippers for a Piano', 'There are three of them. They are lined with fur.'], hammer: [6, 'A Hammer Made of Felt', 'It took eleven years to put up a shelf. It is a lovely shelf.'], shh: [6, 'A Shh', 'It is in a small box, with cotton wool. If you open it, everybody in the room stops talking.'], cough: [6, 'Somebody\'s Cough', 'They swallowed it, in the middle of the concert, in the year of the great silence. It was found under seat fourteen.'],
  spoon1: [7, 'The First Spoon', 'It is a stick, with an idea in it.'], nail: [7, 'The Nail', 'There is only the one. Everything else in the house was hanging on it.'], cup1: [7, 'Two Cups', 'One of them has been used every day. The other one has been washed every day.'], stone1: [7, 'A Stone with a Line on It', 'It says how high the door ought to be. A little further down there is another line, and it is for the dog.'],
  tick: [8, 'A Ticket to the Opening of the Bridge', 'There is no bridge. It is in eleven years, and you are in the second row.'], paint: [8, 'A Tin of Paint', 'The name on the tin is a colour that you have not seen. You would know it again.'], photo: [8, 'A Photograph of the Square', 'It is the square in Haven, with the fountain. There are a lot of people in it that you do not know. One of them has got your nose.'], plaque: [8, 'A Brass Plate', '"IN THIS HOUSE LIVED" and then your name. It does not say when. Mr. Loam has polished it, and he has not said anything all evening.'],
};
export const CURIO_IDS = Object.keys(CURIOS);
export const curiosOf = (L) => CURIO_IDS.filter((k) => CURIOS[k][0] === Math.min(8, L));

// ---- the tools. Buttons were money in all of the seven towns, and they never found out about one another
export const TOOLS = {
  pick: ['A Better Pick', (n) => `Hits ${30 * n}% harder`, [10, 22, 40, 70]], lamp: ['A Bigger Lamp', (n) => `Burns ${20 * n} seconds longer`, [8, 18, 34, 60]], bag: ['A Bigger Satchel', (n) => `Room for ${2 * n} more things`, [12, 28, 55]],
  boots: ['Boots with Nails In', (n) => `You walk ${7 * n}% faster down there`, [10, 24]], pegs: ['A Box of Pegs', (n) => `${n} more ${n > 1 ? 'pegs' : 'peg'} to put in a block that you do not like the look of`, [8, 16, 30]], brush: ['Badger, for the Fine Work', (n) => `The brush waits ${n > 1 ? 'much' : 'a little'} longer for you`, [10, 24]],
  pocket: ['Deep Pockets', (n) => `If the lamp goes out, you still have ${['', 'one thing', 'two things', 'three things'][n]} left`, [12, 26, 48]], canary: ['A Canary Called Gerald', () => 'He sees the nearest gas on every layer, and says so', [36]], ear: ['An Ear Trumpet', () => 'You hear not only how far it is to the hollow ground, but where', [45]],
};
export const TOOL_IDS = Object.keys(TOOLS);
export const costOf = (x, id) => TOOLS[id][2][x.up[id] || 0] || 0;
export function buyTool(x, id) { if (!has(TOOLS, id)) return false; const c = costOf(x, id); if (!c || x.k < c) return false; x.k -= c; x.up[id] = (x.up[id] || 0) + 1; return true; }
export const whole = (x, b) => PARTS.every((_, p) => x.bones.includes(partId(b, p)));
export function kitOf(x) {
  const u = (k) => x.up[k] || 0, on = (k) => { const i = BEASTS.findIndex((b) => b[k]); return whole(x, i) ? BEASTS[i][k] : 0; };
  return { power: 1 + 0.3 * u('pick'), oil: 115 + 20 * u('lamp') + on('oil'), step: 25 + on('step'), bag: 6 + 2 * u('bag') + on('bag'), run: 7 * u('boots') + on('run'), pegs: 3 + u('pegs'), brush: 0.62 + 0.2 * u('brush'), pocket: u('pocket'), canary: u('canary'), ear: u('ear'), dry: on('dry') || 1, calm: on('calm') || 1, luck: on('luck'), egg: on('egg'), nose: on('nose') };
}

// ---- one layer. t: what every step is: '.' open, e earth, b wall, s stone, x rock, o buttons, h bone, f a bundle, q oil, n a nest, w water, g gas
export const at = (x, y) => y * N + x;
export const near8 = (i) => { const x = i % N, y = (i / N) | 0, l = []; for (let b = -1; b <= 1; b++) for (let a = -1; a <= 1; a++) if ((a || b) && x + a >= 0 && y + b >= 0 && x + a < N && y + b < N) l.push(at(x + a, y + b)); return l; };
export const near4 = (i) => { const x = i % N, y = (i / N) | 0; return [[1, 0], [-1, 0], [0, 1], [0, -1]].filter(([a, b]) => x + a >= 0 && y + b >= 0 && x + a < N && y + b < N).map(([a, b]) => at(x + a, y + b)); };
export function makeLayer(L, rnd = Math.random) {
  const Q = layerOf(L), t = Array(N * N).fill('e'), ri = (a, b) => a + Math.floor(rnd() * (b - a + 1)), D = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]); for (let i = 0; i < N * N; i++) { const x = i % N, y = (i / N) | 0; if (!x || !y || x === N - 1 || y === N - 1) t[i] = 'x'; }
  const side = ri(0, 3), c = ri(5, N - 6), shaft = [[4, c], [N - 5, c], [c, 4], [c, N - 5]][side], kept = new Set(), rooms = []; for (let b = -2; b <= 2; b++) for (let a = -2; a <= 2; a++) { const x = shaft[0] + a, y = shaft[1] + b, i = at(x, y); if (t[i] === 'x' || t[i] === undefined) continue; kept.add(i); if (Math.abs(a) < 2 && Math.abs(b) < 2) t[i] = '.'; }
  for (let v = 0; v < Q.s; v++) { let x = ri(2, N - 3), y = ri(2, N - 3); for (let k = 0; k < 9; k++) { const i = at(x, y); if (t[i] === 'e' && !kept.has(i)) t[i] = 's'; x = Math.max(1, Math.min(N - 2, x + ri(-1, 1))); y = Math.max(1, Math.min(N - 2, y + ri(-1, 1))); } }
  for (let v = 0, tries = 0; v < Q.rooms && tries < 900; tries++) { const w = Q.first ? 5 : ri(3, 5), h = Q.first ? 5 : ri(3, 4), x = ri(2, N - 3 - w), y = ri(2, N - 3 - h), m = [x + w / 2, y + h / 2]; if (D(m, [shaft[0] + 0.5, shaft[1] + 0.5]) < (v ? 6.5 : 13 - tries / 60) || rooms.some((r) => x < r.x + r.w + 2 && r.x < x + w + 2 && y < r.y + r.h + 2 && r.y < y + h + 2)) continue;
    for (let b = -1; b <= h; b++) for (let a = -1; a <= w; a++) { const i = at(x + a, y + b); if (t[i] === 'x') continue; kept.add(i); t[i] = a < 0 || b < 0 || a === w || b === h ? 'b' : '_'; } rooms.push({ x, y, w, h, m: [x + (w >> 1), y + (h >> 1)] }); v++; }
  const free = mix(t.map((c2, i) => (c2 === 'e' && !kept.has(i) ? i : -1)).filter((i) => i >= 0), rnd), put = (ch, n) => { for (let v = 0; v < n && free.length; v++) t[free.pop()] = ch; };
  put('w', Q.w); put('g', Q.g); put('n', Q.nests); put('h', 4); put('f', 2); put('q', 3); put('o', 13); return { L, t, shaft, stair: rooms[0].m, rooms };
}
export const HARD = { e: 2, o: 2, h: 2, f: 2, q: 2, n: 2, w: 2, g: 2, b: 3, s: 5, x: 1e9 };
export const hardOf = (Q, ch, L = 1) => (Q.ice && 'eohfqnwg'.includes(ch) ? 4 : HARD[ch] || 2) * (1 + 0.28 * Math.min(11, L - 1)); // the deeper, the longer it has been lying there
export const seenAs = (ch, open) => (ch === '.' ? '.' : ch === 'x' ? 'x' : ch === 'u' ? 'u' : !open ? 'e' : 'bsoh'.includes(ch) ? ch : 'e'); // what one can see from the outside. `open`: there is air beside it
export const clue = (t, i) => { let w = 0, g = 0; for (const j of near8(i)) { if (t[j] === 'w') w++; if (t[j] === 'g') g++; } return [w, g]; };
// the way to somewhere through the earth: open ground is cheap, stone is dear, a peg is a peg
export function route(t, from, to, bad = new Set()) {
  const cost = new Float32Array(N * N).fill(1e9), prev = new Int16Array(N * N).fill(-1), Q = [[0, from]]; cost[from] = 0; if (t[to] === 'x') return [];
  while (Q.length) { let b = 0; for (let i = 1; i < Q.length; i++) if (Q[i][0] < Q[b][0]) b = i; const [c, i] = Q.splice(b, 1)[0]; if (i === to) break; if (c > cost[i]) continue; for (const j of near4(i)) { const ch = t[j]; if (ch === 'x' || (bad.has(j) && j !== to)) continue; const n = c + (ch === '.' ? 1 : ch === 's' ? 11 : ch === 'b' ? 8 : 5); if (n < cost[j]) { cost[j] = n; prev[j] = i; Q.push([n, j]); } } }
  if (cost[to] >= 1e9) return []; const out = []; for (let i = to; i !== from && i >= 0; i = prev[i]) out.push(i); return out.reverse();
}
// which bone it is: mostly one that is still missing, from an animal that lived so far down
export function boneFor(x, L, held = [], rnd = Math.random) { const pool = BEASTS.flatMap((b, i) => (b.from <= L ? PARTS.map((_, p) => partId(i, p)) : [])), miss = pool.filter((k) => !x.bones.includes(k) && !held.includes(k)), dog = miss.filter((k) => k >= 40); if (dog.length && rnd() < 0.5) return dog[Math.floor(rnd() * dog.length)]; return miss.length && rnd() < 0.8 ? miss[Math.floor(rnd() * miss.length)] : pool[Math.floor(rnd() * pool.length)]; }
export function curioFor(x, L, held = [], rnd = Math.random) { const l = curiosOf(L), miss = l.filter((k) => !x.cur.includes(k) && !held.includes(k)); return miss.length && rnd() < 0.85 ? miss[Math.floor(rnd() * miss.length)] : l[Math.floor(rnd() * l.length)]; }

// ---- what is remembered: { n trips, b deepest, k buttons, up: { tool }, bones: [id], cur: [id], met: { layer: times }, end: 1 up / 2 left there }
export const digOf = (c) => { const x = (c.x2.dg = c.x2.dg || {}); x.n = x.n || 0; x.b = x.b || 0; x.k = x.k || 0; x.up = x.up || {}; x.bones = x.bones || []; x.cur = x.cur || []; x.met = x.met || {}; return x; };
export function cleanDig(c) {
  const o = c.x2.dg; if (o === undefined) return; if (!o || typeof o !== 'object' || Array.isArray(o)) { delete c.x2.dg; return; } const obj = (v) => (v && typeof v === 'object' && !Array.isArray(v) ? v : {}), x = { n: clampI(o.n, 0, 1e6), b: clampI(o.b, 0, 999), k: clampI(o.k, 0, 9999), up: {}, bones: [], cur: [], met: {} };
  for (const k of TOOL_IDS) { const v = clampI(obj(o.up)[k], 0, TOOLS[k][2].length); if (v) x.up[k] = v; } if (Array.isArray(o.bones)) x.bones = [...new Set(o.bones.filter((k) => Number.isInteger(k) && k >= 0 && k < BEASTS.length * 5))]; if (Array.isArray(o.cur)) x.cur = [...new Set(o.cur.filter((k) => CURIO_IDS.includes(k)))]; for (let i = 1; i <= 7; i++) { const v = clampI(obj(o.met)[i], 0, 99); if (v) x.met[i] = v; } if (o.end) x.end = clampI(o.end, 1, 2); if (o.d) { x.d = clampI(o.d, 0, 1e6); x.dn = clampI(o.dn, 0, 1e6); } c.x2.dg = x;
}
