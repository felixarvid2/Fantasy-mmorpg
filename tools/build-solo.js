// Builds dist/: the client with the world simulation running in the page. No server, saves in localStorage.
import { cpSync, mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs';
import { Worker } from 'node:worker_threads';
import { availableParallelism } from 'node:os';
const root = new URL('..', import.meta.url), at = (p) => new URL(p, root);
rmSync(at('dist'), { recursive: true, force: true }); mkdirSync(at('dist'));
for (const d of ['js', 'assets', 'vendor', 'style.css', 'favicon.svg']) cpSync(at(`client/${d}`), at(`dist/${d}`), { recursive: true });
cpSync(at('shared'), at('dist/shared'), { recursive: true });
const sheets = {}; // one index for all sprite sheets instead of a small file for each
for (const d of ['heroes', 'bare', 'monsters', 'npcs']) for (const f of readdirSync(at(`dist/assets/${d}`))) if (f.endsWith('.json')) { sheets[`${d}/${f}`] = JSON.parse(readFileSync(at(`dist/assets/${d}/${f}`))); rmSync(at(`dist/assets/${d}/${f}`)); }
sheets['faces/index.json'] = JSON.parse(readFileSync(at('dist/assets/faces/index.json'))); rmSync(at('dist/assets/faces/index.json'));
const pics = {}, jobs = [], shelf = (to, names) => jobs.push({ to, names }); // pictures share files, because a static host may allow only so many
for (const f of new Set(readdirSync(at('dist/assets/bare')).map((n) => n.slice(0, -6)))) shelf(`forms/${f}.png`, ['heroes', 'bare'].flatMap((d) => ['m', 'f'].map((s) => `${d}/${f}_${s}.png`))); // the four pictures of one form: two bodies, with and without a hat
for (const [d, by] of [['npcs', 4], ['monsters', 3]]) { const all = readdirSync(at(`dist/assets/${d}`)).filter((n) => n.endsWith('.png')).sort(); for (let k = 0; k < all.length; k += by) shelf(`${d}/${k / by}.png`, all.slice(k, k + by).map((n) => `${d}/${n}`)); } // people share one by fours, and monsters by threes
mkdirSync(at('dist/assets/forms'), { recursive: true });
await Promise.all(Array.from({ length: Math.max(1, Math.min(8, availableParallelism())) }, () => new Promise((ok, no) => { // as many hands as the machine has got
  const W = new Worker(new URL('./stack-hand.js', import.meta.url)), next = () => { const J = jobs.shift(); if (J) W.postMessage(J); else W.terminate().then(ok); };
  W.on('message', ({ to, names, at: rows }) => { names.forEach((n, i) => { pics[n] = [to, ...rows[i]]; }); next(); }); W.on('error', no); next();
})));
sheets.pics = Object.fromEntries(Object.entries(pics).sort(([a], [b]) => (a < b ? -1 : 1))); writeFileSync(at('dist/assets/sheets.json'), JSON.stringify(sheets));
writeFileSync(at('dist/index.html'), readFileSync(at('client/index.html'), 'utf8').replace('<html lang="en">', '<html lang="en" data-mode="solo" data-sheets="sheets.json">')
  .replace(/<link rel="(manifest|apple-touch-icon)"[^>]*>\n/g, '').replace('</title>', '</title>\n<meta name="claude:search" content="An isometric pixel-art fantasy and sci-fi role-playing game, a solo preview of an MMORPG in the spirit of Ragnarok Online. You start as a novice who can take up one of ten classes, each with two roads of four evolutions, or none of them, explore towns, wilds, a sunken temple, a copper canyon, a giant hive and islands in the sky, meet about 230 kinds of monsters, play music with the townsfolk and take part in 227 scripted stories. Other adventurers are simulated.">'));
console.log('dist/ is ready. Serve it from any static host.');
