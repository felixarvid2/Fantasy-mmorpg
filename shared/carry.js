// A hero as a piece of text: to keep, or to take along to another browser. What comes in is checked as if a stranger had written it.
import { ITEMS } from './items.js';
import { LINES } from './classes.js';
import { MAPS } from './maps.js';

const own = (o, k) => typeof k === 'string' && Object.prototype.hasOwnProperty.call(o, k), MAX = 4e6, NAME = /^[\p{L}\p{N}][\p{L}\p{N}_-]{2,15}$/u;
const plain = (o) => !!o && typeof o === 'object' && !Array.isArray(o), int = (v, a, b, d = a) => (Number.isFinite(v) ? Math.max(a, Math.min(b, Math.floor(v))) : d);
export const pipe = async (bytes, T, cap = Infinity) => { const R = new Blob([bytes]).stream().pipeThrough(T).getReader(), L = []; let n = 0; for (;;) { const { done, value } = await R.read(); if (done) break; n += value.length; if (n > cap) { R.cancel().catch(() => {}); throw new Error('too long'); } L.push(value); } const out = new Uint8Array(n); let i = 0; for (const v of L) { out.set(v, i); i += v.length; } return out; };
export const to64 = (b) => { let s = ''; for (let i = 0; i < b.length; i += 8192) s += String.fromCharCode(...b.subarray(i, i + 8192)); return btoa(s); }, from64 = (s) => Uint8Array.from(atob(s), (c) => c.charCodeAt(0));

export async function packHero(c) { const raw = new TextEncoder().encode(JSON.stringify(c)); return `HOLLOWSTAR1.${to64(await pipe(raw, new CompressionStream('deflate')))}.`; }
// gives a clean hero, or says in plain words what is wrong
export async function unpackHero(text) {
  const t = String(text).replace(/\s+/g, ''), m = /^HOLLOWSTAR1\.([A-Za-z0-9+/=]+)(\.?)$/.exec(t); if (!m) throw new Error('This is not a hero. The text begins with HOLLOWSTAR1.'); if (!m[2] || t.length > MAX) throw new Error('The end of the text is missing. Copy all of it.');
  let c; try { c = JSON.parse(new TextDecoder().decode(await pipe(from64(m[1]), new DecompressionStream('deflate'), MAX)), (k, v) => (k === '__proto__' || k === 'constructor' || k === 'prototype' ? undefined : v)); } catch { throw new Error('Something in the text has been changed on the way. Copy it again.'); }
  return cleanHero(c);
}
export function cleanHero(c) {
  const bad = () => { throw new Error('This hero cannot be read.'); }; if (!plain(c) || typeof c.name !== 'string' || !NAME.test(c.name) || !own(LINES, c.line) || !plain(c.stats) || !plain(c.equip) || !Array.isArray(c.inv)) bad();
  c.level = int(c.level, 1, 80); c.job = int(c.job, 1, 99); c.tier = int(c.tier, 1, 5); for (const k of ['xp', 'jxp', 'pts', 'skp', 'cr']) c[k] = int(c[k], 0, 1e12); for (const k of ['hp', 'sp']) c[k] = Number.isFinite(c[k]) ? c[k] : 1e9; for (const k in c.stats) c.stats[k] = int(c.stats[k], 1, 999); c.sex = c.sex === 'f' ? 'f' : 'm'; for (const k of ['hair', 'dye']) c[k] = int(c[k], 0, 7);
  const item = (i) => plain(i) && own(ITEMS, i.id) && (i.n === undefined || (Number.isFinite(i.n) && i.n > 0)), list = (L, n) => (Array.isArray(L) ? L.filter(item).slice(0, n) : []); c.inv = list(c.inv, 200); c.store = list(c.store, 400); for (const k in c.equip) if (!item(c.equip[k])) delete c.equip[k];
  for (const k of ['skills', 'quests']) if (!plain(c[k])) c[k] = {}; for (const k of ['done', 'hot', 'visited']) if (!Array.isArray(c[k])) c[k] = []; c.visited = c.visited.filter((k) => own(MAPS, k)); if (c.x2 !== undefined && !plain(c.x2)) delete c.x2;
  if (!own(MAPS, c.map) || !Number.isFinite(c.x) || !Number.isFinite(c.y)) Object.assign(c, { map: 'haven', x: 30.5, y: 35.5 }); if (!plain(c.save) || !own(MAPS, c.save.map)) c.save = { map: 'haven', x: 30.5, y: 35.5 }; return c;
}
// the last test: let the hero walk about in a world of their own for a moment
export function tryHero(World, c) { const w = new World({ unhurried: true }), q = JSON.parse(JSON.stringify(c)); try { const p = w.join(q, () => {}); for (let i = 0; i < 30; i++) w.tick(0.1); p.flush(); w.leave(p); return q; } catch { throw new Error('This hero cannot be read.'); } }
