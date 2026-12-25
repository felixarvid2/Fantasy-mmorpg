// Windows and rules are mixed into one Game and one UI, so a method and a value must never share a name.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, readdirSync } from 'node:fs';
const dir = new URL('../client/js/', import.meta.url), src = Object.fromEntries(readdirSync(dir).filter((f) => f.endsWith('.js')).map((f) => [f, readFileSync(new URL(f, dir), 'utf8')]));
function parts(want) { const out = []; for (const [f, s] of Object.entries(src)) { let who = f === 'game.js' ? 'game' : f === 'ui.js' ? 'ui' : ''; s.split('\n').forEach((l, i) => { if (/^(export )?const \w*Game\w* = /.test(l)) who = 'game'; else if (/^(export )?const \w*Ui\w* = /.test(l)) who = 'ui'; else if (/^export function \w*Ui\b/.test(l)) who = 'ui'; else if (/^(\}|\]);?\)?;?$/.test(l) && f !== 'game.js' && f !== 'ui.js') who = ''; if (who === want) out.push([f, i + 1, l]); }); } return out; }
for (const who of ['game', 'ui']) test(`${who}: no value is stored under the name of a method, and no method is written twice`, () => {
  const L = parts(who), M = new Map(), twice = []; for (const [f, i, l] of L) { const m = /^ {2,4}(?:async )?([a-zA-Z_]\w*)\([^)]*\)? ?.*\{/.exec(l); if (m && !['if', 'for', 'while', 'switch', 'return', 'put', 'addEventListener', 'super', 'constructor'].includes(m[1]) && /^ {2,4}(?:async )?\w+\((?:[^()]|\([^()]*\))*\) \{/.test(l)) { if (M.has(m[1])) twice.push(`${m[1]} in ${M.get(m[1])} and ${f}:${i}`); M.set(m[1], `${f}:${i}`); } }
  assert.ok(M.size > 60, `found ${M.size}`); const bad = []; for (const [f, i, l] of L) for (const m of l.matchAll(/\bthis\.(\w+) = /g)) if (M.has(m[1])) bad.push(`${m[1]} (${f}:${i}, a method in ${M.get(m[1])})`); for (const [f, t] of Object.entries(src)) for (const m of t.matchAll(who === 'ui' ? /\b(?:U|this\.ui|g\.ui|HS\.ui)\.(\w+) = /g : /\b(?:g|this\.g)\.(\w+) = (?!.*getContext)/g)) if (M.has(m[1]) && !(who === 'game' && /const g = .*getContext/.test(t) && f === 'render.js')) bad.push(`${m[1]} (${f}, a method in ${M.get(m[1])})`); assert.deepEqual(bad, []); assert.deepEqual(twice, []);
});

test('every skill that brings a thing along exists, and has got a picture', async () => {
  const { SKILLS } = await import('../shared/skills.js'), icons = JSON.parse(readFileSync(new URL('../client/assets/world/icons.json', import.meta.url))).i, src = readFileSync(new URL('../client/js/gestures.js', import.meta.url), 'utf8'); let n = 0;
  for (const m of src.matchAll(/put\('([a-z]*)', '([a-z ]+)'/g)) for (const k of m[2].split(' ')) { n++; if (k === 'nottoday') continue; assert.ok(SKILLS[k], `no skill ${k}`); assert.ok(icons[`s:${k}`], `no picture ${k}`); if (m[1]) assert.notEqual(SKILLS[k].type, 'passive', `${k} is never used`); } assert.ok(n > 90);
});

test('no class has the same method written twice', () => {
  const all = { ...src }; for (const d of ['../shared/', '../shared/tales/', '../shared/craft/', '../shared/vault/']) for (const f of readdirSync(new URL(d, import.meta.url)).filter((q) => q.endsWith('.js'))) all[d + f] = readFileSync(new URL(d + f, import.meta.url), 'utf8');
  const twice = []; let n = 0; for (const [f, s] of Object.entries(all)) { let seen = null; s.split('\n').forEach((l, i) => { if (/^(?:export )?(?:default )?class \w+/.test(l)) seen = new Map(); else if (/^\}/.test(l)) seen = null; if (!seen) return; const m = /^ {2}(?:static |async |\*)?((?:get |set )?[a-zA-Z_]\w*)\(.*\) \{/.exec(l); if (!m || ['if', 'for', 'while', 'switch'].includes(m[1])) return; n++; if (seen.has(m[1])) twice.push(`${m[1]} (${f}:${i + 1} and ${seen.get(m[1])})`); seen.set(m[1], i + 1); }); }
  assert.ok(n > 150, `found ${n}`); assert.deepEqual(twice, []);
});
