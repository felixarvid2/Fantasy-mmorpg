// Behind twelve windows. The walls are done in crayon, and there is nobody who has ever seen the stairs.
import { room, strip, AT } from '../craft/sets.js';
const YEL = ['tw_wall', 'tw_wall1', 'tw_wall', 'tw_wall2'], PINK = ['tw_wallp', 'tw_wallp1', 'tw_wallp', 'tw_wallp2'], BLUE = ['tw_wallb', 'tw_wallb1', 'tw_wallb', 'tw_wallb2'];
const EVE = [1.0, 0.84, 0.72], NIGHT = [0.62, 0.62, 0.92], all = { p: 0.5, air: 'motes', sea: 'clouds' };
room('w_kettle', 'The First Window', 13, 11, 'crayboard', 'crayrug', YEL, { ...all, deco: 'fu_books fu_plant fu_lamp', ambient: EVE, f: (i, j) => (i > 3 && i < 9 && j > 3 && j < 8 ? ',' : '.') });
room('w_under', 'The Second Window', 15, 11, 'craynight', 'crayrug', YEL, { ...all, deco: 'yl_gift tw_yarnb fu_lava dr_box1', ambient: NIGHT, f: (i, j) => ((i - 7) ** 2 + (j - 5) ** 2 < 7 ? ',' : '.') });
room('w_wall', 'The Third Window', 17, 11, 'crayboard', 'crayrug', YEL, { ...all, deco: 'fu_books fu_plant2 fu_chair', ambient: EVE, f: (i, j) => (i === 8 ? '.' : (i > 1 && i < 6 && j > 3 && j < 8) || (i > 10 && i < 15 && j > 3 && j < 8) ? ',' : '.') });
room('w_bowl', 'The Fourth Window', 15, 12, 'craytile', 'crayboard', YEL, { ...all, deco: 'fu_books', p: 0.2, ambient: [0.86, 0.94, 1.04], air: 'bubbles' });
room('w_cake', 'The Fifth Window', 13, 14, 'crayboard', 'craytile', PINK, { ...all, deco: 'fu_plant hu_frame', p: 0.3, ambient: NIGHT, f: (i, j) => (j < 3 ? ',' : '.') });
room('w_wool', 'The Sixth Window', 15, 13, 'crayboard', 'crayrug', PINK, { ...all, deco: 'tw_yarn tw_yarnb fu_lamp fu_books', ambient: EVE, f: (i, j) => ((i - 7) ** 2 + (j - 6) ** 2 < 28 ? ',' : '.') });
room('w_fuse', 'The Seventh Window', 14, 12, 'crayrug', 'craytile', PINK, { ...all, deco: 'fu_sofa fu_books hu_frame fu_plant', ambient: [0.5, 0.48, 0.72], f: (i, j) => (i > 3 && i < 10 && j > 2 && j < 9 ? ',' : '.') });
room('w_word', 'The Eighth Window', 17, 12, 'crayboard', 'drawing', PINK, { ...all, deco: 'fu_books fu_books fu_lamp ik_stack2', p: 0.7, ambient: EVE });
room('w_play', 'The Ninth Window', 15, 12, 'crayboard', 'crayrug', BLUE, { ...all, deco: 'fu_lamp dr_box1 dr_box3', p: 0.3, ambient: [0.84, 0.74, 0.9], f: (i, j) => ((i - 7) ** 2 / 14 + (j - 3) ** 2 / 5 < 1 ? ',' : '.') });
room('w_move', 'The Tenth Window', 14, 12, 'crayboard', 'drawing', BLUE, { ...all, deco: '', ambient: [1.02, 0.96, 0.92], f: (i, j) => (i > 2 && i < 11 && j > 2 && j < 9 ? ',' : '.') });
room('w_cots', 'The Eleventh Window', 17, 13, 'craynight', 'crayrug', BLUE, { ...all, deco: 'tw_yarn yl_gift2 fu_lava', p: 0.3, ambient: [0.5, 0.52, 0.86] });
room('w_draw', 'The Twelfth Window', 15, 13, 'drawing', 'drawing', BLUE, { ...all, deco: '', ambient: [1.0, 0.94, 0.88] });
// outside, in the snow, and a long way to the right of it: the room that has got no window
strip('w_door', 'In Front of the House', 36, 13, 'snow', 'crayboard', { walls: ['tw_wall', 'tw_wallp1', 'tw_wallb', 'tw_wallp', 'tw_wall1', 'tw_wallb1'], sea: 'void', deco: 'yl_pine lamp yl_snowman2 bench', p: 0.3, ambient: [0.62, 0.62, 0.98], air: 'snow', f: (x, y) => { const a = (x + 18) / 15.2, b = y / 12.2; if (a * a + b * b < 1) return '.'; const i = x - 19, j = y; return i >= -8 && i <= 8 && j >= -5 && j <= 6 ? ',' : (i === -9 && j >= -6 && j <= 6) || (j === -6 && i >= -9 && i <= 8) ? '#' : ' '; }, more: [['tw_house1', -18, -6]] });
AT.tr_w_hall = [AT.tr_w_door[0] + 19, AT.tr_w_door[1]]; AT.tr_w_door = [AT.tr_w_door[0] - 18, AT.tr_w_door[1]];
