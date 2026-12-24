// HTTP (static client) + WebSocket host for the world simulation.
import { createServer } from 'node:http';
import { createReadStream } from 'node:fs';
import { readdir, stat } from 'node:fs/promises';
import { randomBytes } from 'node:crypto';
import { extname, join, normalize, resolve, sep } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { WebSocketServer } from 'ws';
import { World, newChar } from '../shared/world.js';
import { dropPost } from '../shared/post.js';
import { seasonOf } from '../shared/maps.js'; import { gleam } from '../shared/gleam.js';
import { trOf } from '../shared/classes.js';
import { addBots } from '../shared/bots.js';
import { openDb } from './db.js';

const ROOT = resolve(fileURLToPath(new URL('..', import.meta.url)));
const MIME = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8', '.json': 'application/json', '.png': 'image/png', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.webmanifest': 'application/manifest+json' };
const TICK = 100, SLOTS = 4;
const brief = (c) => ({ name: c.name, line: c.line, tier: c.tier, tr: trOf(c), sex: c.sex, hair: c.hair, dye: c.dye, level: c.level, job: c.job, map: c.map, wg: gleam(c.equip || {}) });

// everything that belongs to the game, for the copy that an installed client keeps
let files = null, filesAt = 0;
async function listing() {
  if (files && Date.now() - filesAt < 60000) return files; const out = {}; for (const [dir, pre] of [['client', ''], ['shared', 'shared/']]) for (const f of await readdir(join(ROOT, dir), { recursive: true })) if (MIME[extname(f)] && f !== 'sw.js') { const s = await stat(join(ROOT, dir, f)); if (s.isFile()) out[pre + f.split(sep).join('/')] = `${s.size.toString(36)}-${Math.floor(s.mtimeMs).toString(36)}`; } filesAt = Date.now(); for (const f in out) if (f.endsWith('.webp')) delete out[f.replace(/webp$/, 'png')]; /* the same picture, for the tools */ return (files = out);
}
async function serve(req, res) {
  const head = { 'X-Content-Type-Options': 'nosniff', 'Referrer-Policy': 'no-referrer', 'X-Frame-Options': 'SAMEORIGIN' };
  const fail = (code, m) => { res.writeHead(code, { ...head, 'Content-Type': 'text/plain' }); res.end(m); };
  if (req.method !== 'GET' && req.method !== 'HEAD') return fail(405, 'Method not allowed');
  let p; try { p = decodeURIComponent(new URL(req.url, 'http://x').pathname); } catch { return fail(400, 'Bad request'); }
  if (p === '/health') { res.writeHead(200, { ...head, 'Content-Type': 'application/json' }); return res.end('{"ok":true}'); }
  if (p === '/files.json') { const b = JSON.stringify(await listing()); res.writeHead(200, { ...head, 'Content-Type': 'application/json', 'Cache-Control': 'no-cache' }); return res.end(req.method === 'HEAD' ? '' : b); }
  if (p === '/') p = '/index.html'; if (p.includes('\0')) return fail(400, 'Bad request');
  const base = join(ROOT, p.startsWith('/shared/') ? 'shared' : 'client'), file = normalize(join(base, p.startsWith('/shared/') ? p.slice(7) : p));
  if (!file.startsWith(base + sep) || !MIME[extname(file)]) return fail(404, 'Not found');
  try {
    const s = await stat(file); if (!s.isFile()) return fail(404, 'Not found');
    const tag = `"${s.size.toString(36)}-${Math.floor(s.mtimeMs).toString(36)}"`, h = { ...head, 'Content-Type': MIME[extname(file)], ETag: tag, 'Cache-Control': 'no-cache' };
    if (req.headers['if-none-match'] === tag) { res.writeHead(304, h); return res.end(); }
    res.writeHead(200, { ...h, 'Content-Length': s.size }); if (req.method === 'HEAD') return res.end(); createReadStream(file).on('error', () => res.destroy()).pipe(res);
  } catch { fail(404, 'Not found'); }
}

