// Builds dist/: the client with the world simulation running in the page. No server, saves in localStorage.
import { cpSync, mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs';
import { Worker } from 'node:worker_threads';
import { availableParallelism } from 'node:os';
import { fileURLToPath } from 'node:url';
import { pack } from './pack.js';
const root = new URL('..', import.meta.url), at = (p) => new URL(p, root);
rmSync(at('dist'), { recursive: true, force: true }); mkdirSync(at('dist'));
for (const d of ['assets', 'vendor', 'style.css', 'favicon.svg']) cpSync(at(`client/${d}`), at(`dist/${d}`), { recursive: true });
rmSync(at('_mods'), { recursive: true, force: true }); cpSync(at('client/js'), at('_mods/js'), { recursive: true }); cpSync(at('shared'), at('_mods/shared'), { recursive: true }); // the modules next to each other, as the server shows them; build-site.js reads them there
const code = pack(fileURLToPath(at('_mods/js/main.js'))); mkdirSync(at('dist/js')); writeFileSync(at('dist/js/main.js'), code.code);
const [{ MOBS }, { TALES }] = await Promise.all(['monsters.js', 'tales/index.js'].map((f) => import(at(`shared/${f}`)))), kinds = Object.values(MOBS).filter((m) => !m.hid).length, tales = Object.keys(TALES).length;
const small = (m) => (m.frames ? { ...m, frames: undefined, f: [Object.keys(m.frames).join(' '), Object.values(m.frames).flat()] } : m); // the frames of a sheet without a pair of brackets around each
const plain = {}, meta = (png) => { const f = at(`dist/assets/${png.replace(/png$/, 'json')}`), m = small(JSON.parse(readFileSync(f))); rmSync(f); return m; };
const pics = {}, jobs = [], shelf = (to, names) => { plain[to] = names.map(meta); jobs.push({ to, names, note: plain[to] }); }; // pictures share files, because a static host may allow only so many
for (const f of new Set(readdirSync(at('dist/assets/bare')).filter((n) => n.endsWith('.png')).map((n) => n.slice(0, -6)))) shelf(`forms/${f}.png`, ['heroes', 'bare'].flatMap((d) => ['m', 'f'].map((s) => `${d}/${f}_${s}.png`))); // the four pictures of one form: two bodies, with and without a hat
for (const [d, by] of [['npcs', 4], ['monsters', 3]]) { const all = readdirSync(at(`dist/assets/${d}`)).filter((n) => n.endsWith('.png')).sort(); for (let k = 0; k < all.length; k += by) shelf(`${d}/${k / by}.png`, all.slice(k, k + by).map((n) => `${d}/${n}`)); } // people share one by fours, and monsters by threes
mkdirSync(at('dist/assets/forms'), { recursive: true });
await Promise.all(Array.from({ length: Math.max(1, Math.min(8, availableParallelism())) }, () => new Promise((ok, no) => { // as many hands as the machine has got
  const W = new Worker(new URL('./stack-hand.js', import.meta.url)), next = () => { const J = jobs.shift(); if (J) W.postMessage(J); else W.terminate().then(ok); };
  W.on('message', ({ to, names, at: rows }) => { names.forEach((n, i) => { pics[n] = [to, ...rows[i], i]; }); next(); }); W.on('error', no); next();
})));
writeFileSync(at('dist/assets/pics.json'), JSON.stringify(Object.fromEntries(Object.entries(pics).sort(([a], [b]) => (a < b ? -1 : 1))))); writeFileSync(at('dist/assets/plain.json'), JSON.stringify(plain));
for (const f of ['props', 'fauna', 'icons', 'terrain', 'liquid', 'ships', 'fish', 'table']) rmSync(at(`dist/assets/world/${f}.png`)); // the same as the .webp next to it, for tools
writeFileSync(at('dist/index.html'), readFileSync(at('client/index.html'), 'utf8').replace('<html lang="en">', '<html lang="en" data-mode="solo" data-packed="1">')
  .replace(/<link rel="(manifest|apple-touch-icon)"[^>]*>\n/g, '').replace('</title>', `</title>\n<link rel="preload" as="fetch" href="assets/world/props.webp" crossorigin>\n<meta name="claude:search" content="An isometric pixel-art fantasy and sci-fi role-playing game, a solo preview of an MMORPG in the spirit of Ragnarok Online. You start as a novice who can take up one of eleven classes, each with two roads of four evolutions, or none of them, explore towns, wilds, a sunken temple, a copper canyon, a giant hive and islands in the sky, meet ${kinds} kinds of monsters, play music with the townsfolk and take part in ${tales} scripted stories. Other adventurers are simulated.">`));
console.log('dist/ is ready. Serve it from any static host.');
