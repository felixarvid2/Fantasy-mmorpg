// Sets: up to four ways to dress, each kept under a name together with the keys that go with it, and put on again in one go.
import { ITEMS, SLOTS, SLOT_NAME, canWear } from './items.js';

export const SETS = 4, SET_REST = 1.5; // seconds between changes
export const setList = (x2) => (Array.isArray(x2.sets) ? x2.sets : []);
// every piece that some set is counting on: { uid: [names] }
export function inSets(x2) { const out = {}; for (const s of setList(x2)) if (s) for (const u of Object.values(s.e)) (out[u] = out[u] || []).push(s.n); return out; }
// is the hero dressed as this set says? Slots that the set says nothing about do not count.
export const dressed = (s, equip) => !!s && Object.keys(s.e).every((k) => equip[k] && equip[k].u === s.e[k]);
const tidy = (n) => String(n || '').replace(/[^\p{L}\p{N} '\-!?.]/gu, '').replace(/\s+/g, ' ').trim().slice(0, 11);

export function useSets(OPS) { // the ways in, with the ordinary way of putting something on
  return {
    set(p, m) {
      const i = Math.floor(+m.i), L = (p.c.x2.sets = setList(p.c.x2)), now = p.w.now; if (!(i >= 0 && i < SETS)) return; while (L.length <= i) L.push(null); const s = L[i];
      if (m.a === 'save') { const e = {}; for (const k of SLOTS) if (p.c.equip[k]) e[k] = p.c.equip[k].u; if (!Object.keys(e).length) return p.note('You are not wearing anything to remember.', 'warn'); L[i] = { n: tidy(m.n) || (s && s.n) || `Set ${i + 1}`, e, h: p.c.hot.slice(0, 18) }; p.note(`${L[i].n}: saved, with what is on your keys.`, 'good'); p.dirty = true; return; }
      if (!s) return; if (m.a === 'name') { const n = tidy(m.n); if (n) s.n = n; p.dirty = true; return; } if (m.a === 'drop') { L[i] = null; p.dirty = true; return; }
      if (m.a !== 'wear') return; if (p.duel || p.cup) return p.note('Not in the middle of a match.', 'warn'); if (p.trade || p.shop) return p.note('Finish your business first.', 'warn'); if (now < (p.setAt || 0)) return; p.setAt = now + SET_REST;
      const gone = [], small = []; let n = 0; for (const k of SLOTS) { const u = s.e[k]; if (!u || (p.c.equip[k] && p.c.equip[k].u === u)) continue; const other = k === 'acc1' ? 'acc2' : k === 'acc2' ? 'acc1' : ''; if (other && p.c.equip[other] && p.c.equip[other].u === u) { [p.c.equip[k], p.c.equip[other]] = [p.c.equip[other], p.c.equip[k]]; if (!p.c.equip[other]) delete p.c.equip[other]; n++; continue; } const it = p.gear(u); if (!it) { gone.push(SLOT_NAME[k].toLowerCase()); continue; } if (!canWear(ITEMS[it.id], p.c)) { small.push(ITEMS[it.id].name); continue; } OPS.equip(p, { u, slot: k }); n++; }
      const keys = Array.isArray(s.h) && s.h.some((v, j) => v !== p.c.hot[j]); if (keys) OPS.hot(p, { s: s.h }); p.recompute(true); p.bag(); p.me(); if (n) p.z.near(p, { t: 'fx', k: 'refine_ok', i: p.id, b: 0, x: p.x, y: p.y });
      p.send({ t: 'setok', i }); p.note(gone.length ? `${s.n}: you no longer have the ${gone.join(' or the ')} for it.` : small.length ? `${s.n}: you cannot wear ${small.join(' or ')} yet.` : n || keys ? `${s.n}.` : `You are already wearing ${s.n}.`, gone.length || small.length ? 'warn' : 'good');
    },
  };
}
