// npm run tiled out|in <map>
// Take a map to the Tiled editor (mapeditor.org) and back.
//   node tools/tiled.js out            every map, to tools/tiled/<map>.tmj
//   node tools/tiled.js out haven      one map
//   node tools/tiled.js in haven       reads it back and writes what you changed to shared/edits.js
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { crc32, deflateSync, inflateSync } from 'node:zlib';
import { EDITS } from '../shared/edits.js';
import { MAPS, MAP_IDS, TERRAIN, LIQUIDS, LIQ0, buildMap } from '../shared/maps.js';

const at = (p) => new URL(p, import.meta.url), P = JSON.parse(readFileSync(at('../client/assets/world/props.json'), 'utf8')), KINDS = Object.keys(P), PROP0 = 1001, r2 = (v) => Math.round(v * 100) / 100;
const png = (p) => { const b = readFileSync(at(p)); return [b.readUInt32BE(16), b.readUInt32BE(20)]; };
const gid = (t) => (t >= LIQ0 ? TERRAIN.length + t - LIQ0 : t) + 1, ground = (id) => (id - 1 >= TERRAIN.length ? LIQ0 + id - 1 - TERRAIN.length : id - 1);
// a sprite hangs from its feet; Tiled hangs it from the middle of its bottom edge
const lean = (k) => { const f = P[k], dx = f[4] + f[2] / 2, dy = f[5] + f[3]; return [(dx + 2 * dy) / 2, (2 * dy - dx) / 2]; };
const props = (o) => Object.entries(o).filter(([, v]) => v != null).map(([name, value]) => ({ name, type: typeof value === 'boolean' ? 'bool' : typeof value === 'number' ? 'float' : 'string', value }));

