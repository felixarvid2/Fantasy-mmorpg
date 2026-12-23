// Sprite sheets. Hero sheets are recoloured at load time by swapping exact palette colours.
const base = new URL('../assets/', import.meta.url);
const cache = new Map();
const once = (k, f) => { if (!cache.has(k)) cache.set(k, f().catch((e) => { cache.delete(k); throw e; })); return cache.get(k); };
const get = async (p) => (await fetch(new URL(p, base))).json(), packed = document.documentElement.dataset.sheets; // static builds merge the sprite indexes into one file
const json = (p) => once(`j:${p}`, async () => (packed && !p.startsWith('world/') ? (await once('sheets', () => get(packed)))[p] : get(p)));
const image = (p) => once(`i:${p}`, async () => createImageBitmap(await (await fetch(new URL(p, base))).blob()));
export const canvas = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
export const assetUrl = (p) => new URL(p, base).href;

export const A = { props: null, propImg: null, ter: null, terPix: [], liq: null, icons: null, iconImg: null };
export async function loadWorld(progress = () => {}) {
  let n = 0; const tick = (p) => p.then((v) => { progress(++n / 7); return v; });
  const [props, propImg, ter, terImg, liq, icons, iconImg] = await Promise.all([tick(json('world/props.json')), tick(image('world/props.png')), tick(json('world/terrain.json')), tick(image('world/terrain.png')), tick(image('world/liquid.png')), tick(json('world/icons.json')), tick(image('world/icons.png'))]);
  Object.assign(A, { props, propImg, ter, liq, icons, iconImg });
  const c = canvas(terImg.width, terImg.height), g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(terImg, 0, 0);
  A.terPix = ter.tex.map((_, i) => new Uint32Array(g.getImageData(0, i * ter.h, ter.w, ter.h).data.buffer));
}
const sheets = new Map(); // key -> { img, meta } once ready
function sheet(key, load) {
  const s = sheets.get(key); if (s) return s.img ? s : null;
  const o = { img: null, meta: null }; sheets.set(key, o);
  load().then(([img, meta]) => { o.img = img; o.meta = meta; o.waiting?.forEach((f) => f(o)); }).catch(() => { setTimeout(() => sheets.delete(key), 4000); });
  return null;
}
export const monsterSheet = (id) => sheet(`m:${id}`, () => Promise.all([image(`monsters/${id}.png`), json(`monsters/${id}.json`)]));
export const npcSheet = (id) => sheet(`n:${id}`, () => Promise.all([image(`npcs/${id}.png`), json(`npcs/${id}.json`)]));
// `bare` picks the second set, drawn without class headgear, for characters wearing a costume.
export const heroSheet = (l, t, sx, hair, dye, bare) => sheet(`h:${l}${t}${sx}${hair}.${dye}${bare ? 'b' : ''}`, async () => {
  const dir = bare ? 'bare' : 'heroes', [img, meta] = await Promise.all([image(`${dir}/${l}${t}_${sx}.png`), json(`${dir}/${l}${t}_${sx}.json`)]);
  const swap = new Map(), rgb = (h) => parseInt(h.slice(1), 16), put = (from, to) => from.forEach((c, i) => to && to[i] && c !== to[i] && swap.set(rgb(c), rgb(to[i])));
  put(meta.ramps.hair, meta.hair[hair]); if (dye) put(meta.ramps.c1, meta.dye[dye]);
  if (!swap.size) return [img, meta];
  const c = canvas(img.width, img.height), g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(img, 0, 0); const d = g.getImageData(0, 0, c.width, c.height), p = d.data;
  for (let i = 0; i < p.length; i += 4) if (p[i + 3]) { const v = swap.get((p[i] << 16) | (p[i + 1] << 8) | p[i + 2]); if (v !== undefined) { p[i] = v >> 16; p[i + 1] = (v >> 8) & 255; p[i + 2] = v & 255; } }
  g.putImageData(d, 0, 0); return [c, meta];
});
const hatSheet = () => sheet('hats', () => Promise.all([image('heroes/hats.png'), json('heroes/hats.json')]));
export function drawHat(g, s, key, hat, x, y, k = 1) { // costume headgear, placed on the head of whichever frame is showing
  const H = hat && s.meta.head && s.meta.head[key], S = H && hatSheet(), f = S && !key.startsWith('dead') && S.meta.frames[`${hat}${H[2]}`]; if (f) g.drawImage(S.img, f[0], f[1], f[2], f[3], x + (H[0] + f[4]) * k, y + (H[1] + f[5]) * k, f[2] * k, f[3] * k);
}
// A small canvas with one frame of a sheet, for portraits and previews.
export function drawFrame(g, s, key, x, y, k = 1) { const f = s.meta.frames[key]; if (f) g.drawImage(s.img, f[0], f[1], f[2], f[3], x + f[4] * k, y + f[5] * k, f[2] * k, f[3] * k); }

const iconCache = new Map();
export function icon(key, cls = '') {
  const e = document.createElement('span'); e.className = `ic ${cls}`; const p = A.icons && A.icons.i[key];
  if (p) { if (!iconCache.has('u')) iconCache.set('u', assetUrl('world/icons.png')); e.style.backgroundSize = `${A.icons.w * 40}px auto`; e.style.backgroundImage = `url("${iconCache.get('u')}")`; e.style.backgroundPosition = `${-p[0] * 40}px ${-p[1] * 40}px`; } return e;
}
