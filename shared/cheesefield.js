// Where the Cheese War is fought: one road between two villages, with a brook across the middle.
import { plan } from './plans.js';

export const WAR = { lv: 8, team: 5, reach: 3.1, goal: 22, time: 300, over: 45, wait: 6, count: 8 };
export const SIDES = [{ n: 'Upper Nettle', c: '#5fa8ff' }, { n: 'Lower Nettle', c: '#ff6a5a' }];
export const MID = [46.5, 27.5];
const HW = 36, HH = 17, EX = 30.5, EY = 12, /* the field, and the wood that keeps it in */ hash = (a, b, s) => { const v = Math.sin(a * 127.1 + b * 311.7 + s * 74.7) * 43758.5; return v - Math.floor(v); };
export const at = (a, b) => [MID[0] + a, MID[1] + b]; // the middle of the bridge is 0, 0. Upper Nettle has got the end where a is small
const brook = (a, b) => Math.abs(a - 1.4 * Math.sin(b * 0.42)) < 1.5, bridge = (b) => Math.abs(b) < 2.1 || Math.abs(Math.abs(b) - 7.5) < 0.9, out = (a, b) => Math.abs(a) > EX || Math.abs(b) > EY - 0.5, lane = (b) => Math.abs(b) < 1.7, side = (a, b) => Math.abs(Math.abs(b) - 7.5) < 0.9 && Math.abs(a) < 19;
const cross = (a, b) => Math.abs(b) < 8.4 && [-18, -9, 9, 18].some((q) => Math.abs(a - q) < 0.9), more = [], put = (k, a, b, o) => { const [x, y] = at(a, b); more.push({ k, x, y, ...o }); };
const free = (a, b) => !lane(b) && !side(a, b) && !cross(a, b) && !(Math.abs(a) < 3.4) && Math.abs(a) < 24;
for (const s of [-1, 1]) { // the same on both sides, or there would be a war about that as well
  put(s < 0 ? 'cw_gate0' : 'cw_gate1', s * 25, 0, { open: 1 }); for (const b of [-4, 4]) for (const a of [21, 16.2, 14.2, 12.2, 7, 5]) put('fence', s * a, b); for (const b of [-6.4, 6.4]) put(s < 0 ? 'cw_flag0' : 'cw_flag1', s * 21, b); put('cw_stand', s * 11.5, -10.2); put('barrel', s * 13.2, 5.4); put('crate', s * 14.2, -5.5); put('crate', s * 6.4, 5.4); put('barrel', s * 5.8, -5.6); put('gl_hay', s * 16.4, 5.6); put('gl_hay', s * 7.2, -5.2);
  put(s < 0 ? 'house_a' : 'house_b', s * 29, -7); put(s < 0 ? 'house_b' : 'house_a', s * 29, 7);
}
const edge = (a, b) => Math.abs(a) > HW - 1.5 + 1.2 * Math.sin(b * 0.6) || Math.abs(b) > HH - 1.4 + 1.1 * Math.sin(a * 0.45), wet = (a, b) => Math.abs(a) < 4 && brook(a, b);
for (let b = -HH; b <= HH; b += 1) for (let a = -HW; a <= HW; a += 1) { const h = hash(a, b, 3); if (edge(a, b) || (Math.abs(a) < 3.5) || (Math.abs(Math.abs(a) - 29) < 3 && Math.abs(Math.abs(b) - 7) < 3)) continue; if (out(a, b) ? h < 0.34 : Math.abs(b) > 9 && Math.abs(a) < 27 && !(b < 0 && Math.abs(Math.abs(a) - 11.5) < 4) && h < 0.09) put(['tree_a', 'tree_c', 'tree_b', 'bush_b', 'bush_a'][Math.floor(hash(a, b, 9) * 5)], a, b); }
const yard = (a, b) => Math.hypot(Math.abs(a) - 27, b) < 3.2 || (Math.abs(a) > 25 && Math.abs(b) < 7.5 && Math.abs(Math.abs(a) - 27) < 0.9), tile = (a, b) => { const h = hash(a, b, 5); if (edge(a, b)) return ' '; if (wet(a, b)) return bridge(b) && !out(a, b) ? 'b' : ' '; if (out(a, b)) return 'm'; if (lane(b) || side(a, b) || cross(a, b) || yard(a, b)) return ','; return free(a, b) && h < 0.14 ? 'G' : h < 0.18 ? 'R' : h < 0.22 ? 'V' : '.'; };
plan('cheese', { name: 'The Cheese Field', sub: 'Five against five', base: 'meadow', patch: 'path', sea: 'water', music: 'cheese', ambient: [1.05, 1, 0.94], air: 'pollen', spawn: at(-27, 0).map(Math.floor), key: { b: [null, 'boards'], m: [null, 'meadow', 0], G: ['grass_a', 'meadow', 1], R: ['flower_r', 'meadow', 1], V: ['flower_v', 'meadow', 1] },
  plan: Array.from({ length: 2 * HH + 1 }, (_, j) => Array.from({ length: 2 * HW + 1 }, (_, i) => tile(i - HW, j - HH)).join('')), more });

