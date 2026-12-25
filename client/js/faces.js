// The faces people talk with (art/portraits.py). A calm face in full, and patches for the rest of what a face can do.
import { faceArt, heroRamps, canvas, drawFrame, npcSheet, heroSheet, monsterSheet } from './assets.js';
import { mumble } from './audio.js';
import { moodOf } from './mood.js';
import { formId } from '../shared/classes.js';

export const FACE_W = 104, FACE_H = 112;
const CALM = 0, TALK = 1, BLINK = 2, MOOD = { calm: 0, glad: 3, sad: 4, cross: 5, shock: 6 }, OPEN = [3, 6];
const swaps = new Map();
async function ramps(k, l) { // hair and cloth of a hero, as a list of colours to exchange
  const id = `${k}|${l.h}|${l.dy}`; if (swaps.has(id)) return swaps.get(id); const M = await heroRamps(formId(l.l, l.tr), l.sx), S = new Map(), n = (c) => parseInt(c.slice(1), 16), put = (a, b) => a.forEach((c, i) => b && b[i] && c !== b[i] && S.set(n(c), n(b[i])));
  put(M.ramps.hair, M.hair[l.h]); if (l.dy) put(M.ramps.c1, M.dye[l.dy]); const br = (c) => [16, 8, 0].reduce((v, q) => v | (Math.max(0, ((n(c) >> q) & 255) - 1) << q), 0); if (M.hair[l.h]) S.set(br(M.ramps.hair[1]), br(M.hair[l.h][1])); swaps.set(id, S); return S;
}
function tint(c, S) { if (!S.size) return; const g = c.getContext('2d'), d = g.getImageData(0, 0, c.width, c.height), p = d.data; for (let i = 0; i < p.length; i += 4) if (p[i + 3]) { const v = S.get((p[i] << 16) | (p[i + 1] << 8) | p[i + 2]); if (v !== undefined) { p[i] = v >> 16; p[i + 1] = (v >> 8) & 255; p[i + 2] = v & 255; } } g.putImageData(d, 0, 0); }
const made = new Map(); // name and colours -> the seven faces, painted once
async function faces(name, hero) {
  const key = hero ? `${name}|${hero.h}|${hero.dy}` : name; if (made.has(key)) return made.get(key);
  const F = await faceArt(name); if (!F) return null; const [img, R, v] = F, S = hero ? await ramps(name, hero) : null, one = (i) => {
    const c = canvas(FACE_W, FACE_H), g = c.getContext('2d'); for (const q of i ? [0, i] : [0]) { const f = R[q]; if (!f) continue; const [x, y, w, h, X, Y] = f; g.clearRect(X, Y, w, h); g.drawImage(img, x, y, w, h, X, Y, w, h); }
    if (S) tint(c, S); return c; };
  const out = { L: [0, 1, 2, 3, 4, 5, 6].map(one), m: R.m, v }; if (made.size > 60) made.delete(made.keys().next().value); made.set(key, out); return out;
}
const hash = (s) => { let v = 7; for (const c of String(s)) v = (v * 31 + c.charCodeAt(0)) >>> 0; return v; };
const PITCH = { m: 132, f: 218, o: 108, O: 178, k: 290, r: 160 };
const voiceOf = (name, kind, sx, beast) => { const q = hash(name), k = beast && !kind ? 'b' : kind || sx || 'm'; return { k, f: (k === 'b' ? 74 : PITCH[k] || 132) * (0.88 + ((q >> 4) % 100) / 380), w: 0.85 + ((q >> 11) % 100) / 330 }; }; // the same person always sounds the same
// `look`: { s } somebody of the world, { l, tr, sx, h, dy } a hero, { b } a monster. `sheet` is what is shown when there is no portrait of it.
export function mug(look, sheet, k = 1.9, ready = null) {
  const c = canvas(FACE_W, FACE_H), g = c.getContext('2d'), hero = look.l ? look : null, name = hero ? `${formId(look.l, look.tr)}:${look.sx}` : look.s || look.b; g.imageSmoothingEnabled = false; c.className = 'mugshot2'; let F = null, mood = 'calm', talk = 0, until = 0, next = performance.now() + 900 + Math.random() * 2500, was = '', gone = 0, plain = false, said = null;
  faces(name, hero).then((f) => { F = f; plain = !f; if (f && f.m) c.style.setProperty('--low', `${Math.min(0, 66 - f.m[1] - f.m[3])}px`); if (f && ready) ready(c, f); }).catch(() => { plain = true; });
  const show = () => {
    if (!c.isConnected) { if (++gone > 60) return; } else gone = 0; const now = performance.now();
    if (said && (F || plain) && c.isConnected) { const n = Math.floor((now - said.at) / 24); if (n >= said.t.length || now > said.at + said.ms) said = null; else if (n > said.n) { mumble(c.voice(), said.t.slice(said.n, n), said.t[n + 4] === '?'); said.n = n; } }
    if (F) {
      const say = now < talk && Math.floor(now / 95) % 2 === 1, i = MOOD[mood], open = OPEN.includes(i); if (now > next) { until = now + 130; next = now + 1800 + Math.random() * 3800; } const wink = now < until && (i === 0 || i === 4), key = `${mood}${say}${wink}`;
      if (key !== was) { was = key; g.clearRect(0, 0, FACE_W, FACE_H); g.drawImage(F.L[wink ? BLINK : i], 0, 0); if (say && F.m) { const [x, y, w, h] = F.m; g.clearRect(x, y, w, h); g.drawImage(F.L[open ? CALM : TALK], x, y, w, h, x, y, w, h); } if (look.b) c.style.translate = say ? '0 -4px' : ''; }
    } else if (plain) { const s = sheet && sheet(); g.clearRect(0, 0, FACE_W, FACE_H); if (s) drawFrame(g, s, `idle1${Math.floor(now / 260) % (s.meta.anims.idle || 1)}`, FACE_W / 2, FACE_H * (k > 1.8 ? 1.12 : 0.95), k); }
    setTimeout(show, plain ? 130 : 48);
  }; show(); c.mood = (m) => { mood = MOOD[m] === undefined ? 'calm' : m; }; c.say = (ms, text) => { talk = performance.now() + ms; if (text) said = { t: text, at: performance.now(), n: 0, ms }; }; c.voice = () => voiceOf(name, F && F.v, look.sx, look.b); return c;
}
// somebody of the world, saying something in a window
export function bust(s, text = '') { const b = s && s.startsWith('b:') ? s.slice(2) : '', c = b ? mug({ b }, () => monsterSheet(b)) : mug({ s }, () => npcSheet(s)), t = typeof text === 'string' ? text : ''; c.mood(moodOf(t)); c.say(Math.min(2400, t.length * 26), t); return c; }
export const heroMug = (l) => mug({ l: l.l, tr: l.tr, sx: l.sx, h: l.h, dy: l.dy }, () => heroSheet(l.l, l.tr, l.sx, l.h, l.dy), 1.9, (c, f) => { if (f.m) c.style.setProperty('--up', `${Math.min(0, 62 - f.m[1] - f.m[3])}px`); }); // however tall the hat is, the face is in the frame
export const beastMug = (b, k) => mug({ b }, () => monsterSheet(b), k);
