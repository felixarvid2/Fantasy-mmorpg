// The Honest Burglars: a society that gives things back. The rules of the museum: what is stolen, who walks about, and what each night has in store.
export const KINDS = { chair: 'chair', palm: 'potted palm', vase: 'vase', armour: 'suit of armour', clock: 'clock', lamp: 'lamp' }, KIND_IDS = Object.keys(KINDS);
const g = (n, tr, s) => ({ n, tr, s });
// tr: what it is like to carry
export const GOODS = {
  spoon: g('The Emperor\'s Soup Spoon', '', 'He ate everything with it. Everything.'), crown: g('The Second-Best Crown', '', 'The best one was never lost. Nobody would have dared.'), mask: g('The Mask of Mild Surprise', '', 'Worn by a priest at every eclipse, although he knew that they were coming.'), teapot: g('The Peace Teapot', '', 'Two armies drank from it. Then they argued about the biscuits.'), book: g('A Book, Overdue', '', 'Taken out by a queen. The fine is larger than her country.'), egg: g('The Winter Egg', '', 'It has been about to hatch for three hundred years.'), boot: g('The General\'s Left Boot', '', 'The right one won the war. This one was there as well.'), key: g('The Key to the City', '', 'It fits a shed.'), medal: g('A Medal for Staying Indoors', '', 'Awarded once, to everybody.'), cup: g('The Runner-Up\'s Cup', '', 'It is larger than the winner\'s. There was a mistake with the engraving.'), fish: g('The Fish That Got Away', '', 'Later, it did not.'), duck: g('The Admiral\'s Duck', '', 'He gave it orders in the bath. It is the only one who ever followed them.'),
  bell: g('The Bell of Bad News', 'loud', 'It has never once rung for anything nice.'), cuckoo: g('A Cuckoo with Opinions', 'loud', 'It is not only about the time.'), drum: g('The Drum of Retreat', 'loud', 'It has only got the one tune, and that one is fast.'), horn: g('The Horn of Plenty of Noise', 'loud', 'There was a horn of plenty as well. That one was eaten.'), parrot: g('The Brass Parrot', 'loud', 'It repeats the last thing that its owner ever said, which was "What does this lever do?"'),
  bust: g('A Bust of Somebody', 'heavy', 'The label has fallen off. Visitors are asked to be respectful in general.'), anvil: g('The Anvil That Fell on a Duke', 'heavy', 'The Duke is in the next room.'), tooth: g('A Dragon\'s Wisdom Tooth', 'heavy', 'She was much wiser without it.'), meteor: g('A Small Meteor', 'heavy', 'It landed on the museum. That saved everybody a lot of time.'),
  lantern: g('The Lantern That Cannot Be Put Out', 'bright', 'People have tried. There is a pond that glows.'), gem: g('The Eye of the Idol', 'bright', 'The idol winked at the wrong moment.'), star: g('A Star in a Jar', 'bright', 'Please do not shake it. It has had a long day.'),
}, GOOD_IDS = Object.keys(GOODS);
export const TRAITS = { loud: ['Loud', 'It makes a noise when you walk with it. Go from cover to cover, and let them look the other way.'], heavy: ['Heavy', 'You are slow with this on your head.'], bright: ['Bright', 'It shines. They see you from further away.'] };
// who works here at night
export const GUARDS = {
  bo: { n: 'Bo Dozewell', s: 'hb_bo', w: 'Night watchman. Falls asleep standing up. Any noise will wake him.', v: 1.7 },
  aunt: { n: 'Agda Holm', s: 'hb_aunt', w: 'Has walked these floors for forty years, and her feet hurt. Sits down on chairs. If you are a chair, do not move.', v: 1.5 },
  water: { n: 'Fennimore Reed', s: 'hb_water', w: 'Waters the palms. If you are a palm, you will be watered, and wet shoes squelch.', v: 1.7 },
  dust: { n: 'Pernilla Fluff', s: 'hb_dust', w: 'Dusts vases and armour, with a feather. If you are one, hold your nose in time.', v: 1.8 },
  count: { n: 'Corinna Tott', s: 'hb_count', w: 'Counts the furniture in every room that she comes to. If there is one more than yesterday, she looks at all of them, one by one. Do not wait until it is your turn.', v: 1.9 },
  lens: { n: 'The Sweeper', s: 'robot', w: 'Stands still and turns its lamp. It never sleeps, and it does not care about noise.', v: 0 },
  cat: { n: 'Director Whiskers', s: '', w: 'The museum cat. It knows exactly who you are, and it loves you. Loudly. Stroke it, and it goes to sleep.', v: 3 },
}, GUARD_IDS = Object.keys(GUARDS);
export const TWISTS = { creak: 'Some of the floorboards creak. They are easy to see, and hard to forget.', dark: 'The lamps go out now and then. In the dark, nobody sees far.', moved: 'They are moving the furniture about tonight, from room to room.', rival: 'One of the chairs in here is not a chair, and it is not one of ours.', last: 'The last night on the list.' };
// ---- the building: rooms on both sides of a corridor, seven by six each, with walls between them that one can look over, and they cannot
export const RW = 7, RH = 6, TALL = RH * 2 + 5;
export const wide = (cols) => cols * (RW + 1) - 1, isDoor = (cols, i, j) => (j === RH || j === RH + 4 ? i % (RW + 1) === 3 || i % (RW + 1) === 4 : i % (RW + 1) === RW && (cols === 2 || Math.floor(i / (RW + 1)) % 2 === (j < RH ? 0 : 1)) && (j === 2 || j === 3 || j === RH + 7 || j === RH + 8));
export const isWall = (cols, i, j) => i >= 0 && j >= 0 && i < wide(cols) && j < TALL && !isDoor(cols, i, j) && (j === RH || j === RH + 4 || (i % (RW + 1) === RW && (j < RH || j > RH + 4)));
export const roomAt = (cols, x, y) => { const i = Math.floor(x), j = Math.floor(y); if (j > RH && j < RH + 4) return 'c'; const c = Math.min(cols - 1, Math.floor(i / (RW + 1))); return j <= RH ? c : cols + c; };
export const corner = (cols, r) => [(r % cols) * (RW + 1), r < cols ? 0 : RH + 5]; // the first tile of a room
const ROOMS = [['chair', 'lamp', 'The Red Salon'], ['palm', 'vase', 'The Palm Room'], ['armour', 'clock', 'Arms and Hours'], ['vase', 'chair', 'The Blue Salon'], ['clock', 'palm', 'The Long Wait'], ['lamp', 'armour', 'Kings, Assorted'], ['chair', 'palm', 'The Reading Room'], ['vase', 'clock', 'Breakables']];
export const roomsOf = (cols, shift = 0) => Array.from({ length: cols * 2 }, (_, i) => ROOMS[(i + shift) % ROOMS.length]);
// furniture of a room: along the wall that has no door, and in the corners
export const standsOf = (cols, r) => { const [x, y] = corner(cols, r), up = r < cols, a = up ? 0 : RH - 1, b = up ? RH - 1 : 0; return [[x, y + a], [x + 2, y + a], [x + 4, y + a], [x + 6, y + a], [x, y + b], [x + 6, y + b]]; };
export const plinthsOf = (cols, r) => { const [x, y] = corner(cols, r); return r < cols ? [[x + 2, y + 2], [x + 4, y + 3]] : [[x + 4, y + 2], [x + 2, y + 3]]; };
export const beatsOf = (cols, r) => { if (r === 'c') return Array.from({ length: cols * 2 - 1 }, (_, i) => [5 + i * 4, RH + 2]); const [x, y] = corner(cols, r); return [[x + 1, y + 1], [x + 5, y + 1], [x + 5, y + 4], [x + 1, y + 4]]; };
export const hallOf = (cols) => Array.from({ length: cols - 1 }, (_, c) => [c * (RW + 1) + RW, RH + 1 + (c % 2) * 2]); // a few things in the corridor
export const HOME = [1, RH + 2]; // the blanket, behind the curtain of the first window
// ---- twelve nights: columns of rooms, what goes back, who walks where, what is odd, how long until dawn, and how quick is quick
const N = (cols, goods, who, tw, sec, par, say) => ({ cols, goods: goods.split(' '), who: who.split(' ').map((q) => q.split(':')).map(([k, r]) => [k, r.split('').map((c) => (c === 'c' ? 'c' : +c))]), tw, sec, par, say });
export const NIGHTS = [
  N(2, 'spoon teapot boot', 'bo:01c23', '', 150, 45, 'Three things, one watchman. The spoon is mine, I mean the Emperor\'s. I took it in the year of the big snow. I have eaten soup with it ever since, and every time I thought: this is not my spoon.'),
  N(2, 'crown fish medal bell', 'bo:0c2 aunt:3c1', '', 170, 65, 'Agda is on tonight. Forty years on those floors. Her feet hurt, so she sits. If it is on you, then for the love of all that is quiet: be a CHAIR.'),
  N(2, 'book mask cup key', 'water:1c2 bo:0c3 dust:2c0', 'creak', 180, 75, 'They have mended the floor. That is to say, they have put new boards where it was quiet. Step round them.'),
  N(3, 'duck cuckoo egg fish', 'dust:0c1 aunt:4c5 bo:2c3', '', 200, 90, 'The new wing. Six rooms! I have not done the new wing. In my day it was a pond. Pernilla dusts. She has got a feather. I have got a nose. That is how I was caught, in nineteen and something.'),
  N(3, 'bust key drum mask', 'bo:0c3 water:1c4 aunt:5c2', 'dark', 220, 110, 'The lamps go out now and then, and then nobody sees anything, us included. The bust is heavy. I took it because I thought it was me.'),
  N(3, 'cup boot lantern book', 'count:0c1 aunt:5c4 dust:2c3', '', 230, 120, 'Miss Tott. She COUNTS. She knows how many chairs there were yesterday. When she says "one, two, three", you find out whether you are the four, and then you find out where the door is.'),
  N(3, 'teapot horn tooth crown spoon', 'cat:c dust:0c4 bo:3c2 water:1c5', '', 260, 145, 'There is a cat now. It is the only one in there with any sense. It will come and sit at your feet, and tell everybody. You can stroke it. You are allowed to. You SHOULD.'),
  N(3, 'gem anvil medal fish parrot', 'lens:c count:2c3 water:0c5 aunt:4c1', 'creak', 270, 150, 'They have bought a machine. It stands in the corridor, and it turns its head. It has not got ears. It has not got a hobby. I do not know what to say to it.'),
  N(4, 'star parrot spoon meteor cup', 'dust:0c5 aunt:2c7 bo:4c1 count:6c3', 'moved', 300, 160, 'The whole house. And they are having the rooms done, so the furniture is moving. No, not like us. By the men. Look before you stand.'),
  N(4, 'cuckoo egg boot gem mask', 'bo:0c6 water:3c4 count:7c1 dust:5c2', 'rival', 300, 165, 'Somebody has been undoing our work. I put a thing back, and in the morning it is gone. AGAIN. Whoever it is, they are good. Look at the chairs. Look at them twice.'),
  N(4, 'bell bust key lantern horn duck', 'cat:c aunt:1c6 dust:3c4 count:0c7 water:2c5', 'dark', 360, 240, 'Six, and most of them are awkward. I have saved the awkward ones. One always does. That is what a cellar is for.'),
  N(4, 'crown tooth star drum meteor teapot', 'lens:c aunt:2c5 count:6c1 water:4c3 dust:0c7', 'last', 360, 240, 'This is the bottom of the list. After tonight the cellar is empty. There is only one thing left down there, and that is a chair. It is not from the museum. I shall tell you about it, if we get that far.'),
];
export const UPS = { slippers: ['Felt Slippers', 5, 'You are quicker, and nobody hears it.'], buttons: ['A Tin of Buttons', 6, 'Three more buttons to throw, every night.'], cork: ['Corks', 7, 'What is loud is only half as loud.'], bow: ['A Convincing Expression', 8, 'If you stand in the wrong room, they take twice as long to think of it.'] };
export const STARS = [['Everything is back', 'home'], ['Nobody was caught', 'clean'], ['Quick about it', 'quick']];
const int = (v, a, b) => (Number.isFinite(+v) ? Math.max(a, Math.min(b, Math.floor(+v))) : a);
export const bits = (v) => (v & 1) + ((v >> 1) & 1) + ((v >> 2) & 1), prizesOf = (r) => (r.s || []).reduce((a, n) => a + bits(n), 0), paidFor = (r) => (r.up || []).reduce((a, k) => a + UPS[k][1], 0), nightsOpen = (r) => { let i = 0; while (i < NIGHTS.length && (r.s || [])[i] & 1) i++; return i; };
export const lootOf = (c) => (c.x2.hb = c.x2.hb || { s: [], up: [], n: 0, g: [] });
export function cleanLoot(c) { const r = c.x2.hb; if (r === undefined) return; if (!r || typeof r !== 'object' || Array.isArray(r)) { delete c.x2.hb; return; } const s = (Array.isArray(r.s) ? r.s : []).slice(0, NIGHTS.length).map((v) => int(v, 0, 7)); let up = [...new Set(Array.isArray(r.up) ? r.up : [])].filter((k) => typeof k === 'string' && Object.hasOwn(UPS, k)); if (paidFor({ up }) > prizesOf({ s })) up = []; c.x2.hb = { s, up, n: int(r.n, 0, 1e9), g: [...new Set(Array.isArray(r.g) ? r.g : [])].filter((k) => typeof k === 'string' && Object.hasOwn(GOODS, k)), ...(r.d ? { d: int(r.d, 0, 1e6), k: int(r.k, 0, 99) } : {}) }; }
export const BURGLAR_OPS = {
  hb(p, m) {
    if (m.a === 'buy') { const r = lootOf(p.c), k = String(m.k); if (!Object.hasOwn(UPS, k) || r.up.includes(k) || (p.z && p.z.stage)) return; if (prizesOf(r) - paidFor(r) < UPS[k][1]) return p.note('That takes more stars.', 'warn'); r.up.push(k); p.dirty = true; p.note(`${UPS[k][0]}. They are in your bag for the next night.`, 'good'); return; }
    const V = p.z && p.z.stage && p.z.stage.hb; if (V && m.a === 'throw') V.toss(p); if (V && m.a === 'nose') V.nose(p);
  },
};
