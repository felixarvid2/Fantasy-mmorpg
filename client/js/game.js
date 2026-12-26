// Client state: applies server messages, animates entities, turns input into messages.
import { logical } from './keys.js';
import { padGame } from './pad.js';
import { signGame } from './signs.js';
import { oddGame } from './odd.js';
import { newsGame } from './news.js';
import { Renderer } from './render.js';
import { sfx, play, area, dusk, heat, ambience, weather, thunder } from './audio.js';
import { A } from './assets.js';
import { buildMap, setSeason, MAPS } from '../shared/maps.js';
import { MOBS } from '../shared/monsters.js';
import { ITEMS, TIER_COLOR } from '../shared/items.js';
import { SKILLS } from '../shared/skills.js';
import { EL_COLOR } from '../shared/formulas.js';
import { dirOf } from '../shared/world.js';
import { EMOTES } from './data.js';
import { buskGame } from './busk.js';
import { encoreGame } from './encore.js';
import { ninesGame } from './nines.js'; import { rumpGame } from './rumpus.js';
import { chartGame } from './charts.js';
import { GIFTS } from '../shared/dawn.js';
import { formName } from '../shared/classes.js';
import { derbyGame } from './derby.js';
import { guideGame } from './guide.js';
import { wantedGame } from './wanted.js';
import { curioGame } from './curios.js'; import { tideGame } from './tide.js'; import { passGame } from './passing.js'; import { tableGame } from './tabletop.js'; import { hotelGame } from './hotel.js'; import { lampGame } from './lamps.js'; import { digGame } from './dig.js'; import { busGame } from './bus.js'; import { courtGame } from './court.js'; import { gateGame } from './gate.js'; import { hallGame } from './variety.js'; import { safariGame } from './safari.js'; import { argueGame } from './argue.js'; import { swapGame } from './swap.js'; import { wordGame } from './words.js'; import { longGame } from './marble.js'; import { hopGame } from './hop.js';
import { watchGame } from './watch.js'; import { kitGame } from './kitchen.js'; import { yardGame } from './yard.js'; import { snowGame } from './snow.js'; import { golfGame } from './golf.js'; import { stintGame } from './stint.js'; import { SHIFTS } from '../shared/stint.js'; import { fishGame } from './fishing.js'; import { hapGame } from './haps.js'; import { burglarGame } from './museum.js';
import { pressGame } from './press.js';
import { postGame } from './post.js';
import { duelGame } from './duel.js'; import { warGame } from './cheese.js'; import { vaultGame } from './vault.js'; import { duoGame } from './duo.js';
import { cupGame } from './cup.js';
import { photoGame } from './photo.js'; import { albumGame } from './album.js';
import { gameMixin } from './more.js';
import { overGame } from './over.js';
import { reactGame } from './reactions.js';
import { setGame } from './sets.js';
import { fellowGame } from './fellows.js';
import { homeGame } from './home.js';
import { hatEvent } from './livehats.js'; import { hatterGame } from './hatter.js'; import { shapeGame } from './shape.js'; import { talkerGame } from './talker.js'; import { sailGame, drawSea, drawShots } from './sail.js'; import { isleGame } from './village.js'; import { gardenGame } from './garden.js'; import { rocketGame } from './rockets.js'; import { paperGame } from './envelope.js';
import { islandMap } from '../shared/tales/island.js'; import { setOut } from '../shared/vault/envelope.js';
import { stageGame, stageMap } from './stage.js';
import { afterGame } from './after.js';

const D = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);
const said = (s) => { const v = s.v || ''; return /shell|boom/.test(v) && s.line === 'gunner' ? 'boom' : /bullets[4-9]/.test(v) ? 'volley' : /bullets/.test(v) || (s.line === 'gunner' && /chain/.test(v)) ? 'gun' : s.line === 'gunner' && /rail/.test(v) ? 'rifle' : /pages|ink/.test(v) ? 'paper' : s.type === 'shape' ? 'poof' : s.line === 'changer' && /claws/.test(v) ? 'crit' : null; }; // what a gun or a book sounds like
export class Game {
  constructor(net, cv, over) { this.net = net; this.r = new Renderer(cv, over); this.ents = new Map(); this.me = null; this.my = null; this.inv = []; this.eq = {}; this.cds = {}; this.keys = new Set(); this.mouse = null; this.ui = null; this.buffs = {}; this.playing = false; this.over = over; this.pets = new Map(); this.ext = null; this.bind(); }
  send(m) { this.net.send(m); }
  reset() { this.ents.clear(); this.pets.clear(); this.ext = this.guild = this.rift = this.hap = this.spire = this.keep = this.stall = null; this.me = this.my = null; this.target = 0; this.playing = false; this.party = null; this.buffs = {}; this.cds = {}; this.dead = null; this.aim = null; this.want = null; this.home = this.placing = this.ghost = null; this.homeAt = ''; this.arrange = this.homeMine = false; }

