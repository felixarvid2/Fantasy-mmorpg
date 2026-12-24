// The album: at the end of a tale one gets a postcard of how it looked when it ended. They stay on the device, in a drawer of their own.
import { canvas } from './assets.js';
import { sfx } from './audio.js';
import { store } from './net.js';
import { TALES } from '../shared/tales/index.js';

const W = 360, H = 240, key = (g, id, e) => `${g.me.name}|${id}|${e}`;
// the drawer. Some browsers do not let a page have one: then the cards last as long as the page does
let base = null; const spare = new Map();
const open = () => base || (base = new Promise((ok) => { try { const q = indexedDB.open('hollowstar', 1); q.onupgradeneeded = () => q.result.createObjectStore('album'); q.onsuccess = () => ok(q.result); q.onerror = () => ok(null); q.onblocked = () => ok(null); } catch { ok(null); } }));
const ask = async (mode, f) => { const db = await open(); if (!db) return null; return new Promise((ok) => { try { const q = f(db.transaction('album', mode).objectStore('album')); q.onsuccess = () => ok(q.result); q.onerror = () => ok(null); } catch { ok(null); } }); };
const keep = (k, v) => { spare.set(k, v); return ask('readwrite', (s) => s.put(v, k)); }, get = async (k) => spare.get(k) || (await ask('readonly', (s) => s.get(k)));
const keys = async (name) => { const p = `${name}|`, a = (await ask('readonly', (s) => s.getAllKeys())) || []; return new Set([...a, ...spare.keys()].filter((k) => String(k).startsWith(p)).map((k) => k.slice(p.length))); };

export const albumGame = {
  lookUp() { clearTimeout(this.lookT); this.lookT = setTimeout(() => this.sight(), 650); }, // somebody has just begun to say something: that is when it looks best
  sight() { // what the camera sees, if there is anything to see
    const S = this.stage, r = this.r; if (!S || !r.m || document.hidden) return; const k = Math.min(1, r.W / W, r.H / H), w = Math.round(W * k), q = Math.round(H * k), X = Math.round((r.W - w) / 2), Y = Math.max(0, Math.round((r.H - q) / 2 - q * 0.08)), c = canvas(W, H), g = c.getContext('2d'); g.imageSmoothingEnabled = false; g.drawImage(r.cv, X, Y, w, q, 0, 0, W, H);
    const t = canvas(12, 8), a = t.getContext('2d', { willReadFrequently: true }); a.drawImage(c, 0, 0, 12, 8); const d = a.getImageData(0, 0, 12, 8).data; let sum = 0; for (let i = 0; i < d.length; i += 4) sum += d[i] + d[i + 1] + d[i + 2]; const lit = sum / (96 * 3); let n = 0; for (const e of this.ents.values()) if ((e.k === 'n' || e.k === 'p' || e.k === 'm') && !e.gone && !(e.fade < 0.5)) { const [x, y] = [(e.x - e.y) * 32 - r.cx - X, (e.x + e.y) * 16 - r.cy - Y - 24]; if (x > 12 && y > 12 && x < w - 12 && y < q - 6) n++; }
    const L = S.sights || (S.sights = []); L.push({ c, v: Math.min(n, 4) + Math.min(lit, 60) / 20 }); if (L.length > 5) L.shift();
  },
  postcard(m) { // the best of the last few, and the later the better
    const L = (this.stage && this.stage.sights) || []; if (!L.length) this.sight(); const S = (this.stage && this.stage.sights) || []; let b = null, v = -1; S.forEach((q, i) => { const z = q.v + i * 0.8; if (z > v) { v = z; b = q; } }); if (!b) return null; const k = key(this, m.id, m.e);
    b.c.toBlob((o) => { if (o) keep(k, o); useEasels(null); }, 'image/webp', 0.86); return b.c;
  },
};

