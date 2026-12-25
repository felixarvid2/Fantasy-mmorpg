// What the browser version is made of: one file out of two hundred, pictures in a smaller format, and a world that is made a bit at a time.
import test from 'node:test';
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { cpSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { pack } from '../tools/pack.js';
import { parse } from '../tools/vendor/acorn.mjs';
import { World, newChar } from '../shared/world.js';
import { MAP_IDS } from '../shared/maps.js';

const at = (p) => fileURLToPath(new URL(`../${p}`, import.meta.url));
const shed = (f) => { const d = mkdtempSync(join(tmpdir(), 'hs-pack-')); return Promise.resolve(f(d)).finally(() => rmSync(d, { recursive: true, force: true })); };

test('names that hide each other stay apart when modules become one file', () => shed(async (d) => {
  writeFileSync(join(d, 'package.json'), '{"type":"module"}');
  writeFileSync(join(d, 'a.js'), `import { n, up as raise, Box } from './b.js';\nexport { n as again } from './b.js';\nconst k = 5, { p, q: [r = k] } = { p: 1, q: [] }; // a comment with ' in it\nexport const out = [n, k, p, r];\nraise(); out.push(n);\nout.push(((n) => { const k = n * 2; return k; })(21)); for (const k of [7]) out.push({ k, n }.k + { n }.n);\nfunction later() { return typeof hid + k; var hid; } out.push(later()); out.push(new Box().k()); switch (k) { case 5: { let n = 'in'; out.push(n); } } out.push(\`\${k}\${'// no'}\`); out.push(((k = n) => k)()); class Mine extends Box { n = k; get p() { return this.n + p; } } out.push(new Mine().p); lbl: for (;;) { break lbl; } try { throw 3; } catch (k) { out.push(k); } export const late = async () => (await import('./c.js')).n;`);
  writeFileSync(join(d, 'b.js'), `export let n = 1; export function up() { n += 1; }\nconst k = 'b'; export class Box { k() { return k; } }`); writeFileSync(join(d, 'c.js'), `import { n as m } from './b.js'; export const n = m + 100;`);
  const A = await import(pathToFileURL(join(d, 'a.js'))), plain = [...A.out, await A.late()], P = pack(join(d, 'a.js')); assert.equal(P.files.length, 3); const name = (k) => new RegExp(`const (${k}\\$\\w+)`).exec(P.code)[1]; writeFileSync(join(d, 'one.js'), `${P.code}\nexport { ${name('out')} as out, ${name('late')} as late };`); const B = await import(pathToFileURL(join(d, 'one.js'))); assert.deepEqual([...B.out, await B.late()], plain); assert.equal(plain[4], 2);
}));

test('the whole client fits into one file, and so does a world that runs', () => shed(async (d) => {
  cpSync(at('client/js'), join(d, 'js'), { recursive: true }); cpSync(at('shared'), join(d, 'shared'), { recursive: true }); writeFileSync(join(d, 'package.json'), '{"type":"module"}');
  const all = pack(join(d, 'js/main.js')); assert.ok(all.files.length > 150); parse(all.code, { ecmaVersion: 'latest', sourceType: 'module' }); assert.doesNotMatch(all.code, /^import /m);
  const w = pack(join(d, 'shared/world.js')), n = (k) => new RegExp(`(?:class|function|const) (${k}\\$\\w+)`).exec(w.code)[1]; writeFileSync(join(d, 'one.js'), `${w.code}\nexport { ${n('World')} as World, ${n('newChar')} as newChar };`); const One = await import(pathToFileURL(join(d, 'one.js')));
  const W = new One.World({}), p = W.join(One.newChar({ name: 'Packed', line: 'novice', sex: 'f', hair: 0, dye: 0 }), () => {}); for (let i = 0; i < 50; i++) W.tick(0.1); assert.equal(p.z.id, 'haven'); assert.equal(Object.keys(W.zones).length, MAP_IDS.length); assert.ok(W.zones.meadow.mobs.size > 5);
}));

test('a world without hurry makes an area when somebody goes there, and the others one by one', () => {
  const w = new World({ unhurried: true }), before = Object.keys(w.zones).length; assert.ok(before < 5); assert.ok('meadow' in w.zones);
  const p = w.join(newChar({ name: 'Early', line: 'novice', sex: 'm', hair: 0, dye: 0 }), () => {}); w.tick(0.1); assert.ok(Object.keys(w.zones).length < MAP_IDS.length); p.enter('meadow', 30, 30); assert.equal(p.z, w.zones.meadow); assert.ok(p.z.mobs.size > 5);
  let n = 0; while (w.makeOne()) { w.tick(0.1); n++; } assert.ok(n > 20 && n < MAP_IDS.length); assert.deepEqual(Object.keys(w.zones).filter((k) => !k.includes('#')).sort(), [...MAP_IDS].sort()); assert.equal(p.z, w.zones.meadow);
});

test('the small pictures were made from the pictures that lie next to them', () => {
  const book = JSON.parse(readFileSync(at('art/webp.json'))); for (const n of ['props', 'fauna', 'icons', 'terrain', 'liquid', 'ships']) assert.equal(createHash('sha1').update(readFileSync(at(`client/assets/world/${n}.png`))).digest('hex'), book[n], `${n}.png is newer than its .webp: python3 art/webp.py ${n}`);
});
