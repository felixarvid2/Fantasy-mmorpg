// Sunday Presents: fifteen small things that the same person hid out of doors, for walks that never came about. Each of them wants one of the four tools.
import { findPath } from '../maps.js';
import { oddSpots } from '../odd.js';
import { TOOLS } from './rooms.js';

// map: [tool, name, hint for the map, what is on the card, what is in it]
export const STRAY = {
  orchard: ['lamp', 'A Lantern Between Two Trees', 'It has gone out.', 'For O. This is a good place for eating pears. If the lantern is lit, I am here already, and I have begun.', 'Two wooden pears. One of them has got a bite in it, carved very carefully.'],
  meadow: ['lamp', 'The Lamp at the Corner of the Pond', 'Somebody used to come home this way.', 'For O. I walk past here every evening, a quarter of an hour too late. I have put a lamp up, so that you can see from your window that I am nearly there.', 'A window, as big as a stamp. If you hold it to the light there is a man in it, with a hat, and he is walking faster than he looks.'],
  coast: ['lamp', 'A Very Small Lighthouse', 'It has never saved a ship. It has saved a shoe.', 'For O. You asked where the lighthouse keepers go when they go home. They go to a smaller lighthouse.', 'A smaller lighthouse. There is a smaller one inside it. You stop counting at nine.'],
  glowcap: ['lamp', 'The One That Does Not Glow', 'Everything here shines, but not that.', 'For O. In here everything shines except for this lamp, and I thought that it might feel left out. Would you see to it?', 'A mushroom with a face. It looks relieved.'],
  dunes: ['magnet', 'A Tin Under the Sand', 'Something answers when you stamp.', 'For O. It is a treasure. One has to dig for a treasure, or it is just a tin.', 'A treasure map. It shows the way to where you are standing. There is a cross on it, and beside the cross it says: "O. was here."'],
  reliquary: ['magnet', 'A Very Heavy Biscuit Tin', 'It has sunk in up to the lid.', 'For O. Some people here have slept for a thousand years. I read that they had honey with them, and that you can still eat it. So I thought: ginger biscuits.', 'Six ginger biscuits. You can still eat them. You can hear it a long way off, though.'],
  salt: ['magnet', 'A Tin That Is All Rust', 'The salt has nearly got it.', 'For O. They say that this was a sea once. I have not told you, because you would have been sad for the fish. They moved. I asked.', 'A tin fish with a tiny suitcase.'],
  copper: ['lamp', 'A Signal Without a Railway Line', 'The train does not stop for it. It slows down, though.', 'For O. The train goes by here at four. If the signal is lit, the driver slows down and pulls the whistle twice. I have spoken with him. He has got a daughter too.', 'A tin driver, leaning out of half an engine. When you wind him up he waves.'],
  frost: ['mirror', 'A Glass in the Snow', 'There is something behind you, but only in there.', 'For O. You breathed on the window, and drew a cat, and in the morning it was gone. It was not gone. I followed it.', 'A cat, out of frosted glass. It is not cold. It has sat down on your hand.'],
  dome: ['mirror', 'A Glass Among the Leaves', 'The garden in it is a little better looked after.', 'For O. You asked if plants know that they are inside. I have put a mirror here, so that they think that it goes on.', 'A glass bell with a daisy under it. When you lift it off, the daisy stretches.'],
  inkwood: ['mirror', 'A Glass With Writing on It', 'One can read it from the other side.', 'For O. You write your letters the wrong way round, and the teacher has complained. I would only like to say that I can read them perfectly well.', 'A pencil with two points, so that it does not matter from which end one begins.'],
  gloam: ['mirror', 'A Glass Where It Is Still Evening', 'It is a little behind.', 'For O. I came home, and you were asleep, and it had been such a lovely evening. So I kept a piece of it. There is not much. It is mostly the end.', 'An evening, in a marmalade jar. Somebody is calling in the children. You close the lid quickly, so that there will be some left.'],
  orbit: ['watch', 'A Present With Legs', 'It does not like to be looked at.', 'For O. You said that you never get to win when we play tag, because I let you. This one will not let you.', 'A medal. "O.," it says. "She caught it herself."'],
  verdigris: ['watch', 'A Present in a Hurry', 'It is late for something.', 'For O. It has run away from me twice today, and I have to go to work now. Tell it that I will be back on Sunday.', 'A wooden dog, with one ear up. On the collar it says: SUNDAY.'],
  morrow: ['watch', 'A Present That Has Not Been Given Yet', 'It keeps going on ahead.', 'For O. I do not know how old you are when you find this one. I have always wondered. Would you write it down here, so that I know?', 'A pencil on a string, and an empty line. The line has been drawn with a ruler.'],
};
export const STRAY_MAPS = Object.keys(STRAY), TURNS = 20, strayId = (map) => `w:${map}`;
const LOOK = { lamp: ['vt_lamp0', 'Light', 'vt_lamp1'], magnet: ['vt_tin', 'Pull', 'vt_gift1'], mirror: ['vt_mirror', 'Look into', 'vt_mirror'], watch: ['vt_gift0', 'Catch', 'vt_gift1'] };
export const strayLook = (map) => LOOK[STRAY[map][0]];
const NO = { lamp: 'Oil, and a wick, and nothing to light it with. It would have to be a very particular light.', magnet: 'Tin, and very heavy. There is an O. on the lid. Nobody could get it out of there with their bare hands.', mirror: 'In the glass there is a present standing right behind you. You turn round. There is nothing behind you.', watch: 'It has jumped up and run away. Nobody could catch that, unless the time stood still.' };
const LAID = new Map();
export function straySpot(map, m, def) { // well away from the odd things, and the same place every day
  if (LAID.has(map)) return LAID.get(map); const odd = oddSpots(map, m, def), L = ['~', '~b', '~c'].flatMap((k) => oddSpots(map + k, m, def)), far = (q) => Math.min(...odd.map(([a, b]) => Math.hypot(a - q[0], b - q[1]))); L.sort((a, b) => far(b) - far(a)); LAID.set(map, L[0]); return L[0];
}
export function plantStray(z) { if (z.inst || !STRAY[z.map]) return; const q = straySpot(z.map, z.m, z.def); if (!q) return; const [s, use] = strayLook(z.map); z.add({ id: z.w.nextId(), k: 'g', st1: 1, s, x: q[0], y: q[1], use, stray: z.map, scale: 0.86 }); }
export function openStray(p, e, count) {
  if (p.dead || p.lock) return; const w = p.z.w, [k] = STRAY[e.stray], id = strayId(e.stray), H = Array.isArray(p.c.x2.hearts) ? p.c.x2.hearts : (p.c.x2.hearts = []), has = (p.c.x2.tools || []).includes(k), had = H.includes(id);
  const d = Math.hypot(p.x - e.x, p.y - e.y); if (d > (k === 'watch' && has && !had ? 5 : 2.8)) { p.tgt = null; p.intent = null; return void w.walk(p, findPath(p.z.m, p.x, p.y, e.x, e.y)); }
  w.halt(p); w.face(p, e); if (had) return void p.send({ t: 'stray', k: e.stray }); if (!has) { p.send({ t: 'stray', k: e.stray, no: 1, i: e.id }); return void p.note(NO[k], 'info'); }
  H.push(id); p.c.cr += 60 + p.c.level * 15; p.recompute(true); count(p, 'turns'); if (H.length >= TURNS) count(p, 'allTurns'); p.dirty = true; p.send({ t: 'stray', k: e.stray, i: e.id, new: 1, n: H.length });
}
void TOOLS;
