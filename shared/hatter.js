// Cosimo Felt makes hats that do something. Nobody can buy one: he needs three things for each of them, and none of the things are to be had in a shop.
// An order is a hat and its three things. A thing is one of these:
//   [name, hint, 'give', item, n]      brought along, and used up when the hat is made
//   [name, hint, 'count', counter, n]  one of the counters in x2.cnt has to go up by so much after the order was taken
//   [name, hint, 'hold', mood, s, 1]   so many seconds in a certain state, all together, or (with the 1) without a break
//   [name, hint, 'face', emote, n, mood]  so many times that emote, a little while apart
//   [name, hint, 'maps', n]            so many different places
import { sky, weatherAt } from './sky.js';
import { LIQUIDS, LIQ0 } from './maps.js';

const TOWNS = ['haven', 'vael', 'lastlight'];
export const HATS = {
  cloud: { lv: 5, does: 'It rains. Only on you, and never very hard.', bits: [['Rain, as fresh as possible', 'Stand still in the rain for half a minute.', 'hold', 'wetstill', 30], ['One sigh', 'Look sad (😢) while there is somebody next to you to notice it.', 'face', 6, 1, 'near'], ['Something that has never been dry', 'Two Silver Minnows. They know what it is all about.', 'give', 'fs_minnow', 2]] },
  tree: { lv: 5, does: 'It has got all four seasons. They take one day.', bits: [['Earth, with something in it', 'Living Fibre, five handfuls.', 'give', 'm_plant', 5], ['A morning', 'Be out of doors when the sun comes up, for twenty seconds.', 'hold', 'dawn', 20], ['Patience', 'Sit down for a minute, and do not do anything else.', 'hold', 'patience', 60, 1]] },
  jack: { lv: 5, does: 'Whenever somebody hits you, somebody else pops up.', bits: [['A spring', 'Three Scrap Plates. One of them used to be a mattress.', 'give', 'm_machine', 3], ['A fright', 'Be down to a quarter of your health, and live to tell it.', 'hold', 'fright', 1], ['Somebody laughing', 'Laugh (😄) with three people around you. Two of them have to be able to stand it.', 'face', 5, 2, 'crowd']] },
  pop: { lv: 5, does: 'It pops. More of it when something falls over.', bits: [['Something to pop', 'Four Living Fibres. He says that it is corn. It was corn once.', 'give', 'm_plant', 4], ['The middle of a day', 'Stand out in the sun around noon, for half a minute.', 'hold', 'noon', 30], ['Something worth watching', 'Help somebody with a happening, somewhere out in the world.', 'count', 'hap', 1]] },
  gramo: { lv: 5, does: 'There is a tune in it. It plays when you stand still.', bits: [['A tune', 'Play an instrument for half a minute.', 'hold', 'music', 30], ['An audience', 'Play while there are two people near you. They do not have to clap.', 'hold', 'gig', 15], ['Brass', 'Four Scrap Plates, the yellow kind. They are all the yellow kind when he has finished with them.', 'give', 'm_machine', 4]] },
  kettle: { lv: 5, does: 'It pours, as soon as you sit down.', bits: [['Leaves', 'Three Sunpetals.', 'give', 'hb_sun', 3], ['Company', 'Sit down next to somebody for half a minute.', 'hold', 'company', 30], ['Gossip', 'Tell him something that he does not know. Say it out loud, next to him.', 'hold', 'gossip', 1]] },

  bowl: { lv: 20, does: 'Somebody lives in it. He goes round and round.', bits: [['The gentleman himself', 'One Lantern Koi. He is only that size because of where he was living.', 'give', 'fs_koi', 1], ['A name for him', 'Stand by some water, and say a name out loud. One word.', 'hold', 'naming', 1], ['What the others say about him', 'Catch five fish, and listen.', 'count', 'fish', 5]] },
  camp: { lv: 20, does: 'It burns. It has not burnt anybody yet.', bits: [['A night', 'Sit out in the dark for forty seconds.', 'hold', 'nightsit', 40], ['A story', 'Tell one at night, sitting down, with somebody near you. Longer than a sentence, please.', 'hold', 'story', 1], ['A spark', 'Make two elements meet, three times.', 'count', 'react', 3]] },
  mill: { lv: 20, does: 'It goes round. It goes round faster when you run.', bits: [['Wind that has got something in it', 'Half a minute in a sandstorm. The dunes have got them, and the canyon.', 'hold', 'sand', 30], ['Something to do', 'Make three things yourself, at a bench.', 'count', 'craft', 3], ['Being in a hurry', 'Keep running for a minute. Pauses do not count, but they do not hurt.', 'hold', 'run', 60]] },
  hive: { lv: 20, does: 'They are out all day, and home at night.', bits: [['What they like', 'Five Sunpetals.', 'give', 'hb_sun', 5], ['What they do not mind', 'Stand still next to two wild things for fifteen seconds. Neither of you hurts the other.', 'hold', 'gentle', 15, 1], ['The way there', 'They tell one another by dancing. Dance (♪) in three different places.', 'face', 3, 3, 'place']] },
  nest: { lv: 20, does: 'It caws when there is something close by that you have not found yet.', bits: [['A view', 'Stand under the lighthouse on Tidewreck Coast, and look out, for twenty seconds.', 'hold', 'lighthouse', 20], ['Something that shines', 'Two pieces of Verdant Ore. It is not a bribe. It is a present that she expects.', 'give', 'mt_lime', 2], ['A secret', 'Dig up a treasure. Crows think a great deal of that.', 'count', 'dug', 1]] },
  brol: { lv: 20, does: 'It opens by itself when it rains. It is seldom wrong.', bits: [['Weather', 'One minute in the rain, or in anything else that falls down.', 'hold', 'wet', 60], ['Good cloth', 'Four pinches of Wisp Dust.', 'give', 'm_spirit', 4], ['Some bad luck', 'Be defeated once. It has to know what it is up against.', 'count', 'deaths', 1]] },

  globe: { lv: 40, does: 'It is always snowing in there. Somebody has just lit the lamp.', bits: [['A blizzard', 'Forty seconds in one. The Reach has got plenty, and Lanternfall now and then.', 'hold', 'blizzard', 40], ['The feeling of looking in from outside', 'Sit in the snow in Lanternfall for half a minute.', 'hold', 'yulesit', 30], ['Good glass', 'Two pieces of Azurite Ore.', 'give', 'mt_cyan', 2]] },
  tub: { lv: 40, does: 'Bubbles. The duck was not on the order.', bits: [['Something to wash off', 'Be on fire, poisoned, bleeding or frozen, for ten seconds in all.', 'hold', 'mess', 10], ['A shower', 'Take off your armour, your helmet and your boots, and stand in the rain for twenty seconds. Everybody has done it. Nobody says so.', 'hold', 'shower', 20], ['A duck', 'One Capacitor Eel. It will be a duck when he is finished with it.', 'give', 'fs_eel', 1]] },
  boo: { lv: 40, does: 'It is shy. It comes out when you stand still.', bits: [['Nobody', 'Sit in Gloamwick at night for half a minute, with nobody near you. Do not ask who the nobody is.', 'hold', 'gloam', 30], ['A whisper', 'Say something at night, in small letters, when nobody can hear it.', 'hold', 'whisper', 1], ['A sheet', 'Four Husk Tags. Sewn together, they are very nearly white.', 'give', 'm_undead', 4]] },
  volc: { lv: 40, does: 'It goes off when you hit something really hard.', bits: [['A temper', 'Lose it (😡) five times.', 'face', 7, 5], ['Ash', 'Half a minute in an ash fall. There is one in the Foundry every so often.', 'hold', 'ash', 30], ['Knowing what it is like', 'Be on fire for four seconds.', 'hold', 'burn', 4]] },
  orr: { lv: 55, does: 'Four planets. One of them is inhabited.', bits: [['Something that goes round', 'Visit six different places. He means it: go there, and come back.', 'maps', 6], ['Midnight', 'Stand out under it for twenty seconds.', 'hold', 'midnight', 20], ['Something that fell off', 'Half a minute under falling stars. The Orbit, the Dream, or further out.', 'hold', 'starfall', 30]] },
  ufo: { lv: 55, does: 'When you stand still for a while, it tries to take you home.', bits: [['Something that is not from here', 'Three pieces of Void Tissue.', 'give', 'm_alien', 3], ['A sign for them', 'Look up and wave (✨) at night, three times, in three different places.', 'face', 11, 3, 'nightplace'], ['Permission', 'Say "take me" out loud, at night, when nobody is near. He has asked you not to do it in the shop.', 'hold', 'takeme', 1]] },
};
export const HAT_IDS = Object.keys(HATS), QUIET = 8;

