// Unique weapons: nobody makes them, and each one does something that nothing else does. Armour and the rest are in uniques2.js.
// [key, name, level, glyph colours, a small second glyph, extra numbers, effects, a line about it, set]
import { WORN, SETS } from './uniques2.js';
import { C, iff, nth, when, per, conv, hit, crit, kill, hurt, skill, pet, every, low, dodge, drink } from './fxkit.js';

const ARMS = {
  sword: [
    ['toaster', 'The Toaster', 12, 'steel.fire', 'flame.fire@-.45,.5*.45', { str: 2 }, [hit(12, 2, C('firebolt'))], 'It does bread as well. Both sides, if you are quick.'],
    ['icicle', 'Borrowed Icicle', 20, 'cyan.white', 'snow.cyan@-.5,.5*.4', { vit: 2 }, [hit(12, 2, C('frostlance'))], 'They want it back in the spring.'],
    ['noon', 'Argument with the Sun', 30, 'gold.fire', 'sun.amber.fire@-.5,.5*.45', { str: 3 }, [hit(11, 3, C('fireball'))], 'You are not winning it. You are, however, making some very good points.'],
    ['weathervane', 'Angry Weathervane', 40, 'steel.amber', 'bolt.amber@-.45,.5*.5', { aspdp: 4 }, [crit(35, 4, C('thunder'))], 'It always points at the storm. Now the storm is where you point it.'],
    ['doorstep', 'The Doorstep', 48, 'gold.cyan', 'door.wood.gold@-.45,.5*.45', { vit: 5, dmgred: 3 }, [hurt(25, 4, C('sweep', 4)), when('still', { dmgred: 6 })], 'This far. No, a bit back. There.'],
    ['redletter', 'Red Letter Day', 56, 'dark.rose', 'drop.rose@-.45,.5*.6', { str: 5 }, [hit(15, 1.5, ['status', 'bleed', 5]), iff({ st: 'bleed' }, hit(10, 1, ['leech', 25]))], 'Everybody remembers the date. Nobody remembers why.'],
    ['metronome', 'Four Four Time', 64, 'white.violet', 'note.violet@-.45,.5*.55', { aspdp: 8 }, [nth('hit', 4, ['twin', 80])], 'One, two, three, FOUR.'],
    ['oathbreaker', 'Previous Owner', 70, 'dark.violet', 'ghosts@-.45,.5*.45', { crit: 6 }, [kill(1, ['buff', 10, { atkp: 3 }, 8]), hit(7, 6, C('assassinate', 1))], 'It keeps on finishing what somebody else started.'],
    ['landlord', 'The Landlord', 76, 'gold.lime', 'coin.gold.amber@-.45,.5*.5', { vit: 8, hpp: 6 }, [conv('def', 'atk', 0.25), hit(8, 7, C('wallfall', 1))], 'It has come about the rent.'],
    ['lasthorizon', 'Everything East of Here', 80, 'white.fire', 'sun.fire.gold@-.5,.5*.55', { str: 10, critdmg: 15 }, [hit(10, 6, C('starfall', 2)), crit(28, 7, C('hundredstorms', 1))], 'One cut, a very long time ago. It has not stopped yet.'],
  ],
  staff: [
    ['kettle', 'Whistling Kettle Rod', 10, 'steel.rose', 'cloud.white@-.4,-.4*.4', { int: 2 }, [skill(18, 2, C('firebolt', 2))], 'You did not put it on. It is always on.'],
    ['conductor', 'Lightning Conductor', 20, 'dark.amber', 'bolt.amber@-.45,-.4*.55', { int: 3 }, [hit(10, 6, C('thunder'))], 'Ladies, gentlemen. Weather. From the top, please.'],
    ['snowglobe', 'Snow Globe on a Stick', 32, 'white.cyan', 'snow.white@-.45,-.4*.45', { int: 3, sp: 30 }, [iff({ el: 'frost' }, hit(26, 2, ['burst', 'frost', 0.9, 2.2], ['status', 'slow', 3]))], 'Do not shake it. DO NOT...'],
    ['twopence', 'Opinion of a Dead Star', 42, 'dark.fire', 'planet.fire.amber@-.45,-.4*.45', { int: 4 }, [skill(12, 6, C('meteor', 1))], 'It has had four billion years to think about it, and it is not impressed.'],
    ['parenthesis', 'The Parenthesis', 50, 'violet.white', 'page.white.dark@-.45,-.4*.45', { castp: 8 }, [iff({ type: ['hit', 'field'] }, skill(14, 5, ['again', 60]))], '(It is always adding something.)'],
    ['holepunch', 'The Hole Punch', 58, 'dark.violet', 'hole@-.45,-.4*.5', { int: 6 }, [hit(8, 6, C('blackhole', 1)), iff({ el: 'void' }, hit(14, 2, ['pull', 4]))], 'For filing things. Under "gone", mostly.'],
    ['allseasons', 'Four Weathers in One Afternoon', 66, 'lime.cyan', 'cloud.white@-.45,-.4*.5', { int: 7 }, [nth('skill', 4, C('fourseasons', 1))], 'Bring a coat. Do not bring a coat. Bring a coat.'],
    ['insomnia', 'Quarter Past Three', 71, 'navy.violet', 'moon.straw@-.4,-.45*.5', { castp: 10, spregen: 20 }, [when('night', { matkp: 14, castp: 8 }), skill(12, 3, ['ready'])], 'It knows exactly what you should have said, in that conversation, nine years ago.'],
    ['librarycard', 'Every Fire There Has Ever Been', 77, 'gold.fire', 'flame.fire@-.45,-.45*.6', { int: 9 }, [hit(12, 2.5, ['pool', 'fire', 0.35, 2.4, 4]), iff({ st: 'burn' }, hit(12, 2, ['burst', 'fire', 1.1, 2.2]))], 'It remembers the first one. Somebody was cold. That is all that it ever was.'],
    ['curtain', 'What Is Behind the Sky', 80, 'dark.white', 'star.white.4@-.45,-.45*.6', { int: 12, spp: 10 }, [skill(14, 5, C('downward', 2)), nth('skill', 7, C('skyfall', 1))], 'It is mostly pipes.'],
  ],
  bow: [
    ['clothesline', 'Clothes Line', 10, 'wood.white', 'silk@-.45,-.45*.4', { dex: 2 }, [hit(14, 2, ['bolt', 'neutral', 0.7, 2])], 'It throws in a couple of pegs.'],
    ['firefly', 'Jar of Fireflies', 20, 'moss.amber', 'jar.amber.lime@-.45,-.45*.45', { dex: 3 }, [hit(12, 2.5, ['rain', 'light', 0.5, 3])], 'They come back. They like you.'],
    ['fencepost', 'Barbed Remark', 30, 'steel.rose', 'links.steel.3@-.45,-.45*.45', { dex: 3, crit: 2 }, [crit(40, 3, ['status', 'bleed', 5], ['status', 'slow', 3])], 'You will think of an answer to it tomorrow, in the bath.'],
    ['kitestring', 'Kite String', 40, 'rose.white', 'wings.white@-.45,-.45*.45', { agi: 4, movep: 3 }, [iff({ moving: 1 }, hit(20, 2, C('gustshot', 1))), per('foe', 4, { flee: 5 })], 'Run a little. There. Now let go.'],
    ['longwayround', 'The Scenic Route', 48, 'lime.cyan', 'swirl.lime@-.45,-.45*.5', { hit: 10 }, [hit(14, 2, ['chain', 'terra', 0.8, 4])], 'Every arrow stops to look at things.'],
    ['patience', 'Patience, Strung', 56, 'dark.cyan', 'clock@-.45,-.45*.5', { dex: 6 }, [when('still', { atkp: 12, crit: 8 }), iff({ far: 6 }, hit(12, 3, C('railshot', 2)))], 'It has nowhere to be.'],
    ['autumn', 'All of the Leaves at Once', 64, 'fire.amber', 'petals.fire@-.45,-.45*.5', { dex: 7 }, [hit(9, 5, C('arrowrain', 6)), crit(25, 3, ['rain', 'terra', 0.6, 5])], 'It only happens on one afternoon a year, and you were always indoors.'],
    ['birdtable', 'The Bird Table', 70, 'wood.gold', 'bird.wood.gold@-.45,-.45*.5', { agi: 7 }, [pet(18, 2, C('dive', 3)), hit(8, 4, C('peck', 3))], 'They have told their friends.'],
    ['secondthought', 'Second Thoughts', 76, 'violet.rose', 'eye.violet@-.45,-.45*.5', { dbl: 10, dex: 8 }, [crit(30, 1.5, ['twin', 70]), dodge(40, 3, C('photonvolley', 1))], 'The first arrow was rash. The second one has thought about it.'],
    ['zenith', 'Straight Up', 80, 'white.gold', 'up.gold@-.45,-.45*.55', { dex: 11, critdmg: 15 }, [nth('hit', 32, C('fallingstars', 3)), iff({ far: 5 }, hit(8, 5, C('longshot', 1)))], 'What goes up is somebody else\'s problem.'],
  ],
  dagger: [
    ['potatopeeler', 'Good Potato Peeler', 10, 'steel.lime', 'leaf@.45,0*.4', { agi: 2 }, [hit(12, 2, ['status', 'bleed', 4])], 'There is no such thing as a bad potato. There are only blunt knives.'],
    ['tinopener', 'Pair of Tin Openers', 20, 'dark.steel', 'keg@.5,0*.35', { crit: 3 }, [iff({ race: ['machine', 'golem'] }, hit(25, 1, ['twin', 60])), { ...hit(10, 3, C('venom', 2)) }], 'Everything has got a lid.'],
    ['sneeze', 'Hiccups', 30, 'violet.cyan', 'swirl.violet@.45,0*.45', { agi: 4 }, [hurt(18, 4, ['step'], ['buff', 4, { flee: 25 }]), hit(10, 3, C('throughyou', 1))], 'Excuse me. Excuse me. Exc...'],
    ['oldmoney', 'Loose Change', 38, 'gold.dark', 'coin.gold.amber@.5,0*.4', { luk: 8 }, [crit(12, 6, ['gold', 1.5]), per('purse', 7, { atkp: 1.5 })], 'Down the back of every sofa in the world, there is one of these.'],
    ['applause', 'Polite Applause', 48, 'white.rose', 'hand.skin@.5,0*.4', { aspdp: 8 }, [hit(100, 0.5, ['buff', 5, { aspdp: 2.5 }, 8])], 'It starts in the back row.'],
    ['snakeoil', 'Two Kinds of Snake Oil', 56, 'lime.violet', 'flask.lime.gold@.5,0*.45', { agi: 6 }, [hit(18, 1.5, ['status', 'poison', 6]), iff({ st: 'poison' }, crit(30, 2, ['burst', 'terra', 1.1, 2]))], 'One of them cures the other. He forgot to write down which.'],
    ['darkroom', 'Lights Out, Please', 64, 'dark.violet', 'moon.straw@.5,0*.4', { crit: 8 }, [kill(6, ['hide', 3]), hit(8, 6, C('eclipse', 1))], 'You had better stay where you are. It knows the way around.'],
    ['twelvestrokes', 'Pickpocket\'s Watch', 71, 'gold.violet', 'clock@.5,0*.45', { aspdp: 6, crit: 6 }, [nth('hit', 12, C('twelfthstroke', 1)), dodge(35, 3, ['frenzy'], ['cds', 1])], 'It is somebody else\'s time. That is why there is always enough of it.'],
    ['alibi', 'The Alibi', 76, 'navy.white', 'mask.white.dark@.5,0*.45', { flee: 25, agi: 8 }, [conv('flee', 'atk', 0.45), dodge(30, 5, C('somebodylikeyou', 3))], 'You were with us, all evening. Ask anybody.'],
    ['lastword', 'Yes and No', 80, 'white.dark', 'cards.white.rose@.5,0*.45', { crit: 12, critdmg: 20 }, [iff({ weak: 25 }, hit(20, 2, ['reap', 12])), crit(22, 2.5, C('doubledeal', 1))], 'They never agree about anything, apart from this.'],
  ],
  mace: [
    ['nightlight', 'Night Light', 10, 'white.amber', 'moon.straw@-.45,-.4*.45', { int: 2 }, [every(8, ['heal', 4]), when('night', { matkp: 6 })], 'For when it is only the coats on the back of the door.'],
    ['teaspoon', 'The Big Spoon', 22, 'steel.lime', 'soup.wood.amber@-.45,-.45*.5', { vit: 3 }, [iff({ type: 'heal' }, skill(30, 3, ['cheer', 10, { atkp: 5, matkp: 5 }]))], 'You are not fighting on an empty stomach. Not on her watch.'],
    ['candour', 'Candour', 32, 'gold.white', 'candle.white@-.45,-.45*.5', { int: 4 }, [hit(14, 2, C('smite', 3)), iff({ race: ['undead', 'alien'] }, hit(20, 2, ['bolt', 'light', 1]))], 'It will tell you honestly whether that hat suits you.'],
    ['doctorsnote', 'Doctor\'s Note', 40, 'white.rose', 'page.white.rose@-.45,-.45*.45', { healp: 10 }, [hurt(15, 6, C('mend', 4)), per('lost', 6, { healp: 5 })], 'Please excuse the bearer from dying. They have got a cold.'],
    ['chorister', 'Third Row, Second from the Left', 50, 'gold.violet', 'note.white@-.45,-.45*.5', { spregen: 25 }, [nth('skill', 4, C('choir', 1)), skill(12, 4, ['nova', 'light', 0.9, 4])], 'Never had a solo. Has not forgotten.'],
    ['lifeboat', 'Room for One More in the Boat', 58, 'cyan.white', 'boat.wood.amber@-.45,-.45*.5', { vit: 7, healp: 12 }, [low(40, ['mend', 25], ['cheer', 6, { dmgred: 15 }]), per('ally', 5, { matkp: 3 })], 'The lifeboat goes round again. It always goes round again.'],
    ['knuckles', 'Prayer with Knuckles', 65, 'dark.gold', 'fist.gold@-.45,-.45*.5', { str: 8, aspdp: 6 }, [conv('matk', 'atk', 0.09), hit(9, 3, C('sevenstars', 1))], 'It is being answered.'],
    ['daybreak', 'The First Five Minutes', 71, 'gold.amber', 'sun.amber.gold@-.45,-.45*.5', { int: 9 }, [when('high', { matkp: 14 }), hit(9, 5, C('sunspear', 1))], 'Before anybody else is up, and the whole day is still in its box.'],
    ['ransom', 'Let There Be', 77, 'white.cyan', 'halo.white@-.45,-.45*.55', { int: 10, healp: 15 }, [skill(10, 10, C('judgement', 1)), iff({ type: 'heal' }, skill(40, 4, ['chain', 'light', 1.2, 5]))], 'It does not say what. It leaves that to you.'],
    ['everyone', 'Everybody Gets Home', 80, 'gold.rose', 'heart.rose@-.45,-.45*.5', { int: 11, healp: 20, hpp: 6 }, [every(6, ['mend', 4]), low(60, C('smallmiracle', 1)), hit(6, 11, C('alloflight', 1))], 'That is all. That is the whole spell.'],
  ],
  hammer: [
    ['paperweight', 'Paperweight', 10, 'steel.rose', 'page@-.45,-.45*.45', { str: 3 }, [hit(12, 3, ['status', 'stun', 1])], 'It has never lost a paper.'],
    ['gong', 'Dinner Gong', 20, 'gold.wood', 'waves.amber@-.4,-.5*.5', { vit: 4 }, [hit(10, 4, ['nova', 'neutral', 0.8, 3], ['taunt', 5])], 'They come running. That is the trouble with it.'],
    ['firework', 'Property of the Fireworks Committee', 30, 'rose.amber', 'star.rose.6@-.45,-.45*.5', { str: 4 }, [hit(12, 3, C('bomb', 2)), kill(2, ['burst', 'fire', 0.9, 2.5])], 'The committee would like to stress that it does not know how you got this.'],
    ['molehill', 'The Molehill', 40, 'wood.lime', 'quake@-.45,-.45*.5', { str: 5 }, [nth('hit', 8, C('quake', 1))], 'Give it a moment. It is making something of it.'],
    ['magnetism', 'Animal Magnetism', 48, 'dark.cyan', 'magnet@-.45,-.45*.5', { hp: 300 }, [hit(12, 4, ['pull', 5], ['nova', 'volt', 0.9, 3]), when('crowd', { dmgred: 8, atkp: 6 })], 'You are suddenly very popular.'],
    ['nightporter', 'The Night Porter', 56, 'navy.gold', 'keg@-.45,-.45*.5', { str: 7 }, [kill(4, C('turret', 5)), pet(14, 2.5, ['burst', 'neutral', 1, 1.8])], 'Will that be all, madam? It will, will it not?'],
    ['overkill', 'One Size Fits All', 64, 'steel.fire', 'bomb@-.45,-.45*.5', { str: 8, aspdp: -8 }, [hit(24, 2, ['twin', 110]), iff({ fresh: 80 }, hit(30, 3, ['status', 'stun', 1.5]))], 'There is no need for the other hammers.'],
    ['steamengine', 'Runs on Tea', 70, 'gold.rose', 'gear.gold.amber@-.45,-.45*.5', { vit: 8, aspdp: 5 }, [hit(100, 1, ['buff', 6, { atkp: 2.5, movep: 1 }, 8]), hurt(12, 5, C('steamwhistle', 3))], 'Milk in first. It can tell.'],
    ['foundations', 'Load-Bearing', 76, 'dark.lime', 'wall.steel.lime@-.45,-.45*.5', { vit: 10, dmgred: 4 }, [conv('hpMax', 'atk', 0.012), hit(8, 5, C('wreckingball', 1), ['shield', 8])], 'Please do not remove this hammer. The building is resting on it.'],
    ['bigbang', 'Again, but Louder', 80, 'white.fire', 'meteor@-.45,-.45*.55', { str: 12, critdmg: 15 }, [nth('skill', 4, C('orbitalcrane', 1)), hit(9, 4, C('colossuspunch', 3))], 'The first one was fourteen billion years ago. They got complaints.'],
  ],
  lute: [
    ['cigarbox', 'Cigar Box Ukulele', 10, 'wood.amber', 'box.wood.gold@.45,-.45*.45', { dex: 2 }, [hit(12, 2.5, C('chord', 2)), every(10, ['sp', 5])], 'Three strings, one chord, no excuses.'],
    ['earworm', 'The Earworm', 20, 'moss.lime', 'note.lime@.45,-.45*.5', { dex: 3 }, [hit(14, 2, ['status', 'poison', 5])], 'You are humming it now.'],
    ['busker', 'Hat on the Pavement', 30, 'straw.wood', 'hat.wood.rose@.45,-.45*.5', { luk: 6 }, [kill(3, ['gold', 2]), skill(12, 4, C('discord', 3))], 'Thank you. Thank you. Mind the hat.'],
    ['oneman', 'One-Man Band', 38, 'rose.gold', 'gear.gold.rose@.45,-.45*.45', { dex: 4, spregen: 15 }, [per('buff', 6, { atkp: 1.5, movep: 0.5 }), hit(10, 3, C('fanstrike', 3))], 'The knees do the cymbals. Do not look at the knees.'],
    ['lullstring', 'Do Not Play After Eight', 48, 'navy.white', 'moon.straw@.45,-.45*.5', { dex: 5 }, [hit(9, 6, C('lullaby', 1)), iff({ st: 'sleep' }, hit(60, 2, ['burst', 'void', 1.4, 2]))], 'The lady downstairs has asked nicely, twice.'],
    ['heckler', 'The Heckler', 56, 'violet.rose', 'mask.white.rose@.45,-.45*.45', { crit: 6 }, [crit(30, 3, C('stringsnap', 4)), hurt(20, 3, ['back', 60])], 'GET OFF! It says this to everybody. It said it to the sun.'],
    ['fullorchestra', 'Everybody Tuning Up', 64, 'gold.amber', 'waves.amber@.45,-.45*.5', { dex: 7, spregen: 20 }, [nth('skill', 3, C('crescendo', 1)), iff({ type: 'buff' }, skill(100, 5, ['cheer', 12, { atkp: 5, matkp: 5, aspdp: 4 }]))], 'This is the best part. It is all downhill once they start.'],
    ['feedbackloop', 'Turned Up to Twelve', 70, 'dark.fire', 'bolt.amber@.45,-.45*.5', { atkp: 5 }, [hit(8, 9, C('feedback', 1)), skill(14, 3, ['chain', 'volt', 0.9, 5])], 'There was a man who said that eleven was enough. He could not hear anybody disagree.'],
    ['silence', 'Four Minutes of Nothing', 76, 'white.steel', 'page.white.steel@.45,-.45*.45', { dex: 9 }, [when('calm', { atkp: 16, crit: 8 }), hit(10, 5, ['hush', 'silence', 3, 4])], 'You can hear the seats creak. You can hear yourself think. You can hear them think it.'],
    ['lastwaltz', 'One More, One More', 80, 'gold.rose', 'star.gold@.45,-.45*.55', { dex: 11, spregen: 30 }, [iff({ type: ['hit', 'field'] }, skill(14, 5, ['again', 60])), nth('skill', 8, C('grandfinale', 1))], 'The house lights are on. The staff are putting the chairs up. Nobody moves.'],
  ],
  bell: [
    ['cowbell', 'Best Cow in Show', 10, 'gold.lime', 'paw@.45,.45*.4', { vit: 2 }, [pet(18, 2, ['bolt', 'terra', 1])], 'Her name was Duchess, and she never came second.'],
    ['doorbell', 'Doorbell of an Empty House', 20, 'dark.cyan', 'door.wood.gold@.45,.45*.4', { int: 3 }, [skill(14, 4, C('coldhand', 2))], 'Somebody is coming to open.'],
    ['beehive', 'Quite a Lot of Bees', 30, 'amber.dark', 'bags.straw@.45,.45*.4', { int: 4 }, [hit(12, 3, ['pool', 'terra', 0.25, 2, 4]), hurt(20, 3, ['bolt', 'terra', 0.7, 3])], 'You do not ring it. You just hold it, and hope.'],
    ['shepherdess', 'Counting Sheep', 40, 'white.straw', 'cloud.white@.45,.45*.45', { sump: 10 }, [per('pet', 5, { matkp: 3, hpp: 1.5 }), pet(8, 5, ['status', 'sleep', 2])], 'Ninety-eight. Ninety-nine. Now where has...'],
    ['ferry', 'Ring for the Ferry', 50, 'navy.violet', 'boat@.45,.45*.45', { int: 6 }, [kill(3, C('callsomebody', 3)), hit(10, 3, ['leech', 20])], 'They are never late. It is one of the worst things about them.'],
    ['wolfhour', 'The Hour of the Wolf', 57, 'dark.rose', 'beast.steel@.45,.45*.5', { sump: 15 }, [when('night', { sump: 18, movep: 5 }), hit(9, 5, C('callwolf', 6))], 'Put another log on. No, a bigger one.'],
    ['springclean', 'First Day of Spring', 65, 'lime.rose', 'petals.pink@.45,.45*.5', { int: 8, healp: 15 }, [every(7, ['mend', 4]), hit(12, 3, ['spread', 'root', 2, 2.5], ['burst', 'terra', 0.8, 2.5])], 'It comes up through the pavement.'],
    ['foghorn', 'Lost at Sea', 71, 'steel.cyan', 'waves.cyan@.45,.45*.5', { int: 9 }, [skill(12, 5, C('gravetide', 2)), dodge(30, 4, ['shield', 8])], 'If you can hear it, you are too close. If you cannot, you are much too close.'],
    ['reunion', 'Family Reunion', 77, 'gold.violet', 'heart.rose@.45,.45*.45', { sump: 25, hpp: 6 }, [every(20, C('callbear', 4)), per('pet', 5, { dmgred: 1.5, matkp: 2 })], 'Everybody has come. Yes, him as well. Be nice.'],
    ['dawnbell', 'Last Orders', 80, 'white.gold', 'moon.white@.45,.45*.5', { int: 12, sump: 20 }, [nth('skill', 6, C('tollbell', 1)), pet(12, 3, C('jointhedots', 1))], 'Time, ladies and gentlemen, please.'],
  ],
  gun: [
    ['popgun', 'The Pop Gun', 10, 'wood.rose', 'star.rose@-.45,.5*.4', { dex: 2 }, [hit(12, 2, ['burst', 'neutral', 0.6, 1.8])], 'The cork is on a string, so you can always have another go.'],
    ['flintlock', 'Wet Powder', 20, 'steel.cyan', 'drop.cyan@-.45,.5*.45', { dex: 3 }, [nth('hit', 6, ['bolt', 'neutral', 2.4])], 'Click. Click. Click. Click. Click.'],
    ['flaregun', 'Birthday Candle', 30, 'rose.white', 'candle.rose@-.45,.5*.45', { dex: 4 }, [hit(12, 2.5, ['status', 'burn', 5]), iff({ st: 'burn' }, crit(35, 2, ['burst', 'fire', 1, 2]))], 'Make a wish. Not that one.'],
    ['luckyshot', 'Beginner\'s Luck', 40, 'gold.lime', 'dice@-.45,.5*.45', { luk: 12 }, [crit(18, 3, C('fiftytwo', 1)), hit(3, 10, ['gold', 5])], 'It only works for as long as you do not know what you are doing. You are doing so well.'],
    ['drivethru', 'No Stopping', 48, 'dark.amber', 'boots.steel.amber@-.45,.5*.45', { movep: 6 }, [when('moving', { flee: 20, atkp: 8 }), iff({ moving: 1 }, hit(20, 2, C('emptyboth', 1)))], 'Monday to Saturday, eight till six. Except for you.'],
    ['sheriff', 'High Forehead', 56, 'gold.wood', 'hat.wood.gold@-.45,.5*.45', { crit: 7 }, [when('duel', { atkp: 9, crit: 8 }), crit(20, 4, C('firstdraw', 2))], 'There is one of you too many in this town. Let us count again.'],
    ['ricochet', 'Around the Corner', 64, 'cyan.gold', 'swirl.cyan@-.45,.5*.45', { dex: 8 }, [hit(16, 1.8, ['chain', 'neutral', 0.85, 5])], 'It asks for directions on the way.'],
    ['blackpowder', 'The Whole Barrel', 70, 'dark.fire', 'keg@-.45,.5*.45', { dex: 8, critdmg: 10 }, [kill(2, ['burst', 'fire', 1.6, 3]), hit(8, 5, C('mortar', 1))], 'The label says "a pinch".'],
    ['witness', 'The Only Witness', 76, 'navy.white', 'eye.cyan@-.45,.5*.45', { hit: 25, crit: 8 }, [conv('hit', 'atk', 0.4), iff({ far: 6 }, crit(25, 4, C('armourpiercing', 2)))], 'It saw everything. It is prepared to say so, once.'],
    ['sunset', 'Riding Off Into It', 80, 'fire.gold', 'sun.fire.amber@-.45,.5*.5', { dex: 11, critdmg: 20 }, [nth('hit', 45, C('highnoon', 1)), kill(3, ['frenzy'], ['buff', 5, { atkp: 12, movep: 8 }])], 'Nobody ever asks what he had for dinner after that, or where.'],
  ],
  tome: [
    ['cookbook', 'Grandmother\'s Cookbook', 10, 'wood.rose', 'soup.wood.amber@-.45,.45*.45', { int: 2 }, [drink(8, ['buff', 15, { matkp: 10, spregen: 30 }]), hit(10, 3, C('firebolt', 2))], 'Page nine is stuck to page ten. It is the best page.'],
    ['phrasebook', 'Useful Phrases', 20, 'cyan.white', 'page.white.cyan@-.45,.45*.4', { int: 3 }, [skill(24, 3, ['bolt', 'void', 0.8, 2])], '"Where is the station?" "I am a doctor." "It is behind you."'],
    ['partychooser', 'Choose Your Own Ending', 30, 'rose.gold', 'dice@-.45,.45*.4', { luk: 8 }, [skill(10, 4, C('fireball', 3)), skill(10, 4, C('frostlance', 4)), skill(10, 4, C('pinhole', 1))], 'To open the door, go to page 40. To run away, go to page 40.'],
    ['guestbook', 'The Visitors\' Book', 40, 'moss.gold', 'quill@-.45,.45*.45', { sump: 10 }, [kill(4, C('callinklings', 4)), per('pet', 6, { matkp: 2 })], '"Lovely stay. Would come again. Could not leave."'],
    ['contractlaw', 'Terms and Conditions', 50, 'white.dark', 'links.steel.3@-.45,.45*.45', { int: 6 }, [hit(12, 3, C('smallprint', 1), ['status', 'mark', 5])], 'By reading this you have agreed to it.'],
    ['joke', 'The Dangerous Joke', 57, 'amber.rose', 'mask.white.amber@-.45,.45*.45', { int: 6 }, [hit(10, 5, ['hush', 'stun', 1.2, 3]), kill(3, ['spread', 'stun', 1.2, 3])], 'A horse walks into a bar. No. No, we had better not.'],
    ['wetink', 'Still Wet', 64, 'dark.violet', 'ink@-.45,.45*.45', { sump: 15 }, [pet(16, 2, ['burst', 'void', 0.7, 2]), nth('skill', 5, C('inkrain', 1))], 'The author has only gone to make a cup of tea.'],
    ['almanac', 'Tomorrow\'s Newspaper', 70, 'white.amber', 'clock@-.45,.45*.45', { castp: 10 }, [nth('skill', 6, ['cds', 4]), dodge(40, 5, ['ready']), when('calm', { matkp: 10 })], 'You are in it. Page seven. It is only a small picture.'],
    ['dramatis', 'List of Characters', 76, 'gold.violet', 'throne@-.45,.45*.45', { sump: 25 }, [every(30, C('calleidolon', 1)), pet(10, 3, C('royalorder', 1))], 'In order of appearance. You are not at the top. You are not at the bottom, either.'],
    ['blankpage', 'Everything That Has Not Happened', 80, 'white.white', 'star.violet.4@-.45,.45*.5', { int: 12, sump: 15 }, [skill(12, 5, C('finalclause', 1)), nth('skill', 9, C('opendoor', 1))], 'It is nearly full.'],
  ],
  claw: [
    ['ovengloves', 'Oven Gloves, Matching', 10, 'rose.white', 'flame.fire@-.45,.5*.4', { vit: 2, res: { fire: 15 } }, [hurt(18, 4, ['burst', 'fire', 0.7, 2])], 'One of them says HOME. The other one says SWEET.'],
    ['scratchingpost', 'Scratching Post, Portable', 20, 'wood.lime', 'paw@-.45,.5*.45', { agi: 3 }, [nth('hit', 9, ['frenzy'])], 'It does them good. It did not do the sofa any good.'],
    ['backscratcher', 'A Little to the Left', 30, 'gold.rose', 'hand.skin@-.45,.5*.45', { aspdp: 6 }, [hit(12, 2, ['back', 40], ['heal', 1.5])], 'There. No. Up a bit. THERE. Oh, you are an angel.'],
    ['falsenails', 'Nails, Painted, Still Wet', 38, 'rose.gold', 'drop.rose@-.45,.5*.45', { crit: 6 }, [crit(22, 2, ['status', 'bleed', 5]), when('calm', { crit: 10 })], 'Do not touch anything for ten minutes. TEN.'],
    ['crabclaws', 'The Crab Would Like Them Back', 46, 'fire.white', 'waves.cyan@-.45,.5*.45', { def: 14 }, [hurt(20, 4, ['shield', 9]), hit(10, 3, ['status', 'root', 1.5])], 'He walks past your window every evening. Sideways. Slowly.'],
    ['catburglar', 'Nine Tenths of the Law', 54, 'dark.gold', 'coin.gold.amber@-.45,.5*.4', { dropp: 6, agi: 5 }, [kill(12, ['gold', 30]), dodge(30, 3, ['buff', 5, { crit: 14 }])], 'The other tenth is running.'],
    ['sharedbirthday', 'Two Left Hands', 61, 'violet.cyan', 'hand.skin@-.45,.5*.45', { aspdp: 9 }, [nth('hit', 5, ['twin', 80])], 'They have never agreed about anything, except you.'],
    ['fullmoon', 'Full Moon, on Prescription', 67, 'white.cyan', 'moon.white@-.45,.5*.5', { shapep: 10, crit: 5 }, [when('night', { atkp: 14, movep: 6 }), kill(2, ['buff', 8, { atkp: 3 }, 5])], 'Two a day, with food. Not with sheep.'],
    ['familytree', 'Your Mother\'s Side of the Family', 74, 'wood.dark', 'antlers@-.45,.5*.5', { shapep: 14, vit: 8 }, [low(50, ['ready'], ['buff', 10, { atkp: 20, dmgred: 10 }]), hit(8, 4, ['leech', 30])], 'She did say that you had her hands.'],
    ['lastmask', 'The Face Under All of Them', 80, 'gold.white', 'mask@-.45,.5*.45', { shapep: 18, critdmg: 15 }, [nth('hit', 40, C('whichone', 1)), hit(9, 5, C('threefaces', 2))], 'It looks tired. It looks kind. It looks as if it has been waiting for you to finish.'],
  ],
};

