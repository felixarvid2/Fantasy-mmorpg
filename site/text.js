// The words on the site that the game itself does not have: how each class plays, and one line about each area.
// Skill names are written {like this}; the build looks each of them up and stops if the game has renamed one.
export const CLASS_TEXT = {
  novice: {
    play: 'You arrive as a Wakeling, and you are allowed to stay one. Any weapon works, and your reach and damage follow whatever you are holding: a bow makes you an archer, a staff makes you a caster. You can wear any armour, too. {Keen} makes you learn a little faster than everybody else, and {First Aid} saves potions.',
    roads: ['Once you are an Odd-Jobber, you may also learn the first four skills of all eight classes. They cost the same skill points as your own, so choose a few that work together. {Pot Lid} and {Stubborn} keep you standing, {Good Neighbours} and {Packed Lunch} make you welcome in any party, and {Not Today} lets you get up from a blow that should have been the last one. The eight relic weapons are the one thing you cannot use.'],
  },
  vanguard: {
    play: 'You stand in front. {War Beacon} pulls every enemy nearby onto you, {Shield Training} lets you take it, and {Arc Sweep} pushes the crowd back. You have the most HP of the eight classes and the smallest pool of SP, so your ordinary swings matter.',
    roads: ['The road for people who like parties. {Aegis Field}, {Rampart} and {Worldwall} protect everybody with you, while {Reprisal} and {The Last Gate} send blows back to where they came from.', 'You trade the shield and some HP for reach and damage. {Open Wound} and {Sunder} leave a target bleeding and marked, and {One Hundred Storms} hits both of those harder. {Bad Temper} and {Unbowed} reward you for staying in a fight that is going badly.'],
  },
  arcanist: {
    play: 'Area magic from far away, with the least HP of the eight classes. Start with {Fire Bolt} and {Frost Lance}, and keep your distance. INT makes spells stronger and DEX makes them faster to cast. You will want both.',
    roads: ['Crowd control. {Black Hole} and {Downward} drag a whole group into one place, and {Volt Storm} or {Orbital Meteor} lands on top of it. {Collapse} is stronger against anybody slowed, stunned or silenced.', 'Set something on fire, freeze it or stun it, and then cast {Chain Reaction}, which hits much harder because of it. {Warm Coat} gives you a barrier, and {Many Facets} makes the whole party stronger.'],
  },
  strider: {
    play: 'The longest reach of the eight classes. DEX gives you both ATK and HIT, and AGI makes you shoot faster. Put an {Arc Snare} between yourself and whatever is coming, and use {Twin Shot} while it is stuck there.',
    roads: ['A few very heavy arrows. {Found You} makes a target take 20% more damage, and {Heavy Draw} makes use of it. {Rail Shot} and {The Long Shot} go through everything in a line, so wait until your enemies stand in one.', 'A falcon fights beside you, and you shoot more often from slightly closer. {Dive} and {Harry} make things bleed, and {Harry} hits harder when they already do. {Tailwind} and {Open Sky} lift the whole party.'],
  },
  shade: {
    play: 'The fastest attacks of the eight classes, at arm\'s length and in light armour. You win by finishing first. {Cloak} hides you and makes the next hit a critical, {Venom Edge} poisons, and {Afterimage} helps you to not be there.',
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
};

export const AREA_TEXT = {
  hall8: 'One round room with nine ways out. Behind eight of the doors are the guilds, one for each class, and the ninth has no door at all.',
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
