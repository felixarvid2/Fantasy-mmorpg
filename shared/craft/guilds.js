// The Hall of Eleven Doors, and what is behind them: a home for every class, with the one who takes you in and the two who teach the roads.
import { plan, H, PAD } from '../plans.js';
const TAU = 6.2832, N = 31, C = (N - 1) / 2, far = 11.6;
export const DOOR_ORDER = ['vanguard', 'arcanist', 'strider', 'shade', 'acolyte', 'tinker', 'minstrel', 'caller', 'gunner', 'summoner', 'changer', 'novice'];
// thirteen gates in a ring. The one towards the viewer goes home
const angle = (i) => TAU / 8 + ((i + 1) / 13) * TAU, gate = (a, r = far) => [Math.round(PAD + C + Math.cos(a) * r), Math.round(PAD + C + Math.sin(a) * r)], more = [];
const LAMPS = { vanguard: 'banner', arcanist: 'cry_v', strider: 'tree_c', shade: 'pillar_v', acolyte: 'gl_candle', tinker: 'gears', minstrel: 'vg_gram1', caller: 'gl_lamp', gunner: 'gg_rack', summoner: 'ik_book', changer: 'st_mirror_b', novice: 'sign' };
DOOR_ORDER.forEach((l, i) => { const a = angle(i); for (const s of [-1, 1]) { const x = PAD + C + 0.5 + Math.cos(a + s * 0.155) * (far + 0.6), y = PAD + C + 0.5 + Math.sin(a + s * 0.155) * (far + 0.6); more.push({ k: LAMPS[l], x: Math.floor(x) + 0.5, y: Math.floor(y) + 0.5 }); } });
const home = gate(TAU / 8);
plan('hall8', {
  name: 'The Hall of Eleven Doors', inst: false, safe: true, craft: true, base: 'marble', patch: 'mosaic', sea: 'clouds', spawn: [home[0] - 2, home[1] - 2], ambient: [0.94, 0.86, 1.06], music: 'choir', air: 'motes', rays: '#ffe9c8',
  plan: Array.from({ length: N }, (_, j) => Array.from({ length: N }, (_, i) => { const d = Math.hypot(i - C, j - C), a = Math.atan2(j - C, i - C), ray = Math.abs((((a - TAU / 8) / TAU * 13) % 1 + 1.5) % 1 - 0.5) < 0.12; return d > C ? ' ' : d < 3.2 || (d > 7.4 && d < 8.6) || (ray && d > 3) ? ',' : '.'; }).join('')),
  more: [...more, { k: 'f_medal2', x: PAD + C + 0.5, y: PAD + C + 0.5 }, { k: 'fountain', x: PAD + C + 0.5, y: PAD + C + 0.5 }],
  portals: [{ x: home[0], y: home[1], to: 'haven' }, ...DOOR_ORDER.map((l, i) => { const [x, y] = gate(angle(i)); return { x, y, to: `g_${l}` }; })], npcs: [{ id: 'gm_door', name: 'Doorkeeper Fitch', sprite: 'steward', x: PAD + C + 3, y: PAD + C + 3, d: 1, role: 'doors' }],
});

