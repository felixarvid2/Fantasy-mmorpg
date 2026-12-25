// The Hotel Below: a lift that only goes down, thirteen floors a night, and guests who have been there for so long that they give things away.
// Everything here is plain rules: who gives what, what a floor can be, what the keys are good for. The play is in tales/hotel.js, the window in client/js/hotel.js.
import { addMods, describeMods } from './items.js';
import { tell } from './procs.js';

const has = (o, k) => Object.prototype.hasOwnProperty.call(o, k), r1 = (v) => Math.round(v * 10) / 10, i0 = (v) => Math.round(v), clampI = (v, a, b) => Math.max(a, Math.min(b, Math.floor(Number.isFinite(+v) ? +v : 0)));
export const mix = (l, rnd = Math.random) => { const a = [...l]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

// ---- the guests. `like` is what the rack says about them
export const GUESTS = {
  cinder: { n: 'Madame Cinder-Vaux', room: 214, el: 'fire', col: '#ff7a3c', s: 'ht_cinder', like: 'Fire. She sang so high that the curtains caught.' },
  hale: { n: 'Commodore Hale', room: 0, el: 'frost', col: '#7fd6ff', s: 'ht_hale', like: 'Frost. He went looking for the coldest place there is. It was in the minibar.' },
  ohm: { n: 'Miss Ohm, Electrician', room: 333, el: 'volt', col: '#ffe14d', s: 'ht_ohm', like: 'Lightning. She came to change a bulb.' },
  mallow: { n: 'Doctor Mallow', room: 71, el: 'terra', col: '#7ed957', s: 'ht_mallow', like: 'Poison and growing things. It started with one pot plant.' },
  ambrose: { n: 'The Widow Ambrose', room: 909, el: 'void', col: '#c58bff', s: 'ht_ambrose', like: 'Endings. She has had nine husbands, and is very sorry about eight of them.' },
  edwin: { n: 'Little Edwin', room: 5, el: 'light', col: '#fff1a8', s: 'ht_edwin', like: 'Light, and being looked after. He is not afraid of the dark. He says so every evening.' },
  grist: { n: 'Gentleman Grist', room: 88, el: 'neutral', col: '#ffb3a1', s: 'ht_grist', like: 'Hitting twice. He retired from the ring undefeated, because the ring moved.' },
  twelve: { n: 'The Cat in Twelve', room: 12, el: 'neutral', col: '#ff9f43', s: 'ht_twelve', like: 'Luck. She has never paid. Nobody has ever asked her to.' },
};
export const GUEST_IDS = Object.keys(GUESTS);
export const GRADE = [['Used', 1], ['Pressed', 1.45], ['Silver', 1.95], ['Gold', 2.5]]; // how good a present is: what it says, and how much more it does

// ---- the presents. k: how good this one is
const on = (o, p, cd, ...d) => ({ on: o, p, cd, do: d }), nth = (o, n, ...d) => ({ on: o, nth: n, cd: 0.5, do: d }), iff = (c, f) => ({ ...f, if: c });
export const GIFTS = {
  encore: ['cinder', 'Encore', (k) => ({ fx: nth('hit', 8, ['burst', 'fire', r1(1.4 * k), 2.4]) })],
  hotnote: ['cinder', 'A Very Hot Note', (k) => ({ fx: on('skill', 40, 1.5, ['pool', 'fire', r1(0.5 * k), 2.2, 4]) })],
  ovation: ['cinder', 'Standing Ovation', (k) => ({ fx: on('kill', 55, 0.6, ['burst', 'fire', r1(1.6 * k), 2.6]) })],
  footlight: ['cinder', 'Footlights', () => ({ fx: on('hit', 20, 0.8, ['status', 'burn', 5]) }), 1],
  applause: ['cinder', 'Applause', (k) => ({ fx: iff({ st: 'burn' }, on('hit', 40, 0.4, ['twin', i0(38 * k)])) })],
  diva: ['cinder', 'The Diva\'s Temper', (k) => ({ mods: { rage: i0(30 * k), atkp: i0(6 * k), matkp: i0(6 * k) } })],
  icebucket: ['hale', 'The Ice Bucket', () => ({ fx: on('hit', 11, 1.5, ['status', 'freeze', 1.4]) }), 1],
  northwind: ['hale', 'The North Wind, in a Bottle', (k) => ({ fx: on('hurt', 32, 5, ['nova', 'frost', r1(1.5 * k), 3.4], ['hush', 'slow', 3, 3.4]) })],
  crack: ['hale', 'The Sound the Ice Makes', (k) => ({ fx: iff({ st: ['freeze', 'slow'] }, on('hit', 60, 0.9, ['burst', 'frost', r1(1.4 * k), 2.1])) })],
  hail: ['hale', 'Weather, Indoors', (k) => ({ fx: nth('hit', 10, ['rain', 'frost', r1(1.1 * k), 5]) })],
  greatcoat: ['hale', 'His Other Greatcoat', (k) => ({ mods: { dmgred: i0(7 * k), hpp: i0(7 * k) } })],
  floe: ['hale', 'A Small Ice Floe', (k) => ({ fx: on('skill', 35, 2, ['pool', 'frost', r1(0.45 * k), 2.5, 4], ['spread', 'slow', 3, 2.5]) })],
  loosewire: ['ohm', 'A Loose Wire', (k) => ({ fx: on('hit', 18, 0.9, ['chain', 'volt', r1(0.95 * k), 4]) })],
  fuse: ['ohm', 'A Blown Fuse', (k) => ({ fx: on('crit', 45, 0.8, ['bolt', 'volt', r1(1.4 * k), 2]) })],
  overtime: ['ohm', 'Overtime', (k) => ({ mods: { aspdp: i0(10 * k), castp: i0(10 * k) } })],
  battery: ['ohm', 'A Spare Battery', (k) => ({ fx: on('kill', 45, 1, ['sp', i0(7 * k)], ['cds', r1(0.7 * k)]) })],
  carpet: ['ohm', 'Socks on a Carpet', (k) => ({ fx: iff({ fight: 1 }, { on: 'tick', p: 100, cd: 3, do: [['nova', 'volt', r1(0.8 * k), 3.3]] }) })],
  bypass: ['ohm', 'A Bypass', (k) => ({ fx: on('skill', i0(16 * k), 5, ['ready']) })],
  compost: ['mallow', 'Compost', () => ({ fx: on('hit', 22, 0.8, ['status', 'poison', 6]) }), 1],
  toadstool: ['mallow', 'Toadstools', (k) => ({ fx: on('kill', 65, 0.8, ['pool', 'terra', r1(0.65 * k), 2.5, 4]) })],
  tonic: ['mallow', 'His Own Tonic', (k) => ({ mods: { hpp: i0(11 * k), hpregen: i0(20 * k) } })],
  ivy: ['mallow', 'Ivy', (k) => ({ fx: on('skill', 32, 4, ['burst', 'terra', r1(0.9 * k), 3], ['spread', 'root', 1.4, 3]) })],
  ripe: ['mallow', 'Ripe', (k) => ({ fx: iff({ st: 'poison' }, on('hit', 40, 0.7, ['burst', 'terra', r1(1.1 * k), 2.1])) })],
  nettletea: ['mallow', 'Nettle Tea', (k) => ({ fx: on('kill', 100, 0.8, ['heal', r1(2.4 * k)]) })],
  veil: ['ambrose', 'The Fourth Husband', (k) => ({ fx: on('hit', 14, 2, ['reap', i0(12 * k)]) })],
  undertow: ['ambrose', 'The Second Husband', (k) => ({ fx: on('skill', 32, 4, ['pull', 5], ['burst', 'void', r1(1.4 * k), 2.7]) })],
  estate: ['ambrose', 'The Inheritance', (k) => ({ fx: on('kill', 100, 0.5, ['buff', 8, { atkp: r1(3 * k), matkp: r1(3 * k) }, 6]) })],
  mourning: ['ambrose', 'Half Mourning', (k) => ({ fx: { when: 'low', mods: { atkp: i0(24 * k), matkp: i0(24 * k), dmgred: i0(9 * k) } } })],
  ninth: ['ambrose', 'The Ninth Husband', (k) => ({ fx: nth('hit', 9, ['bolt', 'void', r1(2.5 * k)]) })],
  lace: ['ambrose', 'Black Lace', (k) => ({ mods: { lifesteal: r1(2.2 * k) } })],
  nightlight: ['edwin', 'The Night Light', (k) => ({ fx: on('hurt', 38, 6, ['shield', i0(13 * k), 6]) })],
  lullaby: ['edwin', 'The Second Verse', (k) => ({ fx: { on: 'tick', p: 100, cd: 9, do: [['heal', r1(4.5 * k)]] } })],
  torch: ['edwin', 'A Torch, under the Blanket', (k) => ({ fx: on('hit', 16, 1, ['bolt', 'light', r1(1.6 * k)]) })],
  brave: ['edwin', 'Being Brave', (k) => ({ fx: { when: 'high', mods: { atkp: i0(13 * k), matkp: i0(13 * k) } } })],
  wardrobe: ['edwin', 'What Is in the Wardrobe', (k) => ({ fx: on('hurt', 35, 7, ['nova', 'light', r1(1.2 * k), 4], ['hush', 'blind', 3, 4]) })],
  story: ['edwin', 'One More Story', (k) => ({ fx: nth('skill', 4, ['rain', 'light', r1(k), 4], ['heal', r1(2.5 * k)]) })],
  onetwo: ['grist', 'The Old One-Two', (k) => ({ mods: { dbl: i0(9 * k) } })],
  footwork: ['grist', 'Footwork', (k) => ({ mods: { movep: i0(7 * k), flee: i0(14 * k), crit: i0(4 * k) } })],
  uppercut: ['grist', 'The Uppercut', (k) => ({ fx: on('crit', 38, 1, ['burst', 'neutral', r1(1.5 * k), 2.2], ['push', 1.6, 2.4]) })],
  jaw: ['grist', 'A Glass Jaw (Theirs)', (k) => ({ mods: { critdmg: i0(20 * k), crit: i0(6 * k) } })],
  counter: ['grist', 'The Counter', (k) => ({ fx: on('hurt', 55, 0.8, ['back', i0(130 * k)]) })],
  seconds: ['grist', 'Seconds Out', (k) => ({ fx: iff({ fresh: 85 }, on('hit', 100, 0.4, ['twin', i0(45 * k)])) })],
  lives: ['twelve', 'One of Nine', (k) => ({ fx: { on: 'low', cd: i0(48 / Math.sqrt(k)), do: [['shield', i0(26 * k), 8], ['heal', i0(14 * k)]] } })],
  tips: ['twelve', 'Somebody Else\'s Tip', (k) => ({ run: { tips: i0(35 * k) }, say: `${i0(35 * k)}% more coins on every floor, and ${i0(15 * k)} right now.` })],
  crowd: ['twelve', 'A Room Full of Mice', (k) => ({ fx: { per: 'foe', max: 5, mods: { atkp: r1(3 * k), matkp: r1(3 * k) } } })],
  yarn: ['twelve', 'Somebody\'s Knitting', (k) => ({ fx: nth('hit', 7, ['chain', 'void', r1(0.9 * k), 5]) })],
  landing: ['twelve', 'Always on Her Feet', (k) => ({ fx: on('dodge', 100, 1.2, ['bolt', 'neutral', r1(1.5 * k)], ['buff', 5, { crit: i0(10 * k) }]) })],
  claws: ['twelve', 'Claws', (k) => ({ fx: on('hit', 24, 0.6, ['bolt', 'neutral', r1(0.85 * k), 2]) })],
};
// ---- presents from two at once. They have to have met on you first
export const PAIRS = {
  steam: [['cinder', 'hale'], 'Steam', () => ({ fx: iff({ st: ['burn', 'freeze', 'slow'] }, on('hit', 45, 1, ['burst', 'fire', 2.4, 3], ['spread', 'slow', 2, 3])) })],
  blackice: [['hale', 'ohm'], 'Black Ice', () => ({ fx: nth('hit', 6, ['chain', 'frost', 1.7, 6], ['spread', 'freeze', 1, 2]) })],
  flambe: [['cinder', 'mallow'], 'Flambe', () => ({ fx: on('kill', 100, 0.4, ['burst', 'fire', 2, 3], ['pool', 'terra', 0.8, 2.6, 4]) })],
  goodnight: [['ambrose', 'edwin'], 'Goodnight', () => ({ fx: on('hit', 20, 1.4, ['reap', 26], ['heal', 2]) })],
  gloves: [['grist', 'ohm'], 'The Electric Gloves', () => ({ fx: on('crit', 100, 0.6, ['chain', 'volt', 1.6, 5]) })],
  tenth: [['ambrose', 'twelve'], 'A Tenth Life', () => ({ fx: { on: 'low', cd: 22, do: [['shield', 45, 8], ['nova', 'void', 3, 4.4], ['pull', 6]] } })],
  camomile: [['mallow', 'edwin'], 'Camomile', () => ({ fx: { on: 'tick', p: 100, cd: 4, do: [['heal', 4], ['nova', 'terra', 1.1, 3.6]] } })],
  dirty: [['grist', 'twelve'], 'Dirty Fighting', () => ({ fx: on('hit', 34, 0.5, ['twin', 80], ['status', 'blind', 3]) })],
};
export const ALL_IDS = [...Object.keys(GIFTS), ...Object.keys(PAIRS)];
export const giverOf = (id) => (has(PAIRS, id) ? PAIRS[id][0] : [GIFTS[id][0]]);
export const nameOf = (id) => (has(PAIRS, id) ? PAIRS[id][1] : GIFTS[id][1]);
export const giftOf = (id, q = 0) => (has(PAIRS, id) ? PAIRS[id][2](1) : GIFTS[id][2](GRADE[q][1]));
export const textOf = (id, q = 0) => { const G = giftOf(id, q); return G.say || (G.fx ? tell(G.fx, 0) : `${describeMods(G.mods).join(', ')}.`); };
export const canPolish = (id, q) => !has(PAIRS, id) && !GIFTS[id][3] && q < GRADE.length - 1;

// ---- what a night is made of. `st` = { got: { id: grade }, ... }
// three presents of one guest: nothing twice, and better ones the deeper it goes
export function offers(got, who, { n = 3, luck = 0, rnd = Math.random } = {}) {
  const free = Object.keys(GIFTS).filter((k) => GIFTS[k][0] === who && !has(got, k)), mine = new Set(Object.keys(got).flatMap(giverOf)), pairs = Object.keys(PAIRS).filter((k) => !has(got, k) && PAIRS[k][0].includes(who) && PAIRS[k][0].every((g) => mine.has(g))), L = mix(free, rnd).slice(0, n).map((id) => [id, GIFTS[id][3] ? 0 : grade(luck, rnd)]);
  if (pairs.length && rnd() < 0.5) { const q = [mix(pairs, rnd)[0], 0]; if (L.length >= n) L[L.length - 1] = q; else L.push(q); } return L;
}
export const grade = (luck, rnd = Math.random) => { const r = rnd() * 100; return r < 5 + luck * 0.6 ? 2 : r < 26 + luck ? 1 : 0; };
export function wear(got) { const mods = [], fx = [], run = { tips: 0 }; for (const id in got) { const G = giftOf(id, got[id]); if (G.mods) mods.push(G.mods); if (G.fx) fx.push([`ht.${id}`, G.fx, nameOf(id)]); if (G.run) addMods(run, G.run); } return { mods, fx, run }; }

// ---- the floors. Each wing has rooms to fight in, and one that somebody lives in
export const WINGS = [
  { n: 'The Corridors', rooms: ['hall', 'cross', 'linen'], boss: ['lostluggage', 'Lost Luggage', 'left'], mobs: ['bellhop', 'towelswan', 'welcomemat', 'wetfloor'], tough: 0.55 },
  { n: 'The Good Floors', rooms: ['baths', 'garden', 'billiard'], boss: ['thegrand', 'The Grand', 'ball'], mobs: ['minibar', 'tubcrab', 'dustdevourer', 'bedsidelamp', 'towelswan'], tough: 0.85 },
  { n: 'The Floors That Were Never Built', rooms: ['unbuilt', 'again', 'boiler', 'archive'], boss: ['nightmanager', 'The Night Manager', 'office'], mobs: ['keymoth', 'longstay', 'minibar', 'bellhop', 'dustdevourer', 'bedsidelamp'], tough: 1.15 },
];
export const PER = 4; // floors before the boss of a wing
export const FLOORS = WINGS.length * (PER + 1);
export const TASKS = { waves: ['Room Service', 'Everybody who has rung for something'], big: ['Won\'t Check Out', 'One large guest, and friends'], hold: ['Between Floors', 'The lift is stuck. Stay alive until it is not'], chutes: ['Laundry Day', 'Break the chutes. More comes out until you do'], lamps: ['Lights Out', 'Light the lamps again. They like it dark'] };
export const PRIZES = { heart: ['A Good Night\'s Sleep', 'More health for the rest of the night, and some of it back'], coins: ['Tips', 'Coins. There is a shop somewhere down there'], polish: ['Turn-Down Service', 'One of your presents gets better'] };
// which buttons light up in the lift, before floor `f` (counted from 1)
export function buttons(st, f, rnd = Math.random) {
  const at = (f - 1) % (PER + 1), W = Math.floor((f - 1) / (PER + 1)); if (at === PER) return [{ kind: 'boss', w: W }]; const G = mix(GUEST_IDS.filter((g) => Object.keys(GIFTS).some((k) => GIFTS[k][0] === g && !has(st.got, k))), rnd), out = [], T = mix(Object.keys(TASKS), rnd); let t = 0; const task = () => (f === 1 ? 'waves' : T[t++ % T.length]);
  out.push({ kind: 'fight', task: task(), gift: G[0] }); out.push(rnd() < 0.45 ? { kind: 'fight', task: task(), prize: mix(Object.keys(PRIZES).filter((k) => k !== 'polish' || Object.keys(st.got).some((id) => canPolish(id, st.got[id]))), rnd)[0] } : { kind: 'fight', task: task(), gift: G[1] || G[0] });
  if (at === PER - 1 && st.shop !== W) out[1] = { kind: 'shop' }; else if (at > 0 && at < PER - 1 && rnd() < 0.5) out.push({ kind: 'odd', id: mix(Object.keys(ODD).filter((k) => !st.odd.includes(k)), rnd)[0] || 'nobody' }); else if (rnd() < 0.4) out.push({ kind: 'fight', task: 'big', gift: G[2] || G[0], hard: 1 }); return out;
}
// ---- somebody's door is ajar. What they say, and what can be done about it: [answer, what it does, what is said then]
export const ODD = {
  tray: ['Room Service, Untouched', 'There is a tray outside a door. Under the lid is a dinner, still hot. The card says: NOT FOR YOU.', [['Eat it', { heal: 45 }, 'It was excellent. Somewhere behind the door, somebody begins to cry very quietly.'], ['Leave it, and knock', { coins: 30 }, 'A hand comes out, takes the tray, and gives you a tip. It is a very old hand.']]],
  mirror: ['A Mirror in the Corridor', 'It is one floor behind. You can see yourself step out of the lift.', [['Swap places', { swap: 1 }, 'You are wearing somebody else\'s present now. It fits.'], ['Wave', { hp: 8 }, 'Your reflection waves back, and looks relieved.']]],
  bet: ['The Gentlemen in the Smoking Room', 'Three hats and a deck of cards. The hats look up. "Forty on black, or are you just passing through?"', [['Play', { bet: 40 }, ''], ['Just passing through', {}, '"They all say that," says a hat.']]],
  blood: ['A Barber, Open Late', 'He has got one chair, one razor, and no other customers. "I can make you sharper," he says. "It costs a little."', [['Sit down', { hp: -12, gift: 1 }, 'He holds up the mirror. You have to admit that he is good.'], ['I am growing it', {}, '"They all say that," says the barber. He has got it from the hats.']]],
  bath: ['Somebody Has Run a Bath', 'It is exactly the right temperature. There is a duck in it. The duck is not a duck you know.', [['Get in', { heal: 100, lose: 1 }, 'You come out as good as new. One of your presents has gone down the plughole.'], ['Take the duck', { coins: 25 }, 'It is worth more than you would think. It says something about you as you leave.']]],
  phone: ['A Telephone, Ringing', 'It rings and rings. It is for you. It is always for you.', [['Answer it', { polish: 1 }, '"This is your wake-up call," says your own voice. "Wake up."'], ['Let it ring', { hp: 6 }, 'It stops. The silence is very restful.']]],
  boots: ['A Row of Boots', 'They have been put out to be polished. One pair is your size.', [['Try them on', { mods: { movep: 12 } }, 'They know the way. You are not sure that you do.'], ['Polish them all', { keys: 2 }, 'It takes an hour. In the last boot there are two keys.']]],
  nobody: ['Nobody Is Here', 'The room is empty. The bed is made. On the pillow is a chocolate.', [['Eat the chocolate', { heal: 20 }, 'It was that kind of chocolate. You feel better.']]],
};
export const SHOP = [['heal', 'A Club Sandwich', 'Forty percent of your health back', 30], ['heart', 'A Better Mattress', 'More health for the rest of the night', 55], ['gift', 'A Parcel, Not Collected', 'A present, from whoever it was', 70], ['polish', 'Silver Polish', 'One of your presents gets better', 60], ['reroll', 'A Word with the Porter', 'Two more times, you can ask for something else', 30]];

// ---- the key rack in the lobby: what the keys are good for, once and for all. [name, what it does, how much for each]
export const RACK = {
  breakfast: ['Breakfast Included', (n) => `${6 * n}% more health down there`, [4, 7, 11, 16]], elbow: ['The Tradesmen\'s Entrance', (n) => `${5 * n}% more damage down there`, [4, 7, 11, 16]], late: ['Late Checkout', (n) => `Get up again ${['', 'once', 'twice'][n]} a night`, [8, 22]], purse: ['An Expense Account', (n) => `Begin with ${25 * n} coins`, [3, 6, 9]],
  porter: ['A Friend at the Desk', (n) => `Ask for something else ${['', 'once', 'twice', 'three times'][n]} a night`, [4, 8, 13]], silver: ['The Good Silver', (n) => `Better presents, ${10 * n}% more often`, [5, 9, 14]], fourth: ['An Extra Pillow', () => 'Every guest lays out four presents, not three', [18]], parcel: ['Post for You', () => 'Begin with a present from whoever you like', [15]],
};
export const RACK_IDS = Object.keys(RACK);
// ---- stars on the door. Once you have beaten the manager, the hotel tries harder. Each star comes on top of those before it
export const STARS = [['The guests have eaten. They last longer', { hp: 1.25 }], ['The staff have been trained. They hit harder', { atk: 1.2 }], ['Fully booked. One more wave on every floor', { wave: 1 }], ['Guests of honour. There is always a large one', { champ: 1 }], ['Prices have gone up', { price: 1.4 }], ['The managers have had coffee. They do not wait between tricks', { quick: 1.3 }], ['No breakfast. Nothing down there heals more than half', { heal: 0.5 }], ['Everything above, and it has been polished', { hp: 1.25, atk: 1.2 }]];
export const rulesOf = (n) => { const o = { hp: 1, atk: 1, wave: 0, champ: 0, price: 1, quick: 1, heal: 1 }; for (let i = 0; i < n; i++) for (const [k, v] of Object.entries(STARS[i][1])) o[k] = ['wave', 'champ'].includes(k) ? o[k] + v : o[k] * v; return o; };

// ---- what is remembered: { n nights, w wins, k keys, up: { rack }, g: { guest: presents taken }, out: [guests who have left], st: stars dared, bs: best star won, b: deepest floor, t: best time, seen: [presents] }
export const hotelOf = (c) => { const x = (c.x2.ht = c.x2.ht || {}); x.n = x.n || 0; x.w = x.w || 0; x.k = x.k || 0; x.up = x.up || {}; x.g = x.g || {}; x.out = x.out || []; x.st = x.st || 0; x.bs = x.bs || 0; x.b = x.b || 0; x.t = x.t || 0; x.seen = x.seen || []; return x; };
export const starsOpen = (x) => (x.w ? Math.min(STARS.length, x.bs + 1) : 0);
export const costOf = (x, id) => RACK[id][2][x.up[id] || 0] || 0;
export function buyKey(x, id) { if (!has(RACK, id)) return false; const c = costOf(x, id); if (!c || x.k < c) return false; x.k -= c; x.up[id] = (x.up[id] || 0) + 1; return true; }
export function cleanHotel(c) {
  const o = c.x2.ht; if (o === undefined) return; if (!o || typeof o !== 'object' || Array.isArray(o)) { delete c.x2.ht; return; } const obj = (v) => (v && typeof v === 'object' && !Array.isArray(v) ? v : {}), x = { n: clampI(o.n, 0, 1e6), w: clampI(o.w, 0, 1e6), k: clampI(o.k, 0, 9999), up: {}, g: {}, out: [], st: 0, bs: clampI(o.bs, 0, STARS.length), b: clampI(o.b, 0, FLOORS), t: clampI(o.t, 0, 99999), seen: Array.isArray(o.seen) ? [...new Set(o.seen.filter((k) => ALL_IDS.includes(k)))] : [] };
  for (const k of RACK_IDS) { const v = clampI(obj(o.up)[k], 0, RACK[k][2].length); if (v) x.up[k] = v; } for (const k of GUEST_IDS) { const v = clampI(obj(o.g)[k], 0, 1e6); if (v) x.g[k] = v; } if (Array.isArray(o.out)) x.out = [...new Set(o.out.filter((k) => GUEST_IDS.includes(k)))]; x.st = clampI(o.st, 0, starsOpen(x)); if (GUEST_IDS.includes(o.pick)) x.pick = o.pick; if (o.end) x.end = 1; c.x2.ht = x;
}
