// The Long Swap: what the server does about it. The rules, the things and the people are in shared/swap.js.
import { FOLKS, GRAND, START, THINGS, deal, fresh, worth } from '../swap.js';
let count = () => {}; export const useSwapCount = (f) => { count = f; };
const pay = (p, k) => { const l = p.c.level, w = p.w; p.gain(l * l * 11 * k * w.xpRate, l * l * 7 * k * w.xpRate); p.c.cr += Math.round((l * 22 + 40) * k); };
const keep = (p, x, k) => { if (!x.all.includes(k)) { x.all.push(k); count(p, 'swThings', x.all.length, true); if (worth(k)) pay(p, 0.12 + worth(k) * 0.05); } };
export const SWAP_OPS = {
  sw(p, m) {
    if (p.dead || p.lock || typeof m.n !== 'string') return; const x = (p.c.x2.sw ||= fresh()); if (!p.nearNpc((q) => q.id === m.n)) return;
    if (m.n === START) { if (m.a !== 'go') return; x.i = 'button'; x.n = 0; keep(p, x, 'button'); p.dirty = true; p.send({ t: 'sw', k: 'button', was: '', n: 0 }); return; }
    if (!Object.hasOwn(FOLKS, m.n)) return; if (m.a === 'ask') { if (!x.k.includes(m.n)) { x.k.push(m.n); p.dirty = true; } return; }
    if (m.a !== 'swap' || m.i !== x.i || deal(x.i, m.n) !== 'yes') return; const k = FOLKS[m.n][1], was = x.i; if (!x.k.includes(m.n)) x.k.push(m.n); x.n++; count(p, 'swSwaps'); keep(p, x, k);
    if (worth(k) === 7) { const first = !x.g[k]; x.g[k] = Math.min(x.g[k] || 99, x.n); x.i = null; if (first) { pay(p, 3); p.give({ id: 'pearl', n: 3 }); p.send({ t: 'got', it: 'pearl', n: 3 }); p.bag(); p.w.all({ t: 'note', m: `${p.c.name} has swapped a red button for ${THINGS[k][0].replace(/^(A|An) /, (q) => q.toLowerCase())}.` }); } count(p, 'swGrand', GRAND.filter((g) => x.g[g]).length, true); } else x.i = k;
    p.me(); p.dirty = true; p.send({ t: 'sw', k, was, n: x.n });
  },
};
