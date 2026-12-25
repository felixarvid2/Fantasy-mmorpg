// The Royal and Ancient Muddle: eighteen holes of crooked golf. The course, how a ball rolls, and how the members play. The round itself is in tales/golf.js.
// Everything here is the same on both sides: the page uses it to draw the first yard of a shot, and the server uses it for the shot.
export const R0 = 0.17, VMAX = 11.5, MOST = 8, CW = 22, CH = 18, COLS = 6;
// one character is one tile. . felt  # block  w water  s sand  i ice  ^v<> slopes  1234 a corner cut off (NW NE SE SW)  o something round  k something round that kicks
// G gate  = bridge  T tee  O cup  A-C burrows, a-c where they come out  n nest  x felt with nothing on it that is not to be stood on
const L = (n, by, rows, o = {}) => ({ n, by, rows, par: 3, ...o });
export const HOLES = [
  L('Good Morning', 'There is the ball, there is the hole. Everything after this is a complication.', ['......##.....', '.T........O..', '......##.....'], { par: 2 }),
  L('The Dog\'s Leg', 'The dog is fine. It is only called that. Do not aim at the hole. Aim at the wall that would like to help you.', ['........2    ', '.T.......2   ', '..........2  ', '        ...  ', '        ...  ', '        ...  ', '        .O.  ', '        ...  '], { par: 2 }),
  L('The Mill', 'It has never ground anything. It just likes to interrupt.', ['......#.......', '......#.......', '.T....G....O..', '......#.......', '......#.......'], { par: 2, gate: [2.6, 0.56], mill: [6.5, 2.5] }),
  L('Mrs. Dune', 'My mother-in-law had this one put in. It is exactly like talking to her. You can go through her, but you had better go round.', ['................', '.....#sssss#....', '.T...sssssss..O.', '.....#sssss#....', '................'], { par: 3 }),
  L('Three Rabbits', 'Two of them are helpful. I have never found out which two.', ['....A #........', '.T..# #.a....O.', '....B #........', '....# #........', '....C #b.######', '....# #........', 'c.... #........'], { par: 2, pair: 1 }),
  L('Right of Way', 'Those are Marigold and Doris. They were here before the golf. They were here before ME.', ['...............', '...............', '.T.............', '.............O.', '...............', '...............'], { par: 2, walk: [['cow', 6.5, 0.9, 6.5, 5.1, 7, 0], ['cow', 10, 5.1, 10, 0.9, 5.6, 0.3]] }),
  L('The Pond in January', 'Hit it as if you did not mean it.', ['...wwwwwwwww...', '.T.iiiiiiiii...', '...iiiiiiiii.O.', '...iiiiiiiii...', '...wwwwwwwww...'], { par: 2, land: 'snow' }),
  L('The Cheese', 'Left over from a war. We are not allowed to eat it. Officially.', ['...............', '....o..o...o...', '.T...o...o.....', '...o...o....oO.', '.....o...o.....', '....o..o...o...', '...............'], { par: 3, round: 'cheese' }),
  L('Halfway House', 'The bridge goes up and down. The man who works it is having his tea. He has been having his tea since spring.', ['....wwwww.....', '.T..=====...O.', '....wwwww.....', '....wwwww.....', '..............'], { par: 4, bridge: [3.4, 0.55] }),
  L('The Cup That Would Rather Not', 'It moves when you hit the ball. It is not malice. It is shy.', ['.............', '.....#....O..', '.T........#..', '.....#....O..', '..........#..', '.....#....O..', '.............'], { par: 3, shy: 1 }),
  L('Mrs. Gander', 'If she takes your ball, let her. She has got a place for it. It is a very good place.', ['...........###....', '.T.........###.nO.', '...........###....', '.........######....', '.........###......', '..................'], { par: 3, walk: [['goose', 7.5, 0.9, 7.5, 5, 6, 0, 1]] }),
  L('Two Fans', 'We had one fan, and it was too much wind. So we bought another one, for the other direction.', ['...............', '.......#.......', '.T.....#.....O.', '.......#.......', '...............'], { par: 3, wind: [4, 10, 3.2, 5], fans: [[4.5, -0.8], [9.5, 5.8]] }),
  L('The Kitchen Drawer', 'Everything in it is made of rubber. Somebody bought it as a set.', ['1............2', '....k....k....', '.T.....k....O.', '....k....k....', '4............3'], { par: 3 }),
  L('Lights Out', 'Economy measures. You remember where it was, do you not?', ['....#.....#....', '.T..#..#..#..O.', '....#..#..#....', '.......#.......', '...............'], { par: 3, dark: 1 }),
  L('The Smaller Planets', 'They are only small ones. They attract about as much as an aunt.', ['wwwwwwwwwwwwwwww', 'w..............w', 'w..............w', 'wT.............w', 'w.............Ow', 'w..............w', 'w..............w', 'wwwwwwwwwwwwwwww'], { par: 3, land: 'nightglass', well: [[5.5, 5.4, 5, 0.62], [10.2, 2.6, 7, 0.78]] }),
  L('Mount Agnes', 'She is asleep. The hole is at the top. Whoever is too gentle comes back, and whoever is too brave comes down on the other side.', ['...............', '.....^^^^^^^...', '.....<^^^^^>...', '.T...<<...>>...', '.....<<.O.>>...', '.....<<...>>...', '.....<vvvvv>...', '.....vvvvvvv...', '...............'], { par: 3, land: 'basaltc' }),
  L('What Time It Is', 'It is always just before. I have had words with it.', ['...............', '...............', '...............', '.T...........O.', '...............', '...............', '...............'], { par: 3, bar: [[7.5, 3.5, 3.2, 0.9, 2]] }),
  L('The Long Way Home', 'He laid out this one last. He did not finish it. Or it did not finish him, there are two opinions.', ['.........G......2', '.T.......#.......', '.........#.......', '########## ......', '1.......===......', '........===.....3', '......>>www...   ', '....########     ', '.......k....2    ', '...........O.    ', '4......k....3    '], { par: 6, gate: [2.8, 0.6], bridge: [3.6, 0.66], last: 1 }),
];
export const PLAY = new Set([...'.TOswikABCabcnxG^v<>1234k='].filter((c) => c));
const cache = [];
// the hole, made ready: where things are, counted in tiles from its own corner
export function hole(i) {
  if (cache[i]) return cache[i]; const H = HOLES[i], h = H.rows.length, w = Math.max(...H.rows.map((r) => r.length)), at = (x, y) => (H.rows[y] && H.rows[y][x]) || ' ', find = (c) => { for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (at(x, y) === c) return [x + 0.5, y + 0.5]; return null; }, all = (c) => { const L2 = []; for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (at(x, y) === c) L2.push([x + 0.5, y + 0.5]); return L2; };
  const rounds = [...all('o').map((p) => [...p, 0.42, 0.75]), ...all('k').map((p) => [...p, 0.42, 1.25]), ...(H.well || []).map(([x, y, , r]) => [x, y, r, 0.8])];
  return (cache[i] = { i, H, w, h, at, tee: find('T'), cups: all('O'), rounds, nest: find('n'), out: { A: find('a'), B: find('b'), C: find('c') } });
}
// where a hole lies on the big map (the plan starts at tile 10, 10)
export const PAD = 10, cell = (i) => { const h = hole(i); return [PAD + (i % COLS) * CW + ((CW - h.w) >> 1), PAD + Math.floor(i / COLS) * CH + ((CH - h.h) >> 1)]; };
export const cupOf = (h, n) => h.cups[h.H.shy ? n % h.cups.length : 0];
// ---- things that move, as a function of the time
export const gateOpen = (H, t) => ((t / H.gate[0]) % 1) < H.gate[1], bridgeDown = (H, t) => ((t / H.bridge[0]) % 1) < H.bridge[1], windAt = (H, t) => (H.wind ? H.wind[2] * Math.sin((t / H.wind[3]) * 2 * Math.PI) : 0);
export const walker = ([k, x0, y0, x1, y1, T, ph], t) => { const q = (((t / T + ph) % 1) + 1) % 1, a = q < 0.5 ? q * 2 : 2 - q * 2; return { k, x: x0 + (x1 - x0) * a, y: y0 + (y1 - y0) * a, dx: (q < 0.5 ? 1 : -1) * Math.sign(x1 - x0), dy: (q < 0.5 ? 1 : -1) * Math.sign(y1 - y0), v: (Math.hypot(x1 - x0, y1 - y0) * 2) / T }; };
export const barAt = ([, , , w], t) => t * w;
const SLOPE = { '^': [0, -1], v: [0, 1], '<': [-1, 0], '>': [1, 0] }, CUT = { 1: [1, 1, 1], 2: [-1, 1, 0], 3: [-1, -1, -1], 4: [1, -1, 0] };
export const hard = (c) => c === ' ' || c === '#';
const DT = 1 / 120;
// a shot: from where, how hard (tiles a second), at what time, and at which cup. Gives where it went, every twentieth of a second, and how it ended
export function roll(i, x, y, vx, vy, t0, cup, { max = 14, path = true } = {}) {
  const h = hole(i), H = h.H, P = path ? [[x, y]] : null, ev = []; let t = 0, n = 0, end = 'rest', bump = -1, still = 0, hopT = -1, safe = [x, y]; const [cx, cy] = cupOf(h, cup), say = (k) => { if (path && t - bump > 0.05) { bump = t; ev.push([+t.toFixed(2), k]); } };
  while (t < max) {
    const c = h.at(Math.floor(x), Math.floor(y)); let ax = 0, ay = 0, fr = 1.5, dr = 0.32; const v = Math.hypot(vx, vy);
    if (c === 's') { fr = 7; dr = 1.6; } else if (c === 'i') { fr = 0.35; dr = 0.05; } const S = SLOPE[c]; if (S) { ax += S[0] * 3.6; ay += S[1] * 3.6; fr = 0.9; } if (H.wind && x > H.wind[0] && x < H.wind[1]) ay += windAt(H, t0 + t);
    if (H.well) for (const [a, b, k, r] of H.well) { const dx = a - x, dy = b - y, d = Math.hypot(dx, dy) || 1, f = d < 4 ? k / (d * d + 0.4) * (d < r + 0.6 ? 0.5 : 1) : 0; if (v > 0.6) { ax += (dx / d) * f; ay += (dy / d) * f; } }
    const push = Math.hypot(ax, ay); if (v < 0.06 && push <= fr) { vx = vy = 0; still += DT; if (still > 0.1) break; } else still = 0;
    if (v > 0) { const f = Math.min(v, (fr + dr * v) * DT) / v; vx -= vx * f; vy -= vy * f; } vx += ax * DT; vy += ay * DT; x += vx * DT; y += vy * DT; t += DT; n++;
    // into the cup
    const dc = Math.hypot(x - cx, y - cy); if (dc < 0.27) { const s = Math.hypot(vx, vy); if (s < 5.2 || dc < 0.07) { end = 'cup'; x = cx; y = cy; ev.push([+t.toFixed(2), 'cup']); break; } vx += ((cx - x) / dc) * 5 * DT; vy += ((cy - y) / dc) * 5 * DT; }
    // walls: every tile round about that is solid pushes back
    const X = Math.floor(x), Y = Math.floor(y); for (let b = Y - 1; b <= Y + 1; b++) for (let a = X - 1; a <= X + 1; a++) {
      const q = h.at(a, b); if (hard(q) || (q === 'G' && !gateOpen(H, t0 + t))) {
        const px = Math.max(a, Math.min(a + 1, x)), py = Math.max(b, Math.min(b + 1, y)), dx = x - px, dy = y - py, d = Math.hypot(dx, dy); if (d >= R0) continue;
        if (d < 1e-6) { const m = [[x - a, -1, 0], [a + 1 - x, 1, 0], [y - b, 0, -1], [b + 1 - y, 0, 1]].filter(([, i1, j1]) => !hard(h.at(a + i1, b + j1))).sort((p, r) => p[0] - r[0])[0] || [0, -Math.sign(vx) || 1, 0]; x += m[1] * (m[0] + R0); y += m[2] * (m[0] + R0); if (m[1]) vx = Math.abs(vx) * m[1] * 0.6; else vy = Math.abs(vy) * m[2] * 0.6; continue; }
        const nx = dx / d, ny = dy / d; x = px + nx * R0; y = py + ny * R0; const s = vx * nx + vy * ny; if (s < 0) { if (s < -0.7) say('wall'); vx -= 1.8 * s * nx; vy -= 1.8 * s * ny; }
      } else if (CUT[q]) { // a corner with a plank across it
        const [sx, sy] = CUT[q], nx = sx * Math.SQRT1_2, ny = sy * Math.SQRT1_2, d = (x - (a + 0.5)) * nx + (y - (b + 0.5)) * ny; if (x > a - 0.02 && x < a + 1.02 && y > b - 0.02 && y < b + 1.02 && d < R0) { x += nx * (R0 - d); y += ny * (R0 - d); const s = vx * nx + vy * ny; if (s < 0) { if (s < -0.7) say('wall'); vx -= 1.86 * s * nx; vy -= 1.86 * s * ny; } }
      }
    }
    for (const [a, b, r, k] of h.rounds) { const dx = x - a, dy = y - b, d = Math.hypot(dx, dy) || 1e-6; if (d < r + R0) { const nx = dx / d, ny = dy / d; x = a + nx * (r + R0); y = b + ny * (r + R0); const s = vx * nx + vy * ny; if (s < 0) { if (s < -0.5) say(k > 1 ? 'boing' : 'wall'); const e = 1 + (k > 1 ? Math.min(k, 9 / Math.max(1, -s)) : k); vx -= e * s * nx; vy -= e * s * ny; if (k > 1 && -s < 2.5 && -s > 0.4) { vx += nx * 1.6; vy += ny * 1.6; } } } }
    for (const M of H.walk || []) { const w = walker(M, t0 + t), dx = x - w.x, dy = y - w.y, d = Math.hypot(dx, dy) || 1e-6; if (d < 0.5 + R0) { if (M[7]) { [x, y] = h.nest; vx = 1.1; vy = 0; ev.push([+t.toFixed(2), 'goose']); P && P.push([x, y, 1]); hopT = t; continue; } const nx = dx / d, ny = dy / d, wx = w.dx * w.v, wy = w.dy * w.v; x = w.x + nx * (0.5 + R0); y = w.y + ny * (0.5 + R0); const s = (vx - wx) * nx + (vy - wy) * ny; if (s < 0) { say('moo'); vx -= 1.6 * s * nx; vy -= 1.6 * s * ny; } } }
    for (const M of H.bar || []) for (let j = 0; j < M[4]; j++) { const an = barAt(M, t0 + t) + (j * 2 * Math.PI) / M[4], ux = Math.cos(an), uy = Math.sin(an), dx = x - M[0], dy = y - M[1], s = Math.max(0, Math.min(M[2], dx * ux + dy * uy)), ex = dx - ux * s, ey = dy - uy * s, d = Math.hypot(ex, ey) || 1e-6; if (d < 0.1 + R0) { const nx = ex / d, ny = ey / d, wx = -uy * s * M[3], wy = ux * s * M[3]; x = M[0] + ux * s + nx * (0.1 + R0); y = M[1] + uy * s + ny * (0.1 + R0); const q = (vx - wx) * nx + (vy - wy) * ny; if (q < 0) { say('tock'); vx -= 1.7 * q * nx; vy -= 1.7 * q * ny; } } }
    const e = h.at(Math.floor(x), Math.floor(y)); if (h.out[e] && t - hopT > 0.4 && Math.hypot(x - Math.floor(x) - 0.5, y - Math.floor(y) - 0.5) < 0.36) { const o = h.out[e], s = Math.max(2.2, Math.min(6, Math.hypot(vx, vy) * 0.8)); P && P.push([x, y]); [x, y] = o; vx = s; vy = 0; hopT = t; ev.push([+t.toFixed(2), 'burrow']); P && P.push([x, y, 1]); }
    if (e === 'w' || (e === '=' && !bridgeDown(H, t0 + t))) { end = 'wet'; ev.push([+t.toFixed(2), 'splash']); break; } if (hard(e) || !Number.isFinite(x + y)) { x = safe[0]; y = safe[1]; vx = vy = 0; } else if (n % 12 === 0) safe = [x, y];
    if (P && n % 6 === 0) P.push([x, y]);
  }
  if (P) P.push([x, y]); return { x, y, t, end, P, ev };
}
// a pull on the ball, from nothing to everything, in tiles a second: gentle at first, because that is where one needs it
export const speedOf = (k) => { const q = Math.max(0, Math.min(1, k)); return 0.9 + (VMAX - 0.9) * q ** 1.35; };
// ---- how far it is from here, for somebody who walks round the walls
const maps = new Map();
export function far(i, cup) { const h = hole(i), n = h.H.shy ? cup % h.cups.length : 0, key = i * 10 + n; if (maps.has(key)) return maps.get(key); const D = new Float32Array(h.w * h.h).fill(99), [cx, cy] = cupOf(h, cup), Q = [[Math.floor(cx), Math.floor(cy)]]; D[Q[0][1] * h.w + Q[0][0]] = 0; while (Q.length) { const [x, y] = Q.shift(), d = D[y * h.w + x]; for (const [a, b, k] of [[1, 0, 1], [-1, 0, 1], [0, 1, 1], [0, -1, 1], [1, 1, 1.42], [1, -1, 1.42], [-1, 1, 1.42], [-1, -1, 1.42]]) { const X = x + a, Y = y + b, c = h.at(X, Y); if (X < 0 || Y < 0 || X >= h.w || Y >= h.h || hard(c) || c === 'o' || c === 'k' || c === 'w' || (a && b && (hard(h.at(X, y)) || hard(h.at(x, Y))))) continue; const e = d + k * (c === 's' ? 2.4 : 1); if (e < D[Y * h.w + X] - 1e-4) { D[Y * h.w + X] = e; Q.push([X, Y]); } } }
  for (const [k, p] of Object.entries(h.out)) if (p) { const g = [...h.H.rows.entries()].flatMap(([y, r]) => [...r].map((c, x) => [c, x, y])).find(([c]) => c === k); if (g) D[g[2] * h.w + g[1]] = Math.min(D[g[2] * h.w + g[1]], D[Math.floor(p[1]) * h.w + Math.floor(p[0])] + 0.5); } maps.set(key, D); return D; }
