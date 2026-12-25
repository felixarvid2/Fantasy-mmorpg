// What one may ask for at the drawing table: see vault/envelope.js. A room arrives as a piece of text, and is taken apart and looked at here, wherever it came from.
import { unfold, fold, same, OWN, GOT } from './vault/envelope.js';
import { beginTale } from './stage.js';
export const tellPaper = (p, o) => { const s = p.c.x2.sun || {}; p.send({ t: 'env', own: s.own || [], got: s.got || [], ...o }); };
const mayDraw = (p) => Object.keys((p.c.x2.tale || {}).sunday || {}).length > 0;
export const PAPER_OPS = {
  env(p, m) {
    if (!mayDraw(p)) return; const s = p.c.x2.sun && typeof p.c.x2.sun === 'object' ? p.c.x2.sun : (p.c.x2.sun = {}), room = m.c == null ? null : unfold(m.c); if (m.a === 'state') return tellPaper(p); if (m.c != null && !room) return p.note('Nobody can read that. Perhaps a piece of it is missing.', 'warn');
    if (m.a === 'save' && room) { // on a page of one's own. Whoever changes it has to do it again before it can be sent
      const O = (s.own ||= []), i0 = Number.isInteger(m.i) && m.i >= 0 && m.i < O.length ? m.i : -1, i = i0 >= 0 ? i0 : O.findIndex((c) => same(unfold(c).m, room.m)), was = i >= 0 ? unfold(O[i]) : null, twin = O.findIndex((c, k) => k !== i && same(unfold(c).m, room.m)); if (twin >= 0) return p.note('You have got one just like it already.', 'warn'); if (i < 0 && O.length >= OWN) return p.note(`The drawer only holds ${OWN} of your own. Throw one away first.`, 'warn');
      const code = fold({ ...room, by: p.c.name, t: was && same(was.m, room.m) ? was.t : null }); if (i < 0) O.push(code); else O[i] = code; p.dirty = true; return tellPaper(p, { at: i < 0 ? O.length - 1 : i });
    }
    if (m.a === 'keep' && room) { const G = (s.got ||= []); if ((s.own || []).some((c) => same(unfold(c).m, room.m))) return p.note('That is one of your own.', 'info'); if (G.some(([c]) => same(unfold(c).m, room.m))) return p.note('You have got that one already.', 'info'); if (G.length >= GOT) return p.note('There is no more space for letters. Throw one away first.', 'warn'); G.push([fold(room), -1]); p.dirty = true; return tellPaper(p, { got1: G.length - 1 }); }
    if (m.a === 'toss') { const L = m.w === 'got' ? s.got : s.own; if (!L || !Number.isInteger(m.i) || !L[m.i]) return; L.splice(m.i, 1); p.dirty = true; return tellPaper(p); }
    if (m.a === 'play' && room) { p.paper = room; beginTale(p, 'envelope'); }
  },
};