// base attack grows with the level that an item asks for
const LV = [1, 8, 16, 26, 36, 46, 55, 64, 72, 80], AT = [18, 36, 58, 84, 114, 150, 196, 246, 292, 340];
export const curve = (l, A = AT) => { let i = 0; while (i < LV.length - 2 && LV[i + 1] <= l) i++; return A[i] + (A[i + 1] - A[i]) * ((l - LV[i]) / (LV[i + 1] - LV[i])); };
const SHAPE = { sword: 1, staff: 0.4, bow: 1, dagger: 0.86, mace: 0.55, hammer: 1.14, lute: 0.94, bell: 0.45, gun: 0.96, tome: 0.4, claw: 0.9 }, MAG = { staff: 1.02, mace: 0.9, bell: 0.94, tome: 0.96 };
export function armsOf(w, l) { const a = curve(l) * 1.02, t = l / 10, r = Math.round, m = { atk: r(a * SHAPE[w]) }; if (MAG[w]) m.matk = r(a * MAG[w]); if (w === 'dagger') m.crit = r(2 + t); if (w === 'bow') m.hit = r(2 + t * 2); if (w === 'mace') m.healp = r(3 + t * 3); if (w === 'lute') Object.assign(m, { spregen: r(4 + t * 3), healp: r(2 + t * 2) }); if (w === 'bell') m.sump = r(3 + t * 3); if (w === 'claw') Object.assign(m, { aspdp: r(1 + t / 2), crit: r(1 + t) }); if (w === 'gun') Object.assign(m, { crit: r(1 + t), hit: r(2 + t) }); if (w === 'tome') Object.assign(m, { sump: r(2 + t * 2), spp: r(1 + t) }); return m; }
export const plus = (a, b) => { const o = { ...a }; for (const k in b) o[k] = k === 'res' || k === 'vs' ? { ...o[k], ...b[k] } : +(((o[k] || 0) + b[k]).toFixed(1)); return o; };