const near = (p, r = 6) => { let n = 0; for (const q of p.z.players) if (q !== p && !q.dead && Math.hypot(q.x - p.x, q.y - p.y) < r) n++; for (const q of p.z.m.npcs) if (Math.hypot(q.x + 0.5 - p.x, q.y + 0.5 - p.y) < r) n++; return n; };
const wx = (p, w, ...k) => { const W = !p.z.inst && weatherAt(p.z.map, w.now); return !!W && W.p > 0.3 && k.includes(W.k); }, out = (p) => !p.z.inst && p.z.def && ['town', 'field', 'keep'].includes(p.z.def.kind), still = (p, w, s) => w.now - p.hatStill >= s, night = (w) => sky(w.now).night > 0.55, day = (w) => sky(w.now).t;
const WET = new Set(LIQUIDS.filter((k) => ['water', 'swamp', 'sea', 'coolant', 'brine'].includes(k)).map((k) => LIQ0 + LIQUIDS.indexOf(k))), shore = (p) => { const m = p.z.m, g = m.g; for (let y = -3; y <= 3; y++) for (let x = -3; x <= 3; x++) if (WET.has(g[((p.y | 0) + y) * m.n + (p.x | 0) + x])) return true; return false; };
const said = (p, w, f) => p.lastSay && w.now - p.lastSay[1] < 3 && f(p.lastSay[0]);
export const MOODS = {
  wet: (p, w) => wx(p, w, 'rain', 'blizzard', 'ash', 'starfall'), wetstill: (p, w) => wx(p, w, 'rain') && still(p, w, 2), dawn: (p, w) => out(p) && day(w) > 0.2 && day(w) < 0.33, noon: (p, w) => out(p) && !wx(p, w, 'rain') && day(w) > 0.42 && day(w) < 0.6, patience: (p, w) => !!p.sit && still(p, w, 0.5), fright: (p) => p.hp > 0 && p.hp < p.hpMax * 0.25,
  near: (p) => near(p) > 0, crowd: (p) => near(p, 9) >= 3, music: (p) => !!p.gig, gig: (p) => !!p.gig && near(p, 10) >= 2, company: (p) => !!p.sit && near(p, 4) > 0, gossip: (p, w) => !!p.nearNpc((n) => n.id === 'cosimo', 7) && said(p, w, (t) => t.length > 11 && t.includes(' ')),
  naming: (p, w) => said(p, w, (t) => /^[\p{L}'-]{2,20}[.!]?$/u.test(t)) && shore(p), nightsit: (p, w) => out(p) && !!p.sit && night(w), story: (p, w) => night(w) && !!p.sit && near(p, 8) > 0 && said(p, w, (t) => t.split(/\s+/).length >= 12), sand: (p, w) => wx(p, w, 'sand'), run: (p) => !!p.path && !p.dead,
  gentle: (p, w) => still(p, w, 1) && w.now - p.lastHit > 4 && !p.tgt && [...p.z.mobs].filter((m) => !m.dead && !m.tgt && Math.hypot(m.x - p.x, m.y - p.y) < 6).length >= 2, lighthouse: (p, w) => p.z.map === 'coast' && Math.hypot(p.x - 45, p.y - 37) < 7 && still(p, w, 1),
  blizzard: (p, w) => wx(p, w, 'blizzard'), yulesit: (p) => p.z.map === 'yule' && !!p.sit, mess: (p) => ['burn', 'poison', 'bleed', 'freeze'].some((k) => p.st[k]), shower: (p, w) => wx(p, w, 'rain') && !p.c.equip.armor && !p.c.equip.head && !p.c.equip.boots, gloam: (p, w) => p.z.map === 'gloam' && !!p.sit && night(w) && near(p, 12) === 0,
  whisper: (p, w) => night(w) && near(p, 12) === 0 && said(p, w, (t) => t.length > 3 && t === t.toLowerCase() && !t.includes('!')), ash: (p, w) => wx(p, w, 'ash'), burn: (p) => !!p.st.burn, midnight: (p, w) => out(p) && (day(w) > 0.95 || day(w) < 0.05), starfall: (p, w) => wx(p, w, 'starfall'), takeme: (p, w) => night(w) && near(p, 12) === 0 && said(p, w, (t) => /take me/i.test(t)),
  place: () => true, nightplace: (p, w) => night(w) && out(p),
};
// does it matter where one stands when one makes the face? Then every time has to be in another place
const APART = { place: 1, nightplace: 1 };
let count = () => {}; export const useHatCount = (f) => { count = f; };
const book = (p) => p.c.x2.hat || (p.c.x2.hat = { on: '', p: [0, 0, 0], got: {} });
export const need = (b) => (b[2] === 'maps' ? b[3] : b[4]);
export function done(p, i) { const H = book(p), b = HATS[H.on].bits[i]; return b[2] === 'give' ? Math.min(b[4], p.count(b[3])) : b[2] === 'count' ? Math.max(0, Math.min(b[4], (p.c.x2.cnt[b[3]] || 0) - H.p[i])) : Math.min(need(b), Math.floor(b[2] === 'hold' ? H.p[i] : b[2] === 'maps' || Array.isArray(H.p[i]) ? H.p[i].length : H.p[i])); }
export const ready = (p) => { const H = book(p); return !!H.on && HATS[H.on].bits.every((b, i) => done(p, i) >= need(b)); };
export function tellHat(p, o) { const H = book(p); p.send({ t: 'hat', on: H.on, got: H.got, ...(H.on ? { p: HATS[H.on].bits.map((b, i) => done(p, i)) } : {}), ...o }); }
export function cleanHat(x) {
  const H = x.hat; if (!H) return; if (typeof H !== 'object' || Array.isArray(H)) { delete x.hat; return; } const got = {}; for (const k of HAT_IDS) if (H.got && H.got[k]) got[k] = 1; H.got = got; if (!Object.hasOwn(HATS, H.on)) { H.on = ''; H.p = [0, 0, 0]; return; }
  H.p = HATS[H.on].bits.map((b, i) => { const v = Array.isArray(H.p) ? H.p[i] : 0; return b[2] === 'maps' || APART[b[5]] ? (Array.isArray(v) ? v.filter((q) => typeof q === 'string').slice(0, 12) : []) : Number.isFinite(v) ? Math.max(0, v) : b[2] === 'count' ? x.cnt?.[b[3]] || 0 : 0; });
}
export const openHats = (p) => Object.keys((p.c.x2.tale || {}).hats || {}).length > 0;
export const HAT_OPS = {
  hat(p, m) {
    const H = book(p); if (m.a === 'state') return tellHat(p); if (!openHats(p)) return; if (!p.nearNpc((n) => n.id === 'cosimo', 9)) return p.note('Too far away. He would have to shout, and he does not shout about hats.', 'warn');
    if (m.a === 'drop') { H.on = ''; H.p = [0, 0, 0]; p.dirty = true; return tellHat(p); }
    if (m.a === 'order') { if (typeof m.k !== 'string' || !Object.hasOwn(HATS, m.k) || H.got[m.k]) return; const T = HATS[m.k]; if (p.c.level < T.lv) return p.note(`Not before level ${T.lv}. It has to do with the neck.`, 'warn'); if (H.on === m.k) return tellHat(p); H.on = m.k; H.p = T.bits.map((b) => (b[2] === 'count' ? p.c.x2.cnt[b[3]] || 0 : b[2] === 'maps' || APART[b[5]] ? [] : 0)); p.dirty = true; return tellHat(p, { took: 1 }); }
    if (m.a === 'make') {
      if (!ready(p)) return p.note('There is still something missing.', 'warn'); const k = H.on, id = `cos_${k}`; for (const b of HATS[k].bits) if (b[2] === 'give' && p.count(b[3]) < b[4]) return; if (!p.give(p.w.roll(id, 0))) return p.note('Your bag is full.', 'warn'); for (const b of HATS[k].bits) if (b[2] === 'give') p.take(b[3], b[4]); H.got[k] = 1; H.on = ''; H.p = [0, 0, 0]; p.dirty = true; p.bag(); p.send({ t: 'got', it: id, n: 1 }); count(p, 'hats', Object.keys(H.got).length, true); tellHat(p, { made: k });
    }
  },
};
export function tickHats(w) { // once a second
  const now = w.now; for (const p of w.players.values()) {
    if (p.bot || !p.z) continue; if (p.path || Math.hypot((p.hatX ?? -9) - p.x, (p.hatY ?? -9) - p.y) > 0.3) { p.hatStill = now; p.hatX = p.x; p.hatY = p.y; } p.hatStill ??= now;
    const H = p.c.x2 && p.c.x2.hat; if (!H || !H.on || p.dead || p.lock) continue; let told = false;
    HATS[H.on].bits.forEach((b, i) => {
      const before = done(p, i), full = need(b); if (b[2] !== 'give' && b[2] !== 'count' && before < full) {
        if (b[2] === 'hold') { if (MOODS[b[3]](p, w)) { H.p[i]++; p.dirty = true; if (b[4] === 1) p.lastSay = null; } else if (b[5] && H.p[i] < full) H.p[i] = 0; }
        else if (b[2] === 'maps') { if (!p.z.inst && !TOWNS.includes(p.z.map) && !H.p[i].includes(p.z.map)) { H.p[i].push(p.z.map); p.dirty = true; } }
        else if (p.lastEm && p.lastEm[0] === b[3] && now - p.lastEm[1] < 1.6 && p.lastEm[1] !== p.hatEm && (!b[5] || MOODS[b[5]](p, w))) { const spot = `${p.z.map}${Math.round(p.x / 9)},${Math.round(p.y / 9)}`; p.hatEm = p.lastEm[1]; if (!Array.isArray(H.p[i])) { H.p[i]++; p.dirty = true; } else if (!H.p[i].includes(spot)) { H.p[i].push(spot); p.dirty = true; } else p.note('It has to be somewhere else this time.', 'info'); }
      }
      const v = done(p, i); p.hatV ||= {}; const key = H.on + i, old = p.hatV[key]; p.hatV[key] = v; if (old === v) return; if (v > (old ?? v) || (b[5] === 1 && v === 0)) told = true; if (v >= full && old !== undefined && old < full) { p.note(`For the hat: ${b[0].toLowerCase()}.`, 'good'); if (ready(p)) p.note('That is everything. Take it to Cosimo Felt in Haven.', 'good'); }
    }); if (told) tellHat(p);
  }
}