export function start({ port = 8080, host, dbFile = join(ROOT, 'data', 'world.db'), dev = false, xpRate = 1, dropRate = 1, maxPlayers = 500, trustProxy = false, quiet = false, bots = 0 } = {}) {
  const db = openDb(dbFile), dirty = new Map(), tokens = new Map(), tries = new Map();
  const world = new World({ season: process.env.SEASON ?? seasonOf(), dev, xpRate, dropRate, onSave: (c) => dirty.set(c.name, c), known: (n) => db.nameOf(n), onCommit: (c, m) => { dirty.set(c.name, c); try { db.tx(() => { db.saveChar(c); db.saveMeta(m); }); dirty.delete(c.name); } catch (e) { world.metaDirty = true; console.error('letter not saved yet', e); } }, meta: db.meta(), onMeta: (m) => { try { db.saveMeta(m); } catch (e) { console.error('meta save failed', e); } } });
  const think = bots ? addBots(world, bots) : () => {};
  const flush = () => { if (!dirty.size) return; const l = [...dirty.values()]; dirty.clear(); try { db.tx(() => l.forEach(db.saveChar)); } catch (e) { l.forEach((c) => dirty.has(c.name) || dirty.set(c.name, c)); console.error('save failed', e); } };
  const http = createServer(serve), wss = new WebSocketServer({ server: http, path: '/ws', maxPayload: 8192, perMessageDeflate: { threshold: 1024, concurrencyLimit: 4 } });
  const limited = (ip) => { const now = Date.now(), t = (tries.get(ip) || []).filter((x) => now - x < 60000); t.push(now); tries.set(ip, t); return !dev && t.length > 20; };

  wss.on('connection', (ws, req) => {
    const ip = (trustProxy && String(req.headers['x-forwarded-for'] || '').split(',').pop().trim()) || req.socket.remoteAddress; let account = 0, player = null, busy = false, n = 0, t0 = Date.now(); ws.alive = true;
    const send = (m) => { if (ws.readyState === 1) ws.send(JSON.stringify(m)); };
    const err = (m) => send({ t: 'err', m }), list = () => send({ t: 'chars', c: db.chars(account).map((c) => brief(world.players.get(c.name.toLowerCase())?.c || dirty.get(c.name) || c)), slots: SLOTS });
    const auth = (id, name) => { account = id; const token = randomBytes(24).toString('base64url'); tokens.set(token, { id, name, t: Date.now() }); send({ t: 'auth', token, name }); list(); };
    const AUTH = {
      async register(m) { const u = String(m.u || ''), p = String(m.p || ''); if (!/^[\p{L}\p{N}_-]{3,20}$/u.test(u)) return err('Account names are 3-20 letters or digits.'); if (p.length < 8 || p.length > 200) return err('Passwords need at least 8 characters.'); if (limited(ip)) return err('Too many attempts. Wait a minute.'); auth(await db.register(u, p), u); },
      async login(m) { if (limited(ip)) return err('Too many attempts. Wait a minute.'); const u = String(m.u || '').slice(0, 40); auth(await db.login(u, String(m.p || '').slice(0, 200)), u); },
      async resume(m) { const s = tokens.get(String(m.token || '')); if (!s || Date.now() - s.t > 7 * 864e5) return send({ t: 'expired' }); tokens.delete(m.token); auth(s.id, s.name); },
      create(m) { if (!account) return; if (db.chars(account).length >= SLOTS) return err('All character slots are used.'); let c; try { c = newChar({ name: String(m.name || ''), line: dev && m.line ? String(m.line) : 'novice', sex: m.sex, hair: m.hair, dye: m.dye }); } catch (e) { return err(e.message); } if (db.nameTaken(c.name)) return err('That name is taken.'); db.addChar(account, c); list(); },
      remove(m) { if (!account) return; const name = String(m.name || ''); if (world.players.has(name.toLowerCase())) return err('That character is online.'); flush(); const was = db.char(account, name); db.delChar(account, name); if (was) dropPost(world, name); list(); },
      enter(m) {
        if (!account || player) return; if (world.players.size >= maxPlayers) return err('The world is full. Try again soon.'); const name = String(m.name || ''), on = world.players.get(name.toLowerCase());
        if (on) { if (!db.char(account, name)) return; world.leave(on); on.kick?.(); } flush(); const c = db.char(account, name); if (!c) return err('No such character.');
        send({ t: 'enter' }); player = world.join(c, (b) => { if (ws.bufferedAmount > 4e6) return ws.terminate(); send({ t: 'b', m: b }); }); player.kick = () => { player = null; send({ t: 'kicked' }); ws.close(4001); };
      },
    };
    ws.on('pong', () => { ws.alive = true; }); ws.on('error', () => {});
    ws.on('close', () => { if (player) { world.leave(player); player = null; } });
    ws.on('message', async (raw, bin) => {
      const now = Date.now(); if (now - t0 > 1000) { t0 = now; n = 0; } if (++n > 80) return ws.close(4008); if (bin) return;
      let m; try { m = JSON.parse(raw); } catch { return; } if (!m || typeof m !== 'object') return;
      if (m.t === 'ping') return send({ t: 'pong', c: m.c }); if (m.t === 'logout') { if (player) { world.leave(player); player = null; } if (account) list(); return; }
      if (player) { try { player.recv(m); } catch (e) { console.error('message failed', m.t, e); } return; }
      if (!Object.hasOwn(AUTH, m.t) || busy) return; busy = true; try { await AUTH[m.t](m); } catch (e) { err(e.message.length < 80 ? e.message : 'Something went wrong.'); } busy = false;
    });
  });

  let last = performance.now(), slow = 0;
  const loop = setInterval(() => { const now = performance.now(), dt = Math.min(0.3, (now - last) / 1000); last = now; try { think(); world.tick(dt); } catch (e) { console.error('tick failed', e); } for (const p of world.players.values()) p.flush(); slow = Math.max(slow * 0.99, performance.now() - now); }, TICK);
  const saver = setInterval(flush, 5000), beat = setInterval(() => { for (const ws of wss.clients) { if (!ws.alive) { ws.terminate(); continue; } ws.alive = false; ws.ping(); } const now = Date.now(); for (const [k, v] of tries) if (now - v[v.length - 1] > 60000) tries.delete(k); for (const [k, v] of tokens) if (now - v.t > 7 * 864e5) tokens.delete(k); }, 30000);
  const stop = () => new Promise((ok) => { [loop, saver, beat].forEach(clearInterval); world.saveAll(); flush(); for (const ws of wss.clients) ws.terminate(); wss.close(); http.close(() => { flush(); db.close(); ok(); }); http.closeAllConnections(); });
  return new Promise((ok, no) => { http.once('error', no); http.listen(port, host, () => { const p = http.address().port; if (!quiet) console.log(`Hollowstar Online is running: http://localhost:${p}`); ok({ port: p, world, stop, slowest: () => slow }); }); });
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const e = process.env, s = await start({ port: Number(e.PORT) || 8080, host: e.HOST, dbFile: e.DB_FILE, dev: e.DEV === '1', xpRate: Number(e.XP_RATE) || 1, dropRate: Number(e.DROP_RATE) || 1, maxPlayers: Number(e.MAX_PLAYERS) || 500, trustProxy: e.TRUST_PROXY === '1', bots: Number(e.BOTS) || 0 });
  let going = false; for (const sig of ['SIGINT', 'SIGTERM']) process.on(sig, async () => { if (going) return; going = true; await s.stop(); process.exit(0); });
}
