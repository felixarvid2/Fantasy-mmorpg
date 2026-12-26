// The guides. Everything that is a number comes from the game's own data (`d`), so that a change in the game changes the guide.
// Helpers from tools/build-site.js: area(id) and cls(line) are links, table(head, rows), n(number), pc(0.65), item(id) is an item's name.
export const GUIDES = [
  {
    id: 'first-steps', title: 'First steps', lead: 'From the night ferry to your first class, with the controls.',
    body: ({ d, area, table, n, item, link }) => `
<p>You wake up in ${area('haven')} with a stick, fifteen red vials and no idea how you got there. That is how it is supposed to be. Yellow marks over people's heads mean that they have something to tell you.</p>
<h2>The first hour</h2>
<ol>
<li><b>Talk to Captain Rook.</b> The captain stands by the big crystal in the middle of town. You get the first watch, and an arrow shows you the way.</li>
<li><b>Go out to ${area('meadow')}.</b> Click a monster to fight it. Press <kbd>Z</kbd> to pick things up, and <kbd>V</kbd> to sit down and recover more than three times faster.</li>
<li><b>Learn a skill.</b> Every job level gives you one skill point. Open Skills (<kbd>K</kbd>) and press the plus sign. A new skill puts itself on your bar.</li>
<li><b>Spend your stat points.</b> Open Hero (<kbd>P</kbd>). Do not worry about getting it wrong: every point comes back when you choose a class.</li>
<li><b>Reach level ${d.CALL.lv} and job level ${d.CALL.job}.</b> Then take the gate in Haven to ${area('hall8')}. ${link('guides/evolution.html', 'Choosing a class and evolving')} takes over from there.</li>
</ol>
<p>Lost? Open Quests (<kbd>L</kbd>) and choose <b>Show me the way</b>. The arrow knows which gate leads where, also when the place is several areas away.</p>
<h2>Controls</h2>
${table(['Key', 'What it does'], [
    ['Click, or <kbd>W</kbd> <kbd>A</kbd> <kbd>S</kbd> <kbd>D</kbd>', 'Walk. Click a monster, a person or a thing to use it'],
    ['<kbd>Space</kbd>', 'Attack the nearest enemy, and pull when you are fishing'], ['<kbd>Tab</kbd>', 'Next target'],
    ['<kbd>1</kbd> to <kbd>9</kbd>', 'First row of the bar'], ['<kbd>Q</kbd> <kbd>E</kbd> <kbd>R</kbd> <kbd>F</kbd> <kbd>G</kbd> <kbd>X</kbd> <kbd>C</kbd> <kbd>T</kbd> <kbd>Y</kbd>', 'Second row of the bar. <kbd>Shift</kbd> and a number does the same'],
    ['<kbd>Z</kbd>', 'Pick up, or talk'], ['<kbd>V</kbd>', 'Sit down, stand up'], ['<kbd>U</kbd>', 'Get on or off your mount'], ['<kbd>Enter</kbd>', 'Chat'],
    ['<kbd>I</kbd> <kbd>K</kbd> <kbd>P</kbd> <kbd>L</kbd> <kbd>M</kbd>', 'Bag, Skills, Hero, Quests, Map'], ['<kbd>O</kbd> <kbd>J</kbd> <kbd>N</kbd> <kbd>B</kbd>', 'Social, Pets, Feats, Bestiary'],
    ['<kbd>H</kbd>', 'Menu, with everything else'], ['<kbd>,</kbd>', 'Music: play an instrument yourself'], ['<kbd>F2</kbd>', 'Photo mode'],
  ])}
<p>On a phone or tablet, tap instead of clicking. All the windows have buttons. A gamepad works as well, and you can move the keys in the settings.</p>
<h2>If you fall over</h2>
<p>You get up at your save point with half your HP and SP. Below level 10 it costs nothing. From level 10 you lose 1% of the experience the next level needs, but never a level, and nothing from your bag. Kestrel operators move your save point: they stand in both cities and in many of the areas.</p>
<h2>Small things worth knowing early</h2>
<ul>
<li>Buy a few of each: ${item('beacon')} takes you home, ${item('blinkchip')} throws you somewhere else on the same map, ${item('scrubber')} cures every harmful status.</li>
<li>A Kestrel operator can send you to any area that you have already walked to, and stores up to ${d.STORE} things for you.</li>
<li>Every boss has a trick of its own, with a rule: stand still, hide, catch the lights. The strip under its name tells you what to do. Follow the rule and it loses its balance, and then you hit much harder.</li>
<li>Two different elements on the same monster often set something off. Try it: there are seventeen reactions.</li>
<li>Something glints? Look closer. There are three odd things in every area, and the map has a hint for each of them.</li>
<li>Sell what monsters drop, but keep a few ${item('runeshard')}s and ${item('starcore')}s for the workbench.</li>
</ul>`,
  },
  {
    id: 'evolution', title: 'Choosing a class and evolving', lead: 'Eleven doors, two roads behind each, and a quest of its own for every form.',
    body: ({ d, table, n, item, link, area, guilds, trials }) => `
<h2>The eleven doors</h2>
<p>A gate in Haven leads to ${area('hall8')}, and behind each door is the guild of one class. Look round in all of them, as often as you like. At level ${d.CALL.lv} and job level ${d.CALL.job}, the master of a guild will let you try: a scripted quest of its own, in a place of its own. Afterwards you go back to the master, and only then do you decide.</p>
${table(['Class', 'Guild', 'Master', 'The quest'], guilds)}
<p>When you join one:</p>
<ul>
<li>all your stat and skill points come back, and you begin with the starting stats of your new class,</li>
<li>your job level starts again at 1, but your base level stays,</li>
<li>you get a weapon and armour that fit, if you have none. Whatever no longer fits goes into your bag.</li>
</ul>
<p>Choosing none is also an answer. A ${link('classes/novice.html', 'Wakeling')} has an evolution path of their own, and a teacher on the Twelfth Road, behind the twelfth door. The other doors stay open until your first evolution.</p>
<h2>Where the road divides</h2>
<p>At level ${d.EVOLVE_BASE[1]} your class divides into two roads. <b>The choice is for good</b>, so look at both first. Each road has its own teacher in the guild. The roads share the six skills of the first form. After that everything is different: the looks, twenty skills, and sometimes the reach, speed and HP as well.</p>
<h2>The trials</h2>
<p>Every evolution needs job level ${d.JOB_CAP} in your current form and a base level: ${d.EVOLVE_BASE.slice(1, 4).join(', ')} and ${d.EVOLVE_BASE[4]}. Then the teacher of your road has a trial for you. It is a scripted quest that was written for that one form, and it is played alone. If you fall, you try again. There is nothing to collect for it.</p>
<details><summary>All ${trials.length} trials</summary>${table(['Form', 'Level', 'Trial', 'Teacher'], trials)}</details>
<p>Every evolution gives you a new look, new skills (five, or six for a Wakeling), 3 extra skill points and 10 extra stat points. Job level starts at 1 again.</p>
<h2>Where the materials come from</h2>
<ul>
<li><b>${item('runeshard')}s</b> drop from monsters between level 5 and 32. You can also smelt them at the workbench in Vael.</li>
<li><b>${item('starcore')}s</b> drop from monsters from level 28 upwards.</li>
<li><b>${item('m_alien')}</b> drops from aliens, about every other time: Coal Imps in ${link('world/yule.html', 'Lanternfall')}, and later most of what flies or crawls in ${link('world/orbit.html', 'Shattered Orbit')}.</li>
<li><b>${item('staralloy')}s</b> always drop from bosses, and shops sell them for ${n(d.ITEMS.staralloy.price)} credits.</li>
</ul>
<h2>Changing your mind</h2>
<p>Scholar Ozren in Haven gives you back every stat and skill point for ${d.RESET} credits per level. Your class and your road stay as they are.</p>`,
  },
  {
    id: 'combat', title: 'Stats, elements and fighting', lead: 'What the six stats do, what beats what, and how to leave the red.',
    body: ({ d, table, elements, link }) => `
<h2>The six stats</h2>
${table(['Stat', 'What it gives you'], d.STATS.map((s) => [`<b>${s.toUpperCase()}</b>`, d.STAT_HELP[s]]))}
<p>For the bow and the lute, ATK comes from DEX instead of STR. Staff, mace and bell use MATK, which comes from INT. Each class page says which two stats suit each road.</p>
<p>A stat costs ${d.statCost(1)} points per step to begin with, and one more for every ten steps: at 50 a step costs ${d.statCost(50)}. The highest is ${d.STAT_CAP}. So two stats at 60 are much cheaper than one at 90.</p>
<h2>Elements</h2>
<p>Read a row from left to right: how much damage an attack of that element does to each kind of monster. The area pages show the element of every monster.</p>
${elements}
<p>Your weapon is neutral, unless a skill or a card changes it. Neutral is safe against everything except void.</p>
<h2>Hitting and being missed</h2>
<p>If your HIT equals the target's FLEE, you hit 82% of the time, and every point of difference is worth one percent. If you miss a lot, you are fighting something too high for you, or you need DEX. Spells never miss.</p>
<h2>Harmful statuses</h2>
${table(['Status', 'What happens'], [['Stunned, Frozen, Asleep', 'You can do nothing. The next hit wakes a sleeper'], ['Rooted', 'You cannot walk, but you can fight'], ['Slowed', 'You walk more slowly'], ['Burning, Poisoned, Bleeding', 'HP drains away over time'], ['Silenced', 'No skills'], ['Blinded', 'You miss far more often'], ['Marked', 'You take 20% more damage']])}
<p>All of these work on monsters as well, and several skills hit harder against a target that has one.</p>
<h2>Bosses</h2>
<p>Every boss attack is drawn on the ground first. If you stand outside the red, it cannot hit you. The shapes are always the same, and ${link('guides/bosses.html', 'the boss guide')} goes through them.</p>
<h2>Champions and rifts</h2>
<p>A monster with a coloured glow is a champion. It is several times tougher, gives five times the experience, and always drops a piece of gear.</p>
<p>Now and then a rift tears open somewhere. Fight at the monolith through four waves, before the time runs out, and everybody nearby is rewarded with ${d.ITEMS.riftshard.name}s and experience.</p>`,
  },
  {
    id: 'where-to-go', title: 'Where to go at which level', lead: 'Every area in order, and the main story from the first watch to the last dream.',
    body: ({ d, area, table, areasByLevel, story, link }) => `
<h2>Areas by level</h2>
${table(['Level', 'Area', 'Boss'], areasByLevel)}
<p>Monsters more than eight levels below you give less and less experience. Monsters more than twelve levels above you give less, too, so there is no point in being carried. Move on when an area turns easy.</p>
<h2>The main story</h2>
<p>The story takes you through most of the world in a sensible order. If you do not know what to do next, do this.</p>
${table(['Level', 'Chapter', 'Ask'], story)}
<h2>Between the chapters</h2>
<ul>
<li><b>Tales.</b> People with a yellow mark have stories with choices in them, and most of them can end in three ways. They give far more experience than hunting.</li>
<li><b>Odd jobs and contracts.</b> Captain Rook and the Harbormaster in ${area('vael')} have a board with three hunts for your level. You are paid in experience, credits and ${d.ITEMS.seal.name}s.</li>
<li><b>Wanted posters.</b> The same two people have three outlaws at a time. The poster gives you a clue, and nobody marks the place for you.</li>
<li><b>Treasure charts.</b> Use a ${d.ITEMS.chart.name}, find the cross, and dig. Then deal with whatever was guarding it.</li>
</ul>`,
  },
  {
    id: 'gear', title: 'Gear, refining and cards', lead: 'How far to refine, what a failure costs, and what to do with a card.',
    body: ({ d, table, n, pc, item, refine, tiers, pages, relics, link }) => `
<h2>Eight tiers</h2>
<p>Weapons, armour, circlets, boots, cloaks and off-hand items come in eight tiers. Smith Borun and Armorer Tilda in Haven sell the first five, and Skytrader Odo in Vael sells tier five and six. The last two have to be found.</p>
${table(['Tier', 'Level', 'A sword, for example', 'ATK', 'Price'], tiers)}
<h2>Refining</h2>
<p>Borun in Haven and Artificer Nell in Vael can refine weapons, armour, circlets, boots, cloaks and off-hand items up to +10. A weapon takes one ${item('staralloy')} per attempt, everything else one ${item('aetherore')}.</p>
${table(['From', 'To', 'Chance', 'If it fails', 'Weapon bonus afterwards'], refine)}
<p><b>Nothing ever breaks.</b> A failure only costs you levels. +4 is certain, so take everything you wear that far. Beyond +6 a weapon gains more per step, but a failure costs two.</p>
<p><b>It shows.</b> From +4 a weapon begins to shine, more at +7, and a +10 lights up the street. Unique weapons look like the thing that they do: one that throws fire burns, one that steals life drips.</p>
<p>The fee is 100 credits, times the tier, times the refine level you are trying for.</p>
<h2>Cards</h2>
<p>Every monster has its own card. An ordinary monster drops it about once in a hundred, a boss about once in eight. Open your bag, choose the card, and put it into a piece of gear of the right kind. It stays there. Weapons from tier three have two slots, everything else has one.</p>
<p>The ${link('world.html', 'area pages')} list what every card does.</p>
<h2>The album</h2>
<p>A spare card can be pressed into your album instead. You lose the card, but you keep ${d.PER_CARD.hp} max HP and ${d.PER_CARD.sp} max SP for ever, and a full page gives a bonus of its own:</p>
${table(['Page', 'Area', 'For ever'], pages)}
<h2>Relic weapons</h2>
<p>From level 46, in your third form or later, somebody has a quest in two parts for you. At the end of it is a weapon that belongs to your class, grows with your level up to 70, and sometimes does something by itself.</p>
${table(['Class', 'Weapon', 'What it does'], relics)}`,
  },
  {
    id: 'bosses', title: 'Bosses', lead: 'All of them, what they are weak to, and how to read the ground.',
    body: ({ d, table, bosses, moves }) => `
<h2>Reading the ground</h2>
<p>Bosses take turns between a few shapes. Learn the shapes, and you know every boss.</p>
${table(['Shape', 'What you see', 'What you do'], moves)}
<p>At about a third of its HP a boss shouts, and from then on it attacks more often. Save your strongest skills for that part.</p>
<h2>All ${d.bossCount} bosses</h2>
<p>A boss comes back about six minutes after it falls, or three in the single-player game. It always drops several pieces of gear and some ${d.ITEMS.staralloy.name}, and there is a good chance of the treasure in the last column.</p>
${table(['Level', 'Boss', 'Where', 'Element', 'Weak to', 'Shapes', 'Treasure'], bosses)}
<p>With friends, let somebody sturdy keep its attention, and spread out: small circles land where people are standing.</p>`,
  },
  {
    id: 'trades', title: 'Gathering, fishing and crafting', lead: 'Four trades, one workbench, and patience with the float.',
    body: ({ d, table, n, area, nodes, recipes }) => `
<p>Everybody can learn all four trades: ${Object.values(d.TRADES).join(', ')}. You get better by doing, up to level ${d.TRADE_CAP}.</p>
<h2>Mining and herbs</h2>
<p>Click glowing ore or a herb. It grows back within a minute and a half. The better kinds need some practice first.</p>
${table(['What', 'Trade', 'Level needed', 'Where there is most of it'], nodes)}
<h2>Fishing</h2>
<ol><li>Click the rings on the water.</li><li>Wait. Do nothing while the float is still.</li><li>When it dives, click or press <kbd>Space</kbd>. You have a second and a half.</li></ol>
<p>If you pull in less than half a second, you get two fish. They bite faster in the rain. Now and then you pull up a ${d.ITEMS.pearl.name}, or a bottle with a treasure chart in it. ${area('coast')} has the most fishing spots.</p>
<h2>The workbench</h2>
<p>Artificer Nell has it, by the eastern bridge in ${area('vael')}. If you have a cabin, a Galley Kitchen does the same work at home.</p>
${recipes}`,
  },
  {
    id: 'companions', title: 'Companions and mounts', lead: 'Eggs, bonds, and the fastest way across the dunes.',
    body: ({ d, table, n, pets, mounts }) => `
<h2>Companions</h2>
<p>Hatch an egg from your bag, and whatever comes out follows you. It shares a bonus with you that grows with your bond, up to bond ${d.BOND_CAP}. The bond grows when you defeat monsters together, and bosses and champions count for much more.</p>
<p>From <b>bond 5</b> it picks up what you drop on the ground nearby. You can keep twenty of them, and one follows you at a time.</p>
<p>Beastkeeper Junia in Vael sells three kinds of egg. The others drop, rarely, from the monster itself, or come from the workbench, the Harbormaster and the Spirekeeper.</p>
${table(['Companion', 'At bond 1', `At bond ${d.BOND_CAP}`], pets)}
<h2>Mounts</h2>
<p>All mounts are equally fast: +${d.MOUNT_SPEED}% speed. Press <kbd>U</kbd> to get on. Fighting, or being hit, makes you hop off.</p>
${table(['Mount', 'Level', 'Where from'], mounts)}`,
  },
  {
    id: 'together', title: 'Things to do together', lead: 'Parties, guilds, a train, a lighthouse and a castle.',
    body: ({ d, n, area, link }) => `
<h2>Parties</h2>
<p>Up to ${d.PARTY_MAX} people. Experience is shared between everybody nearby, and there is 15% more of it for every extra person. Somebody who can take a beating and somebody who can heal make everything easier, but any mixture works.</p>
<h2>The Long Watch</h2>
<p>From level 20. Odda keeps the lighthouse in ${area('coast')}, and every night things come up out of the sea to get at the lamp. Build machines on the plinths, and keep the light burning through ten waves. Soup Kettles are good against crowds but cannot reach anything that flies, so build a Harpoon Gun or two. If you ring the bell early, you are paid in oil. One to six people.</p>
<h2>The Nine Forty</h2>
<p>From level 30. Guard Philippa in ${area('vael')} lets you on to a night train that has been running for eighty years without arriving. Five carriages, different every time. After each one you choose a ticket that changes how you fight for the rest of the journey. One to six people.</p>
<h2>The Endless Spire</h2>
<p>From level 20, from Spirekeeper Aurelie in Vael. Clear each floor before the bell rings: two minutes, or a little over three on every fifth floor, where a boss is waiting. You start again from the last group of five that you finished. You are paid in ${d.ITEMS.sigil.name}s, which buy accessories, costumes and a cloud to ride.</p>
<h2>The Cheese War</h2>
<p>From level ${d.WAR.lv}. Old Magda in Haven takes names for the oldest war there is: Upper Nettle against Lower Nettle, five against five. Stand close to the cheese, and it rolls towards the other village; the more of you there are, the faster it goes. Whoever gets it to the other gate wins, or whoever has pushed it further when ${d.WAR.time / 60} minutes are up. Levels are evened out, falling costs you a few seconds and nothing else, and villagers fill the empty places, so you can go there on your own. You are paid in cheese rinds, which buy hats.</p>
<h2>The Sunday House</h2>
<p>From level 15, from Odile Underhay in Haven, once you have been in the room under the stairs with her. Every room has a big one and a small one in it, and both of them have to get to the mats by the way out. The big one holds down heavy plates, pushes blocks, and can throw the small one three tiles, over anything that is not a wall. The small one gets through mouse holes and may walk on the newspaper. If nobody is with you, you are both of them, and Space changes you over. If you are the leader of a party and a friend stands next to you when you go in, you are one each.</p>
<p>When you have been through the house you may look in the drawer. There are 64 more rooms in it, and one of them is today's. Mondays are easy, and Sundays are not.</p>
<p>You may also draw rooms of your own. Open the drawer, choose Yours, and go to the drawing table. It tells you while you draw whether the room can be done, and in how many turns. Try it with your own feet, and when you have got through it, you can send it to anybody as a short line of text. They paste it in under From others, and have to beat you.</p>
<h2>Duels and the Little Cup</h2>
<p>Click a hero and ask for a duel. Nobody dies, everything is put back afterwards, and if you are more than three levels apart the fight is evened out. The Little Cup is a knockout for eight in the square in Haven. Ask Warmaster Sigrun. Computer-run heroes fill the empty places. From level ${d.CUP_LV}.</p>
<p>If you would rather fight without asking, go to ${area('crucible')}.</p>
<h2>Guilds and Starfall Keep</h2>
<p>Founding a guild costs ${n(d.GUILD_COST)} credits, and there is room for ${d.GUILD_MAX} members. The guild gains levels as its members fight, up to level 10, and every level gives everybody 1% more experience and drops.</p>
<p>${area('keep')} belongs to one guild at a time. Break the Heartstone, and the castle is yours. Then there is a truce for ${d.KEEP.truce / 60} minutes before anybody can try to take it back. The owners get ${d.KEEP_BONUS}% more experience and drops, and a daily tribute.</p>
<h2>Trading, stalls and letters</h2>
<ul>
<li>Trade directly with somebody standing next to you, or open a stall with up to ${d.STALL_SLOTS} things in it from your bag, in any town.</li>
<li>Letters cost ${d.POSTAGE} credits, and arrive even when the other person is asleep. You can put credits or an item in the envelope.</li>
</ul>
<h2>A quieter evening</h2>
<ul>
<li><b>A cabin</b> of your own costs ${n(d.HOME.price)} credits from level ${d.HOME.level}. Ask Steward Maren in Haven. Furnish it, and let people visit.</li>
<li><b>Nines</b> is the card game that everybody plays: three by three squares, five cards each.</li>
<li><b>Music.</b> Press <kbd>,</kbd> and play an instrument yourself, alone or in a band.</li>
<li><b>The Haven Gazette</b> needs pictures. Editor Quillfeather gives you an assignment, and your own photograph is printed on the front page.</li>
<li><b>The races</b> at ${area('derby')}: put something on something, or bring a companion and let it run.</li>
</ul>`,
  },
  {
    id: 'island', title: 'The island, the garden and the rockets', lead: 'Twelve neighbours, ninety-six flowers, and what happens when one sets fire to them.',
    body: ({ d, table, n }) => `
<h2>An island that is not on the map</h2>
<p>Clementine Halfpenny, by the south road in Haven, takes you across from level ${d.ISLAND.lv}. Nobody lives there yet. Give it a name, and wait for the letters: there are twelve people who would like to move in, and each of them wants something from the place and something from the neighbours. A roof is one heart, the right place is one, and a good neighbour is one. The wrong neighbour costs you one. A house takes good timber, which turns up nearly everywhere, and credits. The more they like it, the better the things that they put on the long table in the morning.</p>
<h2>The garden</h2>
<p>Wilbur Loam has got a spade and a shed in the south of the island. You begin with eight beds. When four people have moved in there are twelve, and with eight of them there are sixteen.</p>
<ul>
<li>Put a seed in a bed and water it. Water lasts for ${d.GARDEN.WET} minutes. Dry flowers grow half as fast, but nothing ever dies, and they go on growing while you are away.</li>
<li>Pick what is in bloom. You get two flowers and often a seed, and the plant begins again.</li>
<li><b>If the bed next to it is in bloom as well</b>, you get a seed that is something of both. Leave one standing, and pick the other.</li>
<li>Colours mix like paint: red and yellow make orange. When red, yellow and blue meet in one flower, for example orange next to blue, there is a chance of a night sky with stars in it.</li>
<li>Every morning there are three notes on the shed door. Those who wrote them pay better than anybody in Haven, and there is always a seed that you have not seen before.</li>
</ul>
${table(['Flower', 'Minutes in wet earth', 'Where from'], d.GARDEN.SPECIES.map((q, k) => [q.n, q.min, k < 6 ? `The drawer in the shed, ${d.GARDEN.seedPrice(k * 8)} credits` : 'Two others, side by side. The book in the shed has a hint']))}
<details><summary>I give up. Which two?</summary><p>${d.GARDEN.SPECIES.filter((q) => q.by).map((q) => `${q.n}: ${d.GARDEN.SPECIES[q.by[0]].n} and ${d.GARDEN.SPECIES[q.by[1]].n}`).join('. ')}.</p></details>
<h2>Rockets</h2>
<p>Every one of the ${d.GARDEN.FLOWERS} flowers is a firework: the kind is the shape, and the colour is the colour. Fuse Wetherby stands by the square in Haven and lets everybody use the six simple kinds in white, red, yellow and blue. All the others go up as soon as they have bloomed in your own garden.</p>
<p>A show has got ${d.ROCKETS.STEPS} moments and ${d.ROCKETS.LANES} tubes, and costs ${d.ROCKETS.ROCKET} credits for each rocket. Have a look at it on the sheet first, keep up to three in the book, and light it in any town, out in the fields, or at home on the island. Tick the box, and your name stands in the sky at the end.</p>
<p><b>On New Year's Eve and New Year's Day</b> there is a show over the square in Haven every ten minutes. It is quiet for the last ten minutes of the year, and then somebody starts to count.</p>`,
  },
  {
    id: 'overmorrow', title: 'After level 80', lead: 'Lastlight, the star map, and everything that there is to do when there is nothing left to do.',
    body: ({ d, ov, uq, area, table, stars, link }) => `
<h2>Where it begins</h2>
<p>The road goes from ${area('vael')} to ${area('lastlight')}, a small town at the edge of the map. People there take you seriously from level ${ov.OVER_LV}. Past it there are three more areas: ${area('leftover')}, ${area('nightglass')} and ${area('hush')}. The story goes on too: eight more chapters, starting with the Harbormaster in Vael.</p>
<p>Press <kbd>.</kbd> or choose Beyond in the menu. Everything on this page has got a tab there. What you are paid in is called Starglass.</p>
<h2>Star ranks</h2>
<p>At level 80 your experience fills star ranks instead, up to ${ov.STAR_CAP}. Every rank is a point, and points light stars on a map of ten constellations. The last star of each costs three points, and does something that no skill does. You can take all of it back for some Starglass.</p>
${table(['Constellation', 'Last star', 'What it does'], stars)}
<h2>Unspent Days</h2>
<p>Lightkeeper Osric Fenn has got a book of days that never happened. You get eight minutes, four errands and somebody who does not want the day to end. Every page is harder than the one before, and from page three there is something wrong with the day as well. One to six people.</p>
<h2>Second Nights</h2>
<p>The Prompter lets you fight any boss that you have beaten before, on a stage. The more curtains it has had, the more there is written in the margin: trapdoors, a heckler, an understudy.</p>
<h2>The Last Minute</h2>
<p>From level 75, from Nan. Four acts, four bosses, twenty minutes. It is best with friends, but you can do it alone. The first time every week pays far better, and each time that you make it you may come a little later next time.</p>
<h2>Grudges and the Overdue</h2>
<p>If an ordinary monster gets the better of you out in the world, it is given a name, and it remembers. It will come and find you. Win, and it leaves something behind. Every half an hour or so, somebody very large turns up somewhere in the world, whom everybody may fight together. You get a warning first.</p>
<h2>The almanac, the cabinet and the lamp</h2>
<ul>
<li>The almanac gives you five goals a day and three a week.</li>
<li>Every unique item that you have ever held goes into your cabinet, even if you sell it. Every ${ov.CAB_STEP} of the ${uq} make you a little stronger for good.</li>
<li>Curator Mabel Thrice can wake a unique item up to ${ov.WAKES} times, and make its effects stronger. She also takes the ones that you do not want.</li>
<li>All of it feeds your lamp in Lastlight. It has got ${ov.LAMP_CAP} ranks.</li>
</ul>
<p>${link('guides/uniques.html', 'All the unique gear')}</p>`,
  },
  {
    id: 'uniques', title: 'All the unique gear', lead: 'Every weapon and piece of armour that does something of its own, and who has got it.',
    body: ({ uq, sets, uniques }) => `
<p>There are ${uq} of them. Five belong to each boss, some are carried by champions, which are the monsters with a coloured glow, and the rest turn up in Unspent Days. You are three times as likely to be given one that you have not had. The numbers grow with your own attack, and when the item is woken.</p>
<h2>Sets</h2>
<ul>${sets}</ul>
${uniques}`,
  },
  {
    id: 'play', title: 'Alone, with friends, or on a server', lead: 'The game in this browser, a friend in your world, or a world of your own for many.',
    body: ({ d, table, link, repo }) => `
<h2>Alone, right now</h2>
<p>${link('play/', 'Open the single-player game')}. There is nothing to install and no account. The whole world runs in the page, with twelve computer-run adventurers for company (they have got a cog in front of their names).</p>
<ul>
<li>Your heroes are saved in this browser, on this device. If you clear the browser's data, they are gone.</li>
<li>To keep a hero safe, or to move one to another device, choose <b>Take along</b> under the hero in the list. You get a piece of text. Copy it, and paste it into the game in the other browser.</li>
<li>There is room for four heroes.</li>
</ul>
<h2>With a friend, browser to browser</h2>
<p>Up to three friends can visit your world, without a server and without an account. Your browser runs the world, and theirs connect straight to it.</p>
<ol>
<li>Enter the game, open <b>Social</b> (<kbd>O</kbd>) and then <b>Friends over</b>. Choose <b>Write an invitation</b>, and send the link to one friend.</li>
<li>Your friend opens the link, chooses a hero, and gets a piece of text to send back to you.</li>
<li>Paste it, and choose <b>Let them in</b>. Write a new invitation for the next friend.</li>
</ol>
<ul>
<li>A visiting hero keeps everything that they find. They are saved in their own browser the whole time.</li>
<li>The world is open for as long as your page is. If you close it, everybody goes home.</li>
<li>Invite one another to a party, and you share experience.</li>
<li>Because your browsers talk straight to each other, each of them learns the other's internet address. If you are in different homes, they also ask Cloudflare or Google what their own address is. So invite people you know.</li>
<li>A few networks, at offices and schools for example, do not let two browsers meet. Then you need a server, or a different network.</li>
</ul>
<h2>Together, on your own server</h2>
<p>You need <a href="https://nodejs.org">Node</a> 22.13 or newer.</p>
<pre><code>git clone ${repo}.git
cd Fantasy-mmorpg
npm install
npm start</code></pre>
<p>Then open <code>http://localhost:8080</code>. Everybody who can reach that address shares the same world. Accounts and heroes are stored in <code>data/world.db</code>.</p>
${table(['Setting', 'Normally', 'What it does'], [['<code>PORT</code>, <code>HOST</code>', '8080, everywhere', 'Where the server listens'], ['<code>BOTS</code>', '0', 'Number of computer-run adventurers'], ['<code>XP_RATE</code>, <code>DROP_RATE</code>', '1', 'More than 1 gives faster levels and more loot'], ['<code>MAX_PLAYERS</code>', '500', 'Player limit'], ['<code>DB_FILE</code>', '<code>data/world.db</code>', 'Where everything is saved']])}
<p>For example, a small world for a few friends, with some company and a bit more speed:</p>
<pre><code>BOTS=12 XP_RATE=2 npm start</code></pre>
<h2>On the open internet</h2>
<p>Put a proxy with HTTPS in front of it, and make sure that it forwards WebSockets: passwords travel over the same connection as the game. Never set <code>DEV=1</code> on a public server. There is a <code>Dockerfile</code> in the repository. Mount a volume for <code>data/</code>, so that the world survives an update.</p>
<p>The <a href="${repo}#readme">README</a> has the rest.</p>`,
  },
];
