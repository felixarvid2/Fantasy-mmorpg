// The Small Hours: a kitchen in Haven that opens at midnight, for everybody who would rather not be seen eating. What there is to cook with, what comes of it, who comes, and twenty nights.
// ---- things one can carry. An x in front: it has been under the knife
export const RAWS = { mush: 'Mushroom', egg: 'Egg', fish: 'Fish', root: 'Turnip', leaf: 'Moonleaf', flour: 'Flour', milk: 'Milk', ember: 'Dragon Pepper', berry: 'Nightberry', ice: 'Ice' };
export const CUTS = ['mush', 'root', 'leaf', 'fish', 'ember'];
export const nameOf = (k) => (!k ? '' : k.startsWith('d_') ? (k === 'd_ash' ? 'Something Burnt' : DISH[k.slice(2)].n) : k[0] === 'x' && RAWS[k.slice(1)] ? `Chopped ${RAWS[k.slice(1)]}` : RAWS[k] || '');
// where it is made, out of what, and how somebody describes it who does not remember what it is called
export const DISH = {
  tea: { n: 'Moon Tea', at: 'pot', of: ['leaf'], sec: 5, r: 'I should like something hot that is not food. It is green, and it has got a handle.' },
  soup: { n: 'Mushroom Soup', at: 'pot', of: ['xmush', 'milk'], sec: 7, r: 'The one with little hats swimming in it.' },
  bread: { n: 'Midnight Loaf', at: 'oven', of: ['flour', 'milk'], sec: 7, r: 'A pillow, but one that I may eat.' },
  salad: { n: 'Lawn', at: 'bowl', of: ['xleaf', 'xroot'], sec: 1, r: 'Outside, in a bowl.' },
  omelette: { n: 'Folded Omelette', at: 'pan', of: ['egg', 'xmush'], sec: 6, r: 'It was round, and then somebody shut it.' },
  pie: { n: 'Nightberry Pie', at: 'oven', of: ['flour', 'berry'], sec: 8, r: 'It has a roof, and it is violet indoors.' },
  chow: { n: 'Harbour Chowder', at: 'pot', of: ['xfish', 'milk'], sec: 8, r: 'The sea, but white, and you can see its tail.' },
  sorbet: { n: 'Violet Sorbet', at: 'bowl', of: ['ice', 'berry'], sec: 1, r: 'Three cold ones, on one leg.' },
  pancake: { n: 'A Pile of Pancakes', at: 'pan', of: ['flour', 'egg', 'milk'], sec: 7, r: 'The same thing, five times, on top of each other.' },
  stew: { n: 'Turnip Stew', at: 'pot', of: ['xroot', 'xleaf'], sec: 9, r: 'What my grandmother made, whether one wanted it or not. It was pink and green.' },
  sushi: { n: 'Three Small Fish Beds', at: 'bowl', of: ['xfish', 'ice'], sec: 1, r: 'Somebody has put them to bed. All three.' },
  bun: { n: 'Gargoyle Bun', at: 'oven', of: ['flour', 'xember'], sec: 8, r: 'It looks back at you. It has got horns.' },
  icecream: { n: 'Ice Cream', at: 'bowl', of: ['ice', 'milk'], sec: 1, r: 'You know. YOU know. With the pointy bit.' },
  fishcake: { n: 'Fishcakes', at: 'pan', of: ['xfish', 'flour'], sec: 7, r: 'A cake. But one that used to swim. Three of them.' },
  fritter: { n: 'Moonleaf Fritters', at: 'pan', of: ['xleaf', 'flour'], sec: 6, r: 'Five green ones in a ring. They crunch.' },
  cake: { n: 'Somebody\'s Birthday', at: 'oven', of: ['flour', 'egg', 'ice'], sec: 10, r: 'It has got two floors, and a cherry lives upstairs.' },
  curry: { n: 'Dragon Curry', at: 'pot', of: ['xember', 'xroot', 'milk'], sec: 10, r: 'It hurts. I should like it to hurt.' },
};
export const DISH_IDS = Object.keys(DISH), STATIONS = { pot: 'Pot', pan: 'Pan', oven: 'Oven', bowl: 'Cold bowl', board: 'Chopping board', shelf: 'Counter', bin: 'Bin' };
export const priceOf = (d) => 8 + 6 * DISH[d].of.length + 3 * DISH[d].of.filter((k) => k[0] === 'x').length;
const same = (a, b) => a.length === b.length && [...a].sort().join() === [...b].sort().join(), within = (a, b) => { const L = [...b]; return a.every((k) => { const i = L.indexOf(k); if (i < 0) return false; L.splice(i, 1); return true; }); };
// what can still become of it, tonight
export const fits = (at, has, menu) => menu.filter((d) => DISH[d].at === at && within(has, DISH[d].of));
export const madeOf = (at, has, menu) => menu.find((d) => DISH[d].at === at && same(has, DISH[d].of)) || '';
// ---- who comes. pat: patience, pay, eat: seconds
export const GUESTS = {
  glimmop: { mob: 'glimmop', n: 'Glimmop', pat: 1, pay: 1, eat: 4, s: 'Easily pleased. Eats the plate as well.' },
  hare: { mob: 'quickhare', n: 'Quicksilver Hare', pat: 0.7, pay: 1.5, eat: 1.5, s: 'In a hurry. Tips well, and is gone.' },
  shell: { mob: 'shellmop', n: 'Shellmop', pat: 1.6, pay: 0.9, eat: 9, s: 'All the time in the world, and one of your tables.' },
  goose: { mob: 'goose', n: 'Goose', pat: 1, pay: 1.1, eat: 3, s: 'If you let it wait, it will go into the kitchen and help itself.' },
  ghost: { mob: 'lampghost', n: 'Lamplight Ghost', pat: 1.1, pay: 1.3, eat: 5, s: 'As long as it is hungry, the lamps stay out.' },
  magmop: { mob: 'magmop', n: 'Magmop', pat: 1, pay: 1.1, eat: 6, s: 'It warms the whole house: everything cooks faster, and burns faster.' },
  snow: { mob: 'snowling', n: 'Snowling', pat: 0.75, pay: 1.6, eat: 4, cold: 1, s: 'Eats nothing warm, and is melting.' },
  tome: { mob: 'tomeling', n: 'Biting Tome', pat: 1.3, pay: 1.4, eat: 5, riddle: 1, s: 'Never remembers what a dish is called.' },
  sheep: { mob: 'lullsheep', n: 'Lullsheep', pat: 1.3, pay: 1.1, eat: 5, s: 'Everybody calms down when it is there. It falls asleep at the table, and somebody has to wake it.' },
  bot: { mob: 'spambot', n: 'Spambot', pat: 1.2, pay: 1.2, eat: 3, s: 'Changes its mind once. It is a feature.' },
  grub: { mob: 'royalgrub', n: 'Royal Grub', pat: 1, pay: 1.2, eat: 3, two: 1, s: 'Two courses. Always.' },
  lamb: { mob: 'cloudlamb', n: 'Cloudlamb', pat: 1.1, pay: 1, eat: 5, s: 'It rains a little where it is, and so nothing burns.' },
};
// ---- twenty nights: what is on the menu, who comes, seconds between them for one cook, what is wrong tonight, and what the cook says about it
const N = (m, g, every, tw, say, news = '') => ({ m: m.split(' '), g: g.split(' '), every, tw, say, news });
export const TWISTS = { dark: 'The lamps are not themselves tonight.', thief: 'There is a magpie about. It takes what is left standing on the counters.', swap: 'Somebody keeps moving the crates.', hot: 'The stoves are too hot: everything is done sooner, and burnt sooner.', crowd: 'They come in threes.', critic: 'Somebody is coming who writes about it.', short: 'Three of the tables are being mended.', gulp: 'Mother Gulp has booked.', seven: 'Table seven.' };
export const NIGHTS = [
  N('tea soup', 'glimmop', 17, '', 'Two dishes. Tea is one leaf in the pot. Soup is a mushroom, but CHOPPED, and then milk. That is all there is to cooking. The rest is shouting.', 'tea soup'),
  N('tea soup bread', 'glimmop glimmop shell', 16, '', 'Bread tonight! Flour and milk in the oven. Take it out in time. If you do not, I shall not say anything. I shall only LOOK.', 'bread'),
  N('soup bread salad', 'glimmop hare shell', 15.5, '', 'A hare has booked. It has got no time. It has never had any time. Nobody knows what it does with it.', 'salad'),
  N('tea bread omelette salad', 'glimmop hare goose', 15.5, '', 'If the goose has to wait, then it goes and looks for itself. Do not leave anything standing about that is finished.', 'omelette'),
  N('soup omelette pie', 'glimmop shell ghost', 15, 'dark', 'We have got a ghost in tonight. As long as it is hungry, nobody can see a thing. So feed it FIRST, and then look for the stove.', 'pie'),
  N('bread pie salad chow', 'glimmop hare goose lamb', 14.5, '', 'Chowder. That is fish, chopped, and milk. My mother cried when she tasted mine. She never did say why.', 'chow'),
  N('sorbet salad pie soup', 'snow glimmop snow shell', 14.5, '', 'The snowlings are here! They want it cold, and they want it now, and please, whatever you do, do not seat them next to the oven.', 'sorbet'),
  N('omelette chow sorbet pancake', 'hare hare glimmop goose', 14, 'crowd', 'They come in threes tonight. It is somebody\'s stag night. I did not ask whether it was a real stag. It is.', 'pancake'),
  N('stew pie tea bread', 'magmop shell glimmop', 14, 'hot', 'Magmops. When they sit down, the whole house gets warm. The stoves like it. They like it TOO much. Stay close to them.', 'stew'),
  N('soup sushi pancake sorbet', 'tome glimmop tome hare', 14, 'critic', 'There is somebody coming tonight who writes. In a PAPER. A real one, with corners. Nobody is nervous. Why is my hat wet?', 'sushi'),
  N('bun chow salad pie', 'goose goose hare lamb', 13.5, 'thief', 'I do not wish to alarm anybody. But there is a magpie in the rafters, and one of my spoons is no longer with us.', 'bun'),
  N('icecream sorbet sushi omelette', 'snow snow bot sheep', 13.5, '', 'Ice, ice, ice. The spambot will change its mind. Let it. It has only got the one.', 'icecream'),
  N('pancake bread bun stew', 'grub glimmop shell magmop', 13.5, 'short', 'We are three tables short. There was a discussion last night, between two shellmops. It is still going on. It is outside now.', ''),
  N('fishcake chow sushi tea', 'tome sheep goose hare', 13, 'swap', 'Something is moving the crates about. Whoever you are, I have been polite so far. I have got more fish than you have got feet.', 'fishcake'),
  N('fritter omelette pancake icecream', 'bot bot hare grub', 13, 'hot', 'Four things in the pan. We have got one pan. I have thought about this for a long time, and I have decided that it is your problem.', 'fritter'),
  N('cake pie bread sorbet tea', 'glimmop sheep grub ghost', 13, 'dark', 'It is a birthday. I do not know whose. Nobody will own up. So everybody gets a cake, until somebody blushes. Flour, egg, and the ice is for the icing. It is in the NAME.', 'cake'),
  N('curry stew chow salad', 'magmop magmop tome goose', 12.5, 'thief', 'The curry. Pepper, turnip and milk. I made it for a drake once. It asked me whether I was all right.', 'curry'),
  N('sushi bun fritter cake soup', 'snow hare bot grub ghost', 12.5, 'crowd', 'Eighteen nights! I had an assistant once who stayed for four. We still write to each other. He mostly writes "no".', ''),
  N('pancake curry pie icecream fishcake', 'goose hare tome sheep magmop', 12, 'gulp', 'She has booked. SHE has booked. Mother Gulp. She eats what there is, and then she looks at the furniture. Get twelve plates out. No. Get all of them out.', ''),
  N('soup stew chow bread pie cake', 'glimmop hare goose grub tome ghost sheep', 12, 'seven', 'Look. It is the last night on the list. I have never told you about the seventh table, and you have never asked, and that is why I like you.', ''),
];
export const OPEN = 20, MENU_OPEN = DISH_IDS;
// ---- for stars one can have things mended
export const UPS = { knife: ['A Sharp Knife', 4, 'Chopping takes half the time.'], shoes: ['Shoes That Do Not Slip', 5, 'You are quicker on your feet in the kitchen.'], board: ['A Second Board', 5, 'Two can chop at once.'], chairs: ['Softer Chairs', 7, 'Everybody waits a good deal longer.'], pot: ['A Second Pot', 8, 'Two soups, or a soup and a mistake.'], cloth: ['A Wet Cloth', 8, 'Things take twice as long to burn.'], pan: ['A Second Pan', 9, 'For the night with four things in the pan.'], bellows: ['Bellows', 10, 'Everything cooks a quarter faster.'] };
export const STARS_AT = [0.4, 0.7, 0.95];
const int = (v, a, b) => (Number.isFinite(+v) ? Math.max(a, Math.min(b, Math.floor(+v))) : a);
export const starsOf = (r) => (r.s || []).reduce((a, n) => a + n, 0), spent = (r) => (r.up || []).reduce((a, k) => a + UPS[k][1], 0), reach = (r) => { let i = 0; while (i < NIGHTS.length && (r.s || [])[i] > 0) i++; return i; };
export const kitOf = (c) => (c.x2.nk = c.x2.nk || { s: [], up: [], best: 0, n: 0 });
export function cleanKit(c) { const r = c.x2.nk; if (r === undefined) return; if (!r || typeof r !== 'object' || Array.isArray(r)) { delete c.x2.nk; return; } const s = (Array.isArray(r.s) ? r.s : []).slice(0, NIGHTS.length).map((v) => int(v, 0, 3)); let up = [...new Set(Array.isArray(r.up) ? r.up : [])].filter((k) => typeof k === 'string' && Object.hasOwn(UPS, k)); if (spent({ up }) > starsOf({ s })) up = []; c.x2.nk = { s, up, best: int(r.best, 0, 9999), n: int(r.n, 0, 1e9), ...(r.d ? { d: int(r.d, 0, 1e6), k: int(r.k, 0, 99) } : {}) }; }
export const KIT_OPS = {
  kit(p, m) {
    if (m.a === 'buy') { const r = kitOf(p.c), k = String(m.k); if (!Object.hasOwn(UPS, k) || r.up.includes(k)) return; if (p.z && p.z.stage) return; if (starsOf(r) - spent(r) < UPS[k][1]) return p.note('That takes more stars.', 'warn'); r.up.push(k); p.dirty = true; p.note(`${UPS[k][0]}. He has already put it up.`, 'good'); return; }
    const V = p.z && p.z.stage && p.z.stage.kit; if (V && m.a === 'drop') V.drop(p);
  },
};
