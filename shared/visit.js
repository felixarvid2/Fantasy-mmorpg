// Friends in one another's worlds. One browser runs the world; the others bring a hero, play, and take the hero home again.
// Nothing here knows how the two are connected: a line is anything with `send(text)` and `close()`.
import { cleanHero, tryHero, unpackHero } from './carry.js';
import { ITEMS } from './items.js';
import { MAP_IDS } from './maps.js';
import { QUESTS } from './quests.js';
import { SKILLS } from './skills.js';

export const SEATS = 3; // how many friends fit into one browser's world
const PART = 14000, BIG = 6e6;
export const EDITION_KEY = [ITEMS, QUESTS, SKILLS].map((o) => Object.keys(o).length).concat(MAP_IDS.length).join('.'); // both must have the same game

// Messages of any length over a line that only takes short ones. The first letter says whether there is more to come.
export class Line {
  constructor(raw, on, cap = BIG) { this.raw = raw; this.on = on; this.cap = cap; this.buf = []; this.n = 0; this.open = true; }
  send(m) { if (!this.open) return; const s = JSON.stringify(m); try { for (let i = 0; i < s.length; i += PART) this.raw.send(`${i + PART < s.length ? '+' : '.'}${s.slice(i, i + PART)}`); } catch { this.close(); } }
  take(t) {
    if (!this.open || typeof t !== 'string') return; this.n += t.length; if (this.n > this.cap) return this.close(); this.buf.push(t.slice(1)); if (t[0] === '+') return undefined;
    let m; const s = this.buf.join(''); this.buf = []; this.n = 0; try { m = JSON.parse(s); } catch { return undefined; } if (m && typeof m === 'object' && !Array.isArray(m)) this.on(m); return undefined;
  }
  close() { if (!this.open) return; this.open = false; try { this.raw.close(); } catch { /* it is closed already */ } this.gone?.(); }
}

// The host's side of one friend. `world` is the host's own, `taken(name)` says whether somebody here has got that name already.
export class Door {
  constructor(world, raw, { World, taken = () => false, beside = () => null, told = () => {} }) {
    Object.assign(this, { world, World, taken, beside, told, p: null, name: '', heard: 0, n: 0, t0: 0, kept: 0, busy: false }); this.line = new Line(raw, (m) => this.hear(m), 2e6); this.line.gone = () => this.leave();
  }
  take(t) { this.line.take(t); }
  hear(m) {
    this.heard = 0; if (m.t === 'ping') return this.line.send({ t: 'pong', c: m.c }); if (m.t === 'hello') return void this.hello(m); if (!this.p) return undefined;
    if (m.t === 'logout') return this.leave('bye'); if (++this.n > 90) return undefined; try { this.p.recv(m); } catch (e) { console.error('a visitor said something odd', m.t, e); } return undefined;
  }
  async hello(m) {
    if (this.p || this.busy) return; this.busy = true; const no = (why) => { this.line.send({ t: 'no', m: why }); this.busy = false; };
    if (m.v !== EDITION_KEY) return no('You two do not have the same edition of the game. Reload the page, both of you, and try again.');
    let c; try { c = tryHero(this.World, await unpackHero(m.hero)); } catch (e) { return no(e.message); }
    if (this.taken(c.name) || this.world.players.has(c.name.toLowerCase())) return no(`There is somebody called ${c.name} here already.`); if (!this.line.open) return;
    this.line.send({ t: 'enter' }); this.p = this.world.join(c, (b) => this.line.send({ t: 'b', m: b })); this.name = c.name; this.p.visitor = true; this.busy = false;
    const at = this.beside(); if (at) this.p.enter(at[0], at[1], at[2]); this.keep(); this.told('in', this);
  }
  keep() { if (!this.p) return; this.p.snapshot(); const s = JSON.stringify(this.p.c); if (s === this.was) return; this.was = s; this.line.send({ t: 'keep', c: this.p.c }); } // the hero lives at the friend's, so the friend hears how it is getting on
  tick(dt) { // from the host, a few times a second
    this.heard += dt; this.t0 += dt; if (this.t0 >= 1) { this.t0 = 0; this.n = 0; } if (this.heard > 25) return this.line.close(); this.kept += dt; if (this.kept > 8) { this.kept = 0; this.keep(); } return undefined;
  }
  leave(why) { const p = this.p; if (!p) return; this.world.leave(p); this.was = ''; if (this.line.open) { this.keep(); this.line.send({ t: why || 'bye' }); } this.p = null; this.told('out', this); }
  sendHome() { this.leave('bye'); setTimeout(() => this.line.close(), 400); }
}

// The friend's side: the same face as the line to a server (client/js/net.js).
export class Trip {
  constructor(raw, { on, keep, over, now = () => Date.now() }) {
    Object.assign(this, { on, keepIt: keep, over, now, ping: 0, solo: false, away: true, at: now(), done: false }); this.line = new Line(raw, (m) => this.hear(m)); this.line.gone = () => this.end(this.why || 'The line to your friend has gone quiet. Your hero is safe.');
    this.beat = setInterval(() => { if (this.now() - this.at > 20000) return this.line.close(); this.line.send({ t: 'ping', c: this.now() }); return undefined; }, 4000);
  }
  take(t) { this.line.take(t); }
  go(name, text) { this.name = name; this.line.send({ t: 'hello', v: EDITION_KEY, hero: text }); }
  hear(m) {
    this.at = this.now();
    if (m.t === 'pong') this.ping = Math.max(0, Math.round(this.now() - m.c)); else if (m.t === 'enter' || m.t === 'b') this.on(m);
    else if (m.t === 'keep') { let c; try { c = cleanHero(m.c); } catch { return; } if (c.name === this.name) this.keepIt(c); } // only ever the hero that went out
    else if (m.t === 'no') this.end(String(m.m || 'They would not let you in.').slice(0, 200)); else if (m.t === 'bye') this.end(this.late ? '' : 'Your friend\'s world has closed for today. You are home again, with everything that you found.');
  }
  send(m) { if (m.t === 'logout') this.late = setTimeout(() => this.end(''), 2500); this.line.send(m); }
  end(why) { if (this.done) return; this.done = true; clearInterval(this.beat); clearTimeout(this.late); this.line.gone = null; this.line.close(); this.over(why); }
}
