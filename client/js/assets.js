// Sprite sheets. Hero sheets are recoloured at load time by swapping exact palette colours.
import { SHAPES } from '../shared/words.js';
import { formId } from '../shared/classes.js';
const base = new URL('../assets/', import.meta.url);
const cache = new Map();
const once = (k, f) => { if (!cache.has(k)) cache.set(k, f().catch((e) => { cache.delete(k); throw e; })); return cache.get(k); };
const packed = document.documentElement.dataset.packed; // static builds put several pictures in one file, with the index of their frames in the file itself
const get = async (p) => (await fetch(new URL(p, base))).json(), blob = async (p) => (await fetch(new URL(p, base))).blob();
const pics = () => once('pics', () => get('pics.json')), shelf = (p) => once(`b:${p}`, () => blob(p));
const inside = (p) => once(`x:${p}`, async () => { // the chunk that tools/stack.js puts right behind the header
  const b = await shelf(p), n = new DataView(await b.slice(33, 37).arrayBuffer()).getUint32(0), d = b.slice(41, 41 + n), L = typeof DecompressionStream === 'function' ? await new Response(d.stream().pipeThrough(new DecompressionStream('deflate'))).json() : (await once('plain', () => get('plain.json')))[p]; // older browsers get the same thing as one big file
  L.forEach((m) => { if (!m.f) return; m.frames = {}; m.f[0].split(' ').forEach((k, i) => { m.frames[k] = m.f[1].slice(i * 6, i * 6 + 6); }); }); return L;
});
const json = (p) => once(`j:${p}`, async () => { const at = packed && (await pics())[p.replace(/json$/, 'png')]; return at ? (await inside(at[0]))[at[4]] : get(p); });
const image = (p) => once(`i:${p}`, async () => { const at = packed && (await pics())[p]; return at ? createImageBitmap(await shelf(at[0]), 0, at[1], at[2], at[3]) : createImageBitmap(await blob(p)); });
export const canvas = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
export const assetUrl = (p) => new URL(p, base).href;