export function toTiled(id) {
  const m = buildMap(id), n = m.n; let oid = 1; const [gw, gh] = png('tiled/ground.png');
  const layer = (o) => ({ opacity: 1, visible: true, x: 0, y: 0, ...o }), thing = (p) => { const f = P[p.k], [a, b] = lean(p.k); return { id: oid++, gid: PROP0 + KINDS.indexOf(p.k), name: '', type: p.k, x: r2(p.x * 32 + a), y: r2(p.y * 32 + b), width: f[2], height: f[3], rotation: 0, visible: true, properties: props({ solid: p.k[1] !== '_' && !!m.block[(p.y | 0) * n + (p.x | 0)], r: p.r, al: p.al }) }; };
  const mark = (name, type, x, y, o = {}) => ({ id: oid++, name, type, x: x * 32 + 16, y: y * 32 + 16, width: 0, height: 0, rotation: 0, visible: true, point: true, properties: props(o) }), list = m.props.filter((p) => P[p.k] && !p.portal), low = (p) => p.k[1] === '_';
  return { type: 'map', version: '1.10', tiledversion: '1.11.0', orientation: 'isometric', renderorder: 'right-down', infinite: false, width: n, height: n, tilewidth: 64, tileheight: 32, nextlayerid: 6, nextobjectid: 0, compressionlevel: -1, properties: props({ map: id, name: MAPS[id].name }),
    tilesets: [{ firstgid: 1, name: 'ground', type: 'tileset', image: 'ground.png', imagewidth: gw, imageheight: gh, tilewidth: 64, tileheight: 32, columns: 8, margin: 0, spacing: 0, tilecount: (gw / 64) * (gh / 32), tiles: [...TERRAIN, ...LIQUIDS].map((type, i) => ({ id: i, type })) },
      { firstgid: PROP0, name: 'props', type: 'tileset', tilewidth: 310, tileheight: 310, columns: 0, margin: 0, spacing: 0, tilecount: KINDS.length, grid: { orientation: 'orthogonal', width: 1, height: 1 }, tiles: KINDS.map((k, i) => ({ id: i, type: k, image: `props/${k}.png`, imagewidth: P[k][2], imageheight: P[k][3] })) }],
    layers: [layer({ id: 1, name: 'ground', type: 'tilelayer', width: n, height: n, data: Array.from(m.g, gid) }), layer({ id: 2, name: 'flat', type: 'objectgroup', draworder: 'index', objects: list.filter(low).map(thing) }), layer({ id: 3, name: 'props', type: 'objectgroup', draworder: 'topdown', objects: list.filter((p) => !low(p)).map(thing) }),
      layer({ id: 4, name: 'people and gates (only to look at)', type: 'objectgroup', draworder: 'topdown', locked: true, objects: [...m.npcs.map((q) => mark(q.name, 'npc', q.x, q.y, { id: q.id })), ...m.portals.map((q) => mark(`to ${MAPS[q.to] ? MAPS[q.to].name : q.to}`, 'gate', q.x, q.y))] })], };
}
// Tiled wants one picture per thing, so the sheet is cut up
function cutProps() {
  const b = readFileSync(at('../client/assets/world/props.png')), C = {}, idat = []; for (let i = 8; i < b.length;) { const n = b.readUInt32BE(i), t = b.toString('latin1', i + 4, i + 8), d = b.subarray(i + 8, i + 8 + n); if (t === 'IDAT') idat.push(d); else C[t] = d; i += n + 12; }
  const [bits, type] = [C.IHDR[8], C.IHDR[9]], W = C.IHDR.readUInt32BE(0), H = C.IHDR.readUInt32BE(4), bpp = { 3: 1, 2: 3, 6: 4 }[type]; if (bits !== 8 || C.IHDR[12]) throw new Error('unexpected kind of PNG'); const raw = inflateSync(Buffer.concat(idat)), w = W * bpp, px = Buffer.alloc(w * H);
  for (let y = 0; y < H; y++) { const f = raw[y * (w + 1)]; for (let x = 0; x < w; x++) { const o = y * w + x, l = x < bpp ? 0 : px[o - bpp], u = y ? px[o - w] : 0, c = y && x >= bpp ? px[o - w - bpp] : 0, q = l + u - c, A = Math.abs(q - l), B = Math.abs(q - u), D = Math.abs(q - c); px[o] = raw[y * (w + 1) + 1 + x] + [0, l, u, (l + u) >> 1, A <= B && A <= D ? l : B <= D ? u : c][f]; } }
  const part = (t, d) => { const o = Buffer.alloc(d.length + 12); o.writeUInt32BE(d.length, 0); o.write(t, 4, 'latin1'); d.copy(o, 8); o.writeUInt32BE(crc32(o.subarray(4, d.length + 8)), d.length + 8); return o; };
  mkdirSync(at('tiled/props'), { recursive: true }); for (const k of KINDS) { const [x, y, a, h] = P[k], out = Buffer.alloc((a * bpp + 1) * h); for (let j = 0; j < h; j++) px.copy(out, j * (a * bpp + 1) + 1, (y + j) * w + x * bpp, (y + j) * w + (x + a) * bpp); const I = Buffer.from(C.IHDR); I.writeUInt32BE(a, 0); I.writeUInt32BE(h, 4); writeFileSync(at(`tiled/props/${k}.png`), Buffer.concat([b.subarray(0, 8), part('IHDR', I), ...(C.PLTE ? [part('PLTE', C.PLTE)] : []), ...(C.tRNS ? [part('tRNS', C.tRNS)] : []), part('IDAT', deflateSync(out)), part('IEND', Buffer.alloc(0))])); }
}
// what is different from the map as it is generated
export function fromTiled(id, T) {
  const old = EDITS[id]; delete EDITS[id]; const m = buildMap(id, true); if (old) EDITS[id] = old; const n = m.n; if (T.width !== n || T.height !== n) throw new Error(`${id} has to stay ${n} by ${n} tiles`);
  const first = (name) => T.tilesets.find((t) => t.name === name || (t.source || '').includes(name)).firstgid, G = first('ground'), Q = first('props'), L = T.layers.find((l) => l.name === 'ground'); if (!Array.isArray(L.data)) throw new Error('Set the tile layer format of the map to CSV in its properties');
  const g = []; L.data.forEach((v, i) => { const t = v ? ground((v & 0x1fffffff) - G + 1) : m.g[i]; if (t !== m.g[i]) g.push([i, t]); });
  const now = T.layers.filter((l) => l.type === 'objectgroup' && ['flat', 'props'].includes(l.name)).flatMap((l) => l.objects).filter((o) => o.gid).map((o) => { const k = KINDS[(o.gid & 0x1fffffff) - Q], [a, b] = lean(k), v = Object.fromEntries((o.properties || []).map((p) => [p.name, p.value])); return { k, x: r2((o.x - a) / 32), y: r2((o.y - b) / 32), solid: v.solid ?? k[1] !== '_', r: v.r }; });
  const del = []; for (const p of m.props) { if (!P[p.k] || p.portal) continue; const i = now.findIndex((q) => q.k === p.k && Math.abs(q.x - p.x) < 0.03 && Math.abs(q.y - p.y) < 0.03); if (i >= 0) now.splice(i, 1); else del.push([p.k, r2(p.x), r2(p.y)]); }
  return { g, del, add: now.map((p) => [p.k, p.x, p.y, p.solid ? 1 : 0, ...(p.r ? [p.r] : [])]) };
}
if (process.argv[1] && import.meta.url.endsWith(process.argv[1].split('/').pop())) {
  const [, , way, id] = process.argv, file = (k) => at(`tiled/${k}.tmj`);
  if (way === 'out' && (!id || MAPS[id])) { cutProps(); for (const k of id ? [id] : MAP_IDS) { writeFileSync(file(k), JSON.stringify(toTiled(k))); console.log(`tools/tiled/${k}.tmj`); } }
  else if (way === 'in' && MAPS[id] && existsSync(file(id))) { const e = fromTiled(id, JSON.parse(readFileSync(file(id), 'utf8'))), n = e.g.length + e.del.length + e.add.length; if (n) EDITS[id] = e; else delete EDITS[id]; const src = readFileSync(at('../shared/edits.js'), 'utf8'); writeFileSync(at('../shared/edits.js'), `${src.slice(0, src.indexOf('export const EDITS'))}export const EDITS = {${Object.entries(EDITS).map(([k, v]) => `\n  ${k}: ${JSON.stringify(v)},`).join('')}${Object.keys(EDITS).length ? '\n' : ''}};\n`); console.log(`${id}: ${e.g.length} tiles, ${e.del.length} things taken away, ${e.add.length} put there. Restart the server to see it.`); }
  else console.log('node tools/tiled.js out [map]   or   node tools/tiled.js in <map>\nMaps:', MAP_IDS.join(' '));
}