  // ---- messages
  batch(list) { for (const m of list) { const f = this[`on_${m.t}`]; if (f) f.call(this, m); } }
  on_map(m) { setSeason(m.s); this.ents.clear(); this.pets.clear(); this.target = 0; this.want = null; this.aim = null; this.id = m.i; const v = m.vil || (m.st && m.st.vil), B = v ? islandMap(buildMap(m.id), v, !!m.st) : m.st && m.st.own ? setOut(m.st.own) : buildMap(m.id), M = m.st ? stageMap(B, m.st) : B; this.leaveStage(); if (m.id !== 'sky') this.leaveSea(); this.r.setMap(M); if (m.c != null) this.r.clock = m.c; this.mapId = m.id; this.pos = { x: m.x, y: m.y }; this.playing = true; this.dead = null; this.ui.dead(null); m.st && m.st.music ? play(m.st.music) : area(MAPS[m.id].music); sfx('portal'); if (!m.st) this.onPaper(); if (m.st) { this.stage = {}; if (m.st.wx) this.r.wxSet = { k: m.st.wx, p: 1 }; } this.newsSoon(); this.ui.nowSoon(); if (m.nw) this.arrive(m.id); if (this.prologue && !m.st) { this.prologue = false; this.ui.curtain({ to: 1, ms: 0 }); setTimeout(() => this.send({ t: 'scene', a: 'prologue' }), 250); setTimeout(() => { if (!this.stage) this.ui.curtain({ to: 0, ms: 500 }); }, 2500); } this.ui.map(m.st ? { ...M.def, tale: 1 } : v ? M.def : MAPS[m.id]); this.guests(); if (this.dawnNews && !m.st) { const d = this.dawnNews; this.dawnNews = null; setTimeout(() => { this.ui.closeAll(); this.ui.banner('Level 1', `${'★'.repeat(d.n)} ${formName(d.l, 1)}. ${GIFTS[d.g][0]}, for good`); setTimeout(() => this.ui.open('char'), 3400); }, 1200); } }
  on_me(m) { const old = this.me; this.me = m; for (const [k, ms] of m.bf) this.buffs[k] = { end: performance.now() + ms, ms: Math.max(ms, this.buffs[k]?.ms || 0) }; for (const k in this.buffs) if (!m.bf.some((b) => b[0] === k)) delete this.buffs[k]; if (this.my && m.D) { this.my.mx = m.D.hpMax; if (m.hp != null) this.my.hp = m.hp; } this.ui.me(old); }
  on_hs(m) { if (!this.me) return; this.me.hp = m.hp; this.me.sp = m.sp; const e = this.ents.get(this.id); if (e) { e.hp = m.hp; e.mx = this.me.D.hpMax; } this.ui.vitals(); }
  on_inv(m) { this.inv = m.inv; this.eq = m.eq; if (this.me) this.me.cr = m.cr; this.ui.bag(); }
  on_sp({ e }) {
    if (e.k === 'n' && this.metFel(e.npc)) return;
    const o = this.ents.get(e.i); Object.assign(e, { fade: 0, at: this.r.t, dist: 0, ox: 0, oy: 0, anim: e.dead ? 'dead' : e.sit ? 'sit' : 'idle' }); if (o) this.ents.delete(e.i); e.pub = true;
    if (e.k === 'd') { const it = ITEMS[e.it]; e.icon = e.cr ? 'credits:gold' : it.icon; e.label = e.cr ? `${e.cr} credits` : `${e.r ? `+${e.r} ` : ''}${it.name}${e.n > 1 ? ` x${e.n}` : ''}`; e.rare = it && (it.kind === 'card' ? '#e79bff' : it.uq ? '#ff9a4a' : it.unique ? '#ffd23d' : it.kind === 'gear' ? TIER_COLOR[it.tier] : ['aetherore', 'staralloy'].includes(it.id) ? '#8fffb0' : null); if (e.rare && it.kind !== 'mat') sfx('rare'); }
    if (e.sc) e.scale = e.sc; if (e.el) e.scale = MOBS[e.m].size === 'L' ? 1.2 : 1.35; if (e.p && e.p.length) e.path = e.p.map((q) => [...q]); this.ents.set(e.i, e); if (e.bt || e.k === 'v') this.seaIn(e); if (e.i === this.id) { this.my = e; if (this.me) this.ui.me(this.me); } if (e.k === 'm' && MOBS[e.m].boss) { sfx('boss', 2); }
  }
  on_de(m) { const e = this.ents.get(m.i); if (!e) return; if (m.w === 1 && e.k === 'g') { this.ents.delete(m.i); this.r.fx.burst(e.x, e.y, 14, e.s.startsWith('herb') ? 'heal' : e.rf ? 'void' : 'gold', 12, 1.8); return; } if (m.w === 1 && e.k !== 'd') { this.anim(e, 'dead'); e.gone = 1; e.path = null; e.hp = 0; if (e.k === 'm') this.r.fx.puff(e.x, e.y, MOBS[e.m].boss ? 10 : 3, MOBS[e.m].boss ? 1.3 : 0.35); if (e.k === 'm' && MOBS[e.m].boss) this.r.fx.boom(e.x, e.y, 3, MOBS[e.m].el); this.r.fx.burst(e.x, e.y, 14, e.k === 'm' ? (MOBS[e.m].el === 'neutral' ? 'neutral' : MOBS[e.m].el) : 'gold', e.k === 'm' && MOBS[e.m].boss ? 60 : 12, 2); sfx('kill'); if (e.k === 'm' && MOBS[e.m].boss) this.r.fx.jolt(10); } else this.ents.delete(m.i); if (this.target === m.i) { this.target = 0; this.ui.target(); } if (this.want === m.i) this.want = null; }
  on_mv(m) { const e = this.ents.get(m.i); if (!e) return; const err = Math.hypot(e.x - m.x, e.y - m.y); if (err > 3) { e.x = m.x; e.y = m.y; e.ox = e.oy = 0; } else { e.ox = m.x - e.x; e.oy = m.y - e.y; } e.v = m.v; e.path = m.p.length ? m.p : null; e.sit = 0; }
  on_glide(m) { const e = this.ents.get(m.i); if (!e) return; Object.assign(e, { path: null, sit: 0, ox: 0, oy: 0, gl: { x0: m.x, y0: m.y, x1: m.x1, y1: m.y1, t0: this.r.t, d: m.d } }); e.d = dirOf(m.x1 - m.x, m.y1 - m.y); this.anim(e, 'idle'); this.r.fx.ring(m.x, m.y, 1.6, 'cyan'); this.r.fx.rise(m.x, m.y, 0.9, 'cyan', 14); if (m.i === this.id) { this.want = null; sfx('wind'); } }
  on_tp(m) { const e = this.ents.get(m.i); if (!e) return; e.path = null; if (e.B) { e.B.x = e.x = m.x; e.B.y = e.y = m.y; e.tail = []; if (e.i === this.id) this.r.snapCam = true; return; } const d = Math.hypot(e.x - m.x, e.y - m.y); if (d < 6) { e.ox = m.x - e.x; e.oy = m.y - e.y; e.fast = 1; } else { e.x = m.x; e.y = m.y; e.ox = e.oy = 0; if (e.i === this.id) this.r.snapCam = d > 14; } }
  on_atk(m) { const a = this.ents.get(m.a), b = this.ents.get(m.b); if (!a) return; if (b) a.d = dirOf(b.x - a.x, b.y - a.y); this.anim(a, 'attack', m.ms / 1000); setTimeout(() => { const A2 = this.ents.get(m.a), B = this.ents.get(m.b); if (A2 && B) this.r.fx.basic(A2, B, m.rg, m.el, a.l); }, m.ms * 0.3); if (this.near(a)) sfx(!m.rg ? 'swing' : a.l === 'gunner' ? a.tr >= 12 ? 'rifle' : 'gun' : a.l === 'summoner' ? 'paper' : 'shot'); }
  on_dmg(m) {
    if (this.yd) this.ydHit(m);
    const b = this.ents.get(m.b), a = this.ents.get(m.a); if (!b) return; const mine = m.b === this.id, far = !mine && m.a !== this.id && m.b !== this.target; if (mine || m.a === this.id) this.fought = performance.now(); const el = m.el, col = mine ? '#ff6b78' : m.c ? '#ffd83d' : el !== 'neutral' ? EL_COLOR[el] : '#ffffff', delay = a && m.k === 0 ? 170 : 0; b.hp = m.hp; if (m.c && a && a.co === 'volc') a.hatGo = this.r.t;
    m.d.forEach((d, i) => setTimeout(() => { if (!d) { this.r.num(b, 'MISS', '#b9c4e0', 0, 1); if (this.near(b)) sfx('miss'); return; } this.r.num(b, m.c ? `${d}!` : d, col, !far && (m.c || (m.d.length === 1 && d > 999)), far); b.flash = 0.09; b.shakeT = 0.18; if (this.near(b)) { this.r.fx.impact(b, el, m.c); sfx(mine ? 'hurt' : m.c ? 'crit' : 'hit'); if (mine || m.a === this.id || b.i === this.target) heat(); } if (b.anim === 'idle') this.anim(b, 'hurt', 0.2); }, delay + i * 90)); if (mine) { const n = m.d.reduce((a, d) => a + d, 0); if (m.c) this.r.fx.jolt(4); if (n && this.me) this.buzz(Math.min(1, 0.15 + (n / this.me.D.hpMax) * 3)); } if (m.b === this.target) this.ui.target();
    if (mine && a && a.k === 'm' && !this.target) { this.lastFoe = a.i; }
  }
  on_hp(m) { const e = this.ents.get(m.i); if (e) { e.hp = m.hp; if (m.mx) e.mx = m.mx; if (this.target === m.i) this.ui.target(); } }
  on_heal(m) { const e = this.ents.get(m.i); if (!e) return; e.hp = m.hp; if (!m.q) { this.r.num(e, `+${m.a}`, '#7dff9a'); this.r.fx.rise(e.x, e.y, 0.5, 'heal', 10); if (this.near(e)) sfx('heal', 0.2); } }
  on_st(m) { const e = this.ents.get(m.i); if (!e) return; e.st = (e.st || []).filter((k) => k !== m.k); if (m.on) { e.st.push(m.k); if (['stun', 'freeze', 'sleep'].includes(m.k)) e.path = null; } if (m.i === this.id) this.ui.buffs(); }
  on_cast(m) { const e = this.ents.get(m.i); if (!e) return; const s = SKILLS[m.k]; e.cast = { t: this.r.t, d: m.ms / 1000, n: s.name }; if (s.own) this.utter(e, m.k, m.ms); if (m.b && m.b !== m.i) { const b = this.ents.get(m.b); if (b) e.d = dirOf(b.x - e.x, b.y - e.y); } else if (m.x) e.d = dirOf(m.x - e.x, m.y - e.y); this.anim(e, 'cast', m.ms / 1000); if (s.aim === 'ground') this.r.fx.ring(m.x, m.y, m.r || 1.5, s.el || 'cyan', m.ms / 1000); this.r.fx.rise(e.x, e.y, 0.8, s.el || 'cyan', 14); e.rune = this.r.fx.anim('rune', e.x, e.y, s.el || 'cyan', Math.max(0.35, m.ms / 1000), { floor: true, r: 1.35, loop: 0.9 }); if (s.aim === 'ground') this.r.fx.rune(m.x, m.y, m.r || 1.5, s.el || 'cyan', Math.max(0.4, m.ms / 1000)); if (this.near(e)) sfx('cast'); }
  on_castx(m) { const e = this.ents.get(m.i); if (e) { e.cast = null; if (e.rune) e.rune.t = e.rune.life; this.anim(e, 'idle'); } }
  on_fx(m) { if (m.k === 'sign') { this.signFx(m); return; }
    const a = this.ents.get(m.i), b = this.ents.get(m.b), s = SKILLS[m.k]; if (a && s && !m.trig) { a.cast = null; if (m.d != null) a.d = m.d; this.anim(a, s.type === 'hit' || s.type === 'dash' ? 'attack' : 'cast', 0.42); if (s.own) this.utter(a, m.k); else if (a.i !== this.id && !a.fe) a.say = { m: `${s.name}!`, t: this.r.t + 1.1 }; if (a.i === this.id) this.ui.cutIn(m.k); }
    this.r.fx.skill(m, a, b); if (m.cb && a) this.r.num(a, 'Combo!', '#ffd76a'); const at = { x: m.x, y: m.y }; if (this.near(at)) sfx({ refine_ok: 'good', refine_bad: 'bad', slam: 'boom', stone: 'boom', horn: 'boss', quake: 'terra', bomb: 'shot', uq_bolt: 'shot', uq_burst: 'fire', uq_nova: 'boom', uq_chain: 'volt', uq_fall: 'fire', uq_pool: 'terra', uq_shield: 'buff', uq_pull: 'void', uq_reap: 'crit' }[m.k] || (s ? (s.type === 'buff' ? 'buff' : s.type === 'heal' || s.type === 'res' || s.type === 'cleanse' ? 'heal' : s.type === 'dash' ? 'dash' : s.type === 'summon' ? s.line === 'summoner' ? 'paper' : 'equip' : said(s) || s.el || 'swing') : 'hit'));
  }
  on_fd(m) { this.r.fx.fields.set(m.i, { ...m, t: 0, life: m.ms / 1000 }); }
  on_fe(m) { const f = this.r.fx.fields.get(m.i); if (f) f.life = Math.min(f.life, f.t + 0.3); }
  on_tg(m) { this.redNote(m); this.r.fx.tele(m.x, m.y, m.r, m.el, m.ms, m.w ? { a: m.a, w: m.w } : m.i ? { i: m.i } : {}); if (!m.s) sfx('warn', 0.3); else if (this.my && Math.hypot(m.x - this.my.x, m.y - this.my.y) < (m.w ? m.r : m.r + 1.5)) sfx('warn', 0.14); }
  on_hab(m) { // what a monster is up to: a name over its head while it winds up, a temper, a shell, a fall it means to get up from
    const e = this.ents.get(m.i); if (!e || e.dead) return; if (m.k) { e.hab = { k: m.k, t: this.r.t + m.ms / 1000 }; if (m.k === 'fall') { e.path = null; this.anim(e, 'dead', m.ms / 1000); } this.r.num(e, { fury: 'Furious!', guard: 'Shell', fall: '' }[m.k], m.k === 'fury' ? '#ff9a7a' : '#cfe6ff'); return; }
    if (!m.n) { if (e.cast) this.r.num(e, 'Interrupted!', '#ffe08a'); e.cast = null; return; } e.path = null; e.cast = { t: this.r.t, d: m.ms / 1000, n: m.n, foe: 1 };
  }
  on_say(m) { const e = this.ents.get(m.i); if (e) e.say = { m: m.m, t: this.r.t + (m.s || 2.5) }; }
  on_em(m) { const e = this.ents.get(m.i); if (e && e.i === this.id && this.r.folk && [2, 3, 5, 8, 11].includes(m.e)) this.r.folk.cheer(e); if (e) e.emo = { m: EMOTES[m.e] || '!', s: this.r.t, t: this.r.t + (e.k === 'm' ? 0.9 : 2.4) }; }
  on_die(m) { const e = this.ents.get(m.i); if (!e) return; if (e.k === 'm') hatEvent(this, 'pop', e); e.dead = 1; e.hp = 0; e.path = null; e.cast = null; this.anim(e, 'dead'); sfx('die'); }
  on_rise(m) { const e = this.ents.get(m.i); if (!e) return; e.dead = 0; e.hp = m.hp; this.anim(e, 'idle'); this.r.fx.skill({ k: 'revive', x: e.x, y: e.y }, e, e); if (m.i === this.id) { this.dead = null; this.ui.dead(null); } }
  on_dead(m) { this.dead = m; this.target = 0; this.aim = null; this.ui.dead(m); }
  on_sit(m) { const e = this.ents.get(m.i); if (e) { if (m.d != null) e.d = m.d; e.sit = m.on; e.path = null; this.anim(e, m.on ? 'sit' : 'idle'); } }
  on_bf(m) { const e = this.ents.get(m.i); if (e) { e.bf = (e.bf || []).filter((k) => k !== m.k); if (m.on) e.bf.push(m.k); } }
  on_hide(m) { const e = this.ents.get(m.i); if (e) { e.hid = m.on; if (m.on) this.r.fx.burst(e.x, e.y, 14, 'void', 20, 1.6); } }
  on_pt(m) { const e = this.ents.get(m.i); if (e) e.pt = m.pt; }
  on_lvup(m) { const e = this.ents.get(m.i); if (!e) return; if (m.b) e.lv = m.b; this.r.fx.levelUp(e, !!m.b); if (m.i === this.id) { sfx(m.b ? 'level' : 'job'); this.ui.levelUp(m); } }
  on_evo(m) { const e = this.ents.get(m.i); if (!e) return; e.tr = m.tr; if (m.l) e.l = m.l; this.r.fx.evolve(e); sfx('evolve'); if (m.i === this.id) this.ui.evolved(m.tr, m.l); }
  on_wal(m) { const e = this.ents.get(m.i); if (e && this.near(e)) { if (m.a) this.r.num(e, `(${m.a})`, '#9fe6ff'); this.r.fx.ring(e.x, e.y, 0.9, 'cyan', 0.3); if (!m.n) { for (let i = 0; i < 6; i++) this.r.fx.spike(e.x + Math.cos(i * 1.05) * 0.8, e.y + Math.sin(i * 1.05) * 0.8, 'cyan', { life: 0.35 }); } } }
  on_xp(m) { this.ui.xp(m); }
  on_got(m) { sfx(m.it === 'credits' ? 'coin' : 'pickup'); this.ui.got(m); }
  on_refine(m) { this.ui.refined(m); }
  on_note(m) { this.ui.toast(m.m, m.c); if (m.c === 'warn') sfx('warn', 0.2); }
  on_sys(m) { this.ui.chat({ c: 'sys', m: m.m, k: m.c }); if (m.c === 'boss') { this.ui.banner(m.m); sfx('boss', 2); } }
  on_chat(m) { this.ui.chat(m); if (m.c === 'say' || m.c === 'party') { const e = this.ents.get(m.i); if (e) e.say = { m: m.m, t: this.r.t + 4 + m.m.length * 0.03 }; } if (m.i !== this.id) sfx('chat', 0.3); }
  on_party(m) { this.party = m.id ? m : null; this.ui.party(); }
  on_pinv(m) { this.ui.ask(`${m.n} invites you to a party.`, 'Join', () => this.send({ t: 'party', a: 'accept' })); }
  on_tinv(m) { this.ui.ask(`${m.n} wants to trade with you.`, 'Trade', () => this.send({ t: 'trade', a: 'accept' })); }
  on_trade(m) { this.ui.trade(m); }
  on_npc(m) { this.want = null; const n = this.r.m.npcs.find((q) => q.id === m.id); if (n) this.ui.npc(n); }
  on_store(m) { this.stored = m.s; this.ui.storage(); }
  on_cd(m) { this.cds[m.k] = { end: performance.now() + m.ms, ms: m.ms }; }
  on_qp(m) { if (this.me.quests[m.q]) this.me.quests[m.q][m.i] = m.n; this.ui.quests(m); }
  on_qdone(m) { if (!/^[ej]_/.test(m.q)) this.ui.questDone(m.q); }
  on_used(m) { const e = this.ents.get(m.i); if (e) this.r.fx.rise(e.x, e.y, 0.4, { rose: 'blood', amber: 'gold', cyan: 'cyan', violet: 'void', lime: 'heal', white: 'light' }[ITEMS[m.it].icon.split(':')[1]] || 'light', 12); }

