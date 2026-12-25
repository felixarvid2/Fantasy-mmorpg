// "What now?": three ideas for this hero, right now, and a button that takes you there. The ideas themselves are in shared/now.js.
import { MOODS_NOW, HOW_LONG, pickNow } from '../shared/now.js';
import { MAPS, season } from '../shared/maps.js';
import { MOBS } from '../shared/monsters.js';
import { QUESTS } from '../shared/quests.js';
import { TALES } from '../shared/tales/index.js';
import { ITEMS } from '../shared/items.js';
import { HATS, need as hatNeed } from '../shared/hatter.js';
import { TALKERS, TALK_AT, need as talkNeed } from '../shared/talker.js';
import { npcAt } from '../shared/way.js';
import { sfx } from './audio.js';
import { icon } from './assets.js';
import { beastMug, bust, heroMug } from './faces.js';
import { canMeet } from './together.js';

const HOURS = 3600e3, HELLO = ['There you are.', 'It is you! Good.', 'You are back.', 'Somebody has been asking for you.'];
export const nowUi = ({ h, btn, store }) => ({
  nowKnows() { // everything that the ideas look at
    const g = this.g, m = g.me, x = g.ext || {}, H = g.hat, T = g.tk, st = (q) => this.qstate(q), B = H && H.on ? HATS[H.on].bits : [], tales = Object.keys(QUESTS).filter((q) => QUESTS[q].goals.some((k) => k.scene) && !QUESTS[q].join && !QUESTS[q].evolve && st(q) === 'avail' && m.level - QUESTS[q].lv < 30).sort((a, b) => QUESTS[b].lv - QUESTS[a].lv || (a < b ? -1 : 1));
    const n = T ? T.pick.length : 4, S = T && n < 4 ? TALKERS[T.l].steps[n] : null, at = S ? [0, 1].findIndex((i) => (T.p[i] || 0) < talkNeed(S[i])) : -1;
    return { lv: m.level, line: m.line, tier: m.tier || m.tr || 1, map: g.mapId, now: g.r.clock, skp: m.skp || 0, pts: m.pts || 0, quests: m.quests, done: m.done, st, has: (i) => this.count(i), x, tales, seed: this.nowSeed || 1, season, home: !!g.home,
      here: { hap: g.hap && g.hap.n, rift: !!g.rift, late: g.late && g.late.on > 1 ? g.late.id : '', oil: !!x.pane, parcel: x.prc === 0, meet: canMeet() }, ship: g.ship && g.ship.s, panes: this.panesLit(), sun: this.sunDone(), turns: this.vtTotal(), vil: this.vil() && { n: g.vilName() },
      hat: H && H.on ? { on: H.on, name: ITEMS[`cos_${H.on}`].name, ready: B.every((b, i) => (H.p[i] || 0) >= hatNeed(b)) } : null, tk: T ? { l: T.l, name: TALKERS[T.l].name, ready: !!S && at < 0 && m.level >= TALK_AT[n], wish: at < 0 ? '' : S[at][1] } : null };
  },
  openNow() { this.nowSeed = Math.floor(Math.random() * 1e6) + 1; this.nowSeen = new Set(); this.nowGot = null; this.open('now', 'What now?'); },
  nowFace(f, t) { const g = this.g, y = g.my; if (f.mob && MOBS[f.mob]) return beastMug(f.mob, MOBS[f.mob].boss ? 0.8 : 1.6); if (f.npc) return bust(f.npc, t); if (f.talk) return bust(`tk_${f.talk}`, t); if (f.me && y) return heroMug(y); return h('span', { class: 'nowic' }, icon(f.icon || 'chart:amber')); },
  nowGo(q) {
    const g = this.g, o = q.go; this.close('now', true); sfx('good'); if (o.q) { if (!(g.way && g.way.q === o.q)) this.showWay(o.q); } else if (o.map) { if (o.map === g.mapId) this.toast(`You are standing in it: ${MAPS[o.map].name}.`, 'good'); else this.showPlace(o.map); }
    else if (o.npc) { const w = npcAt(o.npc, g.mapId); if (!w) return this.toast('Nobody can say for certain where that is.', 'info'); g.setWay(w); this.toast(w.to === g.mapId ? `Follow the arrow to ${w.n}.` : `Follow the arrow. ${w.n} is in ${MAPS[w.to].name}.`, 'good'); }
    else if (o.win) this.open(o.win[0], o.win[1]); else if (o.call) this[o.call](); else if (o.over) this.openOver(o.over); else if (o.send) this.send(o.send); else if (o.visit) { this.socTab = 'visit'; this.open('party', 'Party and guild'); }
    else if (o.near) { const e = g.hap || g.rift || g.late; if (e && e.x) g.setWay({ to: e.map || g.mapId, x: e.x, y: e.y, n: e.n || 'the spot' }); }
  },
  w_now() {
    const g = this.g; if (!g.me || !g.ext) return []; const mood = this.nowMood || 'any', c = this.nowKnows(), key = `${mood}${this.nowSeed}`; if (!this.nowGot || this.nowGot.key !== key) { const L = pickNow(c, mood, 3, this.nowSeen); this.nowGot = { key, L: L.map((q) => ({ ...q, pic: this.nowFace(q.face, q.m) })) }; }
    const L = this.nowGot.L, B = this.nowBack, end = B && B.end && TALES[B.end[0]], E = end && end.ends.find((e) => e[0] === B.end[1]);
    return [B && h('p', { class: 'nowback' }, h('b', {}, HELLO[c.seed % HELLO.length]), ` ${B.map && MAPS[B.map] ? `You were in ${MAPS[B.map].name}, and you were level ${B.lv}.` : ''}${E ? ` The last thing that you did was “${end.name}”. ${E[2]}` : ''}`),
      h('div', { class: 'nowmood', role: 'group', 'aria-label': 'What do you feel like?' }, MOODS_NOW.map(([k, t]) => h('button', { type: 'button', class: k === mood ? 'on' : '', 'aria-pressed': k === mood, onclick: () => { this.nowMood = k; this.nowSeen = new Set(); this.nowGot = null; sfx('click'); this.refresh('now'); } }, t))),
      h('div', { class: 'nowlist' }, L.length ? L.map((q) => h('article', {}, h('div', { class: 'nowpic' }, q.pic), h('div', { class: 'nowtx' }, h('h4', {}, q.t), h('p', {}, q.m), h('small', {}, [HOW_LONG[q.long], q.foot].filter(Boolean).join(' · '))), btn(q.go.win || q.go.call || q.go.over || q.go.visit ? 'Open it' : q.go.send ? 'Go' : 'Show me the way', () => this.nowGo(q), 'pri'))) : h('p', { class: 'mut' }, 'Nothing of that sort just now. Try one of the others.')),
      h('div', { class: 'row' }, btn('Something else', () => { for (const q of L) this.nowSeen.add(q.id); if (this.nowSeen.size > 36) this.nowSeen = new Set(L.map((q) => q.id)); this.nowSeed++; this.nowGot = null; sfx('click'); this.refresh('now'); }))];
  },
  // where one was, so that it can be told when one comes back
  nowKeep(o) { const g = this.g, m = g.me; if (!m || !m.name) return; const k = `hs.last.${m.name}`, was = store.get(k) || {}; store.set(k, { ...was, t: Date.now(), lv: m.level, ...(g.stage || g.sail || !MAPS[g.mapId] || g.mapId.startsWith('tr_') ? {} : { map: g.mapId }), ...o }); },
  nowSoon(n = 0) { // the first time that it is quiet
    const g = this.g, m = g.me; clearTimeout(this.nowQ); if (!n && g.ext && m && this.nowFor !== m.name) { this.nowFor = m.name; this.nowHello(); } else if (!n && (!m || !g.ext)) { this.nowQ = setTimeout(() => this.nowSoon(), 1500); return; } if (!this.nowWait || n > 90) return;
    this.nowQ = setTimeout(() => { if (!g.playing || !g.my) return; if (g.stage || g.sail || g.war || g.dead || g.arriving || document.querySelector('.bannered, .cine') || Object.keys(this.wins).length || g.target) return this.nowSoon(n + 1); this.nowWait = false; this.openNow(); }, 3500);
  },
  nowHello() { // called when a hero steps into the world
    const g = this.g, m = g.me; clearInterval(this.nowT); this.nowBack = null; if (!m) return; const L = store.get(`hs.last.${m.name}`); this.nowT = setInterval(() => { if (g.playing) this.nowKeep(); else clearInterval(this.nowT); }, 60e3);
    if (L && Number.isFinite(L.t) && Date.now() - L.t > 5 * HOURS && m.level >= 8) { this.nowBack = { map: Object.hasOwn(MAPS, L.map) ? L.map : '', lv: Math.min(99, Math.floor(+L.lv) || 1), end: Array.isArray(L.end) && Object.hasOwn(TALES, L.end[0]) ? L.end : null }; this.nowWait = true; } this.nowKeep();
  },
});
