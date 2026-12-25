// Upper Street against Lower Street, with snowballs: who plays and how, the matches, and the three ways to throw. The play itself is in tales/snow.js.
const int = (v, a, b) => (Number.isFinite(+v) ? Math.max(a, Math.min(b, Math.floor(+v))) : a);
export const FIELD = [8, 5]; // from the middle: along the street, and across it
// how much snow it takes, how long until the next, how long the arm goes back, tiles a second (or seconds, for the one that goes over things), how wide it lands, and what it does to a wall
export const THROWS = { throw: { n: 'Throw', cost: 1, cd: 0.5, wind: 0.12, v: 11, r: 0.8, arc: 16, wall: 1 }, lob: { n: 'Over the wall', cost: 1, cd: 0.9, wind: 0.25, t: 1.2, r: 0.95, arc: 110, wall: 0 }, big: { n: 'The big one', cost: 3, cd: 1.1, wind: 0.75, v: 7.5, r: 1.6, arc: 24, wall: 4 } };
export const WARM = 3, THIN = 2, AMMO = 5, PACK = 0.42, BENCH = 6, REACH = 9.5;
// sprite, name, speed, seconds between throws, how far off, dodges, over the wall, big ones, how far forward, and what is special
const F = (s, n, v, cd, err, dodge, lob, big, brave, w, q = {}) => ({ s, n, v, cd, err, dodge, lob, big, brave, w, ...q });
export const FOLK = {
  ida: F('kid', 'Ida', 3.1, 1.7, 0.8, 0.5, 0.25, 0, 0.6, 'Lives at number four, and has opinions about it.'),
  tage: F('kid3', 'Tage', 2.9, 1.9, 0.85, 0.4, 0.35, 0.05, 0.4, 'Has been building snowballs since October.'),
  ned: F('kid2', 'Ned', 3.7, 1.5, 1.05, 0.75, 0.1, 0, 0.9, 'Cannot stand still. Cannot aim, either.'),
  klas: F('postmaster', 'Klas from the Post Office', 2.2, 1.9, 0.45, 0.3, 1, 0, 0.2, 'Only throws over walls. He delivers.'),
  odo: F('chef', 'Baker Odo', 2.2, 1.6, 0.4, 0.25, 0.4, 0, 0.3, 'Throws buns. Fresh ones. Whoever is hit gets warmer, so he aims at his friends.', { bun: 1 }),
  agda: F('hb_aunt', 'Agda Holm', 1.7, 2, 0.6, 0.1, 0.3, 0.05, 0.5, 'It takes four to get her to the bench. She has been colder than this.', { warm: 4 }),
  tott: F('hb_count', 'Miss Tott', 2.3, 1.7, 1, 0.4, 0.3, 0, 0.4, 'One, two, THREE. The third one always lands.', { third: 1 }),
  reed: F('hb_water', 'Mr. Reed', 2.2, 2.1, 0.7, 0.35, 0.35, 0, 0.3, 'Waters the walls. In this weather, that makes them ice.', { ice: 1 }),
  pia: F('toymaker', 'Toymaker Pia', 2.4, 2.2, 0.7, 0.45, 0.3, 0, 0.3, 'When a wall comes down, she puts up another.', { mend: 1 }),
  borun: F('smith', 'Smith Borun', 1.9, 2.7, 0.55, 0.15, 0, 1, 0.6, 'Only throws big ones. He says that the small ones get lost in his hands.'),
  gran: F('fk_elder', 'Granny Aase', 1.1, 2.7, 0.08, 0, 0.45, 0, 0.1, 'Has never missed. Has never hurried, either.', { lead: 1 }),
  judge: F('magistrate', 'Magistrate Oakhart', 2.1, 1.9, 0.6, 0.3, 0.3, 0.1, 0.5, 'The first hit does not count. He has made a ruling about it.', { rule: 1 }),
  sigrun: F('warmaster', 'Warmaster Sigrun', 2.9, 1.25, 0.35, 0.6, 0.35, 0.2, 0.8, 'Has done this for a living.'),
  edvin: F('sb_edvin', 'Edvin of Upper Street', 2.9, 1.2, 0.3, 0.65, 0.4, 0.15, 0.7, 'Captain of Upper Street for nineteen winters.'),
  sixten: F('kid3', 'Sixten', 2.9, 2, 0.95, 0.35, 0.2, 0, 0.5, 'Ned has told him what to do.'),
  nils: F('kid2', 'Nils', 3.3, 1.7, 0.85, 0.55, 0.25, 0.05, 0.7, 'Moved to Upper Street last week, and takes it very seriously.'),
  porter: F('fk_porter', 'The Porter', 2.1, 2.1, 0.7, 0.2, 0.3, 0.3, 0.4, 'Is really only here to carry things.'),
  halla: F('sb_halla', 'Halla of Lower Street', 2.8, 1.3, 0.35, 0.6, 0.4, 0.15, 0.6, 'Captain of Lower Street for nineteen winters.'),
};
export const START = ['ida', 'tage'];
export const MATCHES = [
  { n: 'The Corner', who: ['ned', 'sixten'], to: 5, sec: 120, join: 'ned', say: 'It is only the children today. Do not let that fool you. The last grown man who said "it is only the children" is still finding snow in his ears.' },
  { n: 'The Post Office', who: ['klas', 'nils', 'sixten'], to: 6, sec: 130, join: 'klas', say: 'That is Klas. He never comes out from behind his wall, and he does not have to. When a shadow lands on you, move your feet. Then you send it back the same way.' },
  { n: 'The Bakery Yard', who: ['odo', 'porter', 'sixten'], to: 7, sec: 130, join: 'odo', say: 'The baker is throwing buns again. Do not laugh, it works. As long as he is on his feet, the others never get cold. So who goes to the bench first? There you are.' },
  { n: 'By Lamplight', who: ['agda', 'tott', 'reed'], to: 7, sec: 150, tw: 'night', join: 'agda', say: 'The night shift from the museum. They are used to seeing in the dark, and we are not. Mr. Reed has watered the walls. It takes the big ones to get through ice.' },
  { n: 'The Thaw', who: ['pia', 'tott', 'nils'], to: 8, sec: 150, tw: 'thaw', join: 'pia', say: 'It is thawing. Nothing stays standing today, and the walls melt while you look at them. So: feet!' },
  { n: 'The Blizzard', who: ['gran', 'reed', 'porter'], to: 8, sec: 150, tw: 'wind', join: 'gran', say: 'The wind takes everything you throw, and Granny Aase knows exactly how far. Watch the little arrow. And do not stand still in front of her. NEVER stand still in front of her.' },
  { n: 'The Runaway', who: ['borun', 'sigrun', 'porter'], to: 9, sec: 160, tw: 'roll', join: 'borun', say: 'Somebody up the hill has started a snowball, and now it cannot stop. It comes down the middle every now and then, and it does not mind who lives in which street.' },
  { n: 'The Last Winter', who: ['edvin', 'sigrun', 'gran', 'judge'], to: 10, sec: 200, tw: 'last', join: 'judge', say: 'This is it. Nineteen winters, nine to us and nine to them. The Magistrate has said that if it is not settled today, he will settle it in WRITING. I am coming with you.' },
];
export const TWIST = { night: 'It is dark', thaw: 'The walls are melting', wind: 'The wind takes what you throw', roll: 'Something is rolling down the hill', last: 'Everything at once' };
export const bits3 = (v) => (v & 1) + ((v >> 1) & 1) + ((v >> 2) & 1), starsOf = (r) => ((r && r.s) || []).reduce((a, v) => a + bits3(v), 0), openTo = (r) => { let i = 0; while (i < MATCHES.length && ((r && r.s) || [])[i] & 1) i++; return i; };
export const friends = (r) => [...START, ...MATCHES.filter((_, i) => ((r && r.s) || [])[i] & 1).map((M) => M.join)];
export const snowOf = (c) => (c.x2.sn = c.x2.sn || { s: [], n: 0, team: [] });
// who comes along: those that you have picked, and then whoever is left. Nobody plays against themselves
export const teamOf = (r, n, M = null) => { const L = friends(r).filter((k) => !M || !M.who.includes(k)), T = [...new Set(((r && r.team) || []).filter((k) => L.includes(k)))]; return [...T, ...[...L].reverse().filter((k) => !T.includes(k))].slice(0, n); };
export function cleanSnow(c) { const r = c.x2.sn; if (r === undefined) return; if (!r || typeof r !== 'object' || Array.isArray(r)) { delete c.x2.sn; return; } c.x2.sn = { s: (Array.isArray(r.s) ? r.s : []).slice(0, MATCHES.length).map((v) => int(v, 0, 7)), n: int(r.n, 0, 1e9), team: [...new Set(Array.isArray(r.team) ? r.team : [])].filter((k) => typeof k === 'string' && Object.hasOwn(FOLK, k)).slice(0, 3), ...(r.d ? { d: int(r.d, 0, 1e6), k: int(r.k, 0, 99) } : {}) }; }
export const SNOW_OPS = {
  sn(p, m) {
    const S = p.z && p.z.stage, V = S && S.sn; if (m.a === 'team') { if (S || typeof m.k !== 'string') return; const r = snowOf(p.c); if (!friends(r).includes(m.k)) return; r.team = r.team.includes(m.k) ? r.team.filter((k) => k !== m.k) : [m.k, ...r.team].slice(0, 3); p.dirty = true; return; }
    if (V && typeof m.a === 'string' && Object.hasOwn(THROWS, m.a)) V.play(p, m.a, Number.isFinite(m.i) ? m.i : 0);
  },
};
