// Cloudline Downs: a racecourse on a flat island, tied to Skyharbor Vael by one bridge and a great deal of money.
import { plan } from './plans.js';
export const TRACK = { x0: 15.4, x1: 52.5, y0: 13.5, lanes: 6 }; // lane i runs along y0 + i
const W = 48, line = (f) => Array.from({ length: W }, (_, i) => f(i)).join(''), turf = line((i) => (i < 3 || i > 44 ? '.' : i % 8 < 4 ? 'T' : 't')), more = [];
for (let i = 0; i < 6; i++) { more.push({ k: `dr_box${i}`, x: 14.5, y: 13.5 + i }); for (const x of [0, 1]) more.push({ k: 'f_cheq', x: TRACK.x1 + x * 0.9, y: 13.5 + i, al: 1 }); }
for (let i = 0; i <= 6; i++) for (let x = 16; x < 52; x += 1.5) if (i % 6) more.push({ k: 'f_lane', x, y: 13 + i, al: 0.8 });
for (let x = 13; x < 55; x++) for (const [y, p] of [[12.5, 'dr_post'], [19.5, 'dr_post2']]) more.push(x === 52 ? { k: p, x: x + 0.5, y } : { k: 'dr_rail', x: x + 0.5, y });
for (let x = 0; x < 14; x++) more.push({ k: x % 5 === 2 ? 'dr_seat' : 'dr_stand', x: 17.5 + x * 2.5, y: 10.4 });
plan('derby', {
  name: 'Cloudline Downs', inst: false, safe: true, sea: 'clouds', base: 'skygrass', patch: 'path', ambient: [1.05, 1.03, 1.0], music: 'derby', air: 'petals', rays: '#fff4d0', spawn: [34, 25], key: {
    T: ['', 'field', 0], t: ['', 'skygrass', 0], x: ['', 'boards', 0], r: ['', 'path', 0], B: ['dr_booth', 'path'], O: ['dr_board', 'path'], C: ['dr_cup', 'plaza'], P: ['', 'plaza', 1], a: ['stall_a', 'path'], b: ['stall_b', 'path'], l: ['lamp_a', 'path'], p: ['planter', 'skygrass'], v: ['planter_v', 'skygrass'], n: ['bench', 'skygrass'], F: ['is_flags', 'skygrass'], A: ['is_tree', 'skygrass'], i: ['is_tree2', 'skygrass'], K: ['is_kite2', 'skygrass'], q: ['is_kite', 'skygrass'], M: ['is_balloon', 'skygrass'], m: ['is_balloon2', 'skygrass'], S: ['is_sock', 'skygrass'], f: ['flower_c', 'skygrass', 1], g: ['flower_r', 'skygrass', 1], w: ['fountain', 'plaza'],
  },
  plan: [
    '  A.f.xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx.f.i ',
    ' ...,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,. ',
    '...rrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrr...', turf, turf, turf, turf, turf, turf,
    '...rrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrr...',
    'S.,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,..q',
    '.,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,.',
    '.,,lf.F.p,,,a,,,l,O,,B,,l,PPPPP,l,,b,,,p.F..l,,.',
    ' .,,..n.g,,,,,,,,,,,,,,,,,PPCPP,,,,,,,,,g.n..,,. ',
    ' .f,,,,,,,,,,,,,,,,,,,,,,,PPPPP,,,,,,,,,,,,,,,f. ',
    '  A..f.K..,,,,,l,,,,,,,l,,,,,,,,l,,,,...M...i.  ',
    '   i.g..v..,,,,,,,,,,,,,,,,,,,,,,,,..v..f..A    ',
    '      A.....fn..g.i.,,,,,,.A.f..n..i....g       ',
    '         ..i....    .,,,,.    ....A...          ',
    '                     ,,,,                       ',
    '                     ,,,,                       ',
  ], more, portals: [{ x: 32, y: 29, to: 'vael' }], npcs: [{ id: 'bookmaker', name: 'Penny Odds', sprite: 'fk_dandy', x: 32, y: 23, d: 1, role: 'derby' }, { id: 'groom', name: 'Groom Fennick', sprite: 'fk_gardener', x: 17, y: 21, d: 2, role: 'groom' }, { id: 'caller', name: 'Old Halloo, who Calls the Race', sprite: 'fk_elder', x: 50, y: 21, d: 6 }],
});
