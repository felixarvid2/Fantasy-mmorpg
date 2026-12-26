// The words on the site that the game itself does not have: how each class plays, and one line about each area.
// Skill names are written {like this}; the build looks each of them up and stops if the game has renamed one.
export const CLASS_TEXT = {
  novice: {
    play: 'You arrive as a Wakeling, and you are allowed to stay one. Any weapon works, and your reach and damage follow whatever you are holding: a bow makes you an archer, a staff makes you a caster. You can wear any armour, too. {Keen} makes you learn a little faster than everybody else, and {First Aid} saves potions.',
    roads: ['Once you are an Odd-Jobber, you may also learn the first six skills of all eleven classes. They cost the same skill points as your own, so choose a few that work together. {Pot Lid} and {Stubborn} keep you standing, {Good Neighbours} and {Packed Lunch} make you welcome in any party, and {Not Today} lets you get up from a blow that should have been the last one. The ten relic weapons are the one thing you cannot use.'],
  },
  vanguard: {
    play: 'You stand in front. {War Beacon} pulls every enemy nearby onto you, {Shield Training} lets you take it, and {Arc Sweep} pushes the crowd back. You have the most HP of the eleven classes and the smallest pool of SP, so your ordinary swings matter.',
    roads: ['The road for people who like parties. {Aegis Field}, {Rampart} and {Worldwall} protect everybody with you, while {Reprisal} and {The Last Gate} send blows back to where they came from.', 'You trade the shield and some HP for reach and damage. {Open Wound} and {Sunder} leave a target bleeding and marked, and {One Hundred Storms} hits both of those harder. {Bad Temper} and {Unbowed} reward you for staying in a fight that is going badly.'],
  },
  arcanist: {
    play: 'Area magic from far away, with the least HP of the eleven classes. Start with {Fire Bolt} and {Frost Lance}, and keep your distance. INT makes spells stronger and DEX makes them faster to cast. You will want both.',
    roads: ['Crowd control. {Black Hole} and {Downward} drag a whole group into one place, and {Volt Storm} or {Orbital Meteor} lands on top of it. {Collapse} is stronger against anybody slowed, stunned or silenced.', 'Set something on fire, freeze it or stun it, and then cast {Chain Reaction}, which hits much harder because of it. {Warm Coat} gives you a barrier, and {Many Facets} makes the whole party stronger.'],
  },
  strider: {
    play: 'The longest reach of the eleven classes. DEX gives you both ATK and HIT, and AGI makes you shoot faster. Put an {Arc Snare} between yourself and whatever is coming, and use {Twin Shot} while it is stuck there.',
    roads: ['A few very heavy arrows. {Found You} makes a target take 20% more damage, and {Heavy Draw} makes use of it. {Rail Shot} and {The Long Shot} go through everything in a line, so wait until your enemies stand in one.', 'A falcon fights beside you, and you shoot more often from slightly closer. {Dive} and {Harry} make things bleed, and {Harry} hits harder when they already do. {Tailwind} and {Open Sky} lift the whole party.'],
  },
  shade: {
    play: 'The fastest attacks of the eleven classes, at arm\'s length and in light armour. You win by finishing first. {Cloak} hides you and makes the next hit a critical, {Venom Edge} poisons, and {Afterimage} helps you to not be there.',
    roads: ['{Phase Step} puts you behind the target. {Assassinate} and {Last Light} do far more damage to something already wounded, so save them for the end. {Blood Edge} and {Night Coat} turn your hits into HP.', 'Poison or blind a target first, and then use {Double Deal}. {Somebody Like You} gives enemies a second you to hit. {Light Fingers} steals credits, and {Loaded Dice} makes monsters drop more, so this is also the road for anybody short of money. You get a little more HP and a little less speed.'],
  },
  acolyte: {
    play: 'The healer. {Mend} and {Blessing} are yours from the beginning, {Quiet Faith} makes them stronger, and {Smite} lets you fight alone without waiting for a party.',
    roads: ['Nobody stays down. {Sanctuary} heals whoever stands in it and burns the undead, {Reboot Soul} brings a fallen ally back, and {Choir of Halos} heals the whole party at once.', 'Prayers with your fists. Each blow is stronger within four seconds of the one before: {Open Palm}, {Three Good Reasons}, {Seven Stars}, {Comet Fist}, {Eight Arms of Light}. {Palm of Mercy} heals you as you go, and {Shared Breath} heals the party.'],
  },
  tinker: {
    play: 'Plenty of HP, a hammer, and machines that fight for you. Put down up to two turrets with {Deploy Turret}, throw a {Scrap Bomb} into the crowd, and knock back whatever reaches you with {Wallop}.',
    roads: ['More machines, and more metal round you. {Magnet Field} pulls enemies in, {Siege Turret} and {Escort Drones} deal with them, and {Fortress Mode} gives you a great barrier and more ATK at the same time.', 'Bottles for enemies and bottles for friends. {Acid Flask} poisons, {Very Sticky} holds a group still, and the {Homunculus} steps in between you and harm. {Catch!}, {Good Soup} and {Panacea} make you a second healer, and {Patent Pending} brings more drops.'],
  },
  minstrel: {
    play: 'You make everybody else better, from a comfortable distance. {Marching Song} speeds up the whole party, {Power Chord} is your own voice in the fight, and {Discord} hurts and slows whatever comes too near. DEX gives you ATK.',
    roads: ['The songs keep getting bigger. {Battle Hymn}, {Standing Ovation} and {Overture} strengthen the party in different ways, and {Healing Refrain} heals everybody who can hear it. {Lullaby} puts an area to sleep. The next hit wakes it, so agree on who hits first.', 'You step into the crowd with a pair of fans and do not get hit. {Turn of the Veil} and {Light Feet} raise your FLEE. Open with {Tide Step} or {Petals in a Draught}, and follow with {The Last Dance}, which is stronger straight after them.'],
  },
  caller: {
    play: 'You ring a bell, and something comes. {Call Wolf} gives you a wolf at once and two of them at skill level 5. {Kinship} makes your spirits hit harder, and {Bramble Grip} holds a target still while they bite it.',
    roads: ['A whole herd. {Call Moth} heals whoever needs it most, {Call Great Bear} steps between you and harm, and {Call Dawn Stag} joins in later. {Pack Howl} and {Stand Together} strengthen the party and the spirits together.', 'The dead, politely asked. {A Small Curse} makes a whole group take 20% more damage, {A Sip} gives you back part of what you deal, and {One Coin Each} shares it with the party. At the end of the road, {Both Ways} brings a fallen ally back.'],
  },
  gunner: {
    play: 'Pistols first, and a rifle later if you want one. {Quick Shot} is fast and cheap, {Leg Shot} slows whatever is running at you, and {Fan the Hammer} deals with a crowd. You wear light armour, so {Dive and Roll} is there for when they arrive anyway. DEX gives you both ATK and HIT.',
    roads: ['Two pistols and a hat, at close range. {Two Irons} often gives you a second shot for nothing, {Dead Eye} makes a target take 20% more damage, and {Everybody Get Down} clears the room. {Gun Smoke} hides you, and the next shot out of it is a critical. {High Noon} ends the argument.', 'A rifle, from as far away as you can. {Aimed Shot} hurts more the further off the target is, and {One Shot} is stronger if you have been standing still. {Flare}, {Mortar} and {All Batteries} cover the ground, {Trip Wire} guards your back, and {Sandbags} gives the whole party a barrier.'],
  },
  summoner: {
    play: 'You carry a book full of creatures. {Call Pocket Fiend} gives you one, and two of them at skill level 5. {Go On, Then} sends everything you have called at one target, {Quill Bolt} is your own shot, and {Shared Supper} heals you and your creatures. Very little HP, so let them stand in front.',
    roads: ['A few large ones. {Call Doorstop} stands in the way, {Call Drake} spits fire from behind it, and {Call Eidolon} sweeps a whole circle with every blow. {Small Print} makes a target take 20% more damage, and at the end {Call the Guest from Downstairs} comes up.', 'A great many small ones. {Call Inklings}, {Call Paper Guard} and {Call Quillers} fill the page, and {New Paragraph} moves all of them forward. When they are nearly finished anyway, {Blot} or {End of Chapter} bursts them over the enemy, and you draw some more.'],
  },
  changer: {
    play: 'Two claws, and nobody inside in particular. {Rake} is your ordinary blow, and it gets better while you are in another shape. {Dog Shape} is the first one: it lasts until you use it again, so put it on before you leave town. {Pounce} takes you to the target, and {Lick Your Wounds} is exactly what it sounds like.',
    roads: ['Animals, learned by heart. {Wolf Shape} is quick and bites, {Bear Shape} stands in front of the others, {Thunder Stag Shape} has got the weather on its horns, and {The Old Animal} is a little of everything. Each skill is at its best in the shape that it was made for: {Maul} is for bears. {Somebody Underneath} gives you one more life when the shape falls off.', 'Point at a monster and use {Borrow a Face}, and you are one of those: its kind, its size and its element decide what you get. Everything that you have ever been hangs in {The Wardrobe}, and every ten kinds make you a little stronger. {Two of Me} and {A Crowd of One} do the rest, and later on {Somebody Important} lets you borrow from bosses as well.'],
  },
};