const near = (i, cup, x, y) => { const h = hole(i), D = far(i, cup), [cx, cy] = cupOf(h, cup), d = D[Math.floor(y) * h.w + Math.floor(x)], s = Math.hypot(x - cx, y - cy); return d > 90 ? 40 + s : Math.max(d, s); };
// the members: how many ideas they have, and how steady the hand is (degrees, share of the force)
export function think(i, x, y, t, cup, { ideas = 60, err = 0.03, rnd = Math.random } = {}) {
  let best = null, b = 1e9; const h = hole(i), [cx, cy] = cupOf(h, cup), a0 = Math.atan2(cy - y, cx - x); for (let j = 0; j < ideas; j++) { const a = j % 3 === 0 ? a0 + (rnd() - 0.5) * 0.5 : best && j % 3 === 1 ? best[0] + (rnd() - 0.5) * 0.25 : rnd() * 6.2832, k = best && j % 3 === 1 ? Math.max(0.02, Math.min(1, best[1] + (rnd() - 0.5) * 0.2)) : 0.05 + rnd() * 0.95, v = speedOf(k), q = roll(i, x, y, Math.cos(a) * v, Math.sin(a) * v, t, cup, { path: false, max: 10 }), s = q.end === 'cup' ? -1 : q.end === 'wet' ? 60 : near(i, cup + (h.H.shy ? 1 : 0), q.x, q.y); if (s < b) { b = s; best = [a, k]; if (s < 0 && j > ideas / 3) break; } }
  return { a: best[0] + (rnd() + rnd() - 1) * err * 2, k: Math.max(0.02, Math.min(1, best[1] * (1 + (rnd() + rnd() - 1) * err * 2))) };
}
// ---- the members
export const RIVALS = {
  dot: { n: 'Dot', s: 'gf_dot', col: '#ff8fb8', ideas: 16, err: 0.1, w: 'Nine years old. Hits first, looks second.', hi: 'I am nine, and I have got my own ball. It is pink. If I win, you have to say it out loud.', win: 'You have to say it out loud! Say it! Say "Dot is better than me"!', lose: 'I was not even trying. I was TRYING, but not WITH MY WHOLE ARM.' },
  vicar: { n: 'The Vicar', s: 'gf_vicar', col: '#c9a4ff', ideas: 34, err: 0.055, w: 'Does not cheat. Prays, which is a grey area.', hi: 'Good afternoon. I ought to say that I have had a word with Somebody about the wind. Nothing definite was promised.', win: 'Oh dear. I shall have to be humble about this until Sunday at the very least.', lose: 'Well played. I shall put it into the sermon. You will not come out of it as well as you think.' },
  rough: { n: 'Perpetua Rough', s: 'gf_rough', col: '#ffd76a', ideas: 90, err: 0.026, w: 'Greenkeeper. Knows every blade, by name.', hi: 'I have mown this course twice a day for eleven years. I know where every bump is. I PUT them there.', win: 'Eleven years, you see. You cannot buy that. You can only mow it.', lose: 'Hm! Well, that is that. I shall move one or two of the bumps tonight.' },
  bunker: { n: 'Sir Archibald Bunker', s: 'gf_bunker', col: '#9fe8ff', ideas: 260, err: 0.009, w: 'Laid out the course. Has been dead for some time, and it has done wonders for his swing.', hi: 'A visitor! Splendid! I have not been beaten since I died. Nor, to be entirely frank, had I been before.', win: 'Ha! Still got it! I have not got anything else, but I have still got IT!', lose: 'Beaten. On my own course. Do you know, I had forgotten what it feels like? It feels... ALIVE.' },
}, RIVAL_IDS = Object.keys(RIVALS);
export const ROUNDS = [{ n: 'The Front Nine', w: 'Holes one to nine', l: [0, 1, 2, 3, 4, 5, 6, 7, 8] }, { n: 'The Back Nine', w: 'Holes ten to eighteen', l: [9, 10, 11, 12, 13, 14, 15, 16, 17] }, { n: 'All Eighteen', w: 'Bring something to eat', l: [...HOLES.keys()] }, { n: 'Today\'s Three', w: 'Three holes, and another three tomorrow' }];
export const dayOf = () => Math.floor(Date.now() / 864e5), todays = (d) => { const L2 = []; let s = (d * 7919 + 13) % 99991; while (L2.length < 3) { s = (s * 48271 + 11) % 99991; const k = s % HOLES.length; if (!L2.includes(k)) L2.push(k); } return L2; };
export const COLS4 = ['#ffffff', '#8ff0a8', '#8fc8ff', '#ffb27a'];
export const golfOf = (c) => (c.x2.gf = c.x2.gf || { b: [], n: 0, r: 0 });
// one star for getting there at all, one for par, one for less than par
export const starsAt = (i, v) => (!v || v >= MOST ? 0 : v < HOLES[i].par ? 3 : v === HOLES[i].par ? 2 : 1), golfStars = (r) => HOLES.reduce((a, _, i) => a + starsAt(i, ((r && r.b) || [])[i]), 0);
export const openRound = (r, k) => k === 0 || k === 3 || (r && r.b && [0, 1, 2, 3, 4, 5, 6, 7, 8].every((i) => r.b[i] > 0));
// what is played, packed into one number: the round, plus ten for every rival; or a hundred and the number of a single hole
export function golfPlan(r, n) { n = Number.isInteger(n) ? n : 0; if (n >= 100) { const i = n - 100; return i < HOLES.length && r.b[i] > 0 ? { l: [i], one: 1, rv: 0, k: -1 } : { l: [0], one: 1, rv: 0, k: -1 }; } let k = n % 10, rv = Math.floor(n / 10); if (!ROUNDS[k] || k < 0 || !openRound(r, k)) k = 0; if (!(rv >= 0) || rv > RIVAL_IDS.length || rv > (r.r || 0) + 1) rv = 0; return { l: k === 3 ? todays(dayOf()) : ROUNDS[k].l, k, rv }; }
const int = (v, a, b) => (Number.isFinite(+v) ? Math.max(a, Math.min(b, Math.floor(+v))) : a);
export function cleanGolf(c) { const r = c.x2.gf; if (r === undefined) return; if (!r || typeof r !== 'object' || Array.isArray(r)) { delete c.x2.gf; return; } c.x2.gf = { b: (Array.isArray(r.b) ? r.b : []).slice(0, HOLES.length).map((v) => int(v, 0, MOST)), n: int(r.n, 0, 1e9), r: int(r.r, 0, RIVAL_IDS.length), ...(r.d ? { d: int(r.d, 0, 1e6), k: int(r.k, 0, 99) } : {}), ...(r.end ? { end: int(r.end, 1, 3) } : {}), ...(Array.isArray(r.td) ? { td: [int(r.td[0], 0, 1e6), int(r.td[1], 0, 99)] } : {}) }; }
export const GOLF_OPS = { gf(p, m) { const V = p.z && p.z.stage && p.z.stage.gf; if (!V) return; if (m.a === 'hit' && Number.isFinite(m.d) && Number.isFinite(m.k)) V.hit(p, m.d, m.k); else if (m.a === 'up') V.up(p); } };