// a guild: 25 by 19, the gate in front, the master at the back, a road on either hand
const W = 25, D = 19, at = (a, b) => ({ x: PAD + 12.5 + a, y: PAD + 9.5 + b }), put = (L) => L.map(([k, a, b]) => ({ k, ...at(a, b) }));
function guild(l, name, base, patch, o, folk, things) {
  const inside = o.walls, f = (i, j) => { const x = (i - 12) / 12.4, y = (j - 9) / 9.4, d = x * x + y * y; if (!inside && d > 1) return ' '; if (inside && (i === 0 || j === 0)) return '#'; return d < 0.12 || (Math.abs((i - 12) - (j - 9)) < 2 && i > 12 && d < 0.95) ? ',' : '.'; };
  const { walls, ...q } = o, ids = [`gm_${l}`, ...(l === 'novice' ? [] : folk.slice(1).map((v) => v[1]))], spots = [[-3, -5, 1], [-7, 2, 0], [4, -6, 2]];
  plan(`g_${l}`, { name, inst: false, safe: true, craft: true, base, patch, sea: 'clouds', spawn: [PAD + 18, PAD + 13], ambient: [0.96, 0.92, 0.96], air: 'motes', ...(walls ? { walls: Array.isArray(walls) ? walls : H(walls), dim: true } : {}), ...q, plan: Array.from({ length: D }, (_, j) => Array.from({ length: W }, (_, i) => f(i, j)).join('')), more: put(things),
    portals: [{ x: PAD + 20, y: PAD + 15, to: 'hall8' }], npcs: folk.map(([n, id], i) => ({ id: id || ids[i], name: n, sprite: id || ids[i], x: PAD + 12 + spots[i][0], y: PAD + 9 + spots[i][1], d: spots[i][2] === 0 ? 0 : 1, role: 'master', line: l })) });
}
guild('vanguard', 'The Gatehouse', 'keepstone', 'flag', { music: 'march', ambient: [0.92, 0.92, 1.02] }, [['Shieldmaster Ottoline Garm'], ['Old Bastian Kerb', 'rm_wall'], ['Hedda Skarn, who Put It Down', 'rm_storm']], [['wall_n', -6, -8], ['wall_n', -5, -8], ['gate', -3, -8], ['wall_n', -1, -8], ['wall_n', 0, -8], ['banner', -6, -6], ['banner', 0, -7], ['rack', -10, -1], ['rack', 7, -5], ['fu_dummy', -10, 4], ['fu_dummy', -7, 6], ['brazier', -9, -3], ['brazier', 3, -8], ['statue', 0, 0], ['barrel', 9, 1], ['crate', 9, 2]]);
guild('arcanist', 'The Leaning Observatory', 'marble', 'carpet', { walls: 'a', music: 'reliquary', ambient: [0.8, 0.72, 0.88] }, [['Magister Ambrose Quell'], ['Doctor Nyx Abelard', 'rm_dark'], ['Madam Pepper Ashdown', 'rm_elem']], [['fu_books', -9, -8], ['fu_books', -7, -8], ['fu_books', -5, -8], ['fu_books', -1, -8], ['fu_scope', 1, -8], ['fu_orrery', 0, 0], ['cry_v', -11, -1], ['cry_v', -11, 5], ['holo', -10, 2], ['brazier', 2, -8], ['cry_r', 7, -8], ['cry_a', 9, -8], ['gl_candle', -11, -5], ['ex_shelf', -11, 8], ['st_lectern', -4, -7]]);
guild('strider', 'The High Hide', 'boards', 'moss', { music: 'wood', ambient: [0.96, 1.02, 0.9], air: 'leaves' }, [['Warden Fern Attley'], ['Silent Corin', 'rm_long'], ['Merle Hawksworth', 'rm_sky']], [['tree_a', -9, -4], ['tree_b', -7, -6], ['tree_c', -10, 0], ['tree_a', 0, -8], ['tent', -5, -7], ['fu_dummy', -10, 3], ['fu_dummy', -9, 5], ['is_sock', 7, -6], ['is_post', 3, -8], ['is_kite', 9, -4], ['crate', -2, -7], ['brazier', 0, 0], ['tree_c', 9, 1], ['bush_a', -5, 7], ['bush_a', 1, 8]]);
guild('shade', 'The Shut Shop', 'boards', 'carpet', { walls: 'd', music: 'noir', ambient: [0.62, 0.54, 0.7] }, [['Mister Nightly'], ['Sister Paring', 'rm_blade'], ['Lady Faro', 'rm_trick']], [['ex_shelf', -9, -8], ['ex_shelf', -7, -8], ['fu_chest', -5, -8], ['st_mirror_a', -1, -8], ['rack', -11, 1], ['rack', -11, 4], ['fu_dummy', -10, 6], ['fu_table', 6, -5], ['fu_chair', 7, -5], ['fu_juke', 8, -8], ['fu_lamp', 3, -8], ['crate', 0, 0], ['st_vault', -11, -3], ['fu_plant', 11, -8], ['barrel', -11, 8]]);
guild('acolyte', 'The Lamp Infirmary', 'marble', 'azure', { music: 'choir', ambient: [1.04, 0.98, 0.94] }, [['Mother Candelora'], ['Brother Anselm', 'rm_light'], ['Abbot Knock', 'rm_fist']], [['altar', -3, -8], ['gl_candle', -5, -8], ['gl_candle', -1, -8], ['pillar', -7, -6], ['pillar', 1, -8], ['fu_bed', -10, -1], ['fu_bed', -10, 1], ['fu_bed', -9, 4], ['fountain', 0, 0], ['door_a', 7, -6], ['door_b', 5, -8], ['brazier', 9, -4], ['blossom_a', -6, 7], ['blossom_b', 9, 2], ['pew', 0, 7], ['pew', -2, 7]]);
guild('tinker', 'The Loud Shed', 'deckrust', 'grate', { walls: 'c', music: 'foundry', ambient: [0.92, 0.76, 0.66], air: 'steam' }, [['Forewoman Greta Bolt'], ['Chief Engineer Ivo Stamp', 'rm_machine'], ['Professor Cordelia Fizz', 'rm_flask']], [['forge', -4, -8], ['workbench', -7, -8], ['workbench', -1, -8], ['pipes', -11, -5], ['gears', -11, -1], ['gears', -11, 3], ['wreck', -10, 7], ['fu_tank', 3, -8], ['tank', 6, -8], ['tank_v', 8, -8], ['fu_kitchen', 10, -8], ['core', 0, 0], ['crate', -9, 8], ['barrel', 11, -5], ['cablepole', 10, 2]]);
guild('minstrel', 'The Back Stage', 'boards', 'mosaic', { walls: 'b', music: 'cafe', ambient: [0.96, 0.8, 0.82], air: 'petals' }, [['Maestro Fermata'], ['Old Treble', 'rm_song'], ['Madame Volante', 'rm_dance']], [['st_piano', -5, -8], ['vg_harp2', -1, -8], ['vg_gram2', -9, -8], ['fu_synth', -11, 0], ['fu_juke', -11, 4], ['st_mirror_a', 5, -8], ['st_mirror_b', 7, -8], ['st_mirror_a', 9, -8], ['fu_plant', 11, -8], ['st_tophat', 0, 0], ['yl_gift', -10, 7], ['fu_chest', -8, 8], ['vg_horn2', -11, -4], ['bench', -3, 7], ['bench', 1, 7]]);
guild('caller', 'The Standing Field', 'gloamgrass', 'path', { music: 'gloam', ambient: [0.9, 0.86, 0.82], air: 'fireflies' }, [['Grandmother Thistle'], ['Hob Withy', 'rm_pack'], ['The Widow Marsh', 'rm_lantern']], [['obelisk', -5, -7], ['obelisk', -1, -8], ['obelisk', -8, -5], ['st_bell', 0, 0], ['gl_fence', -10, 0], ['gl_fence', -11, 1], ['gl_hay', -10, 3], ['gl_hay', -9, 5], ['tomb', 6, -7], ['tomb', 8, -5], ['gl_cross', 9, -3], ['gl_lamp', 2, -8], ['tree_a', -6, 7], ['tree_c', 9, 2], ['bush_a', -2, 8]]);
guild('gunner', 'The Long Range', 'boards', 'redsand', { music: 'copper', ambient: [1.0, 0.88, 0.78], air: 'sand' }, [['Range Warden Mabel Cordite'], ['Twice Delacroix', 'rm_irons'], ['Gaffer Long', 'rm_barrel']], [['gg_rack', -5, -7], ['gg_rack', -1, -8], ['gg_target', -10, -2], ['gg_target', -11, 1], ['gg_bandit', -10, 4], ['gg_bandit', -8, 6], ['gg_bags', -7, -2], ['gg_bags', 7, -4], ['cp_cactus', 1, -8], ['cp_cactus2', 9, 2], ['barrel', 6, -6], ['crate', 8, -5], ['cp_skull', 0, 0], ['fu_table', -2, -6], ['brazier', 3, -8]]);
guild('summoner', 'The Registry of Names', 'marble', 'carpet', { walls: 'b', music: 'reliquary', ambient: [0.84, 0.78, 0.94] }, [['Registrar Ignatius Plume'], ['Mother Sealwax', 'rm_pact'], ['Blot Finnegan', 'rm_page']], [['fu_books', -9, -8], ['fu_books', -7, -8], ['sg_deed', -5, -8], ['sg_deed', -1, -8], ['fu_books', 7, -8], ['ex_shelf', 9, -8], ['sg_cards', -11, 2], ['sg_cards', -11, 5], ['ik_well', -10, -3], ['ik_ball', -9, 7], ['st_lectern', -4, -7], ['f_summon', 0, 0], ['door_b', 2, -8], ['gl_candle', 5, -8], ['fu_plant', 11, -8]]);
guild('changer', 'The Cloakroom', 'boards', 'moss', { walls: 'd', music: 'gloam', ambient: [0.92, 0.8, 0.74], air: 'motes' }, [['Madam Motley, Today'], ['Grandfather Hide', 'rm_fur'], ['Somebody or Other', 'rm_face']], [['ex_shelf', -9, -8], ['fu_chest', -7, -8], ['st_mirror_a', -5, -8], ['st_mirror_b', -1, -8], ['st_mirror_a', 1, -8], ['fu_dummy', -11, -2], ['fu_dummy', -11, 1], ['fu_dummy', -11, 4], ['tree_c', -9, 7], ['bush_a', -7, 8], ['gl_hay', -10, 6], ['fu_chest', 7, -8], ['ex_shelf', 9, -8], ['fu_lamp', 3, -8], ['fu_table', -4, -7]]);
guild('novice', 'The Twelfth Road', 'meadow', 'path', { music: 'field', ambient: [1.04, 0.98, 0.92], air: 'pollen' }, [['Jo Sundry']], [['tent', -5, -6], ['f_circle', 0, 0], ['brazier', 0, 0], ['bench', 1, 2], ['bench', -2, 2], ['cart', -8, -2], ['crate', -7, -4], ['barrel', -6, -4], ['sign', 4, 2], ['tree_a', 2, -7], ['tree_b', 7, -5], ['tree_c', -10, 2], ['fence', -7, 6], ['fence', -6, 6], ['fence', -5, 6], ['well', 8, 0], ['yl_gift', -4, -5]]);

