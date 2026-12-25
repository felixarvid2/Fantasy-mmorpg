// Day and night. One day lasts 24 minutes; the server sends its clock with every map change.
export const DAY = 1440;
const KEYS = [ // [time of day, light colour, sun strength, shadow length, night]
  [0.0, [0.44, 0.52, 0.86], 0.25, 0.5, 1], [0.2, [0.5, 0.54, 0.84], 0.2, 0.9, 0.9], [0.26, [1.0, 0.8, 0.76], 0.6, 1, 0.25], [0.33, [1.0, 0.98, 0.92], 0.95, 0.55, 0], [0.5, [1.03, 1.02, 0.98], 1, 0.15, 0],
  [0.68, [1.02, 0.96, 0.86], 0.95, 0.6, 0], [0.75, [1.02, 0.74, 0.6], 0.7, 1, 0.3], [0.81, [0.66, 0.54, 0.8], 0.3, 1, 0.75], [0.87, [0.46, 0.53, 0.86], 0.25, 0.6, 1], [1.0, [0.44, 0.52, 0.86], 0.25, 0.5, 1],
];
export const timeOfDay = (clock) => (((clock / DAY + 0.36) % 1) + 1) % 1;
export function sky(clock) {
  const t = timeOfDay(clock); let i = 0; while (i < KEYS.length - 2 && KEYS[i + 1][0] <= t) i++; const a = KEYS[i], b = KEYS[i + 1], f = (t - a[0]) / (b[0] - a[0]), m = (x, y) => x + (y - x) * f;
  return { t, amb: a[1].map((v, k) => m(v, b[1][k])), sun: m(a[2], b[2]), long: m(a[3], b[3]), night: m(a[4], b[4]) };
}
// Weather comes in three-minute spells that everyone in an area shares, worked out from the clock alone.
const WX = { haven: ['rain', 0.2], meadow: ['rain', 0.26], rustwood: ['rain', 0.36], mire: ['rain', 0.5], coast: ['rain', 0.3], dome: ['rain', 0.42], vael: ['rain', 0.12], keep: ['rain', 0.3], warrens: ['rain', 0.72], gloam: ['rain', 0.22], isles: ['rain', 0.24], yule: ['blizzard', 0.12], dunes: ['sand', 0.4], frost: ['blizzard', 0.45], foundry: ['ash', 0.4], orbit: ['starfall', 0.45], orchard: ['rain', 0.45], copper: ['sand', 0.24], inkwood: ['rain', 0.3], verdigris: ['rain', 0.5], willow: ['rain', 0.16], ebb: ['fog', 0.34], salt: ['fog', 0.24], dream: ['starfall', 0.4], lastlight: ['starfall', 0.3], leftover: ['rain', 0.24], nightglass: ['starfall', 0.5], hush: ['fog', 0.3] };
const roll = (map, n) => { let h = n * 374761393; for (const c of map) h = Math.imul(h ^ c.charCodeAt(0), 668265263); h = Math.imul(h ^ (h >>> 13), 1274126177); return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
export function weatherAt(map, clock) {
  const W = WX[map]; if (!W) return null; const n = Math.floor(clock / 180), f = (clock % 180) / 180, on = (k) => k > 1 && roll(map, k) < W[1]; if (!on(n)) return null;
  return { k: W[0], p: Math.min(1, on(n - 1) ? 1 : f * 9, on(n + 1) ? 1 : (1 - f) * 9) };
}
// everywhere that has got one of these kinds of weather at the moment
export const WET_MAPS = (clock, kinds) => Object.keys(WX).filter((k) => kinds.includes(WX[k][0]) && weatherAt(k, clock)).map((k) => [k, WX[k][0]]);
export const clockText = (clock) => { const m = Math.floor(timeOfDay(clock) * 1440); return `${String(Math.floor(m / 60)).padStart(2, '0')}:${String(Math.floor((m % 60) / 10) * 10).padStart(2, '0')}`; };
