// Everybody comes off the night ferry as a Wakeling. Around level 8 a Wakeling hears one of ten callings, or none: whoever stays grows along a road of their own.
// A calling forks at base level 20 into two roads, and every road has four evolutions (base 20, 40, 55 and 70).
// On the wire a form is one number, `tr`: 1 is the first form, 2 to 5 the first road, 12 to 15 the second. The sprite of vanguard 13 is "vanguard3b" (see art/heroes.py).
export const EVOLVE_BASE = [0, 20, 40, 55, 70]; // base level needed to become tier index+1
export const TIERS = 5;
export const CALL = { lv: 8, job: 8 };  // when the doors open for a Wakeling
export const JOB_CAP = 20;              // job level cap in every tier
export const BASE_CAP = 80;

export const LINES = {
  vanguard: {
    forms: ['Vanguard', 'Runeguard', 'Aegis Paragon', 'Bastion Marshal', 'Worldwall'], weapon: 'sword', armor: 'plate', range: 1.6, color: '#4fc8ff',
    hp: 1.5, sp: 0.6, pow: 0.8, aspd: 1.15, start: { str: 9, agi: 5, vit: 8, int: 1, dex: 6, luk: 1 },
    blurb: 'Front line. Sword, energy shield and a very loud taunt.',
    lore: ['A shield-bearer of the Haven watch.', 'Runes cut into plate, each one a promise.', 'The last wall between Haven and the Hollow Star.', 'A gate that walks to where it is needed.', 'Behind you there is a town, and it is asleep.'],
    roads: [{ name: 'The Wall', blurb: 'Shield up. Barriers for the party, and a very large door on your arm.' },
      { name: 'The Storm', blurb: 'Shield down. A two-handed sword, long leaps, and more damage the worse it goes.',
        forms: ['Cometblade', 'Stormcleaver', 'Sunderlord', 'Worldbreaker'], lore: ['Put the shield down one evening, and found the other hand.', 'The sword arrives first. The thunder is polite, and waits.', 'Has been told to calm down by three separate mountains.', 'There was a cliff here. There was an argument.'], k: { range: 1.8, aspd: 1.1, pow: 0.9, hp: 1.35 } }],
  },
  arcanist: {
    forms: ['Arcanist', 'Voidweaver', 'Singularity Sage', 'Nebula Magister', 'Voidcrown'], weapon: 'staff', armor: 'robe', range: 5.5, color: '#c78bff',
    hp: 0.86, sp: 1.5, aspd: 0.8, magic: true, start: { str: 1, agi: 3, vit: 3, int: 10, dex: 9, luk: 4 },
    blurb: 'Area magic. Fire, frost, volt and, later, black holes.',
    lore: ['A student of the light inside crystals.', 'Folds space and does not always fold it back.', 'Carries a collapsed star on a stick.', 'Wears a galaxy. It is on loan.', 'The crown does not touch the head. Nothing touches the head.'],
    roads: [{ name: 'The Dark Between', blurb: 'Gravity and the void. Pulls everything into one place, and then closes the place.' },
      { name: 'The Elements', blurb: 'Fire, frost and volt, one after another. Whatever burns, freezes or crackles takes more from the next one.',
        forms: ['Emberwright', 'Tempest Magus', 'Prism Savant', 'Elderstorm'], lore: ['Keeps a small fire, and feeds it words.', 'The weather asks first, these days.', 'Splits one spell into all its colours, and throws them all.', 'Older than the ship, some say. It is the hat.'] }],
  },
  strider: {
    forms: ['Strider', 'Railhunter', 'Starpiercer', 'Orbit Marksman', 'Horizon\'s Eye'], weapon: 'bow', armor: 'leather', range: 7.5, color: '#6df29a',
    hp: 0.95, sp: 0.9, aspd: 1.05, dexAtk: true, start: { str: 3, agi: 8, vit: 3, int: 2, dex: 10, luk: 4 },
    blurb: 'Long range. Fast shots, traps and piercing rail arrows.',
    lore: ['Knows every trail out of the meadows.', 'Bow limbs replaced with magnetic rails.', 'Shoots down things that are still in orbit.', 'Has the target on a map, and the map on a satellite.', 'Sees tomorrow, if tomorrow stands still.'],
    roads: [{ name: 'The Long Shot', blurb: 'One enormous arrow at a time, from further away than is fair.' },
      { name: 'The Sky Hunt', blurb: 'A falcon, the wind and a great many quick arrows.',
        forms: ['Falconer', 'Galewarden', 'Stormtalon', 'Skysovereign'], lore: ['The bird chose. The bird is very sure.', 'Knows the wind by its first name.', 'Two hunters, six wings. Nobody has counted properly.', 'Everything that flies looks down to see whether you are coming.'], k: { aspd: 1.2, range: 7 } }],
  },
  shade: {
    forms: ['Shade', 'Phasewalker', 'Eclipse Reaper', 'Nightfall Harvester', 'Final Midnight'], weapon: 'dagger', armor: 'leather', range: 1.5, color: '#ff6b7d',
    hp: 1.05, sp: 0.8, aspd: 1.4, pow: 0.2, start: { str: 7, agi: 10, vit: 3, int: 1, dex: 5, luk: 4 },
    blurb: 'Speed and criticals. Twin blades, stealth and phase steps.',
    lore: ['Was never here. Neither was your purse.', 'Steps through walls between heartbeats.', 'Where the light ends, the harvest starts.', 'Comes in with the evening and leaves with the rest.', 'Twelve strokes. Nobody has ever counted the last one.'],
    roads: [{ name: 'The Blade', blurb: 'Criticals, phase steps and one very good cut.' },
      { name: 'The Trick', blurb: 'Cards, poison, borrowed purses and somebody who looks exactly like you.',
        forms: ['Grifter', 'Mirage Thief', 'Phantom Rogue', 'Nobody'], lore: ['Has never cheated. Has never been asked.', 'Was on the balcony. Was also in the garden.', 'Sends a card the day before. It is only manners.', 'Who did it? Nobody. Who was seen? Nobody. Who is rich?'], k: { hp: 1.15, aspd: 1.3 } }],
  },
  acolyte: {
    forms: ['Acolyte', 'Luminary', 'Seraph Archon', 'Dawnspeaker', 'Living Halo'], weapon: 'mace', armor: 'robe', range: 4.5, color: '#ffe07a',
    hp: 0.95, sp: 1.3, aspd: 0.9, magic: true, start: { str: 2, agi: 3, vit: 6, int: 9, dex: 7, luk: 3 },
    blurb: 'Healer. Keeps the party standing and burns the void.',
    lore: ['Tends the wounded under the old hull.', 'Speaks with the ship\'s sleeping mind.', 'The mind answered, and gave them wings.', 'Says good morning, and it is.', 'Reads by their own light. Everybody else does, too.'],
    roads: [{ name: 'The Light', blurb: 'Heals, barriers and holy ground. Nobody in your party stays down.' },
      { name: 'The Fist', blurb: 'Prayers at arm\'s length. Combos that follow one another, and a palm that heals.',
        forms: ['Sunfist', 'Starfist Abbot', 'Comet Saint', 'Fist of Morning'], lore: ['Found that some doors only open if you knock.', 'Sat under a waterfall for a year. The waterfall moved.', 'Breathes in. The room leans closer.', 'Eight arms of light, and all of them are being patient with you.'], k: { range: 1.7, aspd: 1.35, hp: 1.3, sp: 1.1, pow: 0.9, magic: false } }],
  },
  tinker: {
    forms: ['Tinker', 'Machinist', 'Titan Architect', 'Colossus Engineer', 'Walking Fortress'], weapon: 'hammer', armor: 'plate', range: 1.6, color: '#ffa94d',
    hp: 1.3, sp: 0.8, aspd: 0.95, pow: 0.4, start: { str: 9, agi: 3, vit: 7, int: 3, dex: 6, luk: 2 },
    blurb: 'Hammers and machines. Turrets, bombs and a walking exo-frame.',
    lore: ['If it moves, oil it. If it does not, hit it.', 'Runs a boiler where others wear a cape.', 'Rebuilt the ship\'s arms, then wore them.', 'Two cannons, one crane, and a flask of tea.', 'Has a postal address. It moves.'],
    roads: [{ name: 'The Machine', blurb: 'Turrets, armour and a hammer with an engine in it.' },
      { name: 'The Flask', blurb: 'Acid, fire and good soup. Bottles for friends, bottles for enemies, and something that hatched.',
        forms: ['Fluxbrewer', 'Homunculist', 'Elixir Magnate', 'Grand Catalyst'], lore: ['It is meant to be that colour.', 'It said its first word yesterday. The word was "more".', 'Owns the patent on Tuesday.', 'Turns lead into gold, gold into soup, and soup into victory.'], k: { hp: 1.15, aspd: 1, pow: 0.6 } }],
  },
  minstrel: {
    forms: ['Minstrel', 'Resonator', 'Starsinger', 'Nova Virtuoso', 'Voice of the Spheres'], weapon: 'lute', armor: 'leather', range: 6, color: '#ff8fc7',
    hp: 1.0, sp: 1.1, aspd: 1, dexAtk: true, start: { str: 3, agi: 7, vit: 4, int: 4, dex: 9, luk: 3 },
    blurb: 'Songs for the whole party, and noise for everyone else.',
    lore: ['Knows one song. It is a good one.', 'Plugged a lute into a starship. No regrets.', 'The stars hum along, slightly behind the beat.', 'Five points, eleven strings, no volume control.', 'The planets have asked for the sheet music.'],
    roads: [{ name: 'The Song', blurb: 'Songs that lift a whole party, and one that brings the house down.' },
      { name: 'The Dance', blurb: 'Fans, ribbons and quick feet. Hits many, is hit by nobody.',
        forms: ['Veildancer', 'Moonstepper', 'Tempest Masquer', 'Endless Encore'], lore: ['Three steps in, and the room has forgotten the door.', 'Dances where the tide goes out.', 'Laughs behind the mask. Or the mask laughs.', 'The curtain came down once. It was sent back up.'], k: { range: 2, aspd: 1.35, hp: 1.1 } }],
  },
  caller: {
    forms: ['Wildcaller', 'Beastbinder', 'Astral Shepherd', 'Warden of the Herd', 'Constellation Keeper'], weapon: 'bell', armor: 'robe', range: 5.5, color: '#5fe3b4',
    hp: 0.95, sp: 1.35, aspd: 0.85, magic: true, start: { str: 2, agi: 4, vit: 5, int: 9, dex: 7, luk: 3 },
    blurb: 'Rings a bell, and spirits answer: a wolf, a moth and a very large bear.',
    lore: ['Rings the bell. Something in the grass rings back.', 'Shares a fire, and a name, with the pack.', 'Leads what the dead stars left behind.', 'Counts them every night. There is always one more.', 'Drew the lines between the stars, so that they would not be lonely.'],
    roads: [{ name: 'The Pack', blurb: 'Wolf, bear, stag and stars: a whole herd that fights beside you.' },
      { name: 'The Lantern', blurb: 'The restless dead, politely asked. Drains, curses and one last boat.',
        forms: ['Gravecaller', 'Wraithwarden', 'Soul Lantern', 'The Ferrier'], lore: ['Rings once for the living, and twice for the others.', 'They are not following you. They are with you.', 'Leaves the light on. Somebody always comes.', 'One coin, one crossing. You row both ways.'] }],
  },
  gunner: {
    forms: ['Gunhand', 'Quickdraw', 'Bullet Dancer', 'Deadeye', 'High Noon'], weapon: 'gun', armor: 'leather', range: 6.5, color: '#e0b48a',
    hp: 1.0, sp: 0.85, aspd: 1.15, dexAtk: true, start: { str: 3, agi: 8, vit: 4, int: 1, dex: 10, luk: 4 },
    blurb: 'Pistols, rifles and a good hat. Fast shots up close, or a single one from the next valley.',
    lore: ['Came in on the copper train, and did not say much.', 'Tips the hat with one hand. Nobody sees the other.', 'It looks like dancing. It sounds like a kitchen falling down.', 'Closes one eye. It is only so as not to waste it.', 'Twelve strokes from the clock, and then somebody has to sweep the street.'],
    roads: [{ name: 'The Two Irons', blurb: 'A pistol in each hand. Close, quick and loud, with a great many criticals.' },
      { name: 'The Long Barrel', blurb: 'Rifles, mines and mortars. One shot at a time, and you only hear it afterwards.',
        forms: ['Rifleer', 'Nightscope', 'Siegebreaker', 'The Last Round'], lore: ['Lies down in the grass with a sandwich, and waits.', 'You were seen an hour ago. You were seen at supper.', 'Knocks. The door is not there any more.', 'There has only ever been the one bullet. It has got your name on it, and it is very neatly written.'], k: { range: 8.5, aspd: 0.8, hp: 1.1, pow: 0.25 } }],
  },
  summoner: {
    forms: ['Summoner', 'Pactmaker', 'Drakebinder', 'Eidolon Sovereign', 'The Open Door'], weapon: 'tome', armor: 'robe', range: 5.5, color: '#8f8cff',
    hp: 0.85, sp: 1.45, aspd: 0.8, magic: true, start: { str: 1, agi: 3, vit: 4, int: 10, dex: 7, luk: 5 },
    blurb: 'A book, a quill and somebody on the other side of the page. Draws creatures, and lets them out.',
    lore: ['Drew a small fiend in the margin. It asked for a biscuit.', 'Reads everything twice before signing. So do they, now.', 'The drake was on page forty. It is not on page forty any more.', 'A king of somewhere stands behind the chair, and holds the coat.', 'Never closed it. It seemed rude.'],
    roads: [{ name: 'The Contract', blurb: 'One great friend at a time: stone, drake, eidolon, and a guest from downstairs. All of it in writing.' },
      { name: 'The Page', blurb: 'Ink and paper, and a great many small opinions. A crowd that swarms, stands guard, and goes off with a bang.',
        forms: ['Inkcaller', 'Page Marshal', 'Legion Scribe', 'The Whole Library'], lore: ['It was only a blot. Then it blinked.', 'Forty sheets of paper, all standing up straight.', 'Has never been alone since. Has never found a clean cup, either.', 'Everybody who was ever written down is standing behind you, and somebody has brought a lamp.'] }],
  },
  changer: {
    forms: ['Changeling', 'Wolfcoat', 'Bearheart', 'Stormmane', 'The Old Animal'], weapon: 'claw', armor: 'leather', range: 1.7, color: '#ff9a4a',
    hp: 1.08, sp: 0.95, pow: 0.3, aspd: 1.05, start: { str: 9, agi: 8, vit: 6, int: 1, dex: 4, luk: 2 },
    blurb: 'Two claws, a red scarf, and no fixed address inside. Turns into animals, and later on into anybody at all.',
    lore: ['Was a coat stand until teatime. Nobody noticed.', 'The neighbours have asked about the howling. So has the moon.', 'Large, warm, and between you and the door.', 'Eleven points on each antler, and there is weather in all of them.', 'It was here before the names. It has heard some of the names, and it was very polite about them.'],
    roads: [{ name: 'The Big Shapes', blurb: 'Dog, wolf, bear, stag, and the one that was here first. Each is a different way to fight, and all of them bite.' },
      { name: 'Other People\'s Faces', blurb: 'Point at a monster and be one. Every kind that you have ever been stays in the wardrobe.',
        forms: ['Facetaker', 'Skin Broker', 'Hundredfold', 'Somebody Else'], lore: ['Only borrows them. Always brings them back, mostly.', 'Buys, sells, exchanges. No refunds on noses.', 'Has forgotten which one was the first. It was probably not important.', 'Takes off the last mask. There is a mirror, and it is you. Hello.'] }],
  },
  novice: {
    forms: ['Wakeling', 'Odd-Jobber', 'Allhand', 'Everyhero', 'Small Wonder'], weapon: 'sword', armor: 'leather', range: 1.6, color: '#a9d8ff',
    hp: 1.05, sp: 1, pow: 0.25, aspd: 1.05, start: { str: 5, agi: 5, vit: 5, int: 5, dex: 5, luk: 5 },
    blurb: 'Fresh off the ferry, with a stick and a pot lid. Uses any weapon the way its owners do, and borrows a little from everybody.',
    lore: ['Fell out of a boat. It has gone quite well since.', 'Can hold a ladder, a lantern and a grudge.', 'A bow, a book, a bell, a hammer and a saucepan.', 'No calling. They call you, instead.', 'You kept the stick. It turned out to be a very good stick.'],
    roads: [{ name: 'Your Own Way', blurb: 'No calling at all. Any weapon, any armour, and the first skills of all eleven classes to choose from.' }],
  },
};
export const LINE_IDS = Object.keys(LINES).filter((l) => l !== 'novice'); // the eleven callings
export const ALL_LINES = ['novice', ...LINE_IDS];
const second = (tr) => tr > 10;
export const trOf = (c) => (c.br && c.tier > 1 ? c.tier + 10 : c.tier);
export const formId = (line, tr) => line + (second(tr) ? `${tr - 10}b` : tr);
export const formName = (line, tr) => (second(tr) ? LINES[line].roads[1].forms[tr - 12] : LINES[line].forms[tr - 1]);
export const formLore = (line, tr) => (second(tr) ? LINES[line].roads[1].lore[tr - 12] : LINES[line].lore[tr - 1]);
export const roadForms = (line, br) => [2, 3, 4, 5].map((t) => t + (br ? 10 : 0));
export const formsOf = (line) => [1, ...LINES[line].roads.flatMap((_, br) => roadForms(line, br))];
// What a body is good at. The second road changes a few of the numbers; somebody without a calling handles a weapon the way its owners do.
const byWeapon = Object.fromEntries(LINE_IDS.map((l) => [LINES[l].weapon, LINES[l]])), KIND = {};
export function traits(c) {
  if (c.line !== 'novice') { if (!c.br || c.tier < 2) return LINES[c.line]; return KIND[c.line] || (KIND[c.line] = { ...LINES[c.line], ...LINES[c.line].roads[1].k }); }
  const w = (/^w_([a-z]+)_/.exec(c.equip?.weapon?.id || '') || [])[1] || 'sword'; if (KIND[`n${w}`]) return KIND[`n${w}`];
  const W = byWeapon[w] || LINES.vanguard; return (KIND[`n${w}`] = { ...LINES.novice, range: W.range, magic: W.magic, dexAtk: W.dexAtk, aspd: (1.05 + W.aspd) / 2 });
}
// Against monsters some roads used to be worth twice as much as others. This evens the worst of it out, from the second form on (measured over ten minutes of fighting at levels 30, 48, 62 and 78). Duels have a scale of their own.
const DEAL = { vanguard: [1.3, 1.1], arcanist: [0.92, 1], strider: [1.25, 1.3], shade: [1.25, 1.3], acolyte: [1.35, 1], tinker: [0.88, 0.75], minstrel: [1.15, 1.3], caller: [1, 1], gunner: [1, 0.88], summoner: [0.72, 0.9], changer: [1, 1], novice: [1.12, 1.12] };
export const dealOf = (c) => (c.tier < 2 ? 1 : DEAL[c.line][c.br ? 1 : 0]);
export const HAIR_COLORS = ['Chestnut', 'Gold', 'Raven', 'Crimson', 'Silver', 'Azure', 'Mint', 'Violet'];
export const DYE_COLORS = ['Class', 'Scarlet', 'Amber', 'Moss', 'Teal', 'Cobalt', 'Violet', 'Rose'];
