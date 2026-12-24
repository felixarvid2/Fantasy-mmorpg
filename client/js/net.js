// Two transports with the same protocol: a WebSocket to the server, or the world simulation running in this page.
const store = { get(k) { try { return JSON.parse(localStorage.getItem(k)); } catch { return null; } }, set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch { return false; } }, del(k) { try { localStorage.removeItem(k); } catch { /* storage is blocked */ } } };
import { seasonOf } from '../shared/maps.js';
export { store };

export class Online {
  constructor(on) { this.on = on; this.solo = false; this.ping = 0; this.tries = 0; this.connect(); setInterval(() => this.send({ t: 'ping', c: Math.round(performance.now()) }), 5000); }
  connect() {
    const u = new URL('ws', location.href.replace(/[^/]*([?#].*)?$/, '')); u.protocol = u.protocol === 'https:' ? 'wss:' : 'ws:'; const ws = (this.ws = new WebSocket(u));
    ws.onopen = () => { this.tries = 0; this.on({ t: 'open' }); }; ws.onmessage = (e) => { const m = JSON.parse(e.data); if (m.t === 'pong') this.ping = Math.round(performance.now() - m.c); else this.on(m); };
    ws.onclose = (e) => { this.on({ t: 'closed', kicked: e.code === 4001 }); if (e.code !== 4001) setTimeout(() => this.connect(), Math.min(8000, 600 * 2 ** this.tries++)); };
  }
  send(m) { if (this.ws.readyState === 1) this.ws.send(JSON.stringify(m)); }
}

export class Solo {
  constructor(on) { this.on = on; this.solo = true; this.ping = 0; this.mem = store.get('hs.chars') || []; this.boot(); }
  async boot() {
    this.list(); await new Promise((r) => setTimeout(r, 60)); // the menu first
    const [{ World, newChar }, { addBots }] = await Promise.all([import('../shared/world.js'), import('../shared/bots.js')]); this.newChar = newChar; this.World = World;
    this.world = new World({ unhurried: true, season: seasonOf(), bossRespawn: 180, meta: store.get('hs.world'), onMeta: (m) => store.set('hs.world', m), known: (n) => (this.mem.find((c) => c.name.toLowerCase() === n.toLowerCase()) || {}).name || '', onSave: (c) => { if (this.mem.includes(c)) store.set('hs.chars', this.mem); } }); let bots = () => {}, last = performance.now();
    this.step = () => { const now = performance.now(), dt = Math.min(0.3, (now - last) / 1000); if (dt < 0.07) return; last = now; if (this.out) return; try { bots(); this.world.tick(dt); } catch (e) { console.error('tick failed', e); } for (const p of this.world.players.values()) p.flush(); }; setInterval(() => this.step(), 100);
    addEventListener('pagehide', () => this.world.saveAll()); if (this.eager) this.send(this.eager);
    const pause = () => new Promise((r) => setTimeout(r, 350)); await pause(); bots = addBots(this.world, 12); do await pause(); while (this.world.makeOne()); // the rest of the world, one area at a time
  }
  // a hero as text, out and in. Resolves to the text, or to the name of whoever has arrived
  async carry(name) { this.world?.saveAll(); const c = this.mem.find((q) => q.name === name); return (await import('../shared/carry.js')).packHero(c); }
  async arrive(text) {
    const { unpackHero, tryHero } = await import('../shared/carry.js'), [c, { World }] = await Promise.all([unpackHero(text), import('../shared/world.js')]), old = this.mem.findIndex((q) => q.name.toLowerCase() === c.name.toLowerCase());
    if (old >= 0) throw new Error(`There is already a ${this.mem[old].name} here. Delete that one first, if this is the one that you want.`); if (this.mem.length >= 4) throw new Error('All four places are taken.'); tryHero(World, c); this.mem.push(c); store.set('hs.chars', this.mem); this.list(); return c.name;
  }
  bring(c) { const i = this.mem.findIndex((q) => q.name === c.name); if (i >= 0) { this.mem[i] = c; store.set('hs.chars', this.mem); } } // a hero of ours, as they are by now, somewhere else
  list() { this.on({ t: 'chars', c: this.mem, slots: 4 }); }
  send(m) {
    m = JSON.parse(JSON.stringify(m)); if (this.player && m.t !== 'logout') return this.player.recv(m);
    if (m.t === 'create') { try { if (this.mem.some((c) => c.name.toLowerCase() === m.name.toLowerCase())) throw new Error('That name is taken.'); this.mem.push(this.newChar(m)); store.set('hs.chars', this.mem); this.list(); } catch (e) { this.on({ t: 'err', m: e.message }); } }
    if (m.t === 'remove') { this.mem = this.mem.filter((c) => c.name !== m.name); store.set('hs.chars', this.mem); this.list(); } if (m.t === 'enter' && !this.world) { this.eager = m; return; } if (m.t === 'enter') { const c = this.mem.find((q) => q.name === m.name); if (c) { this.on({ t: 'enter' }); this.player = this.world.join(c, (b) => this.on({ t: 'b', m: b })); } } if (m.t === 'logout') { if (this.player) { this.world.leave(this.player); this.player = null; } this.list(); }
  }
}
