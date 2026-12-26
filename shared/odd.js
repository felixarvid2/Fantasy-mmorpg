// Odd Things: three in every area, for people who look about them. Each of them is a thing, a line on the map that hints at it, and a few words.
import { findPath, walkable } from './maps.js';
import { needBase } from './formulas.js';

// [prop, size, name, hint, words]
export const ODD = {
  haven: [
    ['st_boot', 1.1, 'A Left Boot', 'Half a pair.', 'A left boot, well polished. Somebody has put a flower in it, and somebody else has been watering the flower. There is a note: "If you find the other one, tell it that I am doing fine."'],
    ['st_duck', 1, 'The Town\'s Oldest Resident', 'It has seen three captains come and go.', 'A brass duck. The plate says that it was here before the wall, before the harbour, and before the captain. It does not say what it is for. People touch its beak for luck, and the beak is almost gone.'],
    ['st_letter', 1, 'A Letter to M.', 'Somebody has not posted something.', '"Dear M. You said that you would write from the coast. It is Thursday. I am not worried. I have only been to the harbour nine times. Yours, E."']],
  meadow: [
    ['st_teapot', 1, 'A Teapot, Still Warm', 'Somebody has been having a nice time.', 'It is a teapot. It is full. It is hot. There is nobody for half a mile, and there are two cups. A slime is sitting at the second one.'],
    ['sg_deed', 0.8, 'A Treaty', 'It is signed in jelly.', '"The slimes shall have the pond. The people shall have the wall. Nobody shall have the bit in the middle, because it is nicest like that." It has been signed forty times, in forty different colours of goo.'],
    ['rock_s', 0.9, 'Gerald\'s Rock', 'A rock with a name on it.', 'Scratched into the side, in very small letters: "This is Gerald\'s rock." Under that, in even smaller letters: "It is not. Yours, the rock."']],
  orchard: [
    ['wo_jar', 1, 'Last Summer', 'Somebody has made jam of the weather.', 'A jar with a label: "One afternoon, late July. Do not open. We may need it." If you put your ear against the glass, you can hear a bee.'],
    ['wo_ladder', 1, 'A Ladder to Nothing', 'It leans on the air.', 'It is leaning against the empty sky, and it does not fall over. On the top rung there is half a sandwich. Whoever it was, they meant to come back down.'],
    ['st_egg', 1, 'An Egg With a Forecast on It', 'The hens have opinions.', 'A hail hen has laid it in the grass, and the shell has got writing on it. "Tomorrow: chick." It is the only forecast in the orchard that has never been wrong.']],
  coast: [
    ['ng_bottle', 1, 'A Letter to E.', 'The tide has brought the post.', '"Dear E. There was a storm, and the post boat is on top of the lighthouse. I am very well. I have found work. I have also found a crab, and it follows me about. I shall write from the forest. Yours, M."'],
    ['shell_a', 1, 'A Shell With the Wrong Sea in It', 'Hold it to your ear.', 'You hold it to your ear, and you do not hear the sea. You hear a kitchen: somebody is washing up, and singing, and getting the words wrong. You put it back very carefully.'],
    ['st_skiff', 0.8, 'The Unsinkable', 'It has never sunk. Look at where it is.', 'A small boat with a proud name on it, and not a scratch. According to the logbook, it has never been put into the water. "I am waiting for the right day," says every page, for nineteen years.']],
  rustwood: [
    ['st_pot', 1, 'A Soup That Is Not Finished', 'Stone, water, patience.', 'A pot, a stone, and some cold water. A card is tied to the handle: "Stone soup. Has only been going since the spring. PLEASE do not add anything, it is nearly there."'],
    ['st_letter', 1, 'M. Passes Through', 'Nailed to a tree at about the height of a crab.', '"Dear E. The trees here have bolts in them, and they creak when they think nobody is listening. The crab is called Bertram. He is afraid of leaves. We are going to the canyon, because he wants to see where it is dry. Yours, M."'],
    ['sign', 1, 'Beware', 'A sign with one word on it.', 'It says "BEWARE". It does not say of what. On the back, somebody has written: "I put this up in case. So far, so good."']],
  copper: [
    ['cp_skull', 0.8, 'A Skull With a Hat Mark', 'It used to have a hat.', 'It has been here for such a long time that the sun has bleached it, all except for a ring where a hat used to be. A line is scratched in the rock: "Gone to look for my hat. Back soon."'],
    ['cp_tnt', 0.8, 'A Box of Very Old Fireworks', 'Do not light the blue one.', '"For the day that the railway is finished," says the lid. Inside there are forty rockets, a box of matches, and a speech. The speech is quite good. Nobody has ever got to hear it.'],
    ['st_letter', 1, 'M. and the Dead Railway', 'Tucked under the rail.', '"Dear E. We have walked for nine days along a railway, and no train has come. Bertram does not mind. He walks sideways, so he sees a good deal more of it than I do. I do hope that you are not worried. Yours, M."']],
  glowcap: [
    ['shroom_b', 0.6, 'A Mushroom With a Door', 'Very small. Very shut.', 'There is a door in the stalk, as high as your thumb. There is a doormat, and the mat says "NOT TODAY". Behind the door somebody turns a very small key, twice.'],
    ['st_lectern', 1, 'The Visitors\' Book', 'Please sign.', 'It lies open on a stand, deep under the ground. The last visitor was here ninety years ago. "Dark," they wrote. "Would come again."'],
    ['lamp_a', 0.7, 'A Lamp That Is Afraid of the Dark', 'It only burns when somebody is there.', 'It lights up when you come close, and it goes on burning for rather longer than it needs to. When you walk away it flickers, once, as if it wanted to say something.']],
  mire: [
    ['st_skiff2', 0.8, 'A Ferry for One Frog', 'The fare is one fly.', 'A boat as long as your arm, with a bench and a bell in it. There is a timetable. Every departure is marked "when he is ready", and there are eleven departures a day.'],
    ['st_lectern', 1, 'A Dictionary of Croaks', 'Volume one.', 'Four hundred pages. "Croak: hello." "Croak: go away." "Croak: it is raining." "Croak: I love you." In the margin, in a tired hand: "It is ALL in how you say it."'],
    ['st_bowl', 1, 'A Bowl of Light', 'Somebody has been ladling.', 'Somebody has scooped the glow out of the water and into a bowl, to take it home. Then they sat down next to it for a while, and thought, and left it here. It is prettier here.']],
  choir: [
    ['vg_horn0', 0.8, 'The Wrong Note', 'It is still ringing.', 'A horn, wedged between two stones. If you listen, it is still sounding: one long, flat, very embarrassed note, from the last concert before the water came. It has been trying to stop for three hundred years.'],
    ['st_bell', 0.9, 'A Bell Full of Fish', 'They have got a good address.', 'It has fallen on its side, and a family of fish has moved in. When one of them turns round, it rings. They seem to have worked out the hours.'],
    ['pew', 0.9, 'The Back Row', 'The best seats are never at the front.', 'Under the last bench, where the choirmaster could not see, someone has carved a game of noughts and crosses. It is not finished. It is your turn.']],
  dunes: [
    ['st_teapot', 1, 'The Other Half of a Tea Party', 'Sugar, but no tea.', 'A sugar bowl, a tablecloth, and a card in a slimy hand: "We said the MEADOW, Gregory."'],
    ['obelisk', 0.6, 'A Monument to Nobody', 'It has been left open.', '"ERECTED IN MEMORY OF" says the stone, and then it is smooth. Dozens of names have been written on it in chalk, and the wind has taken every one of them. Somebody has left you a piece of chalk.'],
    ['st_letter', 1, 'M. Has Sand in Everything', 'It crunches when it is opened.', '"Dear E. I have got sand in my shoes, my bread and my opinions. Bertram is happier than I have ever seen him. I had meant to be home by now. The thing is, there was another hill. Yours, M."']],
  reliquary: [
    ['gears', 0.7, 'A Machine for Doing Nothing', 'It does it extremely well.', 'Two hundred and six wheels, all of brass, all of them turning. You follow the movement from the first wheel to the last. The last one turns the first. A plate reads: "PLEASE DO NOT STOP IT. We are not sure what would happen."'],
    ['ex_clock', 0.7, 'A Clock That Is Right', 'Twice a day is for amateurs.', 'It shows the right time. It always shows the right time. It has no hands and no face, and you cannot say how you know.'],
    ['st_watch1', 1, 'A Watchman\'s Lunch', 'He was only gone for a moment.', 'A brass guard is standing next to a tin box. In the box there is an oil can, a folded napkin, and a drawing by a child of a brass guard, with the word DAD.']],
  comb: [
    ['cb_pot', 0.9, 'The First Jar', 'It has never been opened. It has been hugged.', 'The oldest honey in the hive, from before there was a queen. The bees file past it every morning. Nobody is allowed to eat it. A very small bee is guarding it, and she takes that extremely seriously.'],
    ['st_ctable', 0.8, 'A Meeting of the Drones', 'They have got an agenda.', '"One: what do we do? Two: should we do it? Three: snacks." There are minutes from six hundred meetings. They have never got past the snacks.'],
    ['st_letter', 1, 'A Sticky Letter', 'You will want to wash your hands.', '"Dear M. A sailor said that he had seen you in the desert with a CRAB. I have bought a map. I have put a pin in every place where you have been, and it looks like somebody who is not coming home. Is it something that I said? E."']],
  derby: [
    ['dr_cup', 0.8, 'The Cup for Coming Last', 'It is bigger than the other one.', '"AWARDED TO SIR PLODS-A-LOT, WHO STOPPED TO SMELL THE FLOWERS." There are a hundred names on it. They all look as if they had a better day than the winner did.'],
    ['fence', 0.9, 'The Horse Who Would Not', 'A jump with a story.', 'A horse called Certainly Not stood in front of this fence for four days. On the fifth day they took the fence away. He jumped anyway.'],
    ['st_egg', 1, 'Somebody\'s Lucky Egg', 'Never bet on it.', 'A stone egg, worn quite smooth. A note is stuck to it: "It is not lucky. I have lost eleven races with this egg. I just like having it with me."']],
  underhull: [
    ['console', 0.7, 'A Terminal With One Message', 'The cursor is still blinking.', '"MAINTENANCE LOG. Day 1: small leak in the lower hull. Will fix it tomorrow. Day 2: Will fix it tomorrow." There are nine thousand entries. You are standing in the leak. It has got its own weather by now.'],
    ['st_cot', 0.8, 'Bed 114', 'Somebody made it, and then left.', 'The blanket is folded into a square, and there is a boiled sweet on the pillow, for the next one. There never was a next one. You leave the sweet where it is.'],
    ['ex_case0', 0.8, 'A Suitcase Marked "FRAGILE"', 'It weighs nothing.', 'It is empty, apart from a card. "I did not know what one takes along to a new world," it says. "So I have brought room."']],
  salt: [
    ['sl_mirror', 0.7, 'A Mirror That Is Running Late', 'You go first.', 'You wave. After a while, your reflection waves back. You smile. It frowns, because it has just seen something behind you. Then it smiles too, and you never find out what it was.'],
    ['sl_boat', 0.7, 'A Boat in the Sky', 'Look down to look up.', 'There is a boat under your feet, in the reflection, sailing across the clouds. When you look up there is nothing there. The man in the boat is looking up as well. He seems to be puzzled.'],
    ['st_letter', 1, 'M. Sees Two of Everything', 'The letter is there twice.', '"Dear E. There are two skies here, and two of me. The other one looks as if she ought to have gone home a long time ago. Bertram fought the other Bertram, and it was a draw. It was nothing that you said. It never was. M."']],
  frost: [
    ['yl_snowman', 0.8, 'A Snowman, Far From Anybody', 'Who built it?', 'There are no footprints. It has got a scarf, a carrot, and an expression. In front of it, somebody has begun to build a smaller one. There are no footprints round that one either.'],
    ['rock_i', 0.8, 'A Fly in the Ice', 'It was in the middle of something.', 'A fly, frozen in the middle of a loop. It must have been a splendid loop. All of the other flies in the ice are looking at it.'],
    ['st_bucket', 1, 'A Bucket of Echoes', 'Somebody has been shouting into it.', 'You bend down. "HELLO?" says the bucket. "Is there anybody there?" You say yes. It is quiet for a long time. Then, very softly, it says: "Oh, GOOD."']],
  yule: [
    ['yl_gift', 0.9, 'A Present for Nobody in Particular', 'Try the label.', '"To: whoever finds this. From: whoever left it." Inside there is a slightly smaller present, with the same label. You stop at the ninth one. It is quite enough to know that it goes on.'],
    ['yl_snowman2', 0.8, 'The Understudy', 'In case the other one melts.', 'It is standing behind a tree, with its lines on a piece of paper. "Good evening," it has written. "What weather." It has crossed out "weather", and written "WEATHER".'],
    ['st_bowl', 1, 'A Bowl of Porridge, With a Spoon', 'Someone is very small, and very hungry.', 'It has been put out for someone. By the look of it, someone has been here. A tiny napkin has been used, and folded, and a button has been left as a tip.']],
  inkwood: [
    ['ik_pencil', 0.7, 'The Pencil That Did It', 'There are bite marks on it.', 'Somebody wrote this wood, and this is what it was written with. It has been chewed at one end, at the difficult places. You find a tree that has been rubbed out four times.'],
    ['ik_ball', 0.8, 'A Crumpled Page', 'It was not good enough. It says so.', '"It was a dark and stormy" is all that it says. Underneath, in another hand: "Night. NIGHT! It was right THERE!"'],
    ['ik_book', 0.8, 'A Book About You', 'Do not turn to the last page.', 'It begins with somebody who arrives on a night ferry. You turn the pages. "They found a book in the wood," it says, "and they turned the pages." The next one is blank. The ink on this one is still wet.']],
  warrens: [
    ['vend_a', 0.8, 'A Machine That Sells Compliments', 'One credit. Exact change.', 'You put in a coin. It hums, and drops a card. "You have got nice hands. I notice hands. I have not got any." You put in another coin. "It is you again! You have got nice hands."'],
    ['dumpster', 0.7, 'The Cat\'s Office', 'By appointment only.', 'Behind the bin there is a cushion, a clock and a dish. A cat is sitting there with a queue of six other cats in front of her. She looks up, and sees that you are not a cat. You will have to come back on Thursday.'],
    ['st_letter', 1, 'E. Asks the Way', 'It is stuck to a lamp post, with a drawing of a crab.', '"HAVE YOU SEEN THIS CRAB? He is called Bertram. The person who is with him is called M. Tell her that I have closed the shop, and that I am on my way. Tell her that I am bringing her other coat. E."']],
  core: [
    ['fu_plant', 0.9, 'The Only Plant in the Core', 'Something green, where nothing grows.', 'In a cup, in the middle of the machine that runs the world, there is a small fern. The machine has been told to remove all foreign objects. It has written a forty-page report on why this is not one.'],
    ['st_plate', 1, 'A Button Marked "Do Not"', 'Do not what?', 'It has been pressed so many times that the letters are almost gone. Nothing happens. You press it. Nothing happens. You press it again. Somewhere, very far away, somebody says: "WHO keeps DOING that?"'],
    ['ex_shelf', 0.8, 'Lost Property', 'Of a whole ship.', 'Eleven umbrellas, a wooden leg, one glove, and a jar with a label that says "Tuesday". There is a form to fill in. Under "reason for loss", everybody has written the same thing: "I looked up."']],
  gloam: [
    ['tomb', 0.8, 'A Grave With a Complaint', 'He has got something to add.', '"HERE LIES ABNER POTTS." Under it, freshly scratched, from the inside: "And I am NOT comfortable." Under that, in the hand of the gravekeeper: "Noted. Have sent down a cushion."'],
    ['gl_candle', 1, 'A Candle for the Ghosts', 'They are afraid of the dark as well.', 'Somebody comes here every night to light it. There is a list of people who are thanked, and there are more ghosts on it than living. The last line reads: "It is not the dark. It is the stairs."'],
    ['gl_hay', 0.7, 'The Needle', 'You know where to look.', 'It is in the haystack. It took you no time at all. Somebody has tied a thread to it, with a small flag, and a card: "I got tired of waiting."']],
  morrow: [
    ['mo_pod0', 0.7, 'A Pod Set to "Five More Minutes"', 'Since the launch.', 'The sleeper has pressed the button four hundred thousand times. It is the longest lie-in in the history of the human race. On the screen it says: "Your breakfast is getting cold. It has been cold for eleven generations."'],
    ['mo_desk', 0.7, 'The Suggestion Box', 'One suggestion.', 'It holds a single piece of paper, folded up very small. "Could we go back? I think that I have left the oven on." It has been stamped: "UNDER CONSIDERATION."'],
    ['st_letter', 1, 'M. Goes Up', 'It is written on the back of a boarding pass.', '"Dear E. I got on a ship, because Bertram had never seen the stars. He was sick. Out of the window one can see all of it at once: the coast, and the canyon, and a town with a lamp in it. I looked at that lamp for a long time. M."']],
  isles: [
    ['is_kite', 0.8, 'A Kite With Nobody at the Other End', 'Follow the string.', 'The string goes down through the clouds, and it is tight. You give it a tug. After a moment something tugs back: twice, quite politely. Then it goes on flying the island.'],
    ['is_sock', 0.9, 'The Sock Where the Wind Lives', 'Knock first.', 'It is empty, and it is hanging quite still. There is a note pinned to it. "Out. Back when I feel like it. If it is urgent, wave something."'],
    ['st_tophat', 1, 'A Hat That Has Come a Long Way', 'It belongs to a skull.', 'A wide hat, faded by the sun, full of small stones from a red canyon. It has blown over half of the world. In the band there is a ticket: "Admit one hat."']],
  vael: [
    ['fu_scope', 0.8, 'A Telescope Pointed at a Window', 'It is not looking at the stars.', 'It is aimed at a small house in Haven, where an old man is feeding a goose. A list is lying next to it. "Monday: fed the goose. Tuesday: fed the goose. Wednesday: the goose fed HIM."'],
    ['ex_bar', 0.7, 'The Longest Queue in Vael', 'It is for nothing.', 'There used to be a kiosk here. It closed two years ago. People have stood in line here for such a long time that there have been two weddings, and they are saving a place for a baby.'],
    ['st_letter', 1, 'E. Is Afraid of Heights', 'The handwriting is rather shaky.', '"To whom it may concern. I have never been farther than the harbour. Today I went up in a KITE. I screamed all of the way. A lady with a crab was here on Tuesday, they say. I am only three days behind. E."']],
  foundry: [
    ['forge', 0.6, 'A Very Small Forge', 'For very small swords.', 'Everything is here: anvil, tongs, bellows, all of it as big as a walnut. On the wall there are eleven swords, each the length of a pin. One hook is empty. Something has been stealing your socks, and now you know what it is armed with.'],
    ['st_bucket', 1, 'A Bucket of Cold Water', 'It is the bravest bucket in the world.', 'It is standing all alone at the edge of a lake of fire. Someone has written on the side: "In case." It has not evaporated. It would not dream of it.'],
    ['statue', 0.6, 'The Unknown Stoker', 'He is only resting.', 'It is a statue of a man asleep on a shovel. The plate reads: "He said that he would be five minutes." You go closer. It is quite a good likeness. It is snoring.']],
  backstage: [
    ['bk_moons', 1.2, 'The Moons', 'Eight of them, on hooks.', 'There is a label under each one. "New." "Nearly new." "Not new." The full one has been mended with tape, on the back, where it does not show. Somebody has written on the tape: "Good night, everybody. W. C." It looks as if it is written again every month.'],
    ['bk_table', 1, 'The Table with the Lamps', 'Somebody has left their face on it.', 'It is in a jar, with a lid. The label says "Me, going to buy bread". Beside it there is another: "Me, when nobody is looking". That jar is empty, and very clean, and has never been used.'],
    ['bk_ghost', 0.8, 'The Lamp That Is Left On', 'It burns when everybody has gone home.', 'There is a card: "This light is for whoever is here when nobody is. You need not say who you are. Please do not move the piano." You look round. There is no piano. There are four dents in the floor, where one has been standing, and they are new.']],
  ebb: [
    ['eb_note', 1, 'The Note', 'It is pinned up at the high water mark.', '"Back in five minutes." It is in a good round hand, and the ink has run, of course. Under it, in pencil: "Take your time." And under that, in a different pencil: "Not THIS much." And under that somebody has drawn a very small boat.'],
    ['eb_tub', 0.9, 'A Bath, Ready', 'Somebody has put out a towel.', 'It is empty, and it is very clean. There is soap, and a towel, folded. A card is standing on the edge: "For the sea, when it comes home, in case it is tired."'],
    ['eb_chair', 1, 'The Best Place', 'One chair, on its own, facing out.', 'It has been standing here for eleven years, in the very best place. On the seat there is a hat, to show that it is taken. You look out for a while. It is a good view. There is nothing in it at all.']],
  willow: [
    ['wl_cloche', 1, 'A Biscuit, Under Glass', 'For visitors.', 'It was baked on the day that the country was finished, and it was put aside for the first guest. The label is in very good handwriting. "Please take one." Somebody has crossed out "please", and then "take", and then "one".'],
    ['wl_chair', 1, 'The Chair for Sitting On', 'It is the only one.', 'All of the other chairs here are for looking at. This one has got a cushion, with a dent in it. There is a note pinned to the back: "Mrs. D., Thursdays, five minutes. Tell NOBODY."'],
    ['wl_shard', 0.8, 'The First One Who Broke', 'Somebody has put flowers here.', 'It was a milk jug. It fell off the edge of a picnic in the second week. That is when they put up the signs. Under the shards a mouse has made a nest, and the mouse seems to think that it is the best thing in the whole country.']],
  verdigris: [
    ['vd_bell', 0.8, 'A Bell for Closing Time', 'It has not been rung.', 'It was meant to be rung when the city closed for the evening. Nobody ever did it, and so, strictly speaking, the city is still open. Something in the jungle has begun to sell tickets.'],
    ['st_piano', 0.7, 'A Piano With a Tree in It', 'It has gone back to its family.', 'It has stood here for so long that it has started to put out leaves. It is only in tune in the spring. In the autumn it drops its low notes, and the monkeys collect them.'],
    ['st_letter', 1, 'M. Hears a Rumour', 'Bertram has signed it too.', '"Dear E. They say that somebody is following me with a COAT. It cannot be you. You do not even like the stairs. If it IS you, then I am sorry about the hills. I shall sit down and wait at the last lamp there is. M. (and a small, inky claw)"']],
  dome: [
    ['greenhouse', 0.5, 'A Greenhouse Inside a Greenhouse', 'And so on.', 'Inside the dome there is a glasshouse, and inside the glasshouse there is a bell jar, and inside the bell jar there is a daisy. The plate says: "The last one. PLEASE do not sneeze."'],
    ['planter', 0.7, 'A Tomato With Ambition', 'It has got a sash.', '"FIRST PRIZE", says the ribbon, "for size, for courage, and for attacking the judge." It turns to look at you. You take one step back. It nods.'],
    ['st_watch0', 1, 'The Gardener Who Forgot to Stop', 'Snip.', 'A robot is trimming a hedge. Long ago there must have been much more hedge. Now there is a twig. He walks round it, and he thinks, and takes off one leaf. "Better," he says.']],
  orbit: [
    ['asteroid', 0.6, 'A Very Small Planet', 'Mind where you step.', 'It has got one tree, one chair, and one volcano as high as your knee. Somebody sweeps it. On the chair there is a card: "Back at sunset. There are forty-four of them a day, so it will not be long."'],
    ['cn_moon2', 0.7, 'A Piece of the Moon', 'It is wanted back.', 'A sign has been planted on it: "PROPERTY OF THE MOON. If found, please throw upwards."'],
    ['st_letter', 1, 'E. Learns to Fly', 'It floats just out of reach. You jump.', '"Dear M. I have missed you by one day. I was in space. I want you to know that. I, who would not go up a LADDER. It is very beautiful, and I am very angry, and I have still got your coat. Wait for me. E."']],
  dream: [
    ['meltclock', 0.8, 'The Time You Were Going to Use Well', 'It has run down the side.', 'It has dripped off the table, and made a puddle. Your face is in the puddle, and it looks rested. "I kept it for you," says the clock. "It does not go off."'],
    ['lo_chair', 0.8, 'Your Chair From When You Were Six', 'You would know it anywhere.', 'It is much too small. There is the mark that you made with the spoon. You sit down on it, very carefully, with your knees at your ears, and for one moment everybody is in the kitchen.'],
    ['st_egg', 1, 'The Thought Before You Fall Asleep', 'You always lose it.', 'So THIS is where it goes. It is round, and warm, and it explains everything. You read all of it. It is wonderful. You must remember to']],
  leftover: [
    ['lo_cake2', 0.6, 'The Last Slice', 'Nobody wants to be the one.', 'Forty people have each cut the last slice in half, to be polite. What is left is a crumb, on a plate, with a fork. As you look at it, the crumb is cut in half.'],
    ['lo_ball', 0.8, 'A Balloon That Remembers', 'It is nearly down.', 'It is hanging one inch above the grass. Every time that it touches, it thinks of the party, and goes up a little. It has been going on like that for years. It must have been some party.'],
    ['yl_gift2', 0.8, 'A Present That Was Not Opened', 'They said that they would do it later.', '"I will save this one," said somebody, "for when I need it." The paper has gone pale. Whatever is in there is knocking, very softly, in the rhythm of a birthday song.']],
  lastlight: [
    ['st_cot', 0.8, 'Where They Met', 'Two coats on one hook.', 'Under the very last lamp there is a bench. There are two cups on it, and a saucer with sea water for a crab. A coat has been hung over the back. Underneath are carved an E, an M, and something that must have been done with a claw. "Three days behind," it says. "In the end she just stood still."'],
    ['st_bucket', 1, 'A Bucket of Spare Light', 'In case the big one goes out.', 'It is full to the brim, and there is a lid on it, so that it can sleep. A small brush is hanging on the handle. Every evening somebody comes out here, and paints a little of it on the edge of the world.'],
    ['sign', 1, 'The End of the Road', 'It is a sign. It is also a joke.', '"THE ROAD ENDS HERE," it says. Under it, in chalk: "Then what am I standing on?" Under that: "Optimism."']],
  nightglass: [
    ['ng_bottle', 1, 'A Bottle With a Ship\'s Bell In It', 'How did it get in there?', 'It rings whenever a ship goes down, they say. It has not rung for sixty years. A card is tied to the neck: "We are getting better at this."'],
    ['st_skiff3', 0.8, 'The Unsinkable II', 'He has gone out at last.', 'It is a small boat with a proud name, a long way out. The logbook has got one new page. "It was a Tuesday, and there was a bit of wind, and I thought: oh, well." The rest of the page is a drawing of a whale. He has given it a smile.'],
    ['ng_buoy', 0.7, 'A Buoy With Good Manners', 'It says good night.', '"Good evening," says the buoy, when the wave lifts it. "Mind the rocks," it says, when it goes down. Nobody has come this way for years. It would not dream of stopping.']],
  hush: [
    ['st_boot', 1.1, 'A Right Boot', 'The other half of a pair.', 'It is dusty, and it is worn right through at the heel. It has walked all of the way out here by itself, to see whether there was anything. In the toe there is a dried flower. "Tell it that there was," says the note.'],
    ['hu_door', 0.6, 'A Door That Is Only a Little Bit Open', 'You can hear something.', 'You put your ear to the gap. On the other side there is a town square, and a fountain, and a captain who is telling somebody to stand up straight. It is where you began. It does not sound very far away at all.'],
    ['hu_frame', 0.7, 'A Picture of Everybody', 'Look at the back row.', 'Everybody whom you have helped is in it. They are standing in rows, and they are all looking into the camera, and somebody has got the goose. In the back row there is one empty place. It is just as wide as you are.']],
};
export const ODD_MAPS = Object.keys(ODD), ODD_IDS = ODD_MAPS.flatMap((m) => ODD[m].map((_, i) => `${m}${i}`));
export const oddOf = (id) => { const m = id.replace(/\d$/, ''), q = Object.hasOwn(ODD, m) && ODD[m][+id.slice(-1)]; return q ? { map: m, i: +id.slice(-1), prop: q[0], size: q[1], name: q[2], hint: q[3], text: q[4] } : null; };
export const LAST = { name: 'The Hundredth', text: 'You close the notebook, and you see that something has been written on the back of it. "Ninety-nine odd things," it says, "and one person who went and looked at all of them. That makes a hundred." Underneath, in a different pen: "Then the porcelain came, with three more, and then the sea went out, and there were three more under that. I am not having the badge done again. (Three more, behind the scenery. I had the badge done again.)"' };

