// A hero as text: the same hero comes out, and nothing that somebody else has tampered with gets in.
import test from 'node:test'; import assert from 'node:assert/strict';
import { World, newChar } from '../shared/world.js'; import { packHero, unpackHero, cleanHero, tryHero } from '../shared/carry.js';
const raw = async (o) => { const s = typeof o === 'string' ? o : JSON.stringify(o), b = new Uint8Array(await new Response(new Blob([s]).stream().pipeThrough(new CompressionStream('deflate'))).arrayBuffer()); return `HOLLOWSTAR1.${Buffer.from(b).toString('base64')}.`; };
const made = () => { const w = new World({ dev: true }), c = newChar({ name: 'Åsa_7', line: 'tinker', sex: 'f', hair: 3, dye: 2 }), p = w.join(c, () => {}); p.recv({ t: 'dev', lv: 62, tier: 4, br: 1, job: 18, map: 'vael', give: 'elixir' }); for (let i = 0; i < 20; i++) w.tick(0.1); w.leave(p); return c; };

test('a hero comes out as text, and the same hero comes back', async () => {
  const c = made(), t = await packHero(c), d = await unpackHero(`  ${t.match(/.{1,70}/g).join('\n')}\n`); assert.deepEqual(d, JSON.parse(JSON.stringify(c))); assert.ok(t.length < 20000, `${t.length}`); const q = tryHero(World, d); assert.equal(q.level, 62); assert.equal(q.name, 'Åsa_7'); assert.deepEqual(d, JSON.parse(JSON.stringify(c)), 'the test walk changes nothing');
});
test('what is broken says so in plain words', async () => {
  const t = await packHero(made()); await assert.rejects(unpackHero('hello'), /not a hero/); await assert.rejects(unpackHero(t.slice(0, -40)), /end of the text/); await assert.rejects(unpackHero(`${t.slice(0, 60)}AAAA${t.slice(64)}`), /changed on the way/); await assert.rejects(unpackHero(await raw('[1,2')), /changed on the way/); for (const o of [null, 7, [], {}, { name: 'Bo' }, { ...made(), name: '<img src=x>' }, { ...made(), line: 'constructor' }]) await assert.rejects(unpackHero(await raw(o)), /cannot be read/);
  await assert.rejects(unpackHero(await raw(`"${'a'.repeat(5e6)}"`)), /changed on the way/, 'a text that swells up is let go of');
});
test('what does not belong is left at the door', async () => {
  const c = made(), d = await unpackHero(await raw(JSON.stringify({ ...c, level: 9e9, cr: -5, map: 'toString', skills: [], inv: [...c.inv, { id: 'nonsense' }, { id: '__proto__' }, null, 3, { id: 'elixir', n: -4 }], equip: { ...c.equip, helm: { id: 'valueOf' } }, stats: { ...c.stats, str: 1e9 } }).replace('{', '{"__proto__":{"evil":1},')));
  assert.equal(d.level, 80); assert.equal(d.cr, 0); assert.equal(d.map, 'haven'); assert.deepEqual(d.skills, {}); assert.equal(d.inv.length, c.inv.length); assert.equal(d.equip.helm, undefined); assert.ok(d.stats.str <= 999); assert.equal({}.evil, undefined); assert.equal(d.evil, undefined); tryHero(World, d);
  assert.throws(() => tryHero(World, { ...d, x2: { cnt: 5, pets: 'no', ach: 7 } }), /cannot be read/); assert.throws(() => cleanHero({ name: 'Abc' }));
});
