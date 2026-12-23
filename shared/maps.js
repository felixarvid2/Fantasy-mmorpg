// World maps. Terrain is generated from a seed with integer hashing, so server and client build the exact same map.
export const TERRAIN = ['meadow', 'moss', 'rustgrass', 'bog', 'dirt', 'path', 'mud', 'sand', 'redsand', 'cobble', 'flag', 'plaza', 'deck', 'deckrust', 'chrome', 'grate', 'snow', 'ice', 'ash', 'basalt', 'basaltc', 'voidf', 'voidtile', 'crystalf', 'marble', 'brickf', 'cave', 'litter', 'boards', 'dreamf', 'wetsand', 'azure', 'field'];
export const LIQUIDS = ['water', 'swamp', 'lava', 'coolant', 'void', 'sea', 'clouds'];
export const LIQ0 = 100;
const tid = (n) => { const i = TERRAIN.indexOf(n); return i >= 0 ? i : LIQ0 + LIQUIDS.indexOf(n); };

export const MAPS = {
  haven: {
    name: 'Hollowstar Haven', kind: 'town', size: 58, seed: 7, base: 'meadow', safe: true, spawn: [30, 35], ambient: [0.92, 0.94, 1.0], music: 'town', air: 'motes',
    portals: [{ x: 50, y: 32, to: 'meadow' }, { x: 9, y: 34, to: 'crucible' }],
    npcs: [
      { id: 'captain', name: 'Captain Halvard Rook', sprite: 'captain', x: 33, y: 29, d: 1, role: 'quest' },
      { id: 'oracle', name: 'Oracle Unit Seren', sprite: 'oracle', x: 26, y: 24, d: 2, role: 'evolve' },
      { id: 'scholar', name: 'Scholar Ozren', sprite: 'scholar', x: 22, y: 30, d: 1, role: 'reset' },
      { id: 'operator', name: 'Kestrel Operator Lune', sprite: 'operator', x: 34, y: 36, d: 2, role: 'operator' },
      { id: 'smith', name: 'Smith Borun', sprite: 'smith', x: 40, y: 24, d: 1, role: 'shop', shop: 'smith', refine: true },
      { id: 'armorer', name: 'Armorer Tilda Voss', sprite: 'armorer', x: 40, y: 38, d: 3, role: 'shop', shop: 'armorer' },
      { id: 'alchemist', name: 'Alchemist Pip Quillon', sprite: 'alchemist', x: 26, y: 41, d: 1, role: 'shop', shop: 'alchemist' },
    ],
  },
  meadow: { name: 'Glimmer Meadows', kind: 'field', size: 84, seed: 11, lv: [1, 10], base: 'meadow', patch: ['moss', 'dirt'], liquid: ['water', 0.7], path: 'path', ambient: [1, 1, 0.98], music: 'field', air: 'motes', trees: [['tree_a', 5], ['tree_b', 4], ['tree_c', 5], ['shroom_a', 1]], solid: [['rock_a', 2], ['rock_b', 1], ['cry_c', 1], ['bush_a', 4]], clutter: [['grass_a', 9], ['flower_c', 3], ['flower_r', 3], ['flower_v', 2], ['reed', 1]], wood: 0.5,
    portals: [{ x: 12, y: 42, to: 'haven' }, { x: 71, y: 40, to: 'rustwood' }], npcs: [], mobs: { glimmop: 20, moonhare: 14, buzzbit: 12, sporeling: 12, dewtoad: 9, petalwing: 9, honeymop: 5, puffcap: 7 } },
  rustwood: { name: 'Rustwood Thicket', kind: 'field', size: 88, seed: 23, lv: [11, 19], base: 'rustgrass', patch: ['moss', 'mud'], liquid: ['water', 0.77], path: 'dirt', ambient: [0.86, 0.8, 0.78], music: 'wood', air: 'leaves', trees: [['rust_a', 6], ['rust_b', 5], ['dead', 2], ['tree_b', 1]], solid: [['wreck', 1.6], ['rock_b', 2], ['bush_b', 3], ['pillar_b', 0.7], ['barrel', 0.8]], clutter: [['grass_b', 8], ['grass_a', 3], ['flower_v', 1]], wood: 0.44, boss: [66, 66, 'bramble'],
    portals: [{ x: 13, y: 44, to: 'meadow' }, { x: 74, y: 26, to: 'mire' }], npcs: [{ id: 'ranger', name: 'Ranger Ysolde', sprite: 'ranger', x: 20, y: 40, d: 1, role: 'quest' }], mobs: { gloombat: 10, rustwolf: 15, thornling: 11, cogbeetle: 11, raider: 11, hollowhare: 9, timbermimic: 6, mossgolem: 8 } },
  mire: { name: 'Luminous Mire', kind: 'field', size: 84, seed: 31, lv: [18, 25], base: 'bog', patch: ['moss', 'mud'], liquid: ['swamp', 0.58], path: 'mud', ambient: [0.55, 0.68, 0.72], music: 'wood', air: 'spores', trees: [['shroom_a', 5], ['shroom_b', 5], ['dead', 4]], solid: [['cry_v', 1], ['rock_b', 1.5], ['cry_c', 0.7]], clutter: [['reed', 7], ['grass_a', 4], ['flower_v', 2], ['flower_c', 2]], wood: 0.55, boss: [20, 66, 'mothergulp'],
    portals: [{ x: 12, y: 28, to: 'rustwood' }, { x: 71, y: 54, to: 'dunes' }], npcs: [], mobs: { mirejelly: 10, bogtoad: 11, leechworm: 12, venomcap: 10, fenwisp: 11, mirestalker: 11, gulper: 8, sporeacolyte: 8 } },
  dunes: { name: 'Chrome Dunes', kind: 'field', size: 92, seed: 43, lv: [26, 34], base: 'sand', patch: ['redsand', 'chrome'], liquid: ['coolant', 0.83], path: 'path', ambient: [1, 0.95, 0.85], music: 'dunes', air: 'sand', trees: [['cry_a', 3], ['dead', 1.5], ['rock_s', 5]], solid: [['ribs', 1], ['wreck', 0.8], ['pillar_b', 1.4], ['rock_s', 3]], clutter: [['dry', 8]], wood: 0.7, boss: [70, 20, 'sandmaw'],
    portals: [{ x: 13, y: 60, to: 'mire' }, { x: 46, y: 45, to: 'underhull' }, { x: 78, y: 70, to: 'frost' }], npcs: [{ id: 'nomad', name: 'Kadir of the Glass Road', sprite: 'nomad', x: 21, y: 57, d: 1, role: 'shop', shop: 'nomad' }, { id: 'kestrel_dunes', name: 'Kestrel Unit K-3', sprite: 'robot', x: 19, y: 64, d: 1, role: 'operator' }],
    mobs: { wisp: 11, scorpion: 13, vulturebot: 11, sandworm: 11, sunmantis: 11, miragejelly: 9, saltgolem: 8, dunechief: 8 } },
  underhull: { name: 'The Underhull', kind: 'dungeon', size: 80, seed: 57, lv: [34, 41], base: 'deck', patch: ['deckrust', 'grate'], walls: ['wall_a', 'wall_b', 'wall_c'], liquid: ['coolant', 0.8], ambient: [0.42, 0.48, 0.62], music: 'dungeon', air: 'sparks', props: [['console', 2], ['crate', 3], ['barrel', 3], ['lamp', 2]],
    portals: [{ x: 0, y: 0, to: 'dunes' }], npcs: [], mobs: { drone: 12, weldbug: 10, coolantmop: 10, cableworm: 10, crawler: 13, sparkwisp: 10, gunwalker: 9, cratemimic: 6, trooper: 13 }, bossMob: 'warden' },
  frost: { name: 'Frostglass Reach', kind: 'field', size: 90, seed: 61, lv: [42, 50], base: 'snow', patch: ['ice', 'ice'], liquid: ['water', 0.76], path: 'flag', ambient: [0.84, 0.92, 1.06], music: 'frost', air: 'snow', trees: [['pine_a', 7], ['pine_b', 2], ['cry_c', 1.5]], solid: [['rock_i', 4], ['cry_big', 1], ['cry_c', 1.5], ['pillar_b', 1]], clutter: [['dry', 3]], wood: 0.5, boss: [68, 68, 'aurorawyrm'],
    portals: [{ x: 14, y: 24, to: 'dunes' }, { x: 76, y: 40, to: 'foundry' }], npcs: [{ id: 'kestrel_frost', name: 'Kestrel Unit K-7', sprite: 'robot', x: 20, y: 28, d: 1, role: 'operator' }], mobs: { glacierhare: 9, icebat: 11, froststalker: 13, rimejelly: 10, icewraith: 11, frostdrake: 9, crystalgolem: 9, frostknight: 11 } },
  foundry: { name: 'Ember Foundry', kind: 'field', size: 88, seed: 71, lv: [49, 55], base: 'ash', patch: ['basaltc', 'basalt'], liquid: ['lava', 0.68], path: 'deckrust', ambient: [0.72, 0.52, 0.46], music: 'dungeon', air: 'embers', trees: [['rock_v', 6], ['cry_a', 2], ['dead', 1.5]], solid: [['wreck', 1.5], ['barrel', 1.5], ['crate', 1], ['pillar', 1], ['wall_c', 1]], clutter: [], wood: 0.62, boss: [20, 66, 'vulkar'],
    portals: [{ x: 13, y: 40, to: 'frost' }, { x: 74, y: 60, to: 'orbit' }], npcs: [{ id: 'kestrel_foundry', name: 'Kestrel Unit K-9', sprite: 'robot', x: 19, y: 44, d: 1, role: 'operator' }], mobs: { magmop: 11, cinderhound: 13, firemantis: 11, forgewalker: 9, ashwraith: 11, pyromancer: 10, emberdrake: 9, slaggolem: 9 } },
  orbit: { name: 'Shattered Orbit', kind: 'field', size: 90, seed: 83, lv: [53, 60], base: 'crystalf', patch: ['voidf', 'chrome'], liquid: ['void', 0.5], edge: 'void', path: 'chrome', ambient: [0.62, 0.58, 0.84], music: 'orbit', air: 'stars', trees: [['cry_v', 4], ['cry_c', 3], ['cry_r', 2]], solid: [['pillar', 2], ['cry_big', 1], ['console', 0.8]], clutter: [['flower_v', 2], ['flower_c', 2]], wood: 0.68,
    portals: [{ x: 14, y: 50, to: 'foundry' }, { x: 74, y: 30, to: 'core' }], npcs: [{ id: 'kestrel_orbit', name: 'Kestrel Unit K-12', sprite: 'robot', x: 20, y: 52, d: 1, role: 'operator' }], mobs: { comethare: 8, starwing: 11, nebulajelly: 11, starspawn: 12, sentinel: 10, lunarmantis: 11, voidworm: 11, prismite: 8, starknight: 11 } },
  core: { name: 'Core Sanctum', kind: 'field', size: 76, seed: 97, lv: [58, 63], base: 'voidf', patch: ['voidtile', 'basaltc'], liquid: ['void', 0.62], edge: 'void', path: 'voidtile', ambient: [0.46, 0.38, 0.62], music: 'boss', air: 'void', trees: [['spire', 6], ['cry_v', 3]], solid: [['pillar_v', 2], ['rock_v', 2]], clutter: [], wood: 0.62, boss: [56, 36, 'nhalzur'],
    portals: [{ x: 13, y: 38, to: 'orbit' }], npcs: [], mobs: { voidacolyte: 12, eclipsehound: 12, voidwraith: 11, watcher: 8, abyssdrake: 8, doomwalker: 8 } },
  crucible: { name: 'The Crucible', kind: 'arena', size: 44, seed: 5, base: 'cobble', pvp: true, ambient: [0.8, 0.76, 0.86], music: 'boss', air: 'embers', portals: [{ x: 22, y: 33, to: 'haven' }], npcs: [], mobs: {} },
};
export const MAP_IDS = Object.keys(MAPS);
export const WARP_COST = { haven: 0, meadow: 50, rustwood: 200, mire: 400, dunes: 700, underhull: 1100, frost: 1600, foundry: 2200, orbit: 2800, core: 3600, crucible: 0 };