export const UNIQUES = {};
const elOf = (fx) => { for (const f of fx) for (const d of f.do || []) if (typeof d[1] === 'string' && ['burst', 'nova', 'bolt', 'chain', 'rain', 'pool'].includes(d[0])) return d[1]; return ''; };
for (const w in ARMS) for (const [key, name, lvl, col, ic, mods, fx, desc, set] of ARMS[w]) UNIQUES[`w_${w}_${key}`] = { name, slot: 'weapon', wtype: w, lvl, mods: plus(armsOf(w, lvl), mods), fx, desc, set, art: `${w}.${col}*.95 ${ic}`, cards: 2, glow: elOf(fx) };
for (const u of WORN(curve, plus)) UNIQUES[u.id] = u;
export const UNIQUE_IDS = Object.keys(UNIQUES);
export { SETS };
export const SET_PARTS = {}; for (const id of UNIQUE_IDS) { const s = UNIQUES[id].set; if (s) (SET_PARTS[s] = SET_PARTS[s] || []).push(id); }
export function setCount(c) { const n = {}, seen = new Set(); for (const it of Object.values(c.equip || {})) { const U = it && UNIQUES[it.id]; if (U && U.set && !seen.has(it.id)) { seen.add(it.id); n[U.set] = (n[U.set] || 0) + 1; } } return n; }