let count = () => {}; export const useOddCount = (f) => { count = f; };
// where they are: the same places every day, off the road, and as far from each other as the land allows
export function oddSpots(id, m, def) {
  let s = 7; for (const c of id) s = (s * 31 + c.charCodeAt(0)) >>> 0; const rnd = () => { s = (s + 0x6d2b79f5) | 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  const at0 = def.spawn || (m.portals && m.portals[0] && [m.portals[0].tx ?? m.portals[0].x, m.portals[0].y]) || [m.n / 2, m.n / 2], shun = [...(m.npcs || []).map((q) => [q.x, q.y, 4]), ...(m.portals || []).map((q) => [q.x, q.y, 6]), ...(m.bossAt ? [[m.bossAt.x, m.bossAt.y, 8]] : [])]; let from = null; for (let r = 0; r < 14 && !from; r++) for (let a = 0; a < 16 && !from; a++) { const x = at0[0] + Math.cos(a * 0.4) * r + 0.5, y = at0[1] + Math.sin(a * 0.4) * r + 0.5; if (walkable(m, x, y)) from = [x, y]; } const out = [];
  for (let gap = m.n * 0.36; out.length < 3 && gap > 1; gap *= 0.8) for (let i = 0; i < 260 && out.length < 3; i++) { const x = Math.floor(3 + rnd() * (m.n - 6)) + 0.5, y = Math.floor(3 + rnd() * (m.n - 6)) + 0.5; let ok = 1; for (let a = -1; a <= 1 && ok; a++) for (let b = -1; b <= 1; b++) if (!walkable(m, x + a, y + b)) { ok = 0; break; } if (!ok || shun.some(([a, b, r]) => Math.hypot(a - x, b - y) < Math.min(r, gap)) || out.some(([a, b]) => Math.hypot(a - x, b - y) < gap)) continue; const p = from && findPath(m, from[0], from[1], x, y, 30000), e = p && p[p.length - 1]; if (e && Math.hypot(e[0] - x, e[1] - y) < 1.2) out.push([x, y]); }
  return out;
}
export function plantOdd(z) { if (z.inst || !ODD[z.map]) return; const id = z.map, L = LAID.get(id) || oddSpots(id, z.m, z.def); LAID.set(id, L); L.forEach(([x, y], i) => { const q = ODD[id][i]; z.add({ id: z.w.nextId(), k: 'g', st1: 1, s: q[0], x, y, scale: q[1], use: 'Look closer', odd: `${id}${i}` }); }); }
const LAID = new Map();
export function lookOdd(p, e) {
  if (p.dead || p.lock) return; if (Math.hypot(p.x - e.x, p.y - e.y) > 2.8) { p.tgt = null; p.intent = null; return void p.z.w.walk(p, findPath(p.z.m, p.x, p.y, e.x, e.y)); }
  p.z.w.halt(p); p.z.w.face(p, e); const x = p.c.x2, L = (x.odd = x.odd || []), id = e.odd, fresh = !L.includes(id), q = oddOf(id); let page = 0, all = 0;
  if (fresh) {
    L.push(id); const lv = p.z.def.lv ? Math.min(p.c.level, p.z.def.lv[1]) : Math.min(p.c.level, 40), mine = L.filter((k) => k.replace(/\d$/, '') === q.map).length; p.gain(Math.round(needBase(Math.min(79, lv)) * 0.05), 0); p.c.cr += 40 + lv * 12; if (mine === 3) { page = 1; const g = lv >= 60 ? ['elixir', 2] : lv >= 30 ? ['elixir', 1] : ['clover', 1]; p.give({ id: g[0], n: g[1] }); p.gain(Math.round(needBase(Math.min(79, lv)) * 0.08), 0); p.send({ t: 'got', it: g[0], n: g[1], g: 1 }); }
    count(p, 'odd', L.length, true); if (page) count(p, 'oddPages'); if (L.length === ODD_IDS.length) { all = 1; count(p, 'odd', ODD_IDS.length + 1, true); } p.bag(); p.dirty = true;
  }
  p.send({ t: 'odd', k: id, new: fresh ? 1 : 0, n: L.length, page, all });
}