// ---- integer hash noise
const h2 = (x, y, s) => { let h = Math.imul(x | 0, 374761393) ^ Math.imul(y | 0, 668265263) ^ Math.imul(s | 0, 1274126177); h = Math.imul(h ^ (h >>> 13), 1274126177); return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
export const hash = h2;
function noise(x, y, s) {
  const xi = Math.floor(x), yi = Math.floor(y), fx = x - xi, fy = y - yi, u = fx * fx * (3 - 2 * fx), v = fy * fy * (3 - 2 * fy);
  return (h2(xi, yi, s) * (1 - u) + h2(xi + 1, yi, s) * u) * (1 - v) + (h2(xi, yi + 1, s) * (1 - u) + h2(xi + 1, yi + 1, s) * u) * v;
}
const fbm = (x, y, s) => noise(x, y, s) * 0.6 + noise(x * 2.1, y * 2.1, s + 9) * 0.28 + noise(x * 4.3, y * 4.3, s + 21) * 0.12;
const pick = (list, r) => { let t = 0; for (const [, w] of list) t += w; r *= t; for (const [k, w] of list) { r -= w; if (r <= 0) return k; } return list[0][0]; };

const cache = {};
export function buildMap(id) {
  if (cache[id]) return cache[id];
  const M = MAPS[id], n = M.size, S = M.seed;
  const g = new Uint8Array(n * n).fill(tid(M.base)), block = new Uint8Array(n * n), keep = new Uint8Array(n * n), props = [];
  const at = (x, y) => y * n + x, inside = (x, y, m = 0) => x >= m && y >= m && x < n - m && y < n - m;
  const put = (k, x, y, solid = true) => { props.push({ k, x: x + 0.5, y: y + 0.5 }); if (solid) block[at(x, y)] = 1; };
  const disc = (cx, cy, r, f) => { for (let y = Math.floor(cy - r); y <= cy + r; y++) for (let x = Math.floor(cx - r); x <= cx + r; x++) if (inside(x, y) && (x - cx) ** 2 + (y - cy) ** 2 <= r * r + 0.3) f(at(x, y), x, y); };
  const road = (a, b, w, t) => {
    const L = Math.max(1, Math.ceil(Math.max(Math.abs(b[0] - a[0]), Math.abs(b[1] - a[1])) * 1.5));
    for (let i = 0; i <= L; i++) {
      const f = i / L, amp = 4 * f * (1 - f) * 7;
      const x = a[0] + (b[0] - a[0]) * f + (noise(f * 5, a[0] + b[1], S + 3) - 0.5) * amp, y = a[1] + (b[1] - a[1]) * f + (noise(f * 5, a[1] + b[0], S + 4) - 0.5) * amp;
      disc(x, y, w, (k) => { if (t != null) g[k] = t; keep[k] = 1; block[k] = 0; });
    }
  };
  const portals = M.portals.map((p) => ({ ...p }));
  let bossAt = null;

  if (M.kind === 'field') {
    const mg = 8;
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
      const k = at(x, y), p = fbm(x / 13, y / 13, S), q = fbm(x / 9 + 40, y / 9, S + 50), l = fbm(x / 10, y / 10 + 70, S + 100);
      if (p > 0.6) g[k] = tid(M.patch[0]); else if (q > 0.66) g[k] = tid(M.patch[1]);
      if (M.liquid && l > M.liquid[1]) { g[k] = tid(M.liquid[0]); block[k] = 1; }
      if (!inside(x, y, mg)) { block[k] = 1; if (M.edge && fbm(x / 5, y / 5, S + 8) > 0.24) g[k] = tid(M.edge); }
    }
    const c = [n / 2, n / 2], pts = portals.map((p) => [p.x, p.y]);
    for (const p of pts) road(p, c, 1.7, tid(M.path));
    for (let i = 0; i < 5; i++) { const a = [mg + 6 + h2(i, 1, S) * (n - 2 * mg - 12), mg + 6 + h2(i, 2, S) * (n - 2 * mg - 12)]; road(a, i ? c : pts[0], 1.3, i % 2 ? null : tid(M.path)); disc(a[0], a[1], 4.2, (k) => { if (g[k] >= LIQ0) g[k] = tid(M.base); block[k] = 0; if (h2(k, 3, S) > 0.3) keep[k] = 1; }); }
    if (M.boss) { const b = M.boss; road([b[0], b[1]], c, 1.6, tid(M.path)); disc(b[0], b[1], 6.5, (k) => { g[k] = tid(M.patch[0]); block[k] = 0; keep[k] = 1; }); bossAt = { x: b[0], y: b[1], mob: b[2] }; }
    for (const p of pts) disc(p[0], p[1], 3.4, (k) => { g[k] = tid(M.path); block[k] = 0; keep[k] = 1; });
    for (const q of M.npcs) disc(q.x, q.y, 1.8, (k) => { if (g[k] >= LIQ0) g[k] = tid(M.path); block[k] = 0; keep[k] = 1; });
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
      const k = at(x, y), r = h2(x, y, S + 5), liquid = g[k] >= LIQ0;
      if (liquid) continue;
      const border = !inside(x, y, mg);
      if (border) { if (inside(x, y, 1) && r < 0.3) put(pick(M.trees, h2(x, y, S + 6)), x, y); continue; }
      if (keep[k]) { if (r > 0.985 && M.clutter.length) put(pick(M.clutter, h2(x, y, S + 7)), x, y, false); continue; }
      const f = fbm(x / 8 + 20, y / 8 + 20, S + 30);
      if (f > M.wood && r < (M.dense || 0.26)) put(pick(M.trees, h2(x, y, S + 6)), x, y);
      else if (r < 0.025) put(pick(M.solid, h2(x, y, S + 6)), x, y);
      else if (r > 0.8 && M.clutter.length) put(pick(M.clutter, h2(x, y, S + 7)), x, y, false);
    }
  } else if (M.kind === 'dungeon') {
    block.fill(1);
    const rooms = [];
    for (let i = 0; i < 400 && rooms.length < 15; i++) {
      const w = 8 + Math.floor(h2(i, 1, S) * 7), h = 8 + Math.floor(h2(i, 2, S) * 7), x = 4 + Math.floor(h2(i, 3, S) * (n - w - 8)), y = 4 + Math.floor(h2(i, 4, S) * (n - h - 8));
      if (rooms.every((r) => x > r.x + r.w + 2 || r.x > x + w + 2 || y > r.y + r.h + 2 || r.y > y + h + 2)) rooms.push({ x, y, w, h, cx: x + (w >> 1), cy: y + (h >> 1) });
    }
    rooms.sort((a, b) => a.cx + a.cy - b.cx - b.cy);
    const fill = (x0, y0, w, h, t) => { for (let y = y0; y < y0 + h; y++) for (let x = x0; x < x0 + w; x++) if (inside(x, y, 2)) { block[at(x, y)] = 0; g[at(x, y)] = t; } };
    rooms.forEach((r, i) => fill(r.x, r.y, r.w, r.h, tid(i % 3 === 1 ? M.patch[0] : i % 4 === 3 ? 'chrome' : M.base)));
    const hall = (a, b) => { const x0 = Math.min(a.cx, b.cx), x1 = Math.max(a.cx, b.cx), y0 = Math.min(a.cy, b.cy), y1 = Math.max(a.cy, b.cy); fill(x0 - 1, a.cy - 1, x1 - x0 + 3, 3, tid(M.patch[1])); fill(b.cx - 1, y0 - 1, 3, y1 - y0 + 3, tid(M.patch[1])); };
    for (let i = 1; i < rooms.length; i++) { hall(rooms[i - 1], rooms[i]); if (i > 2 && i % 3 === 0) hall(rooms[i - 3], rooms[i]); }
    const first = rooms[0], last = rooms[rooms.length - 1];
    portals[0].x = first.cx; portals[0].y = first.cy;
    bossAt = { x: last.cx, y: last.cy, mob: M.bossMob };
    const door = (x, y) => rooms.some((r) => (Math.abs(x - r.cx) < 3 || Math.abs(y - r.cy) < 3));
    for (const r of rooms) for (let y = r.y; y < r.y + r.h; y++) for (let x = r.x; x < r.x + r.w; x++) {
      const e = x === r.x || y === r.y || x === r.x + r.w - 1 || y === r.y + r.h - 1;
      if (e && !door(x, y) && h2(x, y, S + 8) < 0.22 && !block[at(x, y)]) put(pick(M.props, h2(x, y, S + 9)), x, y);
    }
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (block[at(x, y)] && !props.some((p) => p.x === x + 0.5 && p.y === y + 0.5)) {
      let near = false;
      for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) if (inside(x + dx, y + dy) && !block[at(x + dx, y + dy)]) near = true;
      if (near) props.push({ k: M.walls[h2(x, y, S) < 0.16 ? 1 : h2(x, y, S) < 0.26 ? 2 : 0], x: x + 0.5, y: y + 0.5 });
      else g[at(x, y)] = LIQ0 + LIQUIDS.indexOf('void');
    }
  } else if (M.kind === 'arena') {
    const c = n / 2;
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const d = Math.hypot(x - c, y - c), k = at(x, y); if (d > 14) { block[k] = 1; g[k] = d > 15.5 ? tid('lava') : tid('basaltc'); } else if (d < 5) g[k] = tid('voidtile'); }
    for (let i = 0; i < 16; i++) { const a = (i / 16) * 6.2832; put(i % 2 ? 'pillar_v' : 'banner', Math.round(c + 14.4 * Math.cos(a)), Math.round(c + 14.4 * Math.sin(a))); }
    for (const [x, y] of [[-6, -6], [6, 6], [-6, 6], [6, -6]]) put('rock_v', c + x, c + y);
  } else { // the town, laid out by hand
    const c = 30;
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const k = at(x, y); if (fbm(x / 9, y / 9, S) > 0.62) g[k] = tid('moss'); if (!inside(x, y, 6)) block[k] = 1; if (fbm(x / 10, y / 10 + 30, S + 2) > 0.74 && Math.hypot(x - c, y - c) > 17) { g[k] = tid('water'); block[k] = 1; } }
    const area = (x0, y0, x1, y1, t) => { for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) { g[at(x, y)] = tid(t); block[at(x, y)] = 0; keep[at(x, y)] = 1; } };
    area(8, 32, 51, 35, 'flag'); area(29, 18, 32, 48, 'flag'); area(20, 21, 42, 23, 'flag'); area(22, 42, 42, 44, 'flag'); area(21, 23, 23, 42, 'flag'); area(40, 23, 42, 42, 'flag');
    disc(c + 0.5, c + 1.5, 7.6, (k) => { g[k] = tid('cobble'); keep[k] = 1; block[k] = 0; });
    disc(c + 0.5, c + 1.5, 5, (k) => { g[k] = tid('plaza'); });
    area(19, 17, 33, 20, 'deck');
    const big = (k, x, y, r) => { props.push({ k, x: x + 0.5, y: y + 0.5, r }); for (let j = y - r; j <= y + r; j++) for (let i = x - r; i <= x + r; i++) { block[at(i, j)] = 1; keep[at(i, j)] = 1; } };
    props.push({ k: 'hull', x: 26, y: 14, r: 4 }); for (let y = 11; y <= 16; y++) for (let x = 21; x <= 31; x++) { block[at(x, y)] = 1; keep[at(x, y)] = 1; }
    big('core', 30, 30, 1);
    for (const [k, x, y] of [['house_a', 37, 17], ['house_b', 45, 19], ['house_b', 16, 26], ['house_a', 15, 40], ['house_a', 46, 40], ['house_b', 37, 48], ['house_a', 24, 48], ['house_b', 46, 27]]) big(k, x, y, 1);
    for (const [k, x, y] of [['stall_a', 38, 26], ['stall_b', 38, 40], ['stall_a', 24, 39]]) big(k, x, y, 0);
    for (const [k, x, y] of [['lamp', 25, 31], ['lamp', 36, 31], ['lamp_a', 28, 25], ['lamp_a', 33, 37], ['lamp', 28, 37], ['lamp_a', 44, 31], ['lamp_a', 16, 31], ['lamp', 28, 45], ['lamp', 33, 45], ['banner', 47, 31], ['banner', 47, 36], ['crate', 39, 27], ['barrel', 41, 26], ['crate', 42, 26], ['crate', 39, 41], ['barrel', 23, 38], ['console', 24, 21], ['console', 28, 21]]) put(k, x, y);
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
      const k = at(x, y), r = h2(x, y, S + 5);
      if (g[k] >= LIQ0 || keep[k] || (block[k] && inside(x, y, 6))) continue;
      if (!inside(x, y, 6)) { if (inside(x, y, 1) && r < 0.34) put(pick([['tree_a', 4], ['tree_b', 4], ['tree_c', 3], ['cry_c', 0.4]], h2(x, y, S + 6)), x, y); } else if (r < 0.05) put(pick([['tree_a', 3], ['tree_c', 3], ['bush_a', 4], ['cry_c', 1]], h2(x, y, S + 6)), x, y);
      else if (r > 0.72) put(pick([['grass_a', 7], ['flower_c', 2], ['flower_r', 2], ['flower_v', 2]], h2(x, y, S + 7)), x, y, false);
    }
  }
  for (const p of portals) props.push({ k: 'gate', x: p.x + 0.5, y: p.y + 0.5, portal: p.to });
  for (const q of M.npcs) block[at(q.x, q.y)] = 1;
  // everything walkable must be reachable from the first portal
  const seen = new Uint8Array(n * n), st = [at(portals[0].x, portals[0].y)];
  seen[st[0]] = 1;
  while (st.length) { const k = st.pop(), x = k % n, y = (k / n) | 0; for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const q = at(x + dx, y + dy); if (inside(x + dx, y + dy) && !block[q] && !seen[q]) { seen[q] = 1; st.push(q); } } }
  const free = [];
  for (let k = 0; k < n * n; k++) { if (!seen[k]) block[k] = 1; else free.push(k); }
  return (cache[id] = { id, n, g, block, props, portals, npcs: M.npcs, bossAt, free, def: M });
}
export const walkable = (m, x, y) => x >= 0 && y >= 0 && x < m.n && y < m.n && !m.block[(y | 0) * m.n + (x | 0)];

