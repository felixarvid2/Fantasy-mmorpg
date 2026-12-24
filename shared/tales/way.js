// The road of the last tale: marble over the clouds, just wide enough for two.
import { plan } from '../plans.js';
const W = 58, H = 21;
export const road = (x) => 10 + 3.4 * Math.sin((x - 9) / 5.2);
const inside = (x, y) => Math.hypot(x - 6, y - 10) < 5.2 || Math.hypot(x - 50, y - road(50)) < 5.6 || (x > 6 && x < 50 && Math.abs(y - road(x)) < 1.9);
export const STONES = [17, 24, 31, 38, 44];
plan('set_dawn', { name: 'The Way Round', base: 'marble', patch: 'mosaic', sea: 'clouds', spawn: [16, 20], ambient: [0.86, 0.84, 1.12], air: 'motes', plan: Array.from({ length: H }, (_, y) => Array.from({ length: W }, (_, x) => (!inside(x, y) ? ' ' : Math.hypot(x - 6, y - 10) < 2.6 || Math.hypot(x - 50, y - road(50)) < 2.6 ? ',' : '.')).join('')) });
