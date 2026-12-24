// Rooms drawn by hand for the scripted tales. One character is one tile.
//   space nothing (void)   . floor   , the other floor   # wall   letters come from `key`: [prop, floor, walk?]
const room = (o) => ({ kind: 'plan', inst: true, base: 'boards', sea: 'void', portals: [], npcs: [], ambient: [0.8, 0.78, 0.8], music: 'haven', ...o });
const H = (s) => [`wall_h0${s}`, `wall_h0${s}`, `wall_h1${s}`, `wall_h0${s}`, `wall_h2${s}`];
export const PLANS = {}, PAD = 10; // a room's first character lands on tile 10, 10
export const plan = (id, o) => { PLANS[id] = room({ size: 2 * PAD + Math.max(o.plan.length, ...o.plan.map((r) => r.length)), seed: 700 + Object.keys(PLANS).length, ...o }); };
export { H };
export function layPlan({ M, n, S, g, block, props, at, tid, h2 }) {
  const rows = M.plan, ox = PAD, oy = PAD; block.fill(1); g.fill(tid(M.sea));
  rows.forEach((row, j) => [...row].forEach((c, i) => {
    if (c === ' ') return; const x = i + ox, y = j + oy, k = at(x, y), q = M.key && M.key[c]; block[k] = 0; g[k] = tid(c === ',' && M.patch ? M.patch : (q && q[1]) || M.base);
    if (c === '#') { block[k] = 1; const w = (M.key && M.key['#']) || M.walls; props.push({ k: w[Math.floor(h2(x, y, S) * w.length)], x: x + 0.5, y: y + 0.5 }); } else if (q && q[0]) { props.push({ k: q[0], x: x + 0.5, y: y + 0.5, ...(q[3] || {}) }); if (!q[2]) block[k] = 1; } else if (q && q[2] === 0) block[k] = 1;
  }));
  for (const p of M.more || []) { props.push({ ...p }); if (p.k[1] !== '_' && !p.open) block[at(p.x | 0, p.y | 0)] = 1; }
}
