// The world remembers. People you met in tales turn up in towns, seen only by you, and the townsfolk talk.
import { guestsOn, gossipFor } from '../shared/tales/after.js';
import { ARRIVALS } from '../shared/arrivals.js';
import { MAPS } from '../shared/maps.js';
const D = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);
export const afterGame = {
  // the first time in a new place: the view goes for a walk, and somebody who knows the area does the talking
  arrive(id) { const L = ARRIVALS[id]; if (!L) return; clearTimeout(this.sightT); this.sightT = setTimeout(() => { if (this.mapId !== id || this.stage || this.dead) return; this.arriving = { id, L, k: -1 }; this.stage = { cut: true }; this.keys.clear(); this.holding = false; this.ui.stageDom(); this.ui.closeAll?.(); document.body.classList.add('cine', 'arriving'); this.ui.titleCard({ m: MAPS[id].name, sub: MAPS[id].lv ? `Level ${MAPS[id].lv[0]}-${MAPS[id].lv[1]}` : '', s: 3.4 }); this.nextSight(); }, 700); },
  nextSight() { const Q = this.arriving; if (!Q) return; clearTimeout(this.sightT); const s = Q.L[++Q.k]; if (!s) return this.endSights(); const [x, y, sp, n, m] = s, sec = 2.6 + m.length * 0.042; this.camAt = { x: x + 0.5, y: y + 0.5 }; const b = this.r.m.bossAt; if (b && Math.hypot(b.x - x, b.y - y) < 5 && ![...this.ents.values()].some((e) => e.m === b.mob)) this.ents.set(-9000, { i: -9000, k: 'm', m: b.mob, x: b.x + 0.5, y: b.y + 0.5, d: 2, hp: 1, mx: 1, v: 1, st: [], at: 0, n: '', scale: 1, fade: 0, anim: 'idle' }); /* the big one, where it lives */ this.ui.radio({ s: sp, n, m, sec: sec + 1 }); this.sightT = setTimeout(() => this.nextSight(), sec * 1000); },
  endSights() { this.ents.delete(-9000); const back = this.my || this.pos; this.leaveStage(); document.body.classList.remove('cine'); if (back) this.r.snapCam = true; },
  guests() { // called when a map opens and when a tale has been finished
    for (const [i, e] of this.ents) if (e.gst) this.ents.delete(i); const st = this.r.m && this.r.m.stage; if (st || !this.ext || !this.r.m) return;
    guestsOn(this.mapId, this.ext.tale).forEach(([, , , x, y, s, n, lines, o = {}], i) => { const { until, prop, ...looks } = o, id = -1000 - i, base = prop ? { k: 'g', st1: 1, s: prop, lb: n, ...looks } : { k: 'n', act: 1, n, d: [1, 2, 3][i % 3], hp: 1, mx: 1, ...(s ? { s } : {}), ...looks }; this.ents.set(id, { i: id, x, y, v: 2, u: 'Talk', gst: 1, lines, li: 0, fade: 1, scale: 1, anim: 'idle', at: 0, st: [], ...base }); }); this.rest();
  },
  talkGuest(e) {
    if (D(e, this.my) > 3) { this.moveTo(e.x + 0.9, e.y + 0.9); this.guestWant = e.i; return; } const l = e.lines[e.li++ % e.lines.length], me = this.my, dx = me.x - e.x, dy = me.y - e.y, sx = dx - dy, sy = (dx + dy) / 2; e.d = (Math.round(Math.atan2(sy, sx) / (Math.PI / 4)) + 8) % 8; e.say = { m: l, t: this.r.t + 2.6 + l.length * 0.05 };
  },
  gossip(dt) {
    if (this.guestWant && this.my) { const e = this.ents.get(this.guestWant); if (!e) this.guestWant = 0; else if (D(e, this.my) < 2.2) { this.guestWant = 0; this.talkGuest(e); } }
    if ((this.gosT = (this.gosT ?? 9) - dt) > 0) return; this.gosT = 6; if (!this.ext || !this.my || this.stage || (this.gosN || 0) > this.r.t) return; const near = [...this.ents.values()].filter((e) => (e.npc || (e.gst && e.act)) && D(e, this.my) < 6 && !(e.say && e.say.t > this.r.t)); if (!near.length) return;
    const e = near[Math.floor(Math.random() * near.length)], L = e.gst ? e.lines : gossipFor(e.npc, this.ext.tale); if (!L.length) return; const m = L[Math.floor(Math.random() * L.length)]; e.say = { m, t: this.r.t + 3 + m.length * 0.05 }; this.gosN = this.r.t + 40;
  },
};
