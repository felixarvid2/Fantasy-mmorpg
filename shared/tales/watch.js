// The Long Watch: one lamp, ten waves, and everything that has ever loved a light. Build things on the plinths, ring the bell when you dare.
// The stage engine runs the story round it; this file holds the island, the contraptions, and what comes out of the sea.
import { ROADS, LAMP, SPOTS, BELL, wx } from './isle.js';
import { mobHp } from '../formulas.js';
const D = (a, b) => Math.hypot(a.x - b.x, a.y - b.y), R = (a, b) => a + Math.random() * (b - a), pick = (a) => a[Math.floor(Math.random() * a.length)], clamp = (v, a, b) => Math.max(a, Math.min(b, v));
// CRUST: how much more there is of these than of their cousins on the beach. Contraptions are measured in the same unit, so this is what decides how far a hero gets alone.
const CRUST = 1, STEEP = 0.05;
export const NIGHT_MAX = 9, LIGHT = 20, OIL = 150;
// ---- what one can build. dmg is a share of what an ordinary crab can take
export const TOWERS = {
  harp: { n: 'Harpoon Gun', cost: 60, up: [55, 100], r: [5.4, 6, 6.8], every: [0.95, 0.8, 0.62], dmg: [0.2, 0.34, 0.56], el: 'neutral', s: 'One bolt at a time, far and fast. Hits anything, flying things too.' },
  kettle: { n: 'Soup Kettle', cost: 80, up: [70, 125], r: [4.6, 5, 5.6], every: [2.3, 2.1, 1.9], dmg: [0.38, 0.64, 1.05], area: [1.6, 1.9, 2.3], el: 'fire', s: 'Throws hot soup over a whole crowd. Cannot reach what flies.' },
  horn: { n: 'Fog Horn', cost: 50, up: [45, 85], r: [3.7, 4.3, 5], every: [3, 2.8, 2.6], slow: [1.7, 2.2, 2.8], dmg: [0.03, 0.05, 0.08], el: 'frost', s: 'Slows everything that hears it. The big one makes them stop and think.' },
  jar: { n: 'Storm Jar', cost: 90, up: [80, 145], r: [4.2, 4.7, 5.3], every: [1.5, 1.35, 1.2], dmg: [0.19, 0.31, 0.48], chain: [3, 4, 6], el: 'volt', s: 'Lightning that jumps from one to the next.' },
  gram: { n: 'Gramophone', cost: 70, up: [60, 110], r: [3.8, 4.4, 5.2], every: [1, 1, 1], boost: [0.25, 0.4, 0.6], el: 'light', s: 'Does no harm. Everything built nearby works faster, and heroes who listen get their health back.' },
};
export const priceUp = (k, l) => TOWERS[k].up[l], worth = (k, l) => Math.floor((TOWERS[k].cost + TOWERS[k].up.slice(0, l).reduce((a, b) => a + b, 0)) * 0.7);
// ---- what comes: monster, health, speed, light eaten, oil left behind, flies
export const COMERS = { crab: ['pebblecrab', 1, 1.25, 1, 7], mop: ['shellmop', 0.55, 1.7, 1, 5], toad: ['dewtoad', 1.5, 1.2, 1, 8], eel: ['voltaiceel', 0.6, 2.7, 1, 6], jelly: ['driftjelly', 0.75, 1.5, 1, 7, 1], ray: ['skimray', 0.85, 2.1, 1, 8, 1], golem: ['saltgolem', 4.8, 0.85, 3, 20], siren: ['holosiren', 1.7, 1.2, 2, 14], squid: ['balloonsquid', 2.3, 1, 2, 13, 1], gulp: ['mothergulp', 18, 0.7, 8, 90], maw: ['tidemaw', 46, 0.62, 6, 0] };
// kind, how many, seconds between, which road (2: both in turn), seconds before the first
export const WAVES = [
  [['crab', 7, 1.7, 0]], [['mop', 9, 1.1, 1], ['crab', 4, 2, 0, 3]], [['eel', 10, 1, 2]], [['jelly', 7, 1.5, 2], ['toad', 7, 1.6, 2, 2]], [['gulp', 1, 1, 0], ['mop', 12, 1.3, 1, 3]],
  [['golem', 4, 3.4, 2], ['eel', 10, 0.9, 2, 6]], [['crab', 14, 0.9, 2], ['siren', 3, 3.5, 2, 1.5]], [['ray', 10, 1.1, 2], ['squid', 4, 2.4, 2, 4], ['golem', 2, 4, 2]], [['golem', 5, 2.8, 2], ['siren', 4, 3, 2, 2], ['mop', 16, 0.7, 2, 3], ['eel', 10, 0.8, 2, 10]], [['maw', 1, 1, 1], ['crab', 12, 1.4, 0, 2], ['jelly', 8, 1.6, 2, 8], ['siren', 2, 4, 2, 5], ['toad', 8, 1.5, 0, 14]],
];
const WHAT = ['Crabs, from the east', 'Mops from the south, and more crabs', 'Eels. They do not walk so much as arrive', 'Jellies in the air, toads on the ground', 'Mother Gulp', 'Salt golems. Slow. Very', 'Crabs, with a choir to look after them', 'Everything that flies', 'Nearly all of it, at once', 'The Tidemaw'];
const HUM = [['Page ninety-four. The duke has lost his hat. Carry on.', 'That is the first of them. It is never only the first of them.'], ['They like the lamp. I like the lamp. I got here first.', 'Oil is oil. Pick up nothing, the plinths will drink it.'], ['Oh, he has FOUND the hat. It was on his head.', 'Eels! In my day they had the decency to swim.'], ['Mind the ones in the air. Soup does not go up.', 'She has said no to the duke. Good. He is a fool.'], ['That was their mother. She comes every year. She never writes.', 'There. Have a sit. Not a long one.'], ['Golems are just the beach, in a mood.', 'You could move the kettle. I would not. But you could.'], ['I had a choir here once. It was the same thing, with hats.', 'The duke is a pirate! I KNEW it.'], ['Look at them. They would be pretty, if they stayed over there.', 'Nearly morning. It always says that.'], ['One more. It will be the big one. He comes last, he has got a long way to walk.', 'I have only got two pages left. Do not let me lose my place.']];

