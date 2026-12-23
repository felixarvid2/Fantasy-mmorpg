// Hand-drawn sets. The first character of a plan lands on tile 10, 10.
import { plan, H } from '../plans.js';
const car = 9, cars = 5, rowOf = (mid) => Array.from({ length: cars }, () => '.'.repeat(car)).join(mid);
plan('set_train', { name: 'The Cloudline Express', base: 'deckrust', patch: 'grate', sea: 'clouds', spawn: [12, 12], ambient: [1.02, 0.94, 0.86], plan: [rowOf('  '), rowOf('  '), rowOf(',,'), rowOf('  '), rowOf('  ')] });
plan('set_salon', { name: 'The Skyharbor Club', base: 'marble', patch: 'mosaic', walls: H('b'), dim: true, spawn: [16, 18], ambient: [0.9, 0.84, 0.82], plan: [
  '###############',
  '#.............',
  '#.............',
  '#...,,,,,,....',
  '#...,,,,,,....',
  '#...,,,,,,....',
  '#...,,,,,,....',
  '#.............',
  '#.............',
  '#.............',
] });
plan('set_clock', { name: 'The Last Minute', base: 'boards', patch: 'brickf', walls: ['wall_g', 'wall_g', 'wall_g2', 'wall_g3'], dim: true, spawn: [16, 17], ambient: [0.84, 0.72, 0.6], air: 'steam', plan: [
  '#############',
  '#...........',
  '#...,,,,,...',
  '#..,,,,,,,..',
  '#..,,,,,,,..',
  '#..,,,,,,,..',
  '#...,,,,,...',
  '#...........',
  '#...........',
] });
plan('set_court', { name: 'The High Court of Vael', base: 'marble', patch: 'plaza', walls: H('b'), dim: true, spawn: [16, 20], ambient: [0.92, 0.88, 0.86], plan: [
  '##############',
  '#............',
  '#............',
  '#...,,,,,....',
  '#...,,,,,....',
  '#...,,,,,....',
  '#...,,,,,....',
  '#...,,,,,....',
  '#............',
  '#............',
  '#............',
  '#............',
] });
