// Hands the icon recipes of the unique items over to the artists: node tools/unique-art.js, then python3 art/icons.py
import { writeFileSync } from 'node:fs';
import { UNIQUES } from '../shared/uniques.js';
writeFileSync(new URL('../art/uniques.json', import.meta.url), `${JSON.stringify(Object.fromEntries(Object.entries(UNIQUES).map(([k, u]) => [k, u.art])), null, 1)}\n`);
