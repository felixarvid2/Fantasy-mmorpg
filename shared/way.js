// Which gate leads where, and where a quest wants you next. Pure lookups, used by the client's arrow.
import { MAPS } from './maps.js';
import { MOBS } from './monsters.js';
import { ITEMS, NODES, dropsOf } from './items.js';
import { QUESTS } from './quests.js';
import { TALES } from './tales/index.js';

// The gates to pass between two places, in order, or null when no road leads there.
export function route(from, to) {
  if (from === to) return []; const seen = new Map([[from, null]]), q = [from];
  while (q.length) { const k = q.shift(); for (const g of (MAPS[k] && MAPS[k].portals) || []) if (!seen.has(g.to) && MAPS[g.to]) { seen.set(g.to, [k, g]); if (g.to === to) { const out = []; for (let c = to; seen.get(c); c = seen.get(c)[0]) out.unshift(seen.get(c)[1]); return out; } q.push(g.to); } }
  return null;
}
const nearest = (from, ok) => { let best = null, bd = 99; for (const k in MAPS) if (ok(MAPS[k], k)) { const r = route(from, k); if (r && r.length < bd) { bd = r.length; best = k; } } return best; };
export const npcAt = (id, from) => { const k = nearest(from, (M) => (M.npcs || []).some((n) => n.id === id)); if (!k) return null; const n = MAPS[k].npcs.find((q) => q.id === id); return { to: k, x: n.x + 0.5, y: n.y + 0.5, n: n.name }; };

// Where a quest wants you next. state: avail | active | ready, prog: how far each goal has come, from: the map you are on.
export function whereTo(id, state, prog, from) {
  const Q = QUESTS[id]; if (!Q) return null; if (state !== 'active') return npcAt(Q.npc, from); const i = Q.goals.findIndex((g, k) => !g.item && ((prog && prog[k]) || 0) < (g.n || 1)), g = Q.goals[i < 0 ? 0 : i], at = (k, n) => (k ? { to: k, n: n || MAPS[k].name } : null);
  if (g.scene) { const s = TALES[g.scene].spot; return s ? { to: s[0], x: s[1] + 0.5, y: s[2] + 0.5, n: TALES[g.scene].name } : npcAt(Q.npc, from); }
  if (g.visit) return at(g.visit); if (g.zone) return at(g.zone); const lives = (mob) => at(nearest(from, (M) => (M.mobs && M.mobs[mob] > 0) || M.bossMob === mob || (M.boss && M.boss[2] === mob)), MOBS[mob].name);
  if (g.kill) return lives(g.kill); if (g.item) { for (const m of Object.keys(MOBS).filter((k) => !MOBS[k].boss && dropsOf(MOBS[k]).some((d) => d[0] === g.item))) { const r = lives(m); if (r) return r; } const k = nearest(from, (M) => Object.keys(M.nodes || {}).some((n) => (n === 'fish' ? g.item === 'fs_minnow' && M.lv && M.lv[0] < 24 : NODES[n][0] === g.item))); return at(k, k && ITEMS[g.item].name); } return null;
}