  near(e) { return !this.my || D(e, this.my) < 14; }
  anim(e, a, dur) { if (e.anim === 'dead' && a !== 'idle' && e.gone) return; e.anim = a; e.at = this.r.t; e.dur = dur || 0.45; }

  // ---- per frame
  update(dt) { this.gossip(dt); this.tideTick(); this.passTick();
    const t = this.r.t; for (const e of this.ents.values()) {
      e.fade = Math.min(1, (e.fade ?? 0) + dt * 5); if (e.flash > 0) e.flash -= dt; if (e.shakeT > 0) e.shakeT -= dt; if (e.gone) { const q = t - e.at; e.fade = Math.min(1, 1.6 - q); if (q > 1.6) this.ents.delete(e.i); continue; }
      if (e.gl) { const G = e.gl, f = Math.min(1, (t - G.t0) / G.d); e.x = G.x0 + (G.x1 - G.x0) * f; e.y = G.y0 + (G.y1 - G.y0) * f; e.up = Math.sin(Math.min(1, f) * Math.PI) ** 0.7 * Math.min(110, 34 + G.d * 26); if (Math.random() < dt * 14) this.r.fx.rise(e.x, e.y, 0.5, 'light', 1); if (f < 1) continue; e.gl = null; e.up = 0; this.r.fx.ring(e.x, e.y, 1.6, 'cyan'); if (e.i === this.id) sfx('land'); }
      if (e.hop) { this.hopTick(e, t); continue; } if (e.growTo) { e.scale = (e.scale || 1) + (e.growTo - (e.scale || 1)) * Math.min(1, dt * 3); if (Math.abs(e.scale - e.growTo) < 0.01) { e.scale = e.growTo; e.growTo = 0; } } if (e.perchTo != null) e.perch += (e.perchTo - e.perch) * Math.min(1, dt * 4); if (e.ox || e.oy) { const k = Math.min(1, dt * (e.fast ? 16 : 6)); e.x += e.ox * k; e.y += e.oy * k; e.ox *= 1 - k; e.oy *= 1 - k; if (Math.abs(e.ox) + Math.abs(e.oy) < 0.01) { e.ox = e.oy = 0; e.fast = 0; } }
      let left = (e.v || 0) * dt; const busy = e.st && (e.st.includes('stun') || e.st.includes('freeze') || e.st.includes('sleep') || e.st.includes('root'));
      if (e.path && !busy && !e.dead) { while (e.path && left > 0) { const [x, y] = e.path[0], dx = x - e.x, dy = y - e.y, d = Math.hypot(dx, dy); if (d > 0.02) e.d = dirOf(dx, dy); if (d <= left) { e.x = x; e.y = y; left -= d; e.dist += d; e.path.shift(); if (!e.path.length) e.path = null; } else { e.x += (dx / d) * left; e.y += (dy / d) * left; e.dist += left; left = 0; } } if (e.anim !== 'walk' && !(e.anim === 'attack' && t - e.at < e.dur * 0.6)) this.anim(e, 'walk'); } else if (e.anim === 'walk') this.anim(e, 'idle');
      if ((e.anim === 'attack' || e.anim === 'hurt' || e.anim === 'cast') && t - e.at > e.dur) this.anim(e, e.dead ? 'dead' : e.sit ? 'sit' : 'idle');
    }
    this.warTick(dt); this.seaTick(dt); this.strayTick(); this.follow(dt); this.input(dt); const w = this.want && this.ents.get(this.want); if (w && w.u && this.my) { if (D(w, this.my) < 2.4 && t - (this.wantT || 0) > 0.2) { this.want = null; this.send({ t: 'scene', a: 'use', id: w.i }); } } else if (w && this.my && D(w, this.my) < (w.k === 'n' ? 3 : w.k === 'g' ? 2.6 : w.k === 'p' ? 4.4 : 2) && t - (this.wantT || 0) > 0.25) { this.wantT = t; this.send(w.k === 'n' ? { t: 'npc', id: w.npc } : w.k === 'g' ? { t: 'home', a: 'use', id: w.i } : w.k === 'p' ? { t: 'vend', a: 'view', id: w.i } : { t: 'pick', id: w.i }); if (w.k === 'd' || w.k === 'p' || w.k === 'g') this.want = null; }
    if (this.mouse && !this.touch) { const h = this.r.pick(this.mouse[0], this.mouse[1], { ok: (e) => e.i !== this.id && !e.gone }); this.hover = h ? h.i : 0; const c = this.aim ? 'crosshair' : !h ? 'default' : this.isFoe(h) ? 'crosshair' : 'pointer'; if (c !== this.cur) this.over.style.cursor = this.cur = c; }
  }
  draw(dt) { if (this.playing) { this.gigTick(); this.encTick(dt); if (this.gf) this.gfTick(); if (this.fight) this.fishTick(dt); if (this.r.hole) this.digTick(); } if (this.playing && (this.wxT = (this.wxT || 0) - dt) < 0) { this.wxT = 0.5; const q = this.r.wx; weather(q ? q.k : '', q ? q.p : 0); const D = this.r.m && this.r.m.def; if (D) { dusk(!this.stage && !D.dim && !D.hour && this.r.sky.night > 0.55); ambience(this.stage && D.sea === 'void' ? '' : this.mapId, D.sea === 'void' ? '' : D.base, D.dim ? 0 : this.r.sky.night, q && q.p > 0.3); } this.r.onThunder = thunder; } const f = this.photoFocus(this.focusOf(this.my || this.pos || { x: 30, y: 30 })); this.r.own = this.id; if (this.r.m) this.r.frame(dt, { ents: this.ents, pets: this.pets, me: this.id, target: this.target, party: this.party ? this.party.id : 0, focus: f, labels: this.playing && !this.photo && !(this.gf && this.gf.on), top: this.photo ? null : this.kit ? (r) => this.kitOver(r) : this.hb ? (r) => this.hbOver(r) : this.gf ? (r) => this.gfOver(r) : this.bs ? (r) => this.bsOver(r) : this.sn || this.snHit ? (r) => this.snOver(r) : null, lone: this.kit || this.hb ? (this.usable() || { i: -1 }).i : 0, noFade: !!this.photo, wash: this.photo ? (g, W, H) => this.photoWash(g, W, H) : null, hover: this.hover, level: this.me ? this.me.level : 1, sp: this.me ? this.me.sp / this.me.D.spMax : null, odd: this.ext && this.ext.odd, marks: this.marks, war: this.war, warCol: (i) => this.warCol(i), slowCam: !!this.camAt || (this.stage && this.stage.cut), under: (g, r) => { if (this.sail) drawSea(this, g, r); if (this.mapId === 'tr_golf') this.gfUnder(g, r); this.drawRoom(g, r); this.drawStage(g, r); this.moonlet(g, r, 1); this.aimCircle(g, r); }, over: (r) => { this.drawGhost(r); this.drawBeams(r); this.moonlet(r.g, r); if (this.sail) drawShots(this, r); }, shiftY: this.shiftY || 0 }); if (this.photo) this.photoFrame(this.r.o, this.r.over.width, this.r.over.height, this.r.dpr); else if (this.playing) { this.stageLabels(this.r); if (this.boatOn()) this.seaLabels(this.r); } }
  aimCircle(g, r) { if (!this.aim || !this.my) return; const s = SKILLS[this.aim], [mx, my] = this.mouse || [r.cssW / 2, r.cssH / 2], [x, y] = r.toWorld(mx, my), R = (s.aoe || s.r || 0.8) * 45.25; const c = (wx, wy, q, col) => { const [a, b] = r.toScreen(wx, wy); g.strokeStyle = col; g.lineWidth = 2; g.beginPath(); g.ellipse(a / r.k, b / r.k, q, q / 2, 0, 0, 7); g.stroke(); }; c(this.my.x, this.my.y, (s.range || 6) * 45.25, 'rgba(160,230,255,.5)'); g.fillStyle = 'rgba(120,220,255,.2)'; c(x, y, R, '#b8f4ff'); g.fill(); }