// straight line of sight between two points
export function sight(m, x0, y0, x1, y1) {
  const L = Math.ceil(Math.hypot(x1 - x0, y1 - y0) * 3);
  for (let i = 1; i < L; i++) if (!walkable(m, x0 + ((x1 - x0) * i) / L, y0 + ((y1 - y0) * i) / L)) return false;
  return true;
}
// A* over tiles (8 directions, no corner cutting), then string-pulled. Returns [[x, y], ...] without the start.
export function findPath(m, sx, sy, tx, ty, max = 1600) {
  const n = m.n; sx = Math.max(0, Math.min(n - 1, sx | 0)); sy = Math.max(0, Math.min(n - 1, sy | 0));
  const ex = tx, ey = ty; tx |= 0; ty |= 0;
  if (tx < 0 || ty < 0 || tx >= n || ty >= n) return [];
  if (!walkable(m, tx, ty)) { // aim for the nearest free tile
    let best = null, bd = 1e9;
    for (let r = 1; r <= 4 && !best; r++) for (let y = ty - r; y <= ty + r; y++) for (let x = tx - r; x <= tx + r; x++) if (walkable(m, x, y)) { const d = (x - ex) ** 2 + (y - ey) ** 2 + ((x - sx) ** 2 + (y - sy) ** 2) * 0.01; if (d < bd) { bd = d; best = [x, y]; } }
    if (!best) return [];
    [tx, ty] = best;
  }
  if (sx === tx && sy === ty) return [[walkable(m, ex, ey) ? ex : tx + 0.5, walkable(m, ex, ey) ? ey : ty + 0.5]];
  const s = sy * n + sx, e = ty * n + tx, G = new Map([[s, 0]]), from = new Map(), heap = [[0, s]], closed = new Set();
  const H = (k) => { const dx = Math.abs((k % n) - tx), dy = Math.abs(((k / n) | 0) - ty); return Math.max(dx, dy) + 0.414 * Math.min(dx, dy); };
  let it = 0, bestK = s, bestH = H(s);
  while (heap.length && it++ < max) {
    const top = heap[0], last = heap.pop();
    if (heap.length) { heap[0] = last; let i = 0; for (;;) { let c = 2 * i + 1; if (c >= heap.length) break; if (c + 1 < heap.length && heap[c + 1][0] < heap[c][0]) c++; if (heap[c][0] >= heap[i][0]) break; [heap[c], heap[i]] = [heap[i], heap[c]]; i = c; } }
    const k = top[1]; if (closed.has(k)) continue; closed.add(k);
    if (k === e) { bestK = e; break; }
    const hh = H(k); if (hh < bestH) { bestH = hh; bestK = k; }
    const x = k % n, y = (k / n) | 0, gk = G.get(k);
    for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) {
      if (!dx && !dy) continue;
      if (!walkable(m, x + dx, y + dy) || (dx && dy && (!walkable(m, x + dx, y) || !walkable(m, x, y + dy)))) continue;
      const q = (y + dy) * n + x + dx, c = gk + (dx && dy ? 1.414 : 1);
      if (c < (G.get(q) ?? 1e9)) { G.set(q, c); from.set(q, k); heap.push([c + H(q), q]); let i = heap.length - 1; while (i) { const p = (i - 1) >> 1; if (heap[p][0] <= heap[i][0]) break; [heap[p], heap[i]] = [heap[i], heap[p]]; i = p; } }
    }
  }
  const pts = []; let k = bestK;
  while (k !== s && k != null) { pts.push([(k % n) + 0.5, ((k / n) | 0) + 0.5]); k = from.get(k); }
  pts.reverse();
  if (bestK === e && pts.length && walkable(m, ex, ey) && (ex | 0) === tx && (ey | 0) === ty) pts[pts.length - 1] = [ex, ey];
  const out = []; let cx = sx + 0.5, cy = sy + 0.5, i = 0;
  while (i < pts.length) { let j = Math.min(pts.length - 1, i + 14); while (j > i && !wide(m, cx, cy, pts[j][0], pts[j][1])) j--; out.push(pts[j]); [cx, cy] = pts[j]; i = j + 1; }
  return out;
}
function wide(m, x0, y0, x1, y1) { // line of sight with a little shoulder room
  const dx = x1 - x0, dy = y1 - y0, L = Math.hypot(dx, dy) || 1, nx = (-dy / L) * 0.28, ny = (dx / L) * 0.28;
  return sight(m, x0 + nx, y0 + ny, x1 + nx, y1 + ny) && sight(m, x0 - nx, y0 - ny, x1 - nx, y1 - ny) && sight(m, x0, y0, x1, y1);
}
