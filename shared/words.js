// The Word Shop: a hero may write spells of their own. A spell is a sentence: what it does, what it is made of, and the words that somebody hangs on it.
// The whole sentence is kept in its name (own.<shape>.<element>.<word>-<word>), so that whoever sees the name knows the spell. Nothing here knows about anybody else's files.
export const OPENS = 12;
export const SHAPES = {
  dart: { n: 'Dart', what: 'Flies at one enemy', say: 'You over there! Kindly receive', ic: 'spiritdart', d: { type: 'hit', aim: 'enemy', range: 7, cd: 4, mult: [2, 0.42], proj: true }, v: 'orb burst' },
  spout: { n: 'Commotion', what: 'Goes off all around you', say: 'Everybody round me is about to have', ic: 'sweep', d: { type: 'hit', aim: 'self', cd: 5.5, mult: [1.5, 0.32], aoe: 2.5 }, v: 'rune! boom! ring2!' },
  rain: { n: 'Downpour', what: 'Falls on a spot', say: 'Out of a clear sky, if it is no trouble,', ic: 'skyfall', d: { type: 'hit', aim: 'ground', range: 7, cast: 0.8, cd: 6.5, mult: [2.1, 0.46], aoe: 2.4 }, v: 'fall boom' },
  pool: { n: 'Puddle', what: 'Stays on the ground, and hurts whoever stands in it', say: 'I shall just put down', ic: 'goodsoup', d: { type: 'field', aim: 'ground', range: 7, cd: 9, mult: [0.36, 0.08], r: 2.3, dur: [4.5, 0.25], tick: 0.5 }, v: 'rise ring' },
  coat: { n: 'Overcoat', what: 'Walks with you, and hurts whoever comes near', say: 'I believe that I shall put on', ic: 'stormeye', d: { type: 'field', aim: 'self', cd: 12, mult: [0.34, 0.075], r: 1.9, dur: [6, 0.3], tick: 0.6, follow: true }, v: 'rise spin' },
  line: { n: 'Ruler', what: 'Goes straight through everybody in a line', say: 'In a straight line, please:', ic: 'faultline', d: { type: 'hit', aim: 'enemy', range: 7, cd: 5.5, mult: [1.6, 0.35], pierce: true }, v: 'rail line' },
  gossip: { n: 'Rumour', what: 'Jumps from one enemy to the next', say: 'Pass it on:', ic: 'passingspark', d: { type: 'hit', aim: 'enemy', range: 7, cd: 5.5, mult: [1.45, 0.3], chain: [3, 0.25] }, v: 'chain' },
  step: { n: 'Entrance', what: 'You are suddenly over there, and it is felt', say: 'I would rather be over there, with', ic: 'icestep', d: { type: 'dash', aim: 'ground', range: 7, cd: 9, mult: [1.4, 0.3], aoe: 1.9, blink: true }, v: 'boom ring2' },
  mend: { n: 'Soup', what: 'Heals you, or a friend', say: 'There, there. Have', ic: 'mend', heals: 1, d: { type: 'heal', aim: 'ally', range: 8, cast: 0.6, cd: 7, mult: [0.8, 0.2], pct: [0.09, 0.012] }, v: 'beam rise petals' },
};
// one word for the name, one for the sentence, and what the element likes to do to people
export const STUFF = {
  neutral: { n: 'Plain', say: '', ink: 0, lv: 1, st: ['slow', 0.4, 3] }, fire: { n: 'Hot', say: 'hot', ink: 1, lv: 1, st: ['burn', 0.4, 5] }, frost: { n: 'Cold', say: 'cold', ink: 1, lv: 1, st: ['freeze', 0.2, 1.8] },
  volt: { n: 'Crackling', say: 'crackling', ink: 1, lv: 1, st: ['stun', 0.18, 1.2] }, terra: { n: 'Muddy', say: 'muddy', ink: 1, lv: 1, st: ['root', 0.3, 2.2] }, light: { n: 'Bright', say: 'bright', ink: 1, lv: 24, st: ['blind', 0.35, 4] }, void: { n: 'Dark', say: 'dark', ink: 1, lv: 24, st: ['silence', 0.35, 3] },
};
const hits = (d) => d.type === 'hit' || d.type === 'field' || d.type === 'dash', round = (d) => !!(d.aoe || d.r), up = (d, k) => { if (d.mult) d.mult = d.mult.map((v) => v * k); if (d.pct) d.pct = d.pct.map((v) => v * k); };
// n: in the name. s: in the sentence. i: ink (less than nothing: it gives ink back). w: what it does. ok: on which shapes. f: how. u: how it is found (counter, how many, a hint)
export const WORDS = {
  very: { n: 'Very', s: 'very', i: 2, w: '25% stronger', f: (d) => up(d, 1.25) },
  big: { n: 'Enormous', s: 'enormous', i: 2, w: '35% wider', ok: round, f: (d) => { if (d.aoe) d.aoe *= 1.35; if (d.r) d.r *= 1.35; } },
  soon: { n: 'Prompt', s: 'at once', i: 2, w: 'No casting, and ready again 20% sooner', f: (d) => { d.cast = 0; d.cd *= 0.8; } },
  far: { n: 'Distant', s: 'from here', i: 1, w: 'Reaches 3 further', ok: (d) => !!d.range, f: (d) => { d.range += 3; } },
  rude: { n: 'Rude', s: 'and rudely', i: 1, w: 'Pushes them away', ok: (d) => d.type === 'hit', not: ['here'], f: (d) => { d.kb = 1.6; } },
  here: { n: 'Clingy', s: 'and come here', i: 1, w: 'Pulls them in', ok: (d) => d.type === 'field' || (d.type === 'hit' && round(d)), not: ['rude'], f: (d) => { if (d.type === 'field') d.pull = 1.2; else d.kb = -1.6; } },
  stay: { n: 'Clinging', s: 'and may it stay on you', i: 2, w: 'Does what the element does: burns, freezes, roots...', ok: hits, not: ['hush', 'nap'], f: (d, e) => { const [k, c, t] = STUFF[e].st; d.status = [k, [d.tick ? c / 4 : c, 0.01], t]; }, u: ['kills', 50, 'Defeat 50 monsters'] },
  twice: { n: 'Double', s: 'twice', i: 2, w: 'Hits twice, 60% each time', ok: (d) => d.type === 'hit' && !d.proj, f: (d) => { d.hits = 2; up(d, 0.6); }, u: ['elites', 3, 'Defeat 3 champions'] },
  hungry: { n: 'Hungry', s: 'with a good appetite', i: 3, w: '10% of what it does comes back as health', ok: hits, f: (d) => { d.drain = [10, 0]; }, u: ['mine', 10, 'Dig out 10 lumps of ore. It makes one hungry'] },
  sharp: { n: 'Pointed', s: 'if I may be frank', i: 2, w: '25% more critical hits', ok: hits, f: (d) => { d.crit = 25; }, u: ['wrote', 1, 'Write a letter to somebody'] },
  end: { n: 'Final', s: 'and that is my last word', i: 2, w: 'Up to 50% more on those who are almost done', ok: hits, f: (d) => { d.execute = 0.32; }, u: ['bosses', 3, 'Defeat 3 bosses'] },
  linger: { n: 'Lingering', s: 'and by the way', i: 2, w: 'Stays 50% longer', ok: (d) => !!d.dur, f: (d) => { d.dur = d.dur.map((v) => v * 1.5); }, u: ['fish', 10, 'Catch 10 fish, and wait for every one of them'] },
  hush: { n: 'Hushed', s: 'and hush', i: 2, w: '35% chance to silence', ok: hits, not: ['stay', 'nap'], f: (d) => { d.status = ['silence', [d.tick ? 0.09 : 0.35, 0.01], 3]; }, u: ['pages', 3, 'Find 3 torn pages out in the world'] },
  nap: { n: 'Drowsy', s: 'and good night', i: 3, w: '22% chance to put to sleep', ok: (d) => d.type === 'hit' || d.type === 'dash', not: ['stay', 'hush'], f: (d) => { d.status = ['sleep', [0.22, 0.01], 3]; }, u: ['mhActs', 1, 'Appear at the Palace of Nearly'] },
  both: { n: 'Generous', s: 'for all of you', i: 3, w: 'For your whole party, 70% each', ok: (d) => d.type === 'heal', f: (d) => { d.aim = 'party'; delete d.range; up(d, 0.7); }, u: ['kitServed', 5, 'Serve 5 guests in the night kitchen'] },
  still: { n: 'Patient', s: 'when it suits you', i: 1, w: '30% stronger if you have stood still for a moment', ok: hits, f: (d) => { d.still = 30; }, u: ['sfShots', 3, 'Take 3 pictures for Cordelia Quist'] },
  friend: { n: 'Remote', s: 'you know who you are', i: 1, w: 'Up to 35% stronger from a long way off', ok: (d) => d.type === 'hit' && d.aim === 'enemy', f: (d) => { d.far = 35; }, u: ['petwin', 1, 'Win in the pet league'] },
  but: { n: 'Contrary', s: 'BUT', i: 1, w: '40% stronger on those who are frozen, burning, stunned or poisoned', ok: hits, f: (d) => { d.bonus = [['freeze', 'burn', 'stun', 'poison'], 40]; }, u: ['arFoes', 1, 'Win a discussion at the Argument Club'] },
  not: { n: 'Not', s: 'NOT', i: 3, w: 'They do NOT move: 30% chance to stun for 2 seconds. And it is 15% stronger', ok: hits, not: ['stay', 'hush', 'nap'], f: (d) => { d.status = ['stun', [d.tick ? 0.06 : 0.3, 0.01], 2]; up(d, 1.15); }, t: 'onlynot' },
  // ---- words that make it worse. They cost nothing. They give ink back
  slow: { n: 'Ceremonious', s: 'with all due respect', i: -2, w: 'Takes a second and a half longer to say', bad: 1, not: ['soon'], f: (d) => { d.cast = (d.cast || 0) + 1.5; } },
  rare: { n: 'Occasional', s: 'on special occasions', i: -2, w: 'Ready again 60% later', bad: 1, not: ['soon'], f: (d) => { d.cd *= 1.6; } },
  dear: { n: 'Costly', s: 'and it hurts me more than it hurts you', i: -2, w: 'Costs you 7% of your health', bad: 1, ok: hits, f: (d) => { d.hpc = 7; } },
  posh: { n: 'Extravagant', s: 'at great expense', i: -1, w: 'Costs twice as much SP', bad: 1, f: (d) => { d.sp = d.sp.map((v) => v * 2); } },
  tiny: { n: 'Tiny', s: 'only a small one', i: -2, w: '35% narrower', bad: 1, ok: round, not: ['big'], f: (d) => { if (d.aoe) d.aoe *= 0.65; if (d.r) d.r *= 0.65; } },
  near: { n: 'Shy', s: 'in a small voice', i: -1, w: 'Only reaches half as far', bad: 1, ok: (d) => !!d.range, not: ['far', 'both'], f: (d) => { d.range *= 0.5; } },
  sorry: { n: 'Apologetic', s: 'sorry', i: -2, w: '22% weaker', bad: 1, not: ['very'], f: (d) => up(d, 0.78), u: ['deaths', 1, 'Be defeated once. It happens to everybody'] },
};
export const MOST = 6, WORD_IDS = Object.keys(WORDS);
export const readSpell = (id) => { if (typeof id !== 'string' || id.length > 90) return null; const q = id.split('.'); if (q.length !== 4 || q[0] !== 'own' || !Object.hasOwn(SHAPES, q[1]) || !Object.hasOwn(STUFF, q[2])) return null; const L = q[3] ? q[3].split('-') : [], S = SHAPES[q[1]]; if (L.length > MOST || new Set(L).size !== L.length) return null; for (const w of L) { const W = Object.hasOwn(WORDS, w) && WORDS[w]; if (!W || (W.ok && !W.ok(S.d)) || (W.not && W.not.some((x) => L.includes(x))) || L.some((x) => WORDS[x] && WORDS[x].not && WORDS[x].not.includes(w))) return null; } return { s: q[1], e: q[2], w: L }; };
// words are always kept in the same order, so that the same spell always has the same name
export const spellId = ({ s, e, w }) => `own.${s}.${e}.${WORD_IDS.filter((k) => w.includes(k)).join('-')}`;
export const inkOfSpell = ({ e, w }) => STUFF[e].ink + w.reduce((a, k) => a + WORDS[k].i, 0);
export const inkAt = (l) => (l < OPENS ? 0 : 3 + Math.floor((l - OPENS) / 8)), pagesAt = (l) => (l < OPENS ? 0 : l < 35 ? 1 : l < 60 ? 2 : 3);
export const sentence = ({ s, e, w }) => { const big = w.includes('big') ? 'enormous' : '', a = STUFF[e].say, v = w.includes('very') ? 'very ' : '', what = big && a ? `${v}${big} and ${a}` : big || a ? `${v}${big || a}` : v ? 'very much' : '', rest = w.filter((k) => !['very', 'big'].includes(k)).map((k) => WORDS[k].s); return `${SHAPES[s].say} something${what ? ` ${what}` : ''}${rest.length ? `, ${rest.join(', ')}` : ''}!`; };
const title = ({ s, e, w }) => { const L = [...w].sort((a, b) => Math.abs(WORDS[b].i) - Math.abs(WORDS[a].i) || WORD_IDS.indexOf(b) - WORD_IDS.indexOf(a)).slice(0, 2).map((k) => WORDS[k].n), a = L.includes('Very') ? ['Very', ...L.filter((x) => x !== 'Very')].join(' ') : L.join(', '); return `${a}${a ? ' ' : ''}${e === 'neutral' && a && a !== 'Very' ? '' : `${STUFF[e].n} `}${SHAPES[s].n}`; };
const cooked = new Map(), tidy = (v) => (Array.isArray(v) ? v.map(tidy) : typeof v === 'number' ? +v.toFixed(3) : v);
export function spellOf(id) {
  if (cooked.has(id)) return cooked.get(id); const q = readSpell(id); if (!q || spellId(q) !== id) return undefined; if (cooked.size > 400) cooked.clear();
  const S = SHAPES[q.s], d = { sp: [9, 5], ...structuredClone(S.d) }; for (const k of q.w) WORDS[k].f(d, q.e); const ink = q.w.reduce((a, k) => a + Math.max(0, WORDS[k].i), 0); d.sp = d.sp.map((v) => v * (1 + ink * 0.05)); for (const k in d) d[k] = tidy(d[k]); if (S.heals && q.e !== 'neutral') up(d, 1.08);
  const c = S.heals ? 'heal' : q.e === 'neutral' ? 'cyan' : q.e, s = { ...d, id, own: 1, name: title(q), line: 'own', tier: 1, br: 0, req: {}, max: 5, dmg: 'any', ...(q.e === 'neutral' || S.heals ? {} : { el: q.e }), v: S.v.split(' ').map((w) => `${w}:${c}`).join(' '), desc: `"${sentence(q)}"` };
  cooked.set(id, s); return s;
}
export const knows = (c, k) => { const W = WORDS[k], x = c.x2 || {}; return !!W && (W.t ? !!(x.tale && x.tale[W.t] && Object.keys(x.tale[W.t]).length) : !W.u || ((x.cnt || {})[W.u[0]] || 0) >= W.u[1]); };
export const mayWrite = (c, id) => { const q = readSpell(id); return !!q && spellId(q) === id && c.level >= STUFF[q.e].lv && inkOfSpell(q) <= inkAt(c.level) && q.w.every((k) => knows(c, k)); };
export const owns = (c, id) => typeof id === 'string' && id.startsWith('own.') && !!(c.x2 && c.x2.wd && c.x2.wd.s.slice(0, pagesAt(c.level)).includes(id));
export const fresh = () => ({ s: [null, null, null], n: 0 });
export function cleanWords(c) { const x = c.x2 && c.x2.wd; if (!x) return; const s = Array.isArray(x.s) ? x.s : []; c.x2.wd = { s: [0, 1, 2].map((i) => (readSpell(s[i]) && spellId(readSpell(s[i])) === s[i] ? s[i] : null)), n: Number.isInteger(x.n) && x.n > 0 ? x.n : 0 }; }
