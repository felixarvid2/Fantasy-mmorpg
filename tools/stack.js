// Puts several indexed PNGs of the same width on top of each other in one file, without touching a colour. A static host may allow only so many files.
import { inflateSync, deflateSync, crc32 } from 'node:zlib';

function read(buf) {
  let p = 8, w, h, depth, type, pal, alpha = Buffer.alloc(0); const idat = [];
  while (p < buf.length) {
    const n = buf.readUInt32BE(p), k = buf.toString('latin1', p + 4, p + 8), d = buf.subarray(p + 8, p + 8 + n); p += 12 + n;
    if (k === 'IHDR') { w = d.readUInt32BE(0); h = d.readUInt32BE(4); depth = d[8]; type = d[9]; if (d[12]) throw new Error('interlaced'); } else if (k === 'PLTE') pal = d; else if (k === 'tRNS') alpha = d; else if (k === 'IDAT') idat.push(d);
  }
  if (type !== 3) throw new Error('not an indexed PNG');
  const raw = inflateSync(Buffer.concat(idat)), row = Math.ceil((w * depth) / 8), out = Buffer.alloc(w * h); let last = Buffer.alloc(row);
  for (let y = 0; y < h; y++) {
    const f = raw[y * (row + 1)], cur = Buffer.from(raw.subarray(y * (row + 1) + 1, (y + 1) * (row + 1)));
    for (let x = 0; x < row; x++) { const a = x ? cur[x - 1] : 0, b = last[x], c = x ? last[x - 1] : 0; let v = 0; if (f === 1) v = a; else if (f === 2) v = b; else if (f === 3) v = (a + b) >> 1; else if (f === 4) { const q = a + b - c, pa = Math.abs(q - a), pb = Math.abs(q - b), pc = Math.abs(q - c); v = pa <= pb && pa <= pc ? a : pb <= pc ? b : c; } cur[x] += v; }
    for (let x = 0; x < w; x++) out[y * w + x] = depth === 8 ? cur[x] : (cur[(x * depth) >> 3] >> (8 - depth - ((x * depth) & 7))) & ((1 << depth) - 1);
    last = cur;
  }
  return { w, h, out, colour: (i) => ((pal[i * 3] << 24) | (pal[i * 3 + 1] << 16) | (pal[i * 3 + 2] << 8) | (i < alpha.length ? alpha[i] : 255)) >>> 0 };
}
const chunk = (k, d) => { const b = Buffer.alloc(12 + d.length); b.writeUInt32BE(d.length, 0); b.write(k, 4, 'latin1'); d.copy(b, 8); b.writeUInt32BE(crc32(b.subarray(4, 8 + d.length)) >>> 0, 8 + d.length); return b; };

export function stack(files) { // -> { png, at: [[y, w, h], ...] }
  const L = files.map(read), w = L[0].w, h = L.reduce((n, i) => n + i.h, 0), ids = new Map(), raw = Buffer.alloc((w + 1) * h), at = []; let y = 0;
  for (const i of L) {
    if (i.w !== w) throw new Error('widths differ'); const map = []; at.push([y, i.w, i.h]);
    for (let r = 0; r < i.h; r++, y++) for (let x = 0; x < w; x++) { const v = i.out[r * w + x]; if (map[v] === undefined) { const c = i.colour(v), key = c & 255 ? c : 0; if (!ids.has(key)) ids.set(key, ids.size); map[v] = ids.get(key); } raw[y * (w + 1) + 1 + x] = map[v]; }
  }
  if (ids.size > 256) throw new Error('too many colours'); const pal = Buffer.alloc(ids.size * 3), alpha = Buffer.alloc(ids.size); for (const [c, i] of ids) { pal[i * 3] = c >>> 24; pal[i * 3 + 1] = (c >>> 16) & 255; pal[i * 3 + 2] = (c >>> 8) & 255; alpha[i] = c & 255; }
  const head = Buffer.alloc(13); head.writeUInt32BE(w, 0); head.writeUInt32BE(h, 4); head[8] = 8; head[9] = 3;
  return { at, png: Buffer.concat([Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]), chunk('IHDR', head), chunk('PLTE', pal), chunk('tRNS', alpha), chunk('IDAT', deflateSync(raw, { level: 9 })), chunk('IEND', Buffer.alloc(0))]) };
}