export const TALK = {
  gm_gunner: 'Hat off indoors. Gun off everywhere. Now, stand up straight, and tell me something true about yourself. It steadies the hand.',
  rm_irons: 'This one is Now, and this one is Also. You may say hello to them. Say it to them both, please. Also gets jealous.',
  rm_barrel: 'Ssh. ...No, it is all right. I thought that I heard something. I have been thinking so for forty years.',
  gm_summoner: 'Name? No, not yours. THEIRS. If you are going to ask somebody to come all the way from another world, you might at least learn how to spell them.',
  rm_pact: 'Sit, dear. This is a contract. You promise something, they promise something, and then there is wax. The wax is the part that everybody likes.',
  rm_page: 'Do not mind the blot. It is called Gerald. It started off as a full stop, and it has had ideas ever since.',
  gm_changer: 'Do come in. Do not mind the coats, some of them are staff. I was a hatstand this morning. It is very restful, and one hears EVERYTHING.',
  rm_fur: 'Sit. ...No, it was a joke. You may also stand. I have been a bear for so long that I have forgotten where I put the other one.',
  rm_face: 'We have met. I was the waiter. I was also the lady with the dog. I was not the dog. The dog was very good, though, I must ask who that was.',
  gm_door: 'Eleven doors. There used to be ten. One of them had been pretending to be a wall, since the opening. And then there is a gap in the hedge that somebody has made by walking through it. Wipe your feet. Knock first. If something knocks back, that is normal.',
  gm_vanguard: 'Chin up. Feet apart. No, further. You look like somebody waiting for a coach. You should look like the reason that the coach has stopped.',
  rm_wall: 'I have stood here for thirty-one years. People say it must be boring. It is. That is how you can tell that I am good at it.',
  rm_storm: 'It was a perfectly nice shield. I put it down to scratch my nose, and I have not been back for it.',
  gm_arcanist: 'Do sit. Not there, that is a sentence. Not there either. Do you know, I think that you had better stand.',
  rm_dark: 'Oh, do not mind the hole. It is asleep. If your hat goes in, that is your hat\'s decision.',
  rm_elem: 'Is it hot in here, or is it Tuesday? It is hot in here. I have set fire to Tuesday.',
  gm_strider: 'You were seen at the bridge, at the fence, and twice at the hedge. It is a start. Last week there was one who sang.',
  rm_long: '...',
  rm_sky: 'She does not like you. No, that is good. She has never not liked anybody so quickly.',
  gm_shade: 'We are closed. We have been closed since we opened. How did you get in? ...Good answer.',
  rm_blade: 'One cut. People think it is about the cut. It is about the hour before it, when you stand quite still and do not cut anything.',
  rm_trick: 'Is this your purse, dear? It was in my hand. You should be more careful where you leave my hand.',
  gm_acolyte: 'Are you hurt? Is somebody else hurt? Then sit for one minute. You are allowed to sit, you know. Nobody ever believes me.',
  rm_light: 'I am only holding the lamp. People keep thanking me for the light. I do explain.',
  rm_fist: 'Knock, knock. ...You are supposed to open. Ah, well. That is the first lesson, and we have both had it.',
  gm_tinker: 'EH? SPEAK UP! IT IS THE BOILER! NO, IT IS MEANT TO! ...THAT was not meant to. Hold this.',
  rm_machine: 'I had the most dreadful trouble with my back. So I built another one. It has got a funnel.',
  rm_flask: 'Do not drink the green one. Do not LOOK at the green one. It has just learnt to look back, and it is still shy.',
  gm_minstrel: 'Darling! You are late, you are early, you are ON! Who are you?',
  rm_song: 'Hm? Wait. ...There. Did you hear it? That was a B flat. It has come all the way from a star. Took nine hundred years, and it was still in tune.',
  rm_dance: 'Stand up straight. Now stand up as if somebody were watching. Now as if they had stopped. There! THAT one was dancing.',
  gm_caller: 'Hush a moment. They are deciding. ...The moth likes you. The moth likes everybody, but it is a beginning.',
  rm_pack: 'They will smell your hand, and then they will smell your boots, and then they will know what you did last Thursday. Do not be embarrassed. They have all done worse.',
  rm_lantern: 'Come in, dears. All of you. ...Oh, I am sorry. You thought that you had come alone.',
  gm_novice: 'Sit down, there is soup. You need not be anything to have soup. That is the whole idea, really. I ought to put up a sign.',
};