export const VIGIL = {
  watch: {
    job: 1, train: 1, q: 'vg', coop: true, lv: 20, npc: 'odda', name: 'The Long Watch', map: 'set_watch', at: [wx(9), wx(11)], hour: 0.88, xp: 0, cr: 0, music: 'boss', goal: 'Keep the lamp lit until morning',
    text: 'One lamp, and everything that has ever loved a light.', hook: 'It is getting dark, and the sea is full of eyes.', ends: [['look', 'They Only Wanted to See', 'It sat in front of the lamp until the sun came up. It has told the others. They will be back, to look.'], ['shut', 'Closing Time', 'You drew the shutter, very gently, as one does for a child. It went home. It looked back twice.']],
    *run(S) {
      const h = S.hero, M = S.mem, rec = (h.c.x2.vg = h.c.x2.vg || { n: 0, best: 0 }), night = (M.night = M.night ?? clamp(S.opt | 0, 0, Math.min(NIGHT_MAX, rec.best))), folk = () => [...S.z.players], crew = S.z.players.size, many = 0.7 + 0.3 * crew, share = 0.72 + 0.28 * crew, tough = 1 + night * STEEP, base = mobHp(S.lv) * CRUST, U = base * many * tough * (1 - S.easy * 0.6);
      const lampAt = { x: wx(LAMP[0]), y: wx(LAMP[1]) }, Q = M.snap || { oil: OIL + (S.z.players.size - 1) * 60, light: LIGHT, t: {} }, V = (S.vig = { oil: (Q.oil += S.fails && M.snap ? 45 : 0), light: Math.max(Q.light, S.fails ? 12 : 0), wave: S.cp ? S.cp - 1 : 0, next: 0, on: false, spots: [], live: [], said: '' }), odda = S.npc('lightkeeper', 'Odda', wx(9.4), wx(10), { d: 1 });
      const snd = (k, gap = 0.12) => { if (S.now < ((V.snd ||= {})[k] || 0)) return; V.snd[k] = S.now + gap; S.sfx(k); };
      const tell = (p) => { const m = { t: 'watch', oil: V.oil, light: V.light, w: V.wave, of: WAVES.length, next: V.on ? -1 : Math.max(0, Math.ceil(V.next - S.now)), up: WHAT[V.wave] || '', live: V.live.length + (V.queue ? V.queue.length : 0), night, sp: V.spots.map((s) => [s.e.id, s.k || '', s.l]) }; if (p) p.send(m); else { const j = JSON.stringify(m); if (j !== V.said) { V.said = j; S.send(m); } } };
      const dress = (s) => { const base = { s: s.k ? `vg_${s.k}${s.l}` : 'vg_plinth', use: s.k ? TOWERS[s.k].n : 'Build something', glow: s.k ? { harp: 'cyan', kettle: 'fire', horn: 'cyan', jar: 'cyan', gram: 'gold' }[s.k] : '' }; S.redo(s.e, base); };
      SPOTS.forEach(([x, y], i) => { const e = S.prop('vg_plinth', wx(x), wx(y), { solid: true, use: 'Build something' }), s = { i, e, k: '', l: 0, at: 0, x: wx(x), y: wx(y) }, was = Q.t[i]; e.on = (_, p = h) => { p.send({ t: 'watch', open: i }); }; V.spots.push(s); if (was) { [s.k, s.l] = was; dress(s); } });
      const bell = S.prop('vg_bell', wx(BELL[0]), wx(BELL[1]), { solid: true, use: 'Ring for the next wave' }), ring = () => { if (V.on || V.wave >= WAVES.length || !V.ready || S.z.hold) return; const left = Math.max(0, Math.floor(V.next - S.now)); if (left > 1) { V.oil += left; S.note(`Rung early: ${left} oil`, 'good'); } V.next = S.now; S.sfx('bell'); S.fx('ring', bell.x, bell.y, { c: 'gold', r: 3 }); }; bell.on = ring;
      V.act = (p, m) => {
        if (S.over || p.lock || p.dead) return; if (m.a === 'bell') return ring(); if (m.a === 'state') return tell(p); const s = Number.isInteger(m.i) ? V.spots[m.i] : null; if (!s) return; if (Math.hypot(p.x - s.x, p.y - s.y) > 5) return p.note('Too far away to reach it.', 'info');
        if (m.a === 'build' && !s.k && Object.hasOwn(TOWERS, m.k)) { const c = TOWERS[m.k].cost; if (V.oil < c) return p.note('Not enough oil.', 'warn'); V.oil -= c; s.k = m.k; s.l = 0; s.at = S.now + 0.6; }
        else if (m.a === 'up' && s.k && s.l < 2) { const c = priceUp(s.k, s.l); if (V.oil < c) return p.note('Not enough oil.', 'warn'); V.oil -= c; s.l++; }
        else if (m.a === 'sell' && s.k) { V.oil += worth(s.k, s.l); s.k = ''; s.l = 0; } else return;
        dress(s); S.fx('dust', s.x, s.y, { n: 8, r: 0.7 }); S.fx('ring', s.x, s.y, { c: s.k ? 'gold' : 'void', r: 1.2 }); S.sfx(s.k ? 'forge' : 'coin'); tell();
      };
      const send = (kind, road) => {
        const [mob, hp, v, bite, oil, fly] = COMERS[kind], off = R(-0.45, 0.45), pts = (fly ? [ROADS[road][0], ROADS[road].at(-1)] : ROADS[road]).map(([x, y]) => [wx(x) + off, wx(y) + off]), [x, y] = pts[0], m = S.foe(mob, x, y, { tgt: false, ...(hp > 40 ? { scale: 1.55 } : hp > 10 ? { scale: 1.2 } : {}) }); m.x = x; m.y = y; m.hp = m.hpMax = Math.max(1, Math.round(U * hp)); m.nap = true; m.peace = false; Object.assign(m, { kind, bite, oil, fly, vg: pts.slice(1), speed: v * 1.3, left: pts.length - 1, ghost: fly });
        if (kind === 'maw') { m.low = m.hpMax * 0.2; V.maw = m; } S.fx('ring', x, y, { c: 'cyan', r: 1.4 }); S.fx('burst', x, y, { c: 'light', n: 10, z: 10 }); S.w.walk(m, m.vg.map((q) => [...q])); V.live.push(m); if (hp > 20) { S.sfx('roar'); S.shake(5); } return m;
      };
      const far = (m) => { if (!m.path) return D(m, lampAt); let d = 0, a = m; for (const [x, y] of m.path) { d += Math.hypot(a.x - x, a.y - y); a = { x, y }; } return d; };
      const harm = (m, d, el) => { const k = { golem: 'neutral', jelly: '', toad: 'fire' }[m.kind] === el ? 0.6 : (m.kind === 'jelly' && el === 'neutral') || (m.kind === 'golem' && el === 'fire') ? 1.35 : 1; S.w.hurt(null, m, Math.max(1, Math.round(base * d * k * (0.9 + Math.random() * 0.2))), true); };
      const eat = (m) => { V.light = Math.max(0, V.light - m.bite); S.fx('suck', lampAt.x, lampAt.y, { c: 'gold', r: 2.4, n: 26 }); snd('light', 0.4); S.shake(3); m.oil = 0; m.gone = 1; m.dead = true; m.hp = 0; S.z.remove(m, 0); S.fx('poof', m.x, m.y); if (V.light <= 5 && !V.warn) { V.warn = 1; S.sfx('alarm'); S.radio(odda, 'It is flickering! I have put the BOOK down! Do you see what you have done?'); } if (!V.light) S.fail('The lamp went out. It was very dark, and very full.'); };
      S.loop((dt, now) => {
        if (S.z.hold || S.over) return; tell();
        if (V.queue) { V.qt += dt; while (V.queue.length && V.queue[0][0] <= V.qt) { const [, k, r] = V.queue.shift(); send(k, r); } }
        for (const m of V.live) {
          if (m.dead || !S.z.ents.has(m.id)) { m.off = 1; if (m.oil && !m.paid) { m.paid = 1; V.oil += Math.round(m.oil * share); S.fx('rise', m.x, m.y, { c: 'gold', n: 5 }); snd('coin', 0.25); } continue; }
          m.tgt = null; // nothing takes their eyes off the lamp
          if (m.path) m.left = m.path.length; else if (now > (m.re || 0)) { m.re = now + 0.4; if (D(m, lampAt) > 3) S.w.walk(m, m.vg.slice(-(m.left || 1)).map((q) => [...q])); } // knocked about, but never lost
          if (D(m, lampAt) < 3.3) { if (m === V.maw) V.come = 1; else eat(m); if (S.over) return; continue; }
          if (m.kind === 'siren' && now > (m.sing || 0)) { m.sing = now + 2.4; S.fx('ring', m.x, m.y, { c: 'heal', r: 2.6 }); for (const q of V.live) if (q !== m && !q.dead && q.hp > 0 && D(q, m) < 2.8) { q.hp = Math.min(q.hpMax, q.hp + U * 0.22); S.near(q, { t: 'hp', i: q.id, hp: Math.ceil(q.hp) }); } }
          if (now > (m.nip || 0)) for (const p of S.z.players) if (!p.dead && !p.hidden && D(p, m) < (m.boss ? 2.2 : 1.1)) { m.nip = now + 1.6; m.face?.(p); S.near(m, { t: 'atk', a: m.id, b: p.id, ms: 500 }); S.burn(p, m.boss ? 0.16 : 0.055, m.M.name); break; }
          if (m.boss && now > (m.spit ||= now + 5)) { m.spit = now + 5; const p = pick(folk().filter((q) => !q.dead && D(q, m) < 9)); if (p) S.boom(p.x, p.y, 1.8, { warn: 1.2, pct: 0.24, el: 'frost', what: 'a great deal of water' }); }
        }
        V.live = V.live.filter((m) => !m.off && !m.gone);
        const inR = (s, r, f) => V.live.filter((m) => m.hp > 0 && !m.dead && !(m.low && m.hp <= m.low) && Math.hypot(m.x - s.x, m.y - s.y) < r && (!f || f(m)));
        for (const s of V.spots) {
          if (!s.k || now < s.at) continue; const T = TOWERS[s.k], l = s.l, r = T.r[l]; if (s.k === 'gram') { s.at = now + 1; if (now > (s.fx || 0)) { s.fx = now + 2.6; S.fx('rise', s.x, s.y, { c: 'gold', n: 5 }); } for (const p of S.z.players) if (!p.dead && p.hp < p.hpMax && Math.hypot(p.x - s.x, p.y - s.y) < r) { p.hp = Math.min(p.hpMax, p.hp + p.hpMax * (0.02 + 0.01 * l)); p.meHp(); } continue; }
          const jazz = Math.max(0, ...V.spots.filter((q) => q.k === 'gram' && Math.hypot(q.x - s.x, q.y - s.y) < TOWERS.gram.r[q.l]).map((q) => TOWERS.gram.boost[q.l])), L = inR(s, r, s.k === 'kettle' ? (m) => !m.fly : null).sort((a, b) => far(a) - far(b)); if (!L.length) { s.at = now + 0.15; continue; } s.at = now + T.every[l] / (1 + jazz); const t = L[0];
          if (s.k === 'harp') { S.near(t, { t: 'atk', a: s.e.id, b: t.id, ms: 160, rg: 1, el: 'neutral' }); S.later(0.16, () => { if (!t.dead && t.hp > 0) harm(t, T.dmg[l], 'neutral'); }); }
          else if (s.k === 'kettle') { const sp = t.path && t.path[0], d = sp ? Math.hypot(sp[0] - t.x, sp[1] - t.y) || 1 : 1, a = sp ? Math.min(1, (t.speed * 0.45) / d) : 0, x = t.x + (sp ? (sp[0] - t.x) * a : 0), y = t.y + (sp ? (sp[1] - t.y) * a : 0); S.fx('burst', s.x, s.y, { c: 'fire', n: 8, z: 40 }); S.send({ t: 'tg', x, y, r: T.area[l], ms: 450, el: 'terra' }); S.later(0.45, () => { S.fx('burst', x, y, { c: 'fire', n: 22, z: 8, sp: 4 }); S.fx('ring', x, y, { c: 'fire', r: T.area[l], s: 0.4 }); snd('fire', 0.3); for (const m of V.live) if (!m.fly && !m.dead && m.hp > 0 && Math.hypot(m.x - x, m.y - y) < T.area[l] + (m.boss ? 0.8 : 0)) harm(m, T.dmg[l], 'fire'); }); }
          else if (s.k === 'horn') { S.fx('ring', s.x, s.y, { c: 'cyan', r, s: 0.8 }); snd('steam', 0.8); for (const m of L) { S.w.afflict(m, 'slow', T.slow[l]); if (l === 2 && !m.boss) S.w.afflict(m, 'stun', 0.7); harm(m, T.dmg[l], 'frost'); } }
          else if (s.k === 'jar') { let a = { x: s.x, y: s.y }; const hit = []; for (let m = t; m && hit.length < T.chain[l]; m = V.live.filter((q) => !q.dead && q.hp > 0 && !hit.includes(q) && D(q, a) < 3).sort((p, q) => D(p, a) - D(q, a))[0]) { const id = `j${s.i}${hit.length}`; S.beam(id, [a.x, a.y], [m.x, m.y], 'cyan'); S.later(0.16, () => S.beam(id)); hit.push(m); a = m; } snd('volt', 0.3); hit.forEach((m, i) => harm(m, T.dmg[l] * (1 - i * 0.1), 'volt')); }
        }
      });
      // whoever falls is dragged up the beach by the collar, and may try again in a moment
      S.rescue = (p) => { p.note('Odda has got you by the collar. A moment.', 'info'); S.later(5, () => { if (p.dead && p.z === S.z) { p.rise(0.7); S.w.warpTo(p, ...S.spot([wx(9), wx(11)])); S.fx('ring', p.x, p.y, { c: 'heal', r: 1.6 }); } }); return true; };
      // ---- the evening
      if (!S.cp) {
        S.cut(true); S.cam(wx(8), wx(9), 10); yield S.fade(0, '', '', 900); S.card('The Long Watch', night ? `Night ${night + 1}` : 'Tidewreck Light, at the edge of dark'); yield S.sec(2); odda.face(h);
        if (!rec.n) {
          yield S.say(odda, 'You again. Good. The oil pipe holds now. It is the VISITORS that do not. They have always come for the lamp, one or two. Tonight there is a tide, and it is all of them.');
          S.cam(wx(23), wx(12), 1500); yield S.say(odda, 'They come up two roads. There are plinths beside the roads, and I have thirty years of driftwood in the shed. Guns, kettles, a gramophone. Build what you like. It all runs on oil, and so, when you look closely, do they.'); S.cam(h);
          const c = yield S.ask(odda, 'Well?', ['"Where do I start?"', '"A gramophone?"', '"What will YOU do?"']); yield S.say(odda, ['With a harpoon gun, beside a bend. A thing going round a bend is in front of you twice. Then ring the bell, or wait for them. They are punctual.', 'Everybody works faster with a tune. Put it between two guns, and see.', 'I have a book. If it gets loud, I will turn the pages louder.'][c]);
        } else yield S.say(odda, night ? pick(['Bigger tide tonight. I have put my slippers by the door, in case I need to stand up.', 'They have been talking about you, out there. More have come to see.', `The ${night + 1}. night. I have started the sequel. The duke has a brother.`]) : pick(['There you are. They have been queueing since six.', 'Again? Good. I got a new book.']));
        S.cut(false); S.save(1, wx(9), wx(11));
      } else { S.fade(0); if (S.fails) S.radio(odda, 'I have found the matches. Again, then. What you built is still there, and I have found a bit more oil.'); }
      S.music(night > 3 ? 'boss' : 'march'); V.ready = true;
      for (; V.wave < WAVES.length; ) {
        const n = V.wave; V.next = S.now + (n ? 15 : 45); S.goal(n ? `Next: ${WHAT[n]}` : 'Build beside the roads, then ring the bell', n ? {} : { x: wx(SPOTS[0][0]), y: wx(SPOTS[0][1]) }); yield S.till(() => (S.now >= V.next ? true : null), 0, () => ring());
        V.on = true; V.qt = 0; V.queue = WAVES[n].flatMap(([k, c, gap, road, t0 = 0]) => Array.from({ length: c + (night > 2 && c > 3 ? Math.floor(night / 3) : 0) }, (_, i) => [t0 + i * gap, k, road === 2 ? i % 2 : road])).sort((a, b) => a[0] - b[0]); S.card(`Wave ${n + 1}`, WHAT[n], 1.8); S.goal(n === 9 ? 'Hold on. This is the last of them' : 'Keep the lamp lit');
        const mow = () => { V.queue.length = 0; for (const m of V.live) if (m !== V.maw) S.w.hurt(null, m, 1e9); if (V.maw) V.maw.hp = V.maw.low; else if (n === 9) send('maw', 1); };
        yield S.till(() => (n === 9 ? (V.maw && (V.come || V.maw.hp <= V.maw.low + 1) ? true : null) : !V.queue.length && !V.live.length ? true : null), 0, mow);
        if (n === 9) break; V.on = false; V.wave++; const extra = Math.round((20 + n * 5) * share); V.oil += extra; S.sfx('good'); S.note(`The tide draws breath. ${extra} oil.`, 'good'); for (const p of folk()) if (p.dead) p.rise(0.7); S.radio(odda, pick(HUM[n]));
        M.snap = { oil: V.oil, light: Math.min(LIGHT, V.light + 1), t: Object.fromEntries(V.spots.filter((s) => s.k).map((s) => [s.i, [s.k, s.l]])) }; V.light = M.snap.light; S.save(V.wave + 1, h.x, h.y);
      }
      // ---- the last of them only wanted one thing
      const B = V.maw; S.goal(); B.ward = true; V.queue.length = 0; for (const m of V.live) if (m !== B) { S.fx('poof', m.x, m.y); m.oil = 0; m.dead = true; m.hp = 0; S.z.remove(m, 0); } V.live = []; S.cut(true); for (const p of folk()) if (p.dead) p.rise(0.7); S.music('dream'); S.w.halt(B); S.w.warpTo(B, wx(11), wx(11.4)); S.w.warpTo(h, ...S.spot([wx(13.4), wx(8.2)])); odda.at(wx(7.6), wx(10.6)); S.cam(wx(9.5), wx(9.5)); S.near(B, { t: 'sc', a: 'face', i: B.id, d: 5 });
      if (V.come) { V.light = Math.max(1, V.light - B.bite); } yield S.sec(1.4);
      if (!rec.n) {
        yield S.tell('The Tidemaw stops in front of the lighthouse. It is as big as the lighthouse. It has every kind of tooth. It does not do anything with them.'); yield S.tell('The beam goes round. Its eyes go round with it. The beam comes back, and all of its eyes are very, very wide.'); odda.face(B); yield S.say(odda, '...Thirty years. I have never let one get this close. I thought that they came to put it out.');
        const c = yield S.ask(odda, 'It is just LOOKING at it.', ['"Then let it look."', '"Draw the shutter, softly. It has to go home."']);
        if (c === 0) { yield S.say(odda, 'Hm. Sit, then, you great wet thing. Mind the flowerpots.'); S.sky({ hour: 0.27 }); S.fx('rise', B.x, B.y, { c: 'gold', n: 30, r: 1.6 }); yield S.sec(1.6); yield S.say(odda, 'I suppose that I could read to it. It can start from chapter one. It has a kind face, for a face.'); S.ending = 'look'; }
        else { S.sky({ hour: 0.02, dim: true }); S.sfx('lever'); yield S.sec(1.4); yield S.tell('It waits for the beam to come round again. It waits quite a long time. Then it makes a small sound, turns, and walks down into the sea.'); S.fx('ring', B.x, B.y, { c: 'cyan', r: 3 }); S.z.remove(B, 0); yield S.say(odda, 'It will be back tomorrow. They are all going to be back tomorrow. Do you know, I think that I am rather pleased.'); S.sky({ hour: 0.27, dim: false }); S.ending = 'shut'; }
      } else { S.sky({ hour: 0.27 }); S.fx('rise', B.x, B.y, { c: 'gold', n: 30, r: 1.6 }); yield S.sec(1.2); yield S.say(odda, pick(['There he is. I kept your place, you great wet thing. Chapter nine.', 'Morning! He has brought a shell. He always brings a shell. I have got nowhere to put them.', 'He likes the bits with the duke. He cannot stand the brother.'])); S.ending = Object.keys(h.c.x2.tale.watch || { look: 1 })[0]; }
      for (const m of [B]) if (S.z.ents.has(m.id)) { m.peace = true; } S.sfx('evolve'); const best = rec.best, full = V.light >= LIGHT; if (night >= rec.best && rec.best < NIGHT_MAX) rec.best = night + 1; rec.n++;
      for (const p of folk()) { const r = (p.c.x2.vg = p.c.x2.vg || { n: 0, best: 0 }); if (p !== h) { r.n++; r.best = Math.max(r.best, Math.min(NIGHT_MAX, night + 1)); } S.tally(p, 'watch', 1); S.tally(p, 'watchBest', r.best, true); if (full) S.tally(p, 'watchFull', 1); if (night && Math.random() < 0.3 + night * 0.07) { const n = 1 + (night >> 1); p.give({ id: 'staralloy', n }); p.send({ t: 'got', it: 'staralloy', n }); } p.dirty = true; S.wage(1.5 + night * 0.35 + V.light / LIGHT * 0.3, p); }
      S.epi = [S.ending === 'look' ? 'They Only Wanted to See' : 'Closing Time', `Light left: ${V.light} of ${LIGHT}.${full ? ' Not one of them got through.' : ''}${rec.best > best ? ` The tide will be higher next time: night ${rec.best + 1}.` : ''}`]; S.rank('watch', night); S.vig = null; S.send({ t: 'watch', off: 1 });
    },
  },
};
export const WATCH_OPS = { watch(p, m) { const V = p.z && p.z.stage && p.z.stage.vig; if (V && V.act) V.act(p, m); } };
