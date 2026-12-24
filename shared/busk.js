// Playing for other people: instruments, sheets written in the songbook's own letters, live keys, and the hat on the ground.
import { SONGS } from './score.js';
// `count` is handed over by systems.js, which cannot be imported from here without going round in a circle
let count = () => {}; export const useCount = (f) => { count = f; };

// name, voice in the band, price, how far it is shifted (semitones), can it play chords alone
export const INSTRUMENTS = {
  whistle: ['Tin Whistle', 'whistle', 0, 12, 0], guitar: ['Guitar', 'guitar', 1200, 0, 1], flute: ['Silver Flute', 'flute', 2400, 0, 0], marimba: ['Marimba', 'marimba', 3000, 0, 1], drums: ['Drum Kit', 'drums', 4000, 0, 0], upright: ['Upright Bass', 'upright', 4500, -24, 0], accordion: ['Accordion', 'accordion', 6000, 0, 1],
  harp: ['Harp', 'harp', 7500, 0, 1], musicbox: ['Music Box', 'musicbox', 9000, 12, 1], trumpet: ['Trumpet', 'trumpet', 12000, 0, 0], violin: ['Violin', 'violin', 16000, 0, 0], glass: ['Glass Bells', 'glass', 20000, 0, 1], piano: ['Piano on Wheels', 'piano', 28000, 0, 1], theremin: ['Theremin', 'theremin', 40000, 0, 0],
};
const has = (o, k) => typeof k === 'string' && Object.prototype.hasOwnProperty.call(o, k), clamp = (v, a, b) => Math.max(a, Math.min(b, v)), int = (v, a, b) => clamp(Math.floor(+v) || 0, a, b);
export const SHEET_MAX = 260, MODES = { bright: 'Bright', dark: 'Dark', dreamy: 'Dreamy' }, SCALE = { bright: [0, 2, 4, 5, 7, 9, 11], dark: [0, 2, 3, 5, 7, 8, 10], dreamy: [0, 2, 4, 6, 7, 9, 11] };
export const DRUM_KEYS = ['k', 's', 'h', 'o', 't', 'w', 'x', 'c', 'r', 'b', 'a'];
export const clean = (s) => String(s || '').replace(/[^a-gA-G1-7.\-|\s]/g, '').replace(/[\s|]+/g, (q) => (q.includes('|') ? '|' : ' ')).slice(0, SHEET_MAX);
export const barsOf = (s, per) => { const t = clean(s).replace(/[|\s]/g, ''), out = []; for (let i = 0; i < t.length; i += per) out.push(t.slice(i, i + per).padEnd(per, '.')); return out; };
const NOTES = 'abcdefg1234567ABCDEFG';
// which chord goes under a bar: the one that has most of its notes, and a small liking for the usual ones
export function chordsFor(bars) {
  const LIKE = [0.9, 0.2, 0, 0.8, 0.8, 0.5, -1]; let was = -1; return bars.map((b, i) => { let best = 0, top = -9; for (let c = 0; c < 7; c++) { let s = LIKE[c] + (c === was ? -0.5 : 0) + ((i === 0 || i === bars.length - 1) && c === 0 ? 1.5 : 0); for (let j = 0; j < b.length; j++) { const q = NOTES.indexOf(b[j]); if (q < 0) continue; let n = 1; while (b[j + n] === '-') n++; const r = ((q % 7) - c + 7) % 7; s += (r === 0 ? 1.1 : r === 2 || r === 4 ? 1 : r === 6 ? 0.1 : -0.8) * n * (j % 4 === 0 ? 1.4 : 1) * 0.5; } if (s > top) { top = s; best = c; } } was = best; return String(best + 1); }).join('');
}
// a song in the songbook's form, from a page of somebody's own
export function sheetSong(o) { const beats = o.w ? 3 : 4, bars = barsOf(o.s, beats * 2), mel = bars.join('|'), ch = chordsFor(bars); return { name: o.n || 'A tune of their own', bpm: o.b || 100, root: 60, sc: SCALE[o.m] || SCALE.bright, beats, form: bars.length < 8 ? 'AA' : 'A', lead: 'flute', lead2: 'violin', pad: 'strings', comp: 'guitar', style: o.w ? 'waltz' : 'arp', bass: 'round', drums: 'folk', A: { mel, ch }, B: { mel, ch } }; }
export const songOf = (g) => (g.id ? { ...SONGS[g.id], form: 'AABA' } : sheetSong(g.o));
export const lengthOf = (g) => { const S = songOf(g), n = (k) => S[k].mel.split('|').length; return [...S.form].reduce((a, k) => a + n(k), 0) * S.beats * (60 / S.bpm); };
export const sheetOf = (o) => ({ s: clean(o && o.s), b: int(o && o.b, 50, 180) || 100, w: o && o.w ? 1 : 0, m: has(MODES, o && o.m) ? o.m : 'bright', n: String((o && o.n) || '').replace(/[^\p{L}\p{N} '!?.,-]/gu, '').slice(0, 28) });

const state = (p) => (p.c.x2.mus = p.c.x2.mus || { own: ['whistle'], k: 'whistle', sh: null }), dist = (a, b) => Math.hypot(a.x - b.x, a.y - b.y), DAY = () => Math.floor(Date.now() / 864e5), TIPS_A_DAY = 80;
const pack = (p, now) => { const g = p.gig; return { t: 'gig', i: p.id, id: g.id, o: g.o, k: g.k, r: g.r, el: Math.round((now - g.at) * 1000), key: g.key }; };
let KEY = 1; const tellMus = (p) => p.send({ t: 'mus', ...state(p) });
export function stopGig(p, done) { const g = p.gig; if (!g) return; p.gig = null; p.z.near(p, { t: 'gig', i: p.id, off: 1, ok: done ? 1 : 0 }); }
function begin(p, what, r, n, now) { p.gig = null; p.w.halt(p); p.gig = { ...what, k: state(p).k, r, at: now, until: now + lengthOf(what) + 0.6, x: p.x, y: p.y, n, key: KEY++, next: now + 7, again: now + 4 }; p.z.near(p, pack(p, now)); }
// somebody listened: coins in the hat, hearts over heads, and tired feet that feel a little better
function hat(w, p, id, now, share) {
  const z = p.z, ears = [...z.players].filter((q) => q !== p && !q.gig && dist(p, q) < 11), folk = z.m.def.safe || z.m.def.kind === 'town' ? z.m.npcs.filter((n) => Math.hypot(n.x + 0.5 - p.x, n.y + 0.5 - p.y) < 9) : [];
  for (const q of [p, ...ears]) if (!q.dead && now - q.lastHit > 6) { q.hp = Math.min(q.hpMax, q.hp + q.hpMax * 0.03); q.sp = Math.min(q.D.spMax, q.sp + q.D.spMax * 0.05); q.meHp(); } if (!ears.length && !folk.length) return;
  const X = state(p); if (X.d !== DAY()) { X.d = DAY(); X.n = 0; X.last = {}; } const stale = (X.last[id] = (X.last[id] || 0) + 1); if (X.n >= TIPS_A_DAY) return; const n = Math.min(4, ears.length * 2 + folk.length * 0.6), cr = Math.round((5 + p.c.level * 1.5) * n * share * (p.c.line === 'minstrel' ? 1.5 : 1) / (1 + stale * 0.07)); if (cr < 1) return; X.n++; p.c.cr += cr; p.me(); count(p, 'tips'); z.near(p, { t: 'tip', i: p.id, n: cr });
}
export function tickGig(w, p, now) { // about once a second
  const g = p.gig; if (g) {
    if (p.dead || p.z.stage || dist(p, g) > 0.35 || p.path) return stopGig(p); if (now > g.until) { count(p, 'gigs'); if (g.n > 1) count(p, 'bands'); if (g.en) p.encored = { id: g.id, t: now }; if (!g.id) count(p, 'ownTunes'); return stopGig(p, true); }
    if (now > g.again) { g.again = now + 4; p.z.near(p, pack(p, now), false); } if (now > g.next) { g.next = now + 7; hat(w, p, g.id || 'own', now, g.n > 1 ? 1.25 : 1); }
  } else if (p.keysAt && now - p.keysAt < 3 && now > (p.liveNext || 0)) { p.liveNext = now + 7; if (p.keysSeen && p.keysSeen.size >= 4) hat(w, p, 'live', now, 1); p.keysSeen = new Set(); }
}
const ROLES = ['comp', 'lead2', 'bass', 'pad', 'comp'];
export const roleOf = (k, i) => (i < 0 ? (k === 'drums' ? 'drum' : k === 'upright' ? 'bass' : INSTRUMENTS[k][4] ? 'solo' : 'lead') : k === 'drums' ? 'drum' : k === 'upright' ? 'bass' : i === 0 ? 'lead' : ROLES[(i - 1) % ROLES.length]);
export const BUSK_OPS = {
  music(p, m) {
    const X = state(p), now = p.w.now; if (m.a === 'see') return tellMus(p);
    if (m.a === 'buy') { if (!has(INSTRUMENTS, m.k) || X.own.includes(m.k)) return; const I = INSTRUMENTS[m.k]; if (p.c.cr < I[2]) return p.note('Not enough credits.', 'warn'); p.c.cr -= I[2]; X.own.push(m.k); X.k = m.k; p.me(); p.note(`${I[0]}. It is yours.`, 'good'); return tellMus(p); }
    if (m.a === 'use') { if (X.own.includes(m.k)) { X.k = m.k; stopGig(p); tellMus(p); } return; }
    if (m.a === 'keep') { X.sh = sheetOf(m.o); return tellMus(p); } if (m.a === 'stop') return stopGig(p); if (p.dead || p.lock || p.z.stage) return;
    if (m.a === 'play' || m.a === 'band') {
      if (now - p.lastHit < 4) return p.note('Not in the middle of a fight.', 'info'); if (now - (p.gigAt || -9) < 1.5) return; p.gigAt = now; let what; if (has(SONGS, m.id) && m.id !== 'haven') what = { id: m.id, o: null, en: m.en && m.a === 'play' ? 1 : 0 }; else { const o = sheetOf(m.o); if (barsOf(o.s, 8).length < 2 || !/[a-gA-G1-7]/.test(o.s)) return p.note('Write at least two bars first.', 'info'); X.sh = o; what = { id: '', o }; }
      const team = m.a === 'band' && p.party ? [...p.z.players].filter((q) => q !== p && q.party === p.party && !q.dead && !q.lock && !q.path && now - q.lastHit > 4 && dist(p, q) < 12) : []; if (m.a === 'band' && !team.length) return p.note('A band needs party members, standing still, close by.', 'info');
      const all = [p, ...team]; all.forEach((q, i) => begin(q, what, roleOf(state(q).k, all.length > 1 ? i : -1), all.length, now)); return;
    }
    if (m.a === 'score') { // you count your own hits, so a good score is worth a round of drinks and no more
      const Q = p.encored; if (!Q || Q.id !== m.id || now - Q.t > 12) return; p.encored = null; const acc = int(m.n, 0, 100), best = (X.best = X.best || {}), old = best[Q.id] || 0, v = Math.min(100, acc) + (m.h ? 0.5 : 0); if (v > old) best[Q.id] = v; count(p, 'encores', Object.values(best).filter((q) => q >= 80).length, true); if (X.d !== DAY()) { X.d = DAY(); X.n = 0; X.last = {}; } const paid = (X.enc = X.enc && X.enc.d === DAY() ? X.enc : { d: DAY(), l: [] });
      if (acc >= 55 && !paid.l.includes(Q.id) && paid.l.length < 8) { paid.l.push(Q.id); const cr = Math.round((60 + p.c.level * 22) * (acc / 100) * (m.h ? 1.4 : 1)); p.c.cr += cr; p.gain(cr * 2.2, cr * 0.8); if (acc >= 95) p.give({ id: 'clover', n: 1 }); p.me(); p.bag(); p.note(`The audience throws ${cr} credits${acc >= 95 ? ' and a clover' : ''}.`, 'good'); p.z.near(p, { t: 'tip', i: p.id, n: cr }); } return tellMus(p);
    }
    if (m.a === 'live') { // [[milliseconds after the first, midi or drum number], ...]
      if (!Array.isArray(m.n) || !m.n.length || m.n.length > 16) return; if (p.gig) stopGig(p); const n = m.n.filter((q) => Array.isArray(q) && q.length === 2).map(([d, k]) => [int(d, 0, 600), int(k, 0, 108)]); if (!n.length) return; p.keysAt = now; (p.keysSeen ||= new Set()); for (const q of n) if (p.keysSeen.size < 12) p.keysSeen.add(q[1]); p.z.near(p, { t: 'keys', i: p.id, k: X.k, n }, false);
    }
  },
};
