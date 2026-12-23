// Builds dist/: the client with the world simulation running in the page. No server, saves in localStorage.
import { cpSync, mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
const root = new URL('..', import.meta.url), at = (p) => new URL(p, root);
rmSync(at('dist'), { recursive: true, force: true }); mkdirSync(at('dist'));
for (const d of ['js', 'assets', 'style.css', 'favicon.svg']) cpSync(at(`client/${d}`), at(`dist/${d}`), { recursive: true });
cpSync(at('shared'), at('dist/shared'), { recursive: true });
writeFileSync(at('dist/index.html'), readFileSync(at('client/index.html'), 'utf8').replace('<html lang="en">', '<html lang="en" data-mode="solo">')
  .replace('</title>', '</title>\n<meta name="claude:search" content="An isometric pixel-art fantasy and sci-fi role-playing game, a solo preview of an MMORPG in the spirit of Ragnarok Online. You create a hero from six classes, walk a town and ten other areas, fight 79 kinds of monsters, collect cards and gear, and evolve twice. Other adventurers are simulated.">'));
console.log('dist/ is ready. Serve it from any static host.');
