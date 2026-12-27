# Hollowstar Online

An isometric science-fantasy MMORPG for the browser, inspired by the classic Ragnarok Online era: click to move, cards in your gear, +10 refining, a town full of players and a job system worth planning for. The world, the names and all the art are original.

A starship fell on a kingdom of mages. People still live in the wreck.

![Hollowstar Haven](docs/town.png)

![A fight in the Ember Foundry](docs/foundry.png)

![The Nine Forty, a night train that never arrived](docs/train.png)

![The Long Watch: keep the lamp lit until morning](docs/watch.png)

## The website

**[felixarvid2.github.io/Fantasy-mmorpg](https://felixarvid2.github.io/Fantasy-mmorpg/)** has every class with all its evolutions and skills, the areas with their monsters, guides, and the single-player game.

`npm run site` builds it into `_site/`. Classes, skills, areas and numbers come from `shared/`, so they follow the game. The texts are in `site/`. `.github/workflows/pages.yml` publishes the default branch, once **Settings > Pages > Source** is set to **GitHub Actions**.

## Play

You need Node 22.13 or newer.

```
npm install
npm start          # http://localhost:8080
```

Everyone who opens that address shares the same world. Accounts and heroes are stored in `data/world.db` (SQLite).

| Variable | Default | What it does |
| --- | --- | --- |
| `PORT`, `HOST` | `8080`, all interfaces | Where the server listens |
| `DB_FILE` | `data/world.db` | Database file |
| `BOTS` | `0` | Number of simulated adventurers |
| `XP_RATE`, `DROP_RATE` | `1` | Server rates |
| `MAX_PLAYERS` | `500` | Player limit |
| `TRUST_PROXY=1` | off | Read the client address from `X-Forwarded-For`. Only behind your own proxy |
| `DEV=1` | off | Developer commands. **Never on a public server** |

There is a `Dockerfile`. Mount a volume for `data/`, and put a TLS proxy that forwards WebSockets in front of a public server: passwords travel over the same connection as the game.

`npm run solo` builds `dist/`, a static single-player preview where the same simulation runs in the page with simulated adventurers. On the website version, up to three friends can visit your world, browser to browser: *Social, Friends over*. Whoever invites runs the world (`shared/visit.js`, `client/js/together.js`, WebRTC). There is no server for it, so the invitation and the answer are pieces of text that the friends send each other. All modules become one file (`tools/pack.js`), and pictures share files that carry their own frame index, so the menu needs about two dozen files and 5 MB. The big sheets of the world are served as lossless WebP; after changing one of those PNGs by hand, run `python3 art/webp.py`.

## What is in it

**Everybody starts as a Wakeling**, who uses any weapon and knows six small skills. In Haven there is a gate to the Hall of Eleven Doors, and behind each door is the guild of one class. At base level 8 and job level 8 its master will let you try. Pass the trial and you are in, or take none of them and walk the Eleventh Road, the Wakeling's own.

**Every class divides into two roads** at level 20, and each road has four evolutions, at levels 20, 40, 55 and 70. The choice is for good. Each step brings a new look and five new skills. With the six from the first form that is 26 on each road, and 490 in the whole game.

**Every single form is earned in a scripted quest of its own**, 103 of them, each written for that one form and played in a place made for it. A Vanguard holds a gate, a Minstrel plays for an inn that hates music, a Grifter runs a con, a Homunculist raises something in a pot, a Gunhand spends an evening trying not to draw, a Summoner has to spell somebody's name correctly. Each guild has a master for the way in and a teacher for each road.

| Class | First road | Second road |
| --- | --- | --- |
| **Vanguard** | Runeguard → Aegis Paragon → Bastion Marshal → Worldwall | Cometblade → Stormcleaver → Sunderlord → Worldbreaker |
| **Arcanist** | Voidweaver → Singularity Sage → Nebula Magister → Voidcrown | Emberwright → Tempest Magus → Prism Savant → Elderstorm |
| **Strider** | Railhunter → Starpiercer → Orbit Marksman → Horizon's Eye | Falconer → Galewarden → Stormtalon → Skysovereign |
| **Shade** | Phasewalker → Eclipse Reaper → Nightfall Harvester → Final Midnight | Grifter → Mirage Thief → Phantom Rogue → Nobody |
| **Acolyte** | Luminary → Seraph Archon → Dawnspeaker → Living Halo | Sunfist → Starfist Abbot → Comet Saint → Fist of Morning |
| **Tinker** | Machinist → Titan Architect → Colossus Engineer → Walking Fortress | Fluxbrewer → Homunculist → Elixir Magnate → Grand Catalyst |
| **Minstrel** | Resonator → Starsinger → Nova Virtuoso → Voice of the Spheres | Veildancer → Moonstepper → Tempest Masquer → Endless Encore |
| **Wildcaller** | Beastbinder → Astral Shepherd → Warden of the Herd → Constellation Keeper | Gravecaller → Wraithwarden → Soul Lantern → The Ferrier |
| **Gunhand** | Quickdraw → Bullet Dancer → Deadeye → High Noon | Rifleer → Nightscope → Siegebreaker → The Last Round |
| **Summoner** | Pactmaker → Drakebinder → Eidolon Sovereign → The Open Door | Inkcaller → Page Marshal → Legion Scribe → The Whole Library |
| **Changeling** | Wolfcoat → Bearheart → Stormmane → The Old Animal | Facetaker → Skin Broker → Hundredfold → Somebody Else |

The **Wakeling** has four evolutions too: Odd-Jobber → Allhand → Everyhero → Small Wonder. After the first of them they may also learn the first six skills of all eleven classes.

![Every form: the Wakeling on top, then the eleven classes with their two roads](docs/forms.png)

**A world**
- **276 kinds of monster**, 34 of them bosses that draw every attack on the ground first. Each boss has a trick of its own, with a rule: stand still, hide, catch the lights, take the parcel back. See through it, and it loses its balance. Each has its own card, habits of its own in a fight, and eight-direction animation
- **38 areas and eleven guild halls**: two cities, fields, an orchard where weather grows on trees, dungeons, a drowned cathedral, a snowed-in toy village, islands on kites, a dream, a copper canyon with a dead railway, a hive as big as a town, a salt flat that is a mirror, a wood that is still being written, a green city in a jungle, a harbour on the bottom of a sea that went out for five minutes and has not come back, a country of porcelain that nobody is allowed to touch, the back of the scenery, where somebody has to shake the thunder, a second ship, and what lies past the edge of the map. Day and night, weather, townsfolk with somewhere to be
- Six stats, HIT and FLEE, seven elements, base and job levels to 80 and 20, card slots, refining to +10

**Stories instead of errands**
- 497 **tales** with 869 endings, the 103 trials of the callings among them: scripted quests with cutscenes, choices, companions, stealth, chases, puzzles, duels at cards and more than one ending. People remember what you did
- **The Forty**: forty hunts for forty monsters that are never seen anywhere else, from level 5 to 76. Just hitting it is the hard way, or no way at all. A goose that only stops for hay, a mirror that only your reflection can hurt, a queue that has to be taken from the back, a cactus that wants a hug first. Each of them has a rule of its own, a reason of its own and two endings. Most of them can be met again in the world afterwards, the way that you left them, and the hunting book keeps your best times and lets you fight every one again in a bad mood. Every day one of them is out again with something odd about it. And when the list is finished, they are all asked to dinner
- **Presents under the ground**: five vaults in the old manner, with locked doors, small keys and a big one, a map that fills in, blocks to push, lamps to light, beams of light to bend, boards that come and go, and a big toy at the end of each. Every vault gives you a tool, and the tools open fifteen small presents out in the world. Twenty hearts on wind-up keys to find, for people who like to look everywhere
- **Nine cases for Inspector Moth**: look for evidence, listen to people, and find what does not fit. A casebook keeps it all together
- **The Sunday House**: rooms for a big one and a small one. Alone you are both of them, and change over whenever you like; with a friend you are one each. Press plates, squeeze through mouse holes, push blocks, hide from tin cats behind somebody bigger, and throw the small one over whatever is in the way. Fifteen rooms with a story, and then a drawer with 64 more, one of which is today's. Or draw a room yourself: the table tells you whether it can be done, you try it with your own feet, and then you send it to somebody as a line of text
- **The Night Round**, in December and the first days of January only: the Night Carrier has a bad foot, the snow has eaten the labels, and somebody has to go round Haven in the dark, shake the parcels, look in through the windows, and work out what belongs to whom
- **The house with twelve windows**, on the square in Haven. The lamplighter lights one of them each evening, you climb up, and behind every window there is somebody with a small story and a small game of its own. Then there is the door
- **An island that is not on the map**, because nobody lives there. Give it a name, build twelve houses where you like, and see who moves in: a baker who cannot sleep, a watchman who is afraid of the dark, a ghost who asks if you have eaten. They like it better in the right place and next to the right neighbour, they quarrel, they leave you breakfast, and the mayor is a goat
- **A garden on that island**: sixteen beds, twelve kinds of flowers in eight colours. Let two of them bloom side by side, pick one, and you get a seed that is something of both. Six kinds only exist because somebody put the right two next to each other, and red, yellow and blue in the same flower turn into a night sky.
- **Rockets**: all 96 flowers are fireworks as well, each with its own shape. Fuse Wetherby in Haven lends you three tubes and thirty-two moments to make a show with, and your name can stand in the sky at the end. On New Year's Eve there is a show in Haven every ten minutes, a countdown, and one very large one at midnight by the clock of your own computer (or of the server, if you play on one).
- **Postcards**: every ending leaves you a picture of how it looked. They go in a shoebox, and the best ones on an easel at home
- **Happenings**: 33 small events that start by themselves out in the world, for whoever is there, and a page that remembers which ones you were there for
- **The Nine Forty**, a night train for one to six people: five random carriages, tickets that change how you fight, and an engine that is afraid of arriving
- **The wanted board**: twelve outlaws, each with a clue to solve instead of a mark on the map
- **The Haven Gazette**: go out with the photo mode, and your own picture is printed on the front page
- **The Long Watch**, a tower-defence night at the lighthouse for one to six people, with five kinds of machine and ten higher tides
- **The Post**: people whom you have helped write to you afterwards, and you can write to other players, awake or asleep, with something in the envelope
- **The Open Sky**: a ship of your own, from level 20. You hold the tiller, the wind blows along rivers between the islands, and the guns are on the sides. Ten ports that make one thing and want another, eighteen odd places where something is the matter, nine people to hire, three ships to refit, name and dye, an order that only your class can give, and one harbour that is not on the chart until you have read the right five things. Whoever is online sails in the same sky
- **Weapons that talk**: one for every calling, eleven of them, out of lost property. Each has a face and a mind of its own: it comments on your fights, the weather and what you do to other weapons. It would like things (thirty seconds of attention, a walk in the rain, somebody to be polite to), and it teaches you four skills that you choose between, eight for each of them. When it trusts you it tells you why it was left behind, and that is a tale of its own with a place of its own. It can also be asked to be quiet
- **Hats that do something**: Cosimo Felt in Haven makes eighteen of them. One rains on you, one has got a fish in it, one goes off when you hit hard, and one opens when it rains. None of them is for sale: every order wants three odd things, such as a sigh with a witness, a minute of patience, or a story told in the dark
- **Duels**: ask any hero, also the computer-run ones. Nobody dies, everything is put back, and a level 8 can fight a level 60
- **The Cheese War**: five against five, one road, and a cheese as tall as a house door. Whoever stands round it rolls it towards the other village. Levels are evened out, nobody loses anything, computer-run villagers fill the empty places, and now and then everybody has to stop for tea. Sign up with Old Magda in Haven
- **The Little Cup**: a knockout for eight in the square in Haven. Ask Warmaster Sigrun; computer-run heroes fill the empty places
- Treasure charts, races at Cloudline Downs, and the card game Nines against people in the world or other players

**After level 80**
- **Lastlight**, a town at the edge of the map, and three areas behind it. Eight more chapters of the story
- **Weapons that show what they are**: from +4 they shine, a +10 lights up the street, and unique ones burn, crackle, drip or snow according to what they do. The light follows the blade through every frame of all 104 hero forms, and a swing leaves a stroke in the air
- **258 unique weapons and pieces of armour**, each with an effect of its own: a toaster that casts Fire Bolt when it hits, a doorbell that casts Cold Hand, boots that leave a trail of fire. Eleven sets, a cabinet that remembers every one you have held, and five steps of waking them
- **Star ranks**: 140 of them, and a map of ten constellations to spend them on
- **Unspent Days**: eight minutes in a day that never happened, with random errands, a boss, and more wrong with it on every page
- **Second Nights**: any boss you have beaten, on a stage, with notes in the margin
- **The Last Minute**: a raid in four acts for one to six people
- **Grudges**: a monster that beats you gets a name, remembers, and comes to find you
- **The Overdue**: every half an hour or so something enormous turns up, for everybody
- An almanac with goals for the day and the week, and a lamp that all of it feeds

**Fellows**: eight people with a tale each, who then travel with you, fight beside you, and talk to each other about it

**Reactions**: two elements on the same monster set something off. There are seventeen of them to find

**Odd things**: a hundred and two of them, three in every area, for people who look about them. They glint when you come close, the map has a hint for each, and a few of them belong together

**Things to do together**: parties with shared XP, guilds and a castle to fight over, rifts, the Endless Spire, trading, market stalls, cabins to furnish and visit, and a player-versus-player arena

**Things to collect**: companions, mounts, costumes, relics, an album, achievements and titles, mining, herbs and a workbench

**Jumping aside** is for everybody, from the first day. Every heavy blow is drawn on the ground in red before it lands; press left Shift (B on a gamepad, the arrow on a phone) and you are somewhere else, and in the air nothing can hit you. Jump out of something in the last half second, and for four seconds you hit a fifth harder and can jump again sooner. The heroes that the computer plays do it too, when they are paying attention.

**Lamplighter's Lane**: one street, one lamp at the end of it that somebody promised to leave on, and everything that wants it out. Build eight kinds of odd lamp on the round stones beside the road (a kettle, a mirror ball, a jack-in-the-box, a lighthouse a long way from the sea), take each of them one of two ways, and fight among them yourself. Eight sorts of dark come up the road with habits of their own, and three large ones. Fifteen nights on four streets, up to four players, stars to spend in Miss Una's cupboard, and then the Longest Night, which goes on until you drop.

**The Hotel Below**: a lift that only goes down, and a night that is never the same twice. Before each of fifteen floors you choose a button: who sends you a present, or what else is up there. Eight guests give away 48 powers, and 8 more that only two of them can give together. Three managers run the place, with their own rules. What you carry home are keys, which make the next night a little easier, and every time that you get all the way down, one of the guests finds the way out. After that there are eight stars to put on the door.

**The Long Swap**: begin with a red button and trade it, one step at a time, with 33 people in every corner of the world who each want one kind of thing. 31 things to have owned, a ledger that remembers who wanted what, and five things at the top that cannot be bought. The rules are in `shared/swap.js`. The five follow you about, one at a time: a moon, a small lighthouse with its beam, a piece of night sky, an hour with wings, and nothing at all.

**The Word Shop**: write spells of your own. A spell is a sentence: one of nine shapes, one of seven elements, and up to six of 26 words (*very*, *enormous*, *rudely*, *at once*, *NOT*), paid for in ink. Bad words (*sorry*, *with all due respect*, *at great expense*) make it worse and give ink back. Most words are found by doing things out in the world. The hero says the whole sentence out loud when it goes off. The rules are in `shared/words.js`.

**The Argument Club**: a deckbuilding card game about being right. Ten rounds up to somebody who has never once changed their mind, against 22 members with habits of their own: the salesbot that fills your pack with special offers, the hourly owl that counts to three, a committee that votes, and yourself. 44 things to say in three tones (reason, heart, nonsense), which get heavier for every one in a row in the same tone; six lasting habits, twelve things to pick up on the way, tea breaks to rehearse in or to stop saying something for good, and eight heights once you have won. An evening is saved as a seed and a list of moves, so you can walk away in the middle of a sentence

**What They Do When Nobody Is Looking**: a naturalist, a camera and twenty-four small scenes from the private life of the monsters. A wolf that is cheating at cards, a dentist, a dragon that is very careful with a pancake. You lie in the grass with six pictures to a roll, find out what is about to happen, and press the button when it does: everybody who belongs to the story has to be in the frame, as close as you dare, and if you swing the camera about they hear you. Every picture that you keep is drawn again from the moment, the place and the lens you chose. From sixteen pictures on, somebody starts taking pictures of you

**The Palace of Nearly**: a music hall in Haven whose artistes have all got the hiccups, or a cousin in the country. Ten acts for one button, a minute each, and every one of them has a rhythm of its own: sneeze after the second "ah", catch the plates (the high ones take two beats), answer a goose, push a grandmother in waltz time, light a rocket when nobody is counting any more. The last act is all of them at once, and then come the encores, which only get faster. There is a rehearsal, a way to tune it for slow loudspeakers, a kind audience and a row of lamps for playing without sound. And in the last row there is a man in very big shoes who has been there for forty years and has never clapped

**The Night Gate**: sit in the window at the west gate of Haven for nine nights and read what people push under the glass. Is it the right seal, is it good tonight, is it the same hat, and what is in the bag? The Mayor adds a rule every night, and some of them are worse than what they are against. You have to say which rule is broken before you can turn anybody away, and then you may let them in all the same: it is remembered. A creature who comes back again and again with a better paper, a baritone in a dress, a boy with a cake, and a stormy night when there are no rules left. After that there is a graveyard shift that goes on until you have made three mistakes

**The Court of Small Grievances**: everything that is too small for the big court ends up here, and the judge is asleep. You argue with cards. 59 things to say, each of them kind, clever or loud, and three alike or one of each in a row do something extra. Three days of four cases each: choose between two files, talk twenty-three people round (a hedge, an echo, a landlord, Next Monday), pick up new things to say, forget the bad ones in the corridor, and put a goose on the table. Eight appeals that make it harder, a list of the day that is the same for everybody, and the story of case number one

**The Long Way Round**: a marble, a table, and a box of planks, turnstiles, mousetraps, bread knives, fans and cuckoo clocks. Put them in the way of the marble until it rings every bell and ends up in the cup, and past the mouse if you can. Thirty tables in five rooms of a house with a wall through it, where two sisters only speak to each other by way of you, a new table every day, and one last run through the whole house beside the marble. Every table was made from its own answer and checked for a shorter one, and the server plays yours through once more before it believes it.

**The Night Bus**: number 0 goes when all the others have stopped, and you are it. Drive round a small town at night, stop where the gold rings are, and give everybody a seat: eight seats, sixteen regulars, and each of them minds something. They do not know what their stop is called, only what it looks like. Mind the sheep, the cobbles and the streets that somebody has dug up, and have them home before it gets light. Ten nights with a story, and then a new one every time. Tips buy cushions, a stove and a better horn.

**Further Down**: there is a Haven under Haven, and another one under that, and each of them thinks that it is the top one. Take the rope down, point at the earth, and dig: every trip is laid out anew. Drops and yellow wisps on the floor say how many of the blocks round that step are full of water or gas, and a number says how far it is to where it is hollow. Brush out bones without cracking them, talk to the people who live there, mind the lady downstairs with the broom, and be back at the rope before the lamp goes out. Forty-five bones make nine animals, thirty-two things were left behind by somebody, and at the bottom is the answer to who was there first. Under that there is a town that has not happened yet, and it goes on.

**Tallow & Nobody, Curiosities**: a shop for things that nobody has asked for. Its owner has gone up to the attic for twelve days, and you stand behind the counter. Every morning a crate of odd things, some of them copies; then seventeen regulars with habits of their own, who never say straight out what they want. Watch their hands, name a price, and see how close you can get. There is rent, a kettle, a cat, forty things to sell, and a jar with paper round it that is not for sale. What is left in the till buys eight things for yourself from behind the counter, and they are nowhere else.

**A quarter of a minute, again**: the last of what comes back to Hob's shop is a watch that gives you the last quarter of a minute again, with yourself still in it. Hold a gate open for yourself, walk through it, and then carry a bed with a sleeping grandmother in it the length of a street, one at each corner, all four of you.

**She has bought a spade**: a rumour that walks from mouth to mouth and grows on the way. By the sixth mouth there are three husbands under the roses. Nothing stops it but somebody who is dull enough, and quick.

**At noon, he said**: the father of the bride does not get on with daylight, and the wedding is in the middle of the day. He runs from shade to shade across the Long Square, and he runs to wherever you are standing. Towards the end there is nothing but clouds.

**Everybody look here**: six Lindqvists, six places to stand, and every one of them minds something. Take one by the arm, then another, and they change places. They tell you what is wrong, and after each picture they have thought of something new.

**The ones that walk**: Hesper Quill, in the Luminous Mire, follows three who are so large that they have been taken for landscape: a hill, a cape with a lighthouse on it, and the eldest. You climb along their backs, hold on to their hair when they shrug, keep behind the rocks when the light comes round, and ask them what is the matter. Afterwards they are to be seen about: the hill walks through the meadows on its toes, the cape stands off the coast at night, and there is a new mountain in Frostglass Reach.

**The Kitchen Table War**: two retired generals play their old war again every evening with lead soldiers on a tablecloth, and you move the blue ones. Turn by turn: everybody shows where they are going to hit, and it is up to you to push them off the table, into the tea, or in front of each other before they do. Twenty battles, nine pieces of your own, good china to look after, and a cat

**Relief & Daughter, Temporary Monsters**: bosses need a day off as well, so you put on the costume, and the heroes come in through the door. Ten shifts as ten of the bosses, with their own moves, a speech, and a party that has booked: beginners, thieves, two healers who heal each other, people who are in a hurry, and a boy on his forty-first try. Sometimes you are supposed to lose. Afterwards you get to read what they wrote about you

**Fishing**: 76 kinds, four for every water, by day, by night or in the rain. Hold on to reel, let go when it runs. Nineteen of them are legends. There is a book to fill, a tank at home for the best six, and an old man on a pier who has been after the same fish for fifty years

**Crooked golf**: eighteen holes, and something the matter with every one of them: a mill, a frozen pond, two cows who were there first, a cup that would rather not, small planets that attract. Pull back from the ball and let go, with a mouse, a finger, the keys or a gamepad. Alone, against four members of the club, or two to four of you with each a ball. Three stars a hole, three holes of the day, and a man who has been on the eighteenth for forty years.

**The Snowball War**: Lower Street against Upper Street, for one to four players and the neighbours. Three ways to throw: straight, over the wall, or a big one that goes right through it. Snow is packed by standing still, which is also how one gets hit. Eighteen neighbours who each play in their own way: Klas only delivers over walls, Baker Odo throws warm buns at his friends, Granny Aase has never missed, and the Magistrate rules that the first hit does not count. Eight matches with a wind, a thaw, a dark night and something large that comes down the hill, a team that grows with everybody you beat, and in the end the evidence of who threw the first one. Out in the street, wherever there is snow, anybody can be hit with a snowball, and some of them throw back.

**The Practice Yard**: Colonel Straw has been hit by everybody worth mentioning, and he has been paying attention. Eleven drills of a minute each that teach what fights are made of: get off the red floor, knock five over at once, find the one with the flag, walk round a shield, spare the bakers, guard a pie, stop when he says stop, and in the end the Colonel himself, who is waiting for somebody. You are weighed first, so the straw is always as tough as you are strong. Three buttons for each drill, seven ranks, and an open yard with a board that shows which of your skills does what, against any element.

**The Honest Burglars**: a stealth game for one to four, backwards. Break into the Museum of Nearly Everything dressed as furniture, and put back what was stolen: a chair is safe among chairs, a palm among palms, and nobody is safe walking. Seven kinds of night staff, each with a habit: the watchman nods off, Agda sits down on you, Mr. Reed waters you, Miss Tott counts the chairs, and the cat simply loves you. Loud, heavy and shining things to carry, creaking floors, lamps that go out, a rival who is also a chair, twelve nights with three stars each, a story at the bottom of the cellar, and one night at noon, when you are the chair in the front row at the unveiling of a founder without a nose.

**The Small Hours**: a kitchen in Haven that opens at midnight, for one to four cooks. Fetch, chop, boil, fry, bake and serve, against the patience of twelve kinds of monster: the hare is in a hurry, the ghost puts out the lamps until it has eaten, the goose helps itself, and the book orders in riddles. Twenty nights with three stars each, eight things to have mended, an Open House with a ranking, and two tales, about a critic and about a pot that was dropped in the woods forty years ago

**The Rumpus**: a ring, two animals, and a rope. Turn by turn, both sides choose at the same time: rush, trick, sit tight, or the one thing that only that animal can do. Each of the 41 companions gives itself away in its own three ways, and you write them down as you learn them. Sixteen rivals, four cups, three tales about sandwiches, science and a goose, and rounds against your friends

**What now?**: a button under the map for everybody who has got ten minutes and no plan. Say what you feel like, and it finds three things that suit your hero, and takes you there. If you have been away, it reminds you of where you were

**Comfort**: a painted world map, keys that you can move, a gamepad, four sets of gear to change between, and advice on what suits your class. The game turns its own graphics down on a slow device, and there are settings for larger text and for less shaking and flashing.

**Music**: every piece is written in code and played by [Tone.js](https://tonejs.github.io). You can play the instruments yourself, alone or in a band

Solo heroes live in the browser. **Take along** turns one into a piece of text, to keep or to paste into another browser. On a phone it can be played standing up or lying down. The game can be installed from the browser, and the solo game then works offline. Maps open in the Tiled editor, and there is a Capacitor configuration for a phone app: see [docs/APPS.md](docs/APPS.md).

Controls: click or WASD to move, click a monster to attack, `Space` nearest target, `1`-`9` and `Q E R F G X C T Y` hotbar, `Z` pick up or talk, `V` sit, `Enter` chat, `F2` photo mode. In the quest log, **Show me the way** points an arrow at the next step. With a gamepad: left stick to walk, right stick to pick a target, and the menu shows the rest. Every key can be moved in the menu.

## How it is built

```
shared/   game data, formulas and the world simulation (no I/O, runs in Node and in the page)
server/   HTTP, WebSocket, accounts, SQLite
client/   the browser client: Canvas 2D world, DOM interface, no build step
art/      Python source for every sprite, tile and icon
test/     npm test
tools/    load test, solo build and the Tiled bridge
```

The server decides everything. A client only sends intentions such as "walk here" or "use this skill", so a modified client cannot give itself items, levels or speed.

`npm test` plays every tale, carriage, happening and outlaw from start to finish, and checks the data, every skill of every class, evolution, trading, hostile input, accounts, persistence and ten simulated minutes with 24 adventurers. `node tools/bots.js 50 30` puts 50 real WebSocket clients on a running server for 30 seconds; start that server with `DEV=1`, which lifts the limit of 20 logins a minute per address.

## Art

Every sprite is sculpted and rendered in code with [PixelForge](https://github.com/saldestechnology/pixelforge). The results are committed, so you only need this to change the art:

```
cd art
pip install -r requirements.txt
python heroes.py && python arms.py && python headgear.py && python mounts.py && python folk.py && python props.py && python terrain.py && python icons.py
for book in monsters depths bestiary yule lantern gloam farm kites rails overmorrow lastfolk fellows weather sleuths kin tenants backfolk digfolk; do python $book.py; done
node ../tools/unique-art.js && python icons.py
```

`python monsters.py glimmop` renders one monster.

Music engine: Tone.js, MIT licence (`client/vendor/`).

Fonts: Chakra Petch and Grenze Gotisch, both under the SIL Open Font License (texts in `client/assets/fonts/`).
