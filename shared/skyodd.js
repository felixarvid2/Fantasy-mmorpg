// The odd places of the Open Sky. Each is a small piece of land with something the matter with it.
// n: name, at: [x, y, radius], b: the ground, put: what stands there, day: pays once a day, nodes: the first one whose `if` holds is what one finds.
// A node: t: what one sees, c: choices [label, needs, results]. needs: { good, cr, crew, no, flag }. results: [weight, what happens, effects].
// Effects: cr and xp (times what the captain's level is worth), hull (a share of it), good: [id, n], flag, clue (a page in the logbook), crew (somebody comes aboard), item: [id, n], sail (a new cloth), cost.
export const CLUES = {
  empty: 'A brig with the table set for eleven. The last line in her log: "Haven at last. How bright it is tonight."',
  ninth: 'There are eight lighthouses in the open sky. Every captain that I ask has seen nine.',
  bell: 'The bell came off a ship that was lost "in harbour, in good weather, with everybody waving".',
  gulls: 'The gulls will not fly to the south-west. It is in their constitution.',
  post: 'A letter that was never sent: "They have moved the harbour, Mother. It is much closer now. It came to meet us."',
};
export const ODD_SKY = {
  empty: { n: 'The Ship That Came Back Empty', at: [86, 66, 3.4], b: 'boards', put: [['st_skiff3', 0.2, -1.4, 0], ['lo_table', -1.6, 0.8], ['barrel', 1.8, 0.6], ['crate', 2.2, -0.4]], nodes: [
    { t: 'A brig, moored to a rock by a rope with a very good knot in it. The lamps are lit. The table is set for eleven, and the soup is still warm. There is nobody aboard.', if: { no: 'empty' }, c: [
      ['Read the log', 0, [[1, 'Fourteen pages of weather, and one of joy. "Haven at last. How bright it is tonight." After that there is a line, as if the pen had been put down for a moment.', { clue: 'empty', xp: 6, flag: 'empty' }]]],
      ['Eat the soup', 0, [[1, 'It is good soup. Somewhere behind you somebody says: "That was mine." You turn round. There is nobody, very distinctly, with a captain\'s hat on. You find the log open beside your plate.', { clue: 'empty', hull: 0.2, flag: 'empty' }]]]] },
    { if: { flag: 'empty', no: 'ghostly' }, t: 'The brig is still here. So is the soup. It is still warm. On the quarterdeck, somebody who is not there is walking up and down.', c: [
      ['"Which way did you turn, that night?"', 0, [[1, '"Left," says the air. "Towards the light. One does." A pause. "Is there room on your ship? I shall not take up any. That is rather the point."', { crew: 'ghost', flag: 'ghostly', xp: 6 }]]],
      ['Leave them in peace', 0, [[1, 'You close the door softly. It opens again, softly. It wanted to be polite too.', {}]]]] },
    { t: 'The brig is properly empty now. Somebody has washed the bowls up.', c: [['Dry them', 0, [[1, 'Eleven bowls. It takes a while. It is a good while.', { hull: 0.1 }]]]] } ] },
  ninth: { n: 'The Keeper of the List', at: [140, 98, 3.6], b: 'skystone', put: [['ll_light', -0.6, -1.4, 1], ['sign', 2, 1], ['lamp_a', -2.4, 1]], nodes: [
    { if: { no: 'ninth' }, t: 'A lighthouse, and a man in it with a list of lighthouses. "Eight," he says. "I have counted them for thirty years. How many have YOU passed?"', c: [
      ['"Eight."', 0, [[1, 'He looks so relieved that you feel bad about it. "They all say nine," he says. "Every captain. They describe it very well. It is Haven\'s light, they say, only nearer." He writes your eight down, and underlines it.', { clue: 'ninth', cr: 40, flag: 'ninth' }]]],
      ['"Nine?"', 0, [[1, 'He puts his pen down. "South-west?" he says. "Warm? Like coming home?" You say that you have not been there yet. "No," he says. "They come and tell me on the way THERE. Nobody has ever told me on the way back."', { clue: 'ninth', xp: 8, flag: 'ninth' }]]]] },
    { if: { flag: 'won' }, t: '"Eight," says the keeper happily. "All week. Everybody. Eight!" He has baked a cake about it.', c: [['Have some cake', 0, [[1, 'There are eight slices. He counts them out loud.', { hull: 0.3, cr: 30 }]]]] },
    { t: '"Still nine," says the keeper. "I have begun to dislike it."', c: [['Polish his lamp with him', 0, [[1, 'It takes two. He has not had two before. The light goes a mile further that night.', { cr: 25, xp: 3 }]]], ['Give him lamp oil', { good: ['oil', 2] }, [[1, '"For the REAL ones," he says, and he pays you more than it is worth, in coins with eight sides.', { cr: 90, xp: 4 }]]]] } ] },
  gulls: { n: 'The Parliament of Gulls', at: [116, 160, 3.4], b: 'skystone', put: [['rock_a', -1.4, -1.2], ['is_cairn', 1.6, -1.4], ['sign_c', 0, -0.4], ['is_post', 2.2, 1]], nodes: [
    { if: { no: 'gulls' }, t: 'Four hundred gulls, sitting in rows. One of them is standing on a box. They all stop shouting and look at you, and then at your sandwich.', c: [
      ['Hand over the sandwich', 0, [[1, 'It is entered into the record. In return you are read Article One: NO GULL SHALL FLY TO THE SOUTH-WEST. There is no Article Two. They have never needed one.', { clue: 'gulls', xp: 6, flag: 'gulls' }]]],
      ['Ask for the floor', 0, [[1, 'You are given four minutes. You speak about bread. You are interrupted by applause and by a motion to adopt you. It says in the small print, next to your new name, that one never flies to the south-west.', { clue: 'gulls', cr: 40, flag: 'gulls' }]]]] },
    { t: 'The house is sitting. Today\'s question is chips.', c: [
      ['Vote for', { good: ['turnip', 1] }, [[1, 'You throw a turnip in, as an amendment. It is carried, by eleven gulls.', { cr: 70, xp: 4 }]]],
      ['Vote against', 0, [[1, 'There is a silence. Then there are four hundred gulls. When it is over your ship is very white and somewhat lighter.', { hull: -0.12, xp: 5 }], [1, 'It turns out that nobody has ever voted against before. They make you leader of the opposition, and there is a salary.', { cr: 80 }]]],
      ['Abstain', 0, [[1, 'You are the first one to have thought of it. They are still talking about it when you are out of sight.', { xp: 3 }]]]] } ] },
  bell: { n: 'The Bell That Nobody Hung', at: [30, 88, 3.2], b: 'skygrass', put: [['bell', 0, -0.8], ['st_bell', -1.8, -1.2], ['is_tree', 2, -1.4], ['grass_a', 1.4, 1]], nodes: [
    { if: { no: 'bell' }, t: 'A ship\'s bell on a post, on an island with nobody on it. The post is new. Underneath, in chalk: PLEASE DO.', c: [
      ['Ring it', 0, [[1, 'It rings, and a long way away, all over the sky, other bells answer. You count them. They are all of them on ships, and all of the ships are in the same place. On the rim it says where she was lost: in harbour, in good weather.', { clue: 'bell', xp: 7, flag: 'bell' }]]],
      ['Read the rim, and leave it alone', 0, [[1, '"The Constance. Lost in harbour, in good weather, with everybody waving." You touch the bell, only to stop it swinging. It was not swinging.', { clue: 'bell', flag: 'bell', cr: 30 }]]]] },
    { t: 'The bell is waiting. The chalk now says: THANK YOU. AGAIN?', c: [['Ring it again', 0, [[2, 'Nearly all of them answer. It is good to know that somebody is up.', { xp: 3 }], [1, 'It rings, and somebody shouts "COMING!" from under the island. Nobody comes. But there is a crate on the grass that was not there.', { good: ['toys', 2] }]]]] } ] },
  post: { n: 'The Dead Letter Buoy', at: [80, 172, 3], b: 'boards', put: [['ng_buoy', 0, -0.6], ['ng_bottle', 1.6, 0.6], ['st_letter', -1.2, 0.8], ['crate', -1.8, -0.6]], nodes: [
    { if: { no: 'post' }, t: 'A buoy with a letterbox in it. It is full. All of the letters are to people\'s mothers.', c: [
      ['Read one', 0, [[1, '"They have moved the harbour, Mother. It is much closer now. It came to meet us." There are thirty more like it, from thirty years. The ink on the top one is wet.', { clue: 'post', flag: 'post', xp: 6 }]]],
      ['Take them all home', 0, [[1, 'You are not going to read them. One falls open. "...it came to MEET us, Mother." You put a stamp on every single one.', { clue: 'post', flag: 'post', cr: 60 }]]]] },
    { t: 'The box is empty, and has been painted. A slot on the other side says: REPLIES.', c: [
      ['Look in', 0, [[2, 'One, for you. "Wear a scarf." It is not signed. It does not have to be.', { hull: 0.15 }], [1, 'A parcel. "They did not have your size, so I have sent the money."', { cr: 85 }]]],
      ['Write a line yourself', 0, [[1, 'You write that you are well, that the soup is all right, and that you have not turned left. It feels like putting down a bag.', { xp: 5 }]]]] } ] },
  tea: { n: 'Tea at the End of the Rope', at: [112, 82, 3], b: 'skygrass', put: [['ex_table', 0, -0.4], ['lo_chair', -1.4, -0.2], ['lo_chair2', 1.4, -0.2], ['is_tree2', -2, -1.6], ['flower_r', 1.6, 1.4]], nodes: [
    { t: 'Two old ladies are having tea. A rope goes over the edge and down into the cloud. Now and then it twitches. "That is Harold," says one of them. "He is getting the milk."', c: [
      ['Wait for the milk', 0, [[2, 'You wait. It is the best kind of waiting: with cake. The rope twitches twice, and up comes a jug. You never do see Harold.', { hull: 0.35, xp: 3 }], [1, 'The rope twitches three times. "Oh dear," they say, "THREE," and they pour you your tea without milk, quickly, and suggest that you go. You find some silver spoons in your pocket. They put them there.', { cr: 80 }]]],
      ['Help with the rope', 0, [[1, 'It is very heavy, for milk. You pull until your hands burn, and then there is a cow. She looks at you. "He never listens," says the other one.', { xp: 7, cr: 40 }], [1, 'You pull, and something on the other end pulls back, and wins. You are helped up. "He is so STRONG," they say proudly.', { hull: -0.06, xp: 6 }]]],
      ['Give them clock parts, for the teapot', { good: ['clock', 1] }, [[1, 'Nobody has ever understood what that teapot was. It ticks now. They cry a little, and they pay you like people who have had money under a cushion for sixty years.', { cr: 170, xp: 5 }]]]] } ] },
  late: { n: 'Eleven Minutes Behind', at: [70, 106, 3], b: 'oldcobble', put: [['clock', 0, -1.6], ['bench', -1.6, 0.4], ['lamp', 1.8, 0.2], ['planter', 1.4, -1.2]], nodes: [
    { t: 'On this island it is eleven minutes ago. You can see your own ship over there, coming in.', c: [
      ['Wave to yourself', 0, [[1, 'You wave. You remember now that somebody waved. You had thought that it was somebody friendly.', { xp: 5 }]]],
      ['Warn yourself', 0, [[1, 'You shout. On the ship you cup a hand to your ear. You remember that too: you did not catch a word. But you did look round, just then, and that is how you saw the crate floating there.', { good: ['wine', 1], xp: 3 }], [1, 'You shout that there is a rock. You hear it! You turn! There was no rock. There is one now, somehow, and you have hit it.', { hull: -0.1, xp: 8 }]]],
      ['Sell yesterday\'s news', 0, [[1, 'It is only eleven minutes old here. They are astonished. They pay for the whole paper.', { cr: 60 }]]]] } ] },
  goat: { n: 'The Goat Republic', at: [46, 146, 3.4], b: 'skygrass', put: [['vi_goat', -1.2, -0.6], ['vi_goat', 1, -1.2], ['ca_goat', 1.8, 0.8], ['banner', 0, -1.8], ['is_crag', -2.2, 0.8]], nodes: [
    { t: 'You are met by a goat with a sash. It is holding a form in its mouth. It has eaten most of the form.', c: [
      ['Fill in what is left of it', 0, [[1, 'There is only one line: REASON FOR VISIT. You write "goats". It is accepted. It is eaten.', { xp: 4, cr: 35 }]]],
      ['Present a gift of turnips', { good: ['turnip', 3] }, [[1, 'There is a stunned hush, and a brass band of one. You are made a Knight of the Hedge, with the right to graze on Wednesdays. It comes with money. The money has been nibbled.', { cr: 190, xp: 6 }]]],
      ['Demand to see the president', 0, [[1, 'You ARE seeing the president. There is an incident.', { hull: -0.08, xp: 6 }], [1, 'You are taken to a rock. On the rock is an older goat. It looks at you for a long time. You promise to do better. You are not sure at what.', { xp: 9 }]]]] } ] },
  door: { n: 'A Door', at: [158, 84, 2.8], b: 'marble', put: [['hu_door', 0, -0.8], ['v_dmat0', 0, 0.5], ['planter_v', 1.8, -0.6], ['planter_v', -1.8, -0.6]], nodes: [
    { t: 'A door in a frame. There is an island on both sides of it, and it is the same island. There is light in the keyhole.', c: [
      ['Knock', 0, [[1, '"We gave at the office!" shouts somebody. A small purse is pushed out under the door all the same.', { cr: 65 }], [1, 'It is opened by you, in slippers. "Not TODAY," you say, and shut it.', { xp: 8 }]]],
      ['Look through the keyhole', 0, [[1, 'An eye looks back. You both say sorry.', { xp: 4 }]]],
      ['Oil the hinges', { good: ['oil', 1] }, [[1, 'It swings open without a sound. Behind it there is a cupboard, and in the cupboard are three crates and a note: AT LAST.', { good: ['dreams', 2], xp: 4 }]]]] } ] },
  piano: { n: 'The Piano Tuner\'s Mistake', at: [88, 24, 3], b: 'carpet', put: [['st_piano', 0, -1], ['st_lectern', 1.8, 0.2], ['lo_candle', -1.8, 0], ['f_ruga', 0, 0.6]], nodes: [
    { t: 'A grand piano. A card on it says: DO NOT PLAY THE LOW F. The low F is worn quite smooth.', c: [
      ['Play something without it', 0, [[1, 'You play the one tune that you know. It goes well, until the end, which is an F. You hum it. The piano hums it with you, an octave down, and the sky moves over a little to make room.', { xp: 7 }]]],
      ['Play the low F', 0, [[1, 'Nothing. Then, a long way below, something very big says the same note back, a bit flat. Then nothing. You close the lid with great care.', { xp: 10, hull: -0.05 }], [1, 'It rains sheet music for a quarter of an hour. Some of it is quite valuable. All of it is in F.', { cr: 100 }]]],
      ['Tune it', { crew: 'gun' }, [[1, 'Ignatius sits down. It takes an hour, and he hits it only twice. "There," he says. The low F is only an F now. He looks happier than you have ever seen him. He looks the same.', { cr: 120, xp: 8 }]]]] } ] },
  plot: { n: 'Somebody\'s Allotment', at: [126, 112, 3], b: 'dirt', put: [['wo_scare', 0, -1.2], ['gd_shed', 1.8, -1.2, 0], ['gd_bed', -1.4, 0.2], ['gd_bed', -0.4, 0.8], ['fence', 2, 1.2]], nodes: [
    { t: 'Eleven rows of turnips, a shed, and a scarecrow. The scarecrow has got a mug of tea. It is steaming.', c: [
      ['Weed a row', 0, [[1, 'You weed a row. When you look up, the scarecrow has turned round. When you look down, there is a bag of turnips.', { good: ['turnip', 4], xp: 3 }]]],
      ['Help yourself', 0, [[1, 'You take four. On the way back to the ship you have the feeling of being disappointed in, from behind.', { good: ['turnip', 4] }], [1, 'You take four. The shed door opens. It is not a shed. It is a tax office. "FOUR," it says.', { cr: -40, xp: 5 }]]],
      ['Bring it wool, for a scarf', { good: ['wool', 1] }, [[1, 'You wind it round twice. The mug is held out to you. It is a very, very good tea.', { hull: 0.4, xp: 8 }]]]] } ] },
  plinth: { n: 'The Monument', at: [32, 60, 3.2], b: 'plaza', put: [['statue', 0, -1], ['pillar', -2, -1], ['pillar', 2, -1], ['bench', 0, 1.4]], nodes: [
    { t: 'A statue of a captain, looking bravely at the horizon. The plaque says only: YOU KNOW WHO YOU ARE.', c: [
      ['Take your hat off', 0, [[1, 'So does the statue. You both put them on again. Neither of you is going to mention it.', { xp: 7 }]]],
      ['Stand next to it, looking brave', 0, [[1, 'A passing tourist drops a coin into your hat. Then another one. They are saying how lifelike you are.', { cr: 70 }]]],
      ['Scratch your name into it', 0, [[1, 'There are four hundred names there already. One of them is yours. It is your handwriting. It is dated tomorrow.', { xp: 9 }]]]] } ] },
  shop: { n: 'The Shop That Sells One Thing', at: [147, 144, 2.8], b: 'boards', put: [['stall_b', 0, -0.8, 0], ['sign_r', 1.8, 0.4], ['lamp_a', -1.8, 0.2]], nodes: [
    { t: 'A stall. On the counter there is one thing, under a cloth. "It is the last one," says the shopkeeper. "It has always been the last one."', c: [
      ['Buy it, unseen', { cr: 60 }, [[3, 'It is a crate of orbit glass. The shopkeeper reaches under the counter and puts out another cloth, with something under it.', { good: ['glass', 2] }], [2, 'It is a smaller cloth. Under that there is a smaller one. In the end there is a coin. It is worth rather a lot.', { cr: 150 }], [1, 'It is nothing. It is a very GOOD nothing, though, with a certificate. You sell the certificate.', { cr: 40, xp: 6 }]]],
      ['Lift a corner', 0, [[1, '"AH-ah," says the shopkeeper. You saw it, though. You are never going to tell anybody. You could not if you wanted to.', { xp: 6 }]]]] } ] },
  chess: { n: 'Two Castaways and One Chessboard', at: [176, 136, 3], b: 'sand', put: [['palm', -1.8, -1.2, 0], ['ex_table2', 0, -0.4], ['ex_seat', 1.2, 0], ['driftwood', -1.2, 1.4], ['cn_moon', 2.2, -1.6, 0]], nodes: [
    { t: 'Two bearded people, a chessboard, and a boat that would hold both of them. "We could leave at any time," says one. "When he resigns," says the other.', c: [
      ['Tell them who is winning', 0, [[1, '"Neither," you say. There is a terrible pause. They look at the board, and at each other. "Then it was a DRAW," they say, and they begin to laugh, and they set up the pieces again.', { xp: 8 }]]],
      ['Make a move while they argue', 0, [[1, 'It is a very bad move. It is so bad that both of them think for the first time in nine years. They are delighted with you. They give you their buried treasure, which was under your chair.', { cr: 130 }], [1, 'It was mate in one. Both of them are quite silent. "Oh," they say. You take them home, and they do not say a word. You feel terrible, and they pay for the trip.', { cr: 90, xp: 4 }]]],
      ['Bring wine', { good: ['wine', 1] }, [[1, 'By midnight they are playing in pairs, against the sea. You are not sure who the fourth one was.', { cr: 220, xp: 6 }]]]] } ] },
  ladder: { n: 'The Tree With the Ladder', at: [22, 136, 3], b: 'moss', put: [['tree_c', 0, -1.2, 0], ['cw_ladder', 0.9, -0.5], ['shroom_b', -1.8, 0.4], ['fern', 1.8, 1]], nodes: [
    { t: 'One tree. A ladder is leaning on it, and it goes on a good deal further than the tree does.', c: [
      ['Climb', 0, [[1, 'Forty rungs up there is a landing with a chair and a view. There is a visitors\' book. You write: "Windy." So has everybody.', { xp: 8 }], [1, 'You climb for ten minutes and arrive at the bottom of the ladder. You are richer, and you cannot explain it.', { cr: 110 }]]],
      ['Hold it for somebody else', 0, [[1, 'You hold it. After a while somebody comes down, thanks you, and walks off across the clouds. The tip is generous.', { cr: 75, xp: 3 }]]],
      ['"Anybody up there?"', { no: 'stowed' }, [[1, '"NO," says the tree. It has got two feet, in different socks. It has been up there since the ship that it was hiding on left without it. "I could be nobody on YOUR ship," it says.', { crew: 'stow', flag: 'stowed', xp: 5 }]]]] } ] },
  hulk: { n: 'The Wreck of the Adequate', at: [178, 68, 3.4], b: 'wetsand', put: [['is_hulk', 0, -1.4, 1], ['crate', 2.2, 0.6], ['barrel', -2.2, 0.4], ['driftwood', 1, 1.8]], nodes: [
    { t: 'She did her best. You can see where. There are still some crates in her, and there is still somebody on watch: a dog.', c: [
      ['Salvage what there is', 0, [[2, 'The dog looks at you. You take only the timber. The dog thinks that that is fair.', { good: ['timber', 4], xp: 3 }], [1, 'The dog looks at you. A plank gives way. The dog looks AWAY, which is worse.', { hull: -0.1, good: ['timber', 2], xp: 5 }]]],
      ['Relieve the watch', 0, [[1, 'You say the words. Somebody ought to have said them a long time ago. The dog gets up, stretches, and trots off, over the clouds, towards somebody whistling.', { xp: 12, flag: 'dog' }]]]] } ] },
  star: { n: 'Where It Fell', at: [28, 26, 3.2], b: 'nightglass', put: [['cry_big', 0, -1.2, 0], ['f_starcrack', 0, 0.4], ['cry_v', -1.8, -0.4], ['cry_c', 1.8, 0.2]], nodes: [
    { t: 'A star came down here, not long ago. It is sitting in its hole with its knees pulled up.', c: [
      ['Sit down next to it', 0, [[1, 'You sit. It is warm on one side. After a while it says: "I was only looking." You say that that is how it starts. It laughs, which looks like weather.', { xp: 12, hull: 0.2 }]]],
      ['Give it a push', 0, [[1, 'One, two, THREE. It goes up like a cork. For a second you can see your shadow in all directions. It leaves something behind, on purpose.', { good: ['glass', 2], xp: 6 }], [1, 'It goes up, stops, thinks, and comes down on your ship. It is terribly sorry. It throws you some stardust for the repairs.', { hull: -0.14, cr: 170 }]]],
      ['Give it a dream', { good: ['dreams', 1] }, [[1, 'It holds it up to its ear. "There is a HORSE in it," it says. By the time that you are aboard it is back in its place, and it is brighter than the ones next to it.', { cr: 150, xp: 14 }]]]] } ] },
  small: { n: 'The Smallest Island in the World', at: [102, 186, 2.2], b: 'sand', put: [['palm_b', -0.6, -0.8], ['fu_chair', 0.8, 0.2]], nodes: [
    { t: 'One palm, one chair, and a sign: PLEASE DO NOT CROWD.', c: [
      ['Sit down', 0, [[1, 'You sit. That is everything there is to do here. You do it for quite some time. The whole crew has painted, by the time that you get up.', { hull: 0.5, xp: 4 }]]],
      ['Bring a second chair', { good: ['timber', 1] }, [[1, 'You build one, badly. The next time that somebody comes here alone, there will be a place for somebody else. A hermit\'s arm comes out from behind the palm, with money.', { cr: 120, xp: 8 }]]]] } ] },
};
export const ODD_SKY_IDS = Object.keys(ODD_SKY), CLUE_IDS = Object.keys(CLUES);
export const LURE = [34, 168]; // where the ninth light is. South-west, where no gull flies
