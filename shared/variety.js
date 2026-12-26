// The Palace of Nearly: ten acts for one button. A cue is a small phrase: what is heard, on which beats, and on which beats somebody ought to do something about it.
// The bill for the evening is a row of cues; everything that has to do with time is worked out here, so that the server and the stage agree about how long it takes.
export const CUES = { // len in beats, snd: [[beat, sound]], hit: [beats]
  'sn.a': { len: 4, snd: [[0, 'ah'], [1, 'ah']], hit: [2] }, 'sn.b': { len: 2, snd: [[0, 'ah'], [0.5, 'ah']], hit: [1] }, 'sn.c': { len: 4, snd: [[0, 'ah'], [1, 'ah'], [2, 'ah']], hit: [3] },
  'pl.a': { len: 2, snd: [[0, 'toss']], hit: [1] }, 'pl.b': { len: 4, snd: [[0, 'high']], hit: [2] }, 'pl.c': { len: 2, snd: [[0, 'toss'], [0.5, 'toss']], hit: [1, 1.5] },
  'tb.a': { len: 8, snd: [[0, 'knock'], [1, 'knock'], [1.5, 'knock'], [2, 'knock'], [3, 'knock']], hit: [5, 6] }, 'tb.b': { len: 4, snd: [[0, 'knock'], [1, 'knock']], hit: [2, 3] },
  'ge.a': { len: 8, snd: [[0, 'honk'], [1, 'honk'], [2, 'honk']], hit: [4, 5, 6] }, 'ge.b': { len: 8, snd: [[0, 'honk'], [0.5, 'honk'], [1, 'honk'], [2, 'honk']], hit: [4, 4.5, 5, 6] }, 'ge.c': { len: 8, snd: [[0, 'honk'], [1.5, 'honk'], [2, 'honk']], hit: [4, 5.5, 6] }, 'ge.d': { len: 8, snd: [[0, 'honk'], [2, 'honk'], [2.5, 'honk'], [3, 'honk']], hit: [4, 6, 6.5, 7] },
  'sw.a': { len: 3, snd: [[0, 'creak']], hit: [2] }, 'sw.b': { len: 3, snd: [[0, 'nono']], hit: [] }, 'sw.c': { len: 3, snd: [[0, 'more']], hit: [1, 2] },
  'fr.a': { len: 4, snd: [[0, 'boot'], [1, 'boot'], [2, 'boot'], [3, 'boot']], hit: [0.5, 1.5, 2.5, 3.5] }, 'fr.b': { len: 4, snd: [[0, 'turn'], [0.5, 'turn'], [1, 'turn']], hit: [2, 3] }, 'fr.c': { len: 4, snd: [[0, 'splash']], hit: [] },
  'ro.a': { len: 4, snd: [[0, 'tick'], [1, 'tick'], [2, 'tick']], hit: [3] }, 'ro.b': { len: 4, snd: [[0, 'tick'], [1, 'tick']], hit: [3] }, 'ro.c': { len: 4, snd: [[0, 'tick']], hit: [3] }, 'ro.d': { len: 2, snd: [[0, 'tick'], [0.5, 'tick'], [1, 'tick']], hit: [1.5] },
  'st.a': { len: 2, snd: [[0, 'drum'], [1 / 3, 'drum'], [2 / 3, 'drum']], hit: [1, 4 / 3, 5 / 3] }, 'st.b': { len: 2, snd: [[0, 'drum'], [2 / 3, 'drum']], hit: [1, 5 / 3] }, 'st.c': { len: 2, snd: [[0, 'hup']], hit: [1] },
  'ty.a': { len: 4, snd: [[0, 'type'], [0.5, 'type'], [1, 'type']], hit: [2, 2.5, 3] }, 'ty.b': { len: 4, snd: [[0, 'type'], [0.75, 'type'], [1.5, 'type']], hit: [2, 2.75, 3.5] }, 'ty.c': { len: 2, snd: [[0, 'ding']], hit: [1] }, 'ty.d': { len: 4, snd: [[0, 'type'], [1, 'type'], [1.5, 'type']], hit: [2, 3, 3.5] },
};
const rep = (s) => s.split(' ').filter(Boolean).flatMap((q) => { const [k, n] = q.split('*'); return Array(+n || 1).fill(k); });
export const ACTS = [
  { id: 'sn', name: 'The Sneezing Family', bpm: 108, how: '"Ah... ah..." and then YOU sneeze. When they are in a hurry, so are you.', learn: 'a b c', bill: 'a*3 b*2 a b*2 a c a c b*4 a c b*2 c b*2 a b*4 c a' },
  { id: 'pl', name: 'Mrs. Ploom and Her Plates', bpm: 114, how: 'She throws, you catch: one beat later. If it whistles it is a high one, and then you wait two.', learn: 'a b c', bill: 'a*4 b*2 a*2 b a*2 b c*2 a*2 c b a c a c b*2 c*2 a b c*3 a b' },
  { id: 'tb', name: 'Not Today, Thank You', bpm: 132, how: 'He goes knock, knock-a-knock, knock... and everybody in the whole world knows what comes after that. Two knocks: two knocks back, at once.', learn: 'a b', bill: 'a b*2 a b*2 a*2 b*4 a b*2 a b a b*3' },
  { id: 'ge', name: 'Conversation with a Goose', bpm: 124, how: 'The goose says something. Wait until it has finished. Then you say exactly the same.', learn: 'a b', bill: 'a b a c b c d b c d a d c b' },
  { id: 'sw', name: 'Pushing Grandmother', bpm: 150, waltz: 1, how: 'One, two, PUSH. If she says "not now", you do not push. If she shouts "HIGHER!", you push twice.', learn: 'a b c', bill: 'a*6 b a*3 c a*2 b a c a b*2 a c*2 a*2 b c a b c a*3 c b a c*2 a b a*2 c*2' },
  { id: 'fr', name: 'The Damp Philharmonic', bpm: 118, how: 'They put their boots down ON the beat. You croak in between. "Tu-tu-TURN" and you are on the beat, twice. If somebody falls in, keep quiet.', learn: 'a b c', bill: 'a*3 b a*2 b a c a b*2 a c b a*2 b c a b a b*2 c a*2' },
  { id: 'ro', name: 'Three, Two...', bpm: 112, how: 'The rocket goes off on FOUR. The one who is counting gets quieter and quieter. The rocket does not mind.', learn: 'a b c d', bill: 'a*3 b*2 a b*2 c*2 d*2 a c b c d*2 b d*2 c d*4 c*2' },
  { id: 'st', name: 'The Strong Lady\'s Assistant', bpm: 96, how: 'Three quick ones on the drum: three quick ones back. Two that limp: two that limp back. "HUP!" is one.', learn: 'a b c', bill: 'a*2 c*2 a*2 b*2 a b a b c a*2 c b*3 a c b a c*2 a b a*2 b c a b*2' },
  { id: 'ty', name: 'A Letter to the Management', bpm: 126, how: 'She writes, you copy, directly after. At the end of the line the bell rings, and then you push it back: one beat later.', learn: 'a b c d', bill: 'a*2 c*2 b*2 c a b c*2 d*2 c a d b c*2 b d c*2 a b d c*2 d b' },
  { id: 'all', name: 'Everybody at Once', bpm: 122, how: 'All of them have come out on the stage at the same time. Nobody wants to leave.', learn: '', bill: 'sn.a*2 sn.b*2 pl.a*2 pl.b pl.c*2 tb.a tb.b*2 ge.a ge.b ro.a ro.b ro.d*2 ty.a ty.c*2 ty.b fr.a*2 fr.b st.a*2 st.b*2 st.c*2 sn.b*2 sn.c pl.c*2 ro.c ty.d ty.c*2 ge.c tb.a sn.a st.a st.c ro.d*2 fr.a fr.b sn.b*2 tb.a' },
];
export const ALL = ACTS.length, LEAD = 4; // four beats of counting in
const full = (a, s) => rep(s).map((q) => (q.includes('.') ? q : `${a.id}.${q}`));
/** One evening: a row of { q: cue, t: seconds, b: seconds a beat }, and how long it is. */
export function billOf(n, practice) { const a = ACTS[n], b = 60 / a.bpm; let t = (a.waltz ? 6 : LEAD) * b; const segs = (practice ? full(a, a.learn).flatMap((q) => [q, q]) : full(a, a.bill)).map((q) => { const s = { q, t, b }; t += CUES[q].len * b; return s; }); return { segs, end: t + 2 * b, bpm: a.bpm, waltz: !!a.waltz }; }
/** The encore: a cue at a time, faster and faster. Everybody works out the same one from the same seed. */
export const MIX = Object.keys(CUES).filter((k) => !k.startsWith('sw') && k !== 'fr.c');
export function encore(seed) { let r = seed >>> 0, i = 0, t = (LEAD * 60) / 104, last = ''; const R = (n) => { r = (Math.imul(r, 1664525) + 1013904223) >>> 0; return Math.floor((r / 2 ** 32) * n); }, easy = MIX.filter((k) => /^(sn|pl|tb|ro\.a|ty\.c|st\.c|ge\.a)/.test(k)); return () => { const L = i < 8 ? easy : MIX; let q; do q = L[R(L.length)]; while (q === last); last = q; const b = 60 / Math.min(190, 104 + i * 1.6), s = { q, t, b, i }; t += CUES[q].len * b; i++; return s; }; }
export const encoreTime = (seed, n) => { const f = encore(seed); let s = f(); for (let i = 1; i < n; i++) s = f(); return s.t; };
export const hitsOf = (segs) => segs.flatMap((s) => CUES[s.q].hit.map((h) => s.t + h * s.b));
export const GOOD = 0.065, NEAR = 0.135, KIND = 1.7;
/** How well it went: q = [on the beat, near enough, missed, pressed for no reason]. */
export const scoreOf = ([a, b, m, x]) => { const n = a + b + m; return n ? Math.max(0, (a + b * 0.7 - x * 0.35) / n) : 0; };
export const starsOf = (v) => (v >= 0.9 ? 3 : v >= 0.74 ? 2 : v >= 0.5 ? 1 : 0);
/** Listens to one bill: `press(t)` says what became of it, `pass(t)` says what has been missed. */
export class Ear {
  constructor(kind) { this.k = kind ? KIND : 1; this.w = []; this.q = [0, 0, 0, 0]; }
  add(s) { CUES[s.q].hit.forEach((h, i) => this.w.push({ t: s.t + h * s.b, s, i, n: NEAR * this.k < s.b * 0.29 ? NEAR * this.k : Math.max(0.07, s.b * 0.29) })); }
  press(t) { const o = this.w.filter((v) => Math.abs(v.t - t) <= v.n).sort((a, b) => Math.abs(a.t - t) - Math.abs(b.t - t))[0]; if (!o) { this.q[3]++; return { r: 'stray' }; } this.w.splice(this.w.indexOf(o), 1); const d = t - o.t, ok = Math.abs(d) <= GOOD * this.k; this.q[ok ? 0 : 1]++; return { r: ok ? 'good' : 'near', d, o }; }
  pass(t) { const L = this.w.filter((v) => v.t + v.n < t); if (L.length) { this.w = this.w.filter((v) => !L.includes(v)); this.q[2] += L.length; } return L; }
}
export const today = () => Math.floor(Date.now() / 864e5);
export const fresh = () => ({ n: 0, s: [], best: 0, d: 0 });
export function cleanHall(c) { const x = c.x2 && c.x2.mh; if (!x) return; const N = (v, m) => Math.max(0, Math.min(m, Math.floor(Number(v)) || 0)), n = N(x.n, ALL); c.x2.mh = { n, s: Array.from({ length: n }, (_, i) => N((Array.isArray(x.s) ? x.s : [])[i], 3)), best: N(x.best, 1e4), d: N(x.d, 1e6) }; }
