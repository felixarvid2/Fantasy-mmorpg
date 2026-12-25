import test from 'node:test'; import assert from 'node:assert/strict';
import { SONGS, fits, compose, clash } from '../shared/score.js';
import { MAPS } from '../shared/maps.js'; import { TALES } from '../shared/tales/index.js'; import { TUNED, opening, tuneFor } from '../shared/tales/tunes.js';
test('every bar of every song adds up, and every note is one that can be played', () => {
  for (const [k, S] of Object.entries(SONGS)) { assert.deepEqual(fits(S), [], k); for (const c of [compose(S), clash(S)]) for (const n of c.notes) { assert.ok(n.t >= 0 && n.d > 0 && n.v > 0 && n.v < 1.2, k); if (n.p !== 'drum') assert.ok(n.m >= 20 && n.m <= 108, `${k} ${n.p} ${n.m}`); assert.ok(n.p === 'drum' || S[n.p], `${k} has nobody to play ${n.p}`); } }
});
test('every area and every tale asks for a song that exists', () => {
  for (const [k, M] of Object.entries(MAPS)) assert.ok(SONGS[M.music], `map ${k}: ${M.music}`);
  for (const [k, T] of Object.entries(TALES)) for (const m of [opening(k, T.music), ...[...String(T.run).matchAll(/S\.music\('([a-z]+)'\)/g)].map((x) => tuneFor(k, x[1]))]) assert.ok(m === 'none' || m === undefined || SONGS[m], `tale ${k}: ${m}`);
  for (const k in TUNED) assert.ok(TALES[k], `no such tale: ${k}`);
});
test('every sound that is asked for by name can be heard', async () => {
  const { readFileSync, readdirSync } = await import('node:fs'), dir = (d) => readdirSync(new URL(d, import.meta.url), { withFileTypes: true }).flatMap((e) => (e.isDirectory() ? dir(`${d}${e.name}/`) : e.name.endsWith('.js') ? [`${d}${e.name}`] : [])), read = (f) => readFileSync(new URL(f, import.meta.url), 'utf8'), bank = read('../client/js/audio.js'), miss = new Set(); for (const f of [...dir('../shared/'), ...dir('../client/js/')]) for (const m of read(f).matchAll(/\bsfx\('(\w+)'/g)) if (!new RegExp(`\\b${m[1]}: `).test(bank)) miss.add(`${m[1]} in ${f}`); for (const f of [...dir('../shared/'), ...dir('../client/js/')]) for (const m of read(f).matchAll(/(?:\.music\(|\bmusic: )'(\w+)'/g)) if (m[1] !== 'none' && !Object.hasOwn(SONGS, m[1])) miss.add(`the song ${m[1]} in ${f}`);
  const ramp = Object.keys(new Function(`return ${read('../client/js/vfx.js').match(/const RAMP = (\{.*?\})/)[1]}`)()); for (const f of dir('../shared/')) for (const m of read(f).matchAll(/\bfx\([^;]*?c: '(\w+)'/g)) if (!ramp.includes(m[1])) miss.add(`the colour ${m[1]} in ${f}`); assert.deepEqual([...miss], []);
});