export const AREA_TEXT = {
  hall8: 'One round room with twelve ways out. Behind eleven of the doors are the guilds, one for each class, and the twelfth has no door at all.',
  haven: 'The town that grew up round the wreck, and the place where everybody begins. The gate to the guilds, the first shops and most of the first quests are here.',
  meadow: 'Slimes with antennas, moonhares and walking mushrooms, just outside the town gate. Your first eight levels happen here.',
  coast: 'Lost ships are coming ashore, four hundred years late. The best fishing in the world, and a lighthouse that needs guarding at night.',
  rustwood: 'A red forest that has grown up round old war machines, and has picked up some of their habits.',
  glowcap: 'A cave lit by a single enormous mushroom. The miners down here have not been told that they can stop.',
  mire: 'A swamp that glows in a pattern. The pattern is a distress call.',
  choir: 'A cathedral that sank with its lamps lit and its choir still singing.',
  dunes: 'Glass, bones and very large worms. The road to the flying city begins here.',
  reliquary: 'The locked archive of Vael, where the librarians are made of brass and the books bite.',
  yule: 'A toy village where it is always the twenty-fourth of December. The toys were wound up a little too far.',
  underhull: 'The lower deck of the ship: still powered, still guarded, by a crew that nobody has relieved.',
  orchard: 'Where the weather comes from. Clouds, suns and thunderstorms grow on trees here, somebody has to pick them, and one storm was never collected. A second place to begin, for levels 4 to 12.',
  copper: 'Red cliffs, one saloon and a railway that nothing has used for eighty years. The telegraph still writes every night, at ten past nine.',
  comb: 'A hive as big as a town, and a Queen with forty thousand children. The guards are very strict about the dance.',
  salt: 'The sea left four hundred years ago and forgot its things. The ground is a mirror here, and what looks back at you is not always in time.',
  inkwood: 'A wood that somebody is still writing. The tigers are folded, the hogs have opinions, and the Author would like some advice.',
  backstage: 'The other side of everything. The forest is held up with sandbags, the moon hangs on a hook in eight sizes, and somebody has to shake the thunder. It comes on every morning before you wake up, and it is a great deal of work.',
  ebb: 'The sea went out eleven years ago, and left a note: back in five minutes. The harbour has moved down on to the sea floor, and lives in its boats, and the ferry still leaves at a quarter past nine.',
  willow: 'A country made of porcelain, and saved for best. Nobody has ever been good enough to use it, and the cups have begun to mind.',
  verdigris: 'A green copper city with a jungle in it, and a king who has not moved for four centuries. His understudy does the talking.',
  morrow: 'The second ship. Eleven thousand people are asleep on board, one is awake, and the clock says one minute to eight.',
  lastlight: 'A lighthouse at the edge of the map, and a small town of people who missed something. The endgame starts here, from level 65.',
  leftover: 'All of the birthdays, weddings and fairs that were cancelled in the last four hundred years. The cake is still warm.',
  nightglass: 'A sea that stopped in the middle of a storm. You can walk on it, if you are polite.',
  hush: 'The part of the map that nobody has drawn yet. The doors have not decided what is behind them.',
  dome: 'It was a salad garden once. Then the lamps never went out.',
  frost: 'Snow, singing ice and old knights who let nobody past.',
  warrens: 'The second city, hanging upside down under Vael. Rain, neon and good noodles.',
  isles: 'Islands that slipped their moorings and sent a postcard asking not to be rescued. Paths of wind carry you between them.',
  foundry: 'Rivers of slag, machines that never stopped working, and a king who lives in a furnace.',
  gloam: 'Lanterns, straw and pumpkins with faces, and a Regent who is made of one.',
  orbit: 'Pieces of the ship that never came down.',
  core: 'The heart of the ship, and the thing that moved into it.',
  dream: 'Somebody is asleep in here, and you are walking about in what they are dreaming.',
  vael: 'The one piece of the ship that refused to fall. It is still up there, drinking tea. The workbench, the Spire and most of the side roads start here.',
  derby: 'Monster racing above the clouds. Six runners, one lap, and a lady with a cash box.',
  keep: 'A castle that belongs to one guild at a time. The other guilds would like a word about that.',
  crucible: 'The arena in Haven, where heroes may fight each other. Nothing is lost here except your dignity.',
};
