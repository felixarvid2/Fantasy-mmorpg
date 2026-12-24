// The kite over your head while the wind has you.
import { A } from './assets.js';

export function drawKite(g, X, Y, e, t) {
  const f = A.props[`is_wing${e.d}`]; if (!f) return; const b = Math.round(Math.sin(t * 3.1 + e.i) * 2); g.drawImage(A.propImg, f[0], f[1], f[2], f[3], X + f[4], Y + f[5] - 26 + b, f[2], f[3]);
}