// an easel in one's own cabin: one of the cards, small, and which one it is stays on this device too
let mine = null, all = null; const small = new Map(), slot = (e) => `${e.x},${e.y}`, shelf = (n) => `hs.easel.${n}`;
export const useEasels = (name) => { mine = name; if (name && !all) { all = []; keys(name).then((K) => { all = [...K]; }); } if (!name) { all = null; small.clear(); } };
export function easelCard(e) {
  if (!mine || !all || !all.length) return null; const S = store.get(shelf(mine)) || {}, at = slot(e), k = all.includes(S[at]) ? S[at] : all[Math.abs(Math.round(e.x * 7 + e.y * 13)) % all.length]; if (small.has(k)) return small.get(k); small.set(k, null);
  get(`${mine}|${k}`).then(async (o) => { if (!o) return; const b = await createImageBitmap(o), a = canvas(104, 70), c = canvas(52, 35); for (const [q, img, w, h] of [[a, b, 104, 70], [c, a, 52, 35]]) { const g = q.getContext('2d'); g.imageSmoothingEnabled = true; g.imageSmoothingQuality = 'high'; g.drawImage(img, 0, 0, w, h); } small.set(k, c); }).catch(() => {}); return null;
}
const card = (id, e) => { const T = TALES[id], E = T && T.ends.find((q) => q[0] === e); return E && { id, e, name: T.name, end: E[1], sub: E[2] }; };
export const albumUi = ({ h, btn }) => ({
  pickCard(e) { this.viewAt = null; this.views = null; this.easelAt = e; this.open('shoebox', 'Postcards'); },
  viewOf(q, small) { // a postcard that fills itself in when the picture has been found
    const i = h('i'), el = h(small ? 'button' : 'figure', small ? { type: 'button', class: 'pcard', title: `${q.name}: ${q.end}`, onclick: () => { this.viewAt = q; sfx('page'); this.refresh('shoebox'); } } : { class: 'pcard big' }, i, h(small ? 'span' : 'figcaption', {}, h('b', {}, q.end), h('em', {}, q.name)));
    get(key(this.g, q.id, q.e)).then((o) => { if (!o) return; const u = URL.createObjectURL(o), im = h('img', { src: u, alt: `${q.end}, from ${q.name}`, width: W, height: H }); im.onload = im.onerror = () => URL.revokeObjectURL(u); i.replaceWith(im); }); return el;
  },
  shoeRow() { return h('div', { class: 'casetag' }, h('button', { type: 'button', onclick: () => { this.viewAt = null; this.views = null; this.easelAt = null; this.open('shoebox', 'Postcards'); } }, h('b', {}, 'Postcards'), h('span', {}, 'One from every ending that you have seen'))); },
  w_shoebox() {
    if (!this.views) { keys(this.g.me.name).then((K) => { this.views = Object.keys(TALES).flatMap((id) => TALES[id].ends.filter((E) => K.has(`${id}|${E[0]}`)).map((E) => card(id, E[0]))); this.refresh('shoebox'); }); return [h('p', { class: 'mut' }, 'Looking for the shoebox.')]; }
    const L = this.views, q = this.viewAt; if (!L.length) return [h('p', {}, 'Nothing in here yet. The next time that you see the end of a tale, there will be a card of how it looked.'), h('p', { class: 'mut' }, 'The cards stay on the device where you played.')];
    if (q) { const i = L.findIndex((c) => c.id === q.id && c.e === q.e), go = (d) => () => { this.viewAt = L[(i + d + L.length) % L.length]; sfx('page'); this.refresh('shoebox'); }; return [this.viewOf(q), h('p', { class: 'cardback' }, q.sub), h('div', { class: 'row' }, this.easelAt && btn('Put it on the easel', () => { const n = this.g.me.name, S = store.get(shelf(n)) || {}; S[slot(this.easelAt)] = `${q.id}|${q.e}`; store.set(shelf(n), S); all = null; useEasels(n); this.easelAt = null; sfx('good'); this.close('shoebox'); }, 'sm pri'), btn('All of them', () => { this.viewAt = null; this.refresh('shoebox'); }, 'sm'), L.length > 1 && btn('The one before', go(-1), 'sm'), L.length > 1 && btn('The next one', go(1), 'sm'))]; }
    return [h('p', { class: 'mut' }, L.length === 1 ? 'One postcard. It is a beginning.' : `${L.length} postcards. Point at one to read the back.`), h('div', { class: 'scroll shoebox' }, L.map((c) => this.viewOf(c, true)))];
  },
});
