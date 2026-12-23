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
export const clockText = (clock) => { const m = Math.floor(timeOfDay(clock) * 1440); return `${String(Math.floor(m / 60)).padStart(2, '0')}:${String(Math.floor((m % 60) / 10) * 10).padStart(2, '0')}`; };