  // ---- input
  bind() {
    const o = this.over; o.addEventListener('contextmenu', (e) => e.preventDefault());
    o.addEventListener('pointerdown', (e) => { if (!this.playing) return; document.activeElement?.blur?.(); this.touch = e.pointerType !== 'mouse'; if (this.padOn) this.padOff(); this.mouse = [e.offsetX, e.offsetY]; if (e.button === 2) { this.aim = null; this.target = 0; this.send({ t: 'stop' }); this.ui.target(); return; } if (e.button) return; try { o.setPointerCapture(e.pointerId); } catch { /* pointer already gone */ } this.tap(e.offsetX, e.offsetY); });
    o.addEventListener('pointermove', (e) => { this.mouse = [e.offsetX, e.offsetY]; }); const up = () => { this.holding = false; this.haul(0); if (this.gfDrag) this.gfUp(); }; o.addEventListener('pointerup', up); o.addEventListener('pointercancel', up); o.addEventListener('pointerleave', () => { if (!this.holding) { this.hover = 0; } });
    addEventListener('keydown', (e) => this.key(e)); addEventListener('keyup', (e) => { const c = logical(e.code); if (e.code === 'ShiftLeft' && this.hopKey) { this.hopKey = 0; if (this.playing && !/^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement?.tagName || '')) this.hop(); } this.keys.delete(c); this.keys.delete(e.code); if (c === 'Space') this.haul(0); if (this.held && this.held[1] === c) this.held = null; }); addEventListener('blur', () => { this.keys.clear(); this.held = null; this.holding = false; this.haul(0); });
    addEventListener('resize', () => { this.r.resize(); });
  }
  tap(x, y) {
    if (this.stage && this.stage.cut) return this.arriving ? this.nextSight() : this.ui.advance(); if (this.dead || this.haul(1) || this.reel()) return; if (this.gf) return this.gfDown(x, y); const [wx, wy] = this.r.toWorld(x, y); if (this.aim) { const k = this.aim; this.aim = null; this.send({ t: 'skill', k, x: wx, y: wy }); this.ui.slots(); return; }
    const e = this.r.pick(x, y, { touch: this.touch, ok: (q) => q.i !== this.id && !q.gone && q.k !== 's' }); this.want = null; if (this.boatOn()) return this.seaTap(wx, wy, e); if (this.tapRoom(x, y, e) || (this.duo && this.duoTap(e))) return;
    if (e) { if (e.amb) { const k = this.my && this.r.folk.poke(e, this.my); sfx(k === 'folk' ? 'chat' : k === 'cat' ? 'blip' : 'pick'); return; } if (e.u) return this.useIt(e); if (e.act) { this.holding = true; return this.moveTo(wx, wy, true); } if (e.k === 'g' && e.nd) { this.send({ t: 'gather', id: e.i }); sfx('click'); return; } if (this.isFoe(e)) return this.attack(e); if (e.k === 'm') { this.target = e.i; this.ui.target(); return; } if (e.k === 'p' && e.sh) { this.want = e.i; this.wantT = 0; if (D(e, this.my) > 4) this.moveTo(e.x, e.y); sfx('click'); return; } if (e.k === 'd' || e.k === 'n') { this.want = e.i; this.wantT = this.r.t; this.send(e.k === 'n' ? { t: 'npc', id: e.npc } : { t: 'pick', id: e.i }); sfx('click'); return; } if (e.k === 'p') { this.target = e.i; this.ui.target(); return; } }
    const hole = this.r.hole && this.digTap(x, y); if (hole === true) return; this.holding = !hole; if (hole) return this.moveTo(hole[0], hole[1], true); this.moveTo(wx, wy, true);
  }
  moveTo(x, y, mark) { if (this.boatOn()) return this.seaTap(x, y, null); this.send({ t: 'move', x, y }); this.lastMove = performance.now(); if (mark) this.r.fx.ring(x, y, 0.45, 'cyan', 0.35); }
  attack(e) { this.target = e.i; this.want = null; this.send({ t: 'atk', id: e.i }); this.ui.target(); sfx('click'); }
  input() {
    const pad = this.padTick(performance.now()); if (!this.playing || this.dead || !this.my || (this.stage && this.stage.cut)) return; const now = performance.now(), K = this.keys; if (this.held) this.again(now); const sea = this.boatOn(); let sx = 0, sy = 0; if (K.has('KeyA') || K.has('ArrowLeft')) sx--; if (K.has('KeyD') || K.has('ArrowRight')) sx++; if (K.has('KeyW') || K.has('ArrowUp')) sy--; if (K.has('KeyS') || K.has('ArrowDown')) sy++; if (pad) { sx += pad[0]; sy += pad[1]; } if (sea) return this.seaSteer(sx, sy, now); if (this.gf) { if (pad) this.gfStick(pad[0], pad[1]); return; } if ((this.vt || this.duo) && this.vtTick(sx, sy)) { if (this.wasd) { this.wasd = false; this.send({ t: 'stop' }); } return; }
    if (sx || sy) { this.want = null; if (now - (this.lastMove || 0) > 140) { const dx = sx + sy, dy = sy - sx, L = Math.hypot(dx, dy); let k = 2.2; const m = this.r.m; for (; k > 0.6; k -= 0.4) { const X = this.my.x + (dx / L) * k, Y = this.my.y + (dy / L) * k; if (!m.block[(Y | 0) * m.n + (X | 0)]) break; } if (this.r.hole) k = 1; this.moveTo(this.my.x + (dx / L) * k, this.my.y + (dy / L) * k); this.wasd = true; } } else if (this.wasd) { this.wasd = false; this.send({ t: 'stop' }); }
    if (this.holding && this.mouse && now - this.lastMove > 220) { const [x, y] = this.r.toWorld(...this.mouse); if (Math.hypot(x - this.my.x, y - this.my.y) > 0.8) this.moveTo(x, y); }
  }
  isFoe(e) { // may I hit this one? The server has the last word
    if (this.war && this.mapId === 'cheese' && e.k !== 'm') return this.warFoe(e);
    if (this.duel && this.duel.on && [this.duel.a, this.duel.b].includes(this.id) && (e.i === this.duel.a || e.i === this.duel.b)) return e.i !== this.id;
    const gd = this.my && this.my.gd, pvp = MAPS[this.mapId].pvp; if (e.k === 'm') return !(e.fr && gd && e.fr === gd); if (e.k !== 'p' || e.dead || !pvp || (e.pt && this.party && e.pt === this.party.id)) return false; return pvp !== 'guild' || !!(gd && e.gd && gd !== e.gd);
  }
  foes() { return [...this.ents.values()].filter((e) => !e.gone && !e.dead && e.i !== this.id && this.isFoe(e) && D(e, this.my) < 13).sort((a, b) => D(a, this.my) - D(b, this.my)); }
  reel(any) { const w = this.my && this.my.work; if (!w || w.k !== 'fish' || !(any || (w.bite && this.r.t - w.bite < 1.5))) return false; this.send({ t: 'reel' }); return true; }
  attackNearest() { if (this.gf) return this.gfHit(this.gfAim); if (this.sn) return this.snThrow('throw'); if (this.bs) return this.bsDo(SHIFTS[this.bs.n].kit[0]); const f = this.foes(); const e = this.ents.get(this.target); if (e && f.includes(e)) this.attack(e); else if (f[0]) this.attack(f[0]); else if (this.usable()) this.useIt(this.usable()); else if (!this.stage) this.ui.toast('No enemy nearby.', 'info'); }
  loot() { if (this.hb && this.hbAct()) return; const u = this.usable(); if (u) return this.useIt(u); const d = [...this.ents.values()].filter((e) => e.k === 'd' && D(e, this.my) < 12).sort((a, b) => D(a, this.my) - D(b, this.my))[0]; if (d) { this.want = d.i; this.wantT = 0; this.send({ t: 'pick', id: d.i }); } else { const n = [...this.ents.values()].filter((e) => (e.k === 'n' || (e.k === 'g' && e.nd)) && D(e, this.my) < 7).sort((a, b) => D(a, this.my) - D(b, this.my))[0]; if (n && n.k === 'g') this.send({ t: 'gather', id: n.i }); else if (n) { this.want = n.i; this.send({ t: 'npc', id: n.npc }); } } }
  pressSlot(i, code) { this.held = [i, code, performance.now() + 420]; this.slot(i); }
  // a key that is held down uses the skill again as soon as it is ready
  again(now) {
    const H = this.held; if (!H || now < H[2]) return; H[2] = now + 140; const h = this.me && this.me.hot[H[0]], s = h && SKILLS[h]; if (!s || (this.cds[h] && this.cds[h].end > now)) return;
    if (s.aim === 'corpse' || s.blink || s.type === 'dash' || (s.aim !== 'ally' && !this.foes().length)) return; const t = this.ents.get(this.target); if (s.aim === 'ground' && !this.padOn && (this.touch ? !(t && t.k === 'm' && !t.dead) : !this.mouse)) return; H[3] = 1; this.slot(H[0]);
  }
  slot(i, clicked) {
    const h = this.me && this.me.hot[i]; if (!h || this.dead) return; if (h.startsWith('i:')) { this.send({ t: 'use', i: h.slice(2) }); return; } const s = SKILLS[h], t = this.ents.get(this.target); if (this.cds[h] && this.cds[h].end > performance.now() + 550) return;
    if (s.aim === 'enemy') { let e = t && this.foes().includes(t) ? t : null; if (!e && this.hover) { const q = this.ents.get(this.hover); if (q && q.k === 'm') e = q; } e = e || this.foes()[0]; if (!e) return this.ui.toast('No enemy nearby.', 'info'); this.target = e.i; this.ui.target(); this.send({ t: 'skill', k: h, id: e.i }); } else if (s.aim === 'ground') { if (this.padOn) { const [x, y] = this.padSpot(s); this.send({ t: 'skill', k: h, x, y }); } else if (!clicked && this.mouse && !this.touch) { const [x, y] = this.r.toWorld(...this.mouse); this.send({ t: 'skill', k: h, x, y }); } else if (this.touch && t && t.k === 'm' && !s.blink) this.send({ t: 'skill', k: h, x: t.x, y: t.y }); else { this.aim = this.aim === h ? null : h; if (this.aim) this.ui.toast('Pick a spot on the ground.', 'info'); this.ui.slots(); } } else if (s.aim === 'ally') this.send({ t: 'skill', k: h, id: t && t.k === 'p' ? t.i : this.id }); else if (s.aim === 'corpse') { const c = [...this.ents.values()].filter((e) => e.k === 'p' && e.dead).sort((a, b) => D(a, this.my) - D(b, this.my))[0]; if (c) this.send({ t: 'skill', k: h, id: c.i }); else this.ui.toast('No fallen ally nearby.', 'info'); } else this.send({ t: 'skill', k: h });
  }
  key(e) {
    if (this.playing && e.altKey && !e.ctrlKey && !e.metaKey && /^Digit[1-4]$/.test(e.code)) { e.preventDefault(); if (!e.repeat) this.ui.wearSet(+e.code[5] - 1); return; }
    if (!this.playing || e.ctrlKey || e.metaKey || e.altKey) return; const typing = /^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement?.tagName || ''); if (this.ar && !typing && !e.repeat && this.ui.arKey(e)) return; if (e.code === 'Enter' && !typing) { e.preventDefault(); if (this.stageKey(e)) return; return this.ui.focusChat(); } if (typing || this.stageKey(e)) return; const c = logical(e.code); if (this.padOn) this.padOff(); if (c === 'Space' && this.derby && this.derby.ph === 'race') { e.preventDefault(); if (!e.repeat) this.cheer6(); return; }
    if (e.code === 'ShiftLeft' && !e.repeat) { if (this.keys.size || (this.my && this.my.path)) this.hop(); else this.hopKey = performance.now(); return; } if (e.code !== 'ShiftLeft') this.hopKey = 0; // standing still, wait and see whether it is Shift and a number
    if (this.placing && (c === 'KeyR' || c === 'Escape')) { e.preventDefault(); if (c === 'KeyR') this.turn(); else { this.placing = null; this.ui.homeBar(); } return; }
    if (this.ring && this.ui.rumpKey(e)) return; if (this.duo && this.duoKey(c, e)) return; if (this.boatOn() && this.seaKey(c, e)) return;
    if (this.sn && this.sn.on && this.snKey(c, e)) return; if (this.ht && this.htKey(c, e)) return; if (this.nb && this.nbKey(c, e)) return; if (this.digH && c === 'KeyG' && !e.repeat && !(this.stage && this.stage.cut)) { this.pegMode(); return; } if (this.lmb && this.lmKey(c, e)) return; if (this.ct && this.ctKey(c, e)) return; if (this.cs && this.stage && !this.stage.cut && this.csKey(c, e)) return; if (this.tw && this.stage && !this.stage.cut && this.twKey(c, e)) return; if (this.bs && this.bs.on && this.bsKey(c, e)) return; if (this.gf && this.gfKey(c, e)) return;
    const n = c.startsWith('Digit') ? +c[5] - 1 : -1; if (n >= 0 && n < 9) { e.preventDefault(); if (!e.repeat) this.pressSlot(n + (e.shiftKey ? 9 : 0), c); return; } const row2 = ['KeyQ', 'KeyE', 'KeyR', 'KeyF', 'KeyG', 'KeyX', 'KeyC', 'KeyT', 'KeyY'].indexOf(c); if (row2 >= 0) { if (!e.repeat) this.pressSlot(9 + row2, c); return; }
    if (['KeyW', 'KeyA', 'KeyS', 'KeyD', 'ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight'].includes(c)) { e.preventDefault(); this.keys.add(c); return; } if (e.repeat) return;
    if (c === 'Space') { e.preventDefault(); if (this.fight) { this.keys.add(c); this.haul(1); } else if (this.kit) this.loot(); else if (this.hb) this.hbThrow(); else if (!this.reel(true)) this.attackNearest(); } else if (c === 'Tab') { e.preventDefault(); const f = this.foes(), i = f.findIndex((q) => q.i === this.target); if (f.length) { this.target = f[(i + 1) % f.length].i; this.ui.target(); } } else if (c === 'KeyZ') this.loot(); else if (this.vt && c === 'KeyU') this.vtUse(); else if (this.vt && c === 'KeyJ') this.vtNext(); else if (c === 'KeyV') this.send({ t: 'sit' }); else if (c === 'Escape') { if (this.aim) { this.aim = null; this.ui.slots(); } else this.ui.escape(); }
  }
}
Object.assign(Game.prototype, shapeGame, tideGame, passGame, curioGame, gameMixin, paperGame, padGame, signGame, oddGame, kitGame, burglarGame, yardGame, snowGame, golfGame, stintGame, tableGame, hotelGame, lampGame, digGame, busGame, longGame, courtGame, gateGame, hallGame, safariGame, argueGame, wordGame, swapGame, hopGame, fishGame, hapGame, newsGame, fellowGame, reactGame, setGame, overGame, homeGame, stageGame, afterGame, buskGame, encoreGame, ninesGame, rumpGame, chartGame, derbyGame, photoGame, guideGame, wantedGame, pressGame, watchGame, postGame, duelGame, cupGame, isleGame, gardenGame, rocketGame, hatterGame, talkerGame, sailGame, albumGame, warGame, vaultGame, duoGame);
export { D as dist, A };