export const A = { props: null, propImg: null, ter: null, terPix: [], liq: null, icons: null, iconImg: null };
export async function loadWorld(progress = () => {}) {
  let n = 0; const tick = (p) => p.then((v) => { progress(++n / 9); return v; });
  const [props, propImg, ter, terImg, liq, icons, iconImg, fxm, fxImg] = await Promise.all([tick(json('world/props.json')), tick(image('world/props.webp')), tick(json('world/terrain.json')), tick(image('world/terrain.webp')), tick(image('world/liquid.webp')), tick(json('world/icons.json')), tick(image('world/icons.webp')), tick(json('world/fx.json')), tick(image('world/fx.png'))]);
  Object.assign(A, { props, propImg, ter, liq, icons, iconImg }); Promise.all([json('world/fauna.json'), image('world/fauna.webp')]).then(([a, b]) => { A.fauna = a; A.faunaImg = b; }).catch(() => {}); // decoration: never worth waiting for
  const c = canvas(terImg.width, terImg.height), g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(terImg, 0, 0);
  const fc = canvas(fxImg.width, fxImg.height), fg = fc.getContext('2d', { willReadFrequently: true }); fg.drawImage(fxImg, 0, 0); const fd = fg.getImageData(0, 0, fc.width, fc.height), lv = new Uint8Array(fc.width * fc.height); for (let i = 0; i < lv.length; i++) lv[i] = fd.data[i * 4 + 3] < 128 ? 0 : fd.data[i * 4] > 220 ? 1 : fd.data[i * 4] > 155 ? 2 : fd.data[i * 4] > 90 ? 3 : 4; A.fx = { ...fxm, lv, w: fc.width, h: fc.height, tint: new Map() };
  A.terPix = ter.tex.map((_, i) => new Uint32Array(g.getImageData(0, i * ter.h, ter.w, ter.h).data.buffer));
}
// Effect flipbooks are stored as four tones; each element's ramp gets its own coloured copy the first time it is used.
export function drawFx(g, name, i, ramp, X, Y, sx = 1, sy = sx, rot = 0, keep = 1) {
  const F = A.fx; if (!F) return; const f = F.frames[`${name}${i}`]; if (!f) return; let c = F.tint.get(ramp);
  if (!c) { c = canvas(F.w, F.h); const q = c.getContext('2d'), d = q.createImageData(F.w, F.h), px = new Uint32Array(d.data.buffer), L = [0, 1, 2, 3, 4].map((k) => { if (!k) return 0; const h = ramp[Math.min(k, ramp.length) - 1], v = parseInt(h.slice(1), 16); return (255 << 24) | ((v & 255) << 16) | (v & 0xff00) | (v >> 16); }); for (let j = 0; j < px.length; j++) px[j] = L[F.lv[j]]; q.putImageData(d, 0, 0); F.tint.set(ramp, c); }
  const h = Math.max(1, Math.round(f[3] * keep)); if (rot) { g.save(); g.translate(X, Y); g.rotate(rot); g.drawImage(c, f[0], f[1], f[2], h, f[4] * sx, f[5] * sy, f[2] * sx, h * sy); g.restore(); } else g.drawImage(c, f[0], f[1], f[2], h, Math.round(X + f[4] * sx), Math.round(Y + (f[5] + f[3] - h) * sy), Math.round(f[2] * sx), Math.round(h * sy));
}
// the painted map of the world, and which area each of its pixels belongs to
export const atlasArt = () => once('atlas', async () => { const [a, b] = await Promise.all([image('world/atlas.png'), image('world/atlasid.png')]), read = (im) => { const c = canvas(im.width, im.height), g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(im, 0, 0); return g.getImageData(0, 0, c.width, c.height).data; }, d = read(b), id = new Uint8Array(d.length / 4); for (let i = 0; i < id.length; i++) id[i] = d[i * 4]; return { px: read(a), id }; });
const sheets = new Map(); // key -> { img, meta } once ready
function sheet(key, load) {
  const s = sheets.get(key); if (s) return s.img ? s : null;
  const o = { img: null, meta: null }; sheets.set(key, o);
  load().then(([img, meta]) => { o.img = img; o.meta = meta; o.waiting?.forEach((f) => f(o)); }).catch(() => { setTimeout(() => sheets.delete(key), 4000); });
  return null;
}
export const monsterSheet = (id) => sheet(`m:${id}`, () => Promise.all([image(`monsters/${id}.png`), json(`monsters/${id}.json`)]));
export const npcSheet = (id) => (id.startsWith('b:') ? monsterSheet(id.slice(2)) : sheet(`n:${id}`, () => Promise.all([image(`npcs/${id}.png`), json(`npcs/${id}.json`)])));
// `bare` picks the second set, drawn without class headgear, for characters wearing a costume.
export const heroSheet = (l, t, sx, hair, dye, bare) => sheet(`h:${l}${t}${sx}${hair}.${dye}${bare ? 'b' : ''}`, async () => {
  const dir = bare ? 'bare' : 'heroes', [img, meta] = await Promise.all([image(`${dir}/${formId(l, t)}_${sx}.png`), json(`${dir}/${formId(l, t)}_${sx}.json`)]);
  const swap = new Map(), rgb = (h) => parseInt(h.slice(1), 16), put = (from, to) => from.forEach((c, i) => to && to[i] && c !== to[i] && swap.set(rgb(c), rgb(to[i])));
  put(meta.ramps.hair, meta.hair[hair]); if (dye) put(meta.ramps.c1, meta.dye[dye]);
  if (!swap.size) return [img, meta];
  const c = canvas(img.width, img.height), g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(img, 0, 0); const d = g.getImageData(0, 0, c.width, c.height), p = d.data;
  for (let i = 0; i < p.length; i += 4) if (p[i + 3]) { const v = swap.get((p[i] << 16) | (p[i + 1] << 8) | p[i + 2]); if (v !== undefined) { p[i] = v >> 16; p[i + 1] = (v >> 8) & 255; p[i + 2] = v & 255; } }
  g.putImageData(d, 0, 0); return [c, meta];
});
const mountSheet = () => sheet('mounts', () => Promise.all([image('heroes/mounts.png'), json('heroes/mounts.json')]));
export function drawMount(g, id, d, X, Y) { const s = mountSheet(), f = s && s.meta.frames[`${id}${d}`]; if (f) g.drawImage(s.img, f[0], f[1], f[2], f[3], X + f[4], Y + f[5], f[2], f[3]); }
const armSheet = () => sheet('arms', () => json('heroes/arms.json').then((m) => [m, m])); // where every hero holds their weapon
export const armsAt = () => { const s = armSheet(); return s && s.meta; };
export const shipSheet = () => sheet('ships', () => Promise.all([image('world/ships.webp'), json('world/ships.json')]));
export const tableSheet = () => sheet('table', () => Promise.all([image('world/table.webp'), json('world/table.json')]));
export const fishSheet = () => sheet('fish', () => Promise.all([image('world/fish.webp'), json('world/fish.json')]));
export const hatSheet = () => sheet('hats', () => Promise.all([image('heroes/hats.png'), json('heroes/hats.json')]));
export function drawHat(g, s, key, hat, x, y, k = 1) { // costume headgear, placed on the head of whichever frame is showing
  const H = hat && s.meta.head && s.meta.head[key], S = H && hatSheet(), f = S && !key.startsWith('dead') && S.meta.frames[`${hat}${H[2]}`]; if (f) g.drawImage(S.img, f[0], f[1], f[2], f[3], x + (H[0] + f[4]) * k, y + (H[1] + f[5]) * k, f[2] * k, f[3] * k);
}
// portraits: a big picture for every three dozen people, and an index that says who is where
export const faceArt = async (name) => { const I = await json('faces/index.json'), f = I[name]; return f ? [await image(`faces/${f[0]}.png`), f[1], f[2]] : null; };
export const heroRamps = (form, sx) => json(`heroes/${form}_${sx}.json`);
// A small canvas with one frame of a sheet, for portraits and previews.
export function drawFrame(g, s, key, x, y, k = 1) { const f = s.meta.frames[key]; if (f) g.drawImage(s.img, f[0], f[1], f[2], f[3], x + f[4] * k, y + f[5] * k, f[2] * k, f[3] * k); }

// a spell that somebody wrote borrows its picture from one in the book
const wordIcon = (id) => { const q = SHAPES[id.split('.')[1]]; return q ? q.ic : ''; };
const iconCache = new Map();
export function icon(key, cls = '') {
  const e = document.createElement('span'); e.className = `ic ${cls}`; if (key && key.startsWith('s:own.')) key = `s:${wordIcon(key.slice(2))}`; const p = A.icons && A.icons.i[key];
  if (p) { if (!iconCache.has('u')) iconCache.set('u', assetUrl('world/icons.webp')); e.style.backgroundSize = `${A.icons.w * 40}px auto`; e.style.backgroundImage = `url("${iconCache.get('u')}")`; e.style.backgroundPosition = `${-p[0] * 40}px ${-p[1] * 40}px`; } return e;
}
