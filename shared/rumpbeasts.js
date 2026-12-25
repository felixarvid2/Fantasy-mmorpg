// Who can rumple, and how. Nobody is hurt in the Rumpus: whoever is pushed over the rope has lost, and is given a biscuit.
// id: [rush, trick, sit] how far each of them pushes, breath, special: [name, kind, what comes with it], tells: how it looks before a rush, a trick, a sit
// Rush goes through a trick, a trick goes round a sit, a sit stops a rush. No animal can keep what it is about to do to itself.
export const BEASTS = {
  // ---- the three that belong to the League, and can always be borrowed
  hen: [[2, 2, 1], 5, ['The Whole Yard', 'r', 'wind'], ['scratches the ground twice', 'tilts its head, and then tilts it the other way', 'settles down as if there were eggs']],
  moonhare: [[1, 3, 1], 4, ['Over the Moon', 't', 'swap'], ['drums with one foot', 'flicks its left ear', 'folds both ears flat']],
  puddling: [[1, 2, 3], 4, ['Spill', 't', 'grease'], ['wobbles forwards, and a bit of it stays behind', 'goes very smooth', 'spreads out at the edges']],
  // ---- everybody else
  glimmop: [[2, 1, 3], 4, ['Second Helping', 's', 'mend'], ['puffs up until it squeaks', 'glimmers on one side only', 'sinks into itself']],
  buzzbit: [[2, 2, 1], 5, ['Short Circuit', 'r', 'daze'], ['hums one note higher', 'stops humming altogether', 'folds in its wings, one, two']],
  petalwing: [[1, 3, 2], 4, ['Pollen', 't', 'nap'], ['holds its wings straight up', 'drops a single petal', 'closes like a book']],
  shellmop: [[1, 1, 3], 4, ['Nobody Home', 's', 'hold'], ['lifts the front of the shell', 'rocks from side to side', 'blows a bubble, and lets it burst']],
  pebblecrab: [[2, 1, 3], 4, ['Rock Bottom', 's', 'hold'], ['clicks both claws', 'walks one step to the left', 'waves the small claw']],
  glowmoth: [[1, 3, 1], 5, ['Look at the Light', 't', 'daze'], ['burns a little brighter', 'burns a little bluer', 'goes nearly dark']],
  cogbeetle: [[3, 1, 2], 4, ['Full Gear', 'r', 'far'], ['ticks faster', 'ticks backwards', 'lets off a small sigh of steam']],
  tomeling: [[2, 2, 2], 4, ['The Last Page', 't', 'peek'], ['snaps shut', 'turns its pages without any wind', 'marks its place with its tongue']],
  clockowl: [[1, 2, 3], 4, ['What Time Will It Be', 's', 'peek'], ['strikes the quarter', 'turns its head all the way round', 'shuts one eye']],
  sparkwisp: [[3, 2, 1], 4, ['Crackle', 'r', 'daze'], ['draws itself into a point', 'splits in two, and thinks better of it', 'hangs quite still']],
  glacierhare: [[2, 3, 1], 4, ['Black Ice', 't', 'grease'], ['breathes out a long white cloud', 'looks over its shoulder', 'digs in its heels, and squeaks']],
  magmop: [[3, 1, 2], 4, ['Too Hot to Hold', 'r', 'wind'], ['bubbles', 'smokes from one corner', 'grows a dark crust']],
  starwing: [[3, 2, 1], 4, ['From a Great Height', 'r', 'far'], ['looks straight up', 'spreads one wing', 'tucks its beak away']],
  dartfrog: [[2, 3, 1], 4, ['Sticky Feet', 't', 'glue'], ['blinks one eye, and then the other', 'sticks out its tongue by a finger', 'swells up at the throat']],
  lullsheep: [[1, 2, 3], 4, ['Count Them', 't', 'nap'], ['stops chewing', 'chews the other way', 'hums']],
  plushling: [[1, 2, 3], 5, ['Hug', 's', 'glue'], ['pulls a thread tight', 'looks at you with only the one button', 'sits exactly where it was put']],
  papercrane: [[2, 3, 1], 4, ['Unfold', 't', 'swap'], ['sharpens a crease', 'rustles', 'lies down flat']],
  brineprancer: [[3, 2, 1], 4, ['High Tide', 'r', 'grease'], ['paws the ground, and it splashes', 'tosses its mane to the left', 'plants all four feet']],
  glitchcat: [[2, 3, 1], 4, ['Copy and Paste', 't', 'echo'], ['flickers red', 'is in two places for a moment', 'freezes in the middle of a yawn']],
  spambot: [[2, 2, 2], 4, ['Tell Your Friends', 'r', 'cheer'], ['says CONGRATULATIONS', 'says YOU HAVE BEEN CHOSEN', 'says PLEASE HOLD']],
  snowling: [[2, 1, 3], 4, ['Drift', 's', 'glue'], ['packs its hands together', 'straightens its nose', 'melts a little at the bottom']],
  giftmimic: [[2, 3, 1], 4, ['Surprise', 't', 'far'], ['rattles', 'loosens its bow', 'pulls down its lid']],
  pumpling: [[3, 1, 2], 4, ['Best Before', 'r', 'daze'], ['glows from the inside', 'grins on the wrong side', 'grows a root']],
  lampghost: [[1, 3, 2], 4, ['Through the Wall', 't', 'swap'], ['turns its flame up', 'turns see-through at the feet', 'folds its hands']],
  kiteling: [[2, 3, 1], 4, ['Gust', 'r', 'far'], ['pulls its string tight', 'loops its tail', 'comes down to the grass']],
  balloonsquid: [[1, 2, 3], 5, ['Deep Breath', 's', 'mend'], ['breathes in through every arm', 'lets out a very small squeal', 'ties a knot in itself']],
  cloudlamb: [[1, 2, 2], 5, ['Forty More', 't', 'nap'], ['goes grey underneath', 'loses a small piece of wool', 'lies down on nothing']],
  bowworm: [[2, 3, 1], 4, ['Tie a Bow', 't', 'glue'], ['stands up like a question', 'changes to the next colour', 'curls into a ring']],
  tumblebur: [[3, 1, 1], 5, ['Downhill', 'r', 'far'], ['rolls back a hand\'s breadth', 'rolls round in a small circle', 'hooks itself to the ground']],
  royalgrub: [[1, 1, 3], 5, ['Her Majesty Is Resting', 's', 'thief'], ['raises its chin', 'offers you its hand', 'has itself fanned']],
  quickhare: [[2, 3, 1], 5, ['Already Gone', 't', 'echo'], ['is a little blurred', 'is standing slightly to one side of itself', 'checks its reflection']],
  inkblot: [[2, 2, 2], 4, ['Sign Here', 't', 'thief'], ['grows a corner', 'looks like a butterfly. Or a hip bone', 'dries']],
  cymbalmonkey: [[3, 2, 1], 4, ['Encore', 'r', 'cheer'], ['holds the cymbals apart', 'winds its own key', 'puts the cymbals over its ears']],
  polisher: [[2, 1, 3], 4, ['Caution: Wet Floor', 's', 'grease'], ['revs', 'indicates left', 'puts out a small yellow sign']],
  goose: [[3, 2, 2], 4, ['No', 'r', 'wind'], ['lowers its neck', 'looks at something that is not there', 'sits down, as if it had paid for the place']],
  cat: [[2, 3, 1], 4, ['Not Interested', 't', 'echo'], ['wiggles its back end', 'washes a paw', 'becomes a loaf']],
  magpie: [[2, 3, 1], 4, ['Mine', 't', 'thief'], ['hops twice', 'admires your buttons', 'counts its feathers']],
  // ---- and these are only ever somebody else's
  cow: [[3, 1, 3], 3, ['The Cow Has Decided', 's', 'mend'], ['stops looking at the grass', 'swings its tail to the right', 'leans']],
  bogtoad: [[2, 1, 3], 5, ['Bog Standard', 's', 'hold'], ['bends its knees', 'smiles', 'becomes a stone']],
};
export const LOAN = ['hen', 'moonhare', 'puddling'], LOAN_NAME = { hen: 'Mrs. Tibbs', moonhare: 'Hopscotch', puddling: 'Kevin' };
export const KIND = { r: 'Rush', t: 'Trick', s: 'Sit tight', x: 'Special', z: 'Nothing' }, KINDS = ['r', 't', 's'];
// what comes with a special. The first word is when: `win` if it comes off, `any` in any case
export const EXTRA = {
  far: ['win', 'Pushes two further.'], wind: ['win', 'Takes two breaths out of them.'], daze: ['win', 'Next time round they do something at random.'], nap: ['win', 'Sends them to sleep for the next one.'],
  hold: ['any', 'Cannot be pushed at all this time.'], swap: ['win', 'If you are the one with your back to the rope, you change places.'], grease: ['win', 'The ring is slippery for three goes: every push goes one further.'], glue: ['win', 'They cannot rush for two goes.'],
  peek: ['any', 'Shows you what they will do for the next two goes.'], mend: ['any', 'Gives you all your breath back.'], echo: ['any', 'If you both do the same, it is yours.'], cheer: ['win', 'The crowd is with you: your next push goes two further.'], thief: ['win', 'Takes two breaths, and keeps them.'],
};
