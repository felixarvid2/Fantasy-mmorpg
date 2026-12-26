"""Twenty-second book: Miss Inka Blott, who sells words by weight.
`python wordfolk.py [names]` renders, `python wordfolk.py preview out.png np:wd_blott:idle:0:1 ...` shows a few frames."""
import sys

import clubfolk  # noqa: F401  registers everything before it
import monsters as M
from bestiary import *
from ebb import eyes, legs
from folk import one, GREY, STRAW, RUST, INK, PLUM  # noqa: F401


def youarehere(s):
    """A square bit of map with a large red arrow stuck in it. It is always exactly where it is."""
    m = KModel(); x = lunge(s, 0.3); hop = 0.2 * abs(s.s) if s.walk else 0.02 * s.s; y = 0.34 + hop + 0.3 * max(-s.atk, 0) - 0.1 * s.dead
    R = rot(roll=0.1 * s.s + 1.3 * s.dead, pitch=0.2 * s.atk); P = frame(V(x, y, 0), R)
    m.box(P(0, 0, 0), (0.24, 0.24, 0.26), "c", R=R, r=0.05)
    for q in (-1, 1): m.box(P(0.245, 0.0, 0.13 * q), (0.012, 0.2, 0.012), "b", R=R, r=0.006)
    b = 0.05 * s.s; m.capsule(P(0, 1.02 + b, 0), P(0, 0.68 + b, 0), 0.085, 0.085, "a")
    for q in (-1, 1): m.capsule(P(0, 0.36 + b, 0), P(0, 0.62 + b, 0.24 * q), 0.075, 0.075, "a"); m.capsule(P(0, 0.36 + b, 0), P(0.24 * q, 0.62 + b, 0), 0.075, 0.075, "a")
    eyes(m, P, 0.25, 0.05, 0.1, s, 0.055, R); m.capsule(P(0.255, -0.09, -0.06), P(0.255, -0.09, 0.06), 0.018, 0.018, "eye")
    for z in (-1, 1): lf, sw = legs(s, (z + 1) // 2); f = V(x + 0.02 + sw, 0.05 + lf + hop * 0.7, 0.13 * z); m.capsule(P(0, -0.2, 0.13 * z), f, 0.04, 0.035, "b"); m.ellipsoid(f + V(0.05, 0, 0), (0.09, 0.05, 0.06), "b")
    m.hd, m.bk = (P(0, 0.3, 0), R, 0.2), (P(-0.24, 0, 0), R, 0.24)
    return m


NEW = {"youarehere": sp(youarehere, (27, (0.36, 0.72), 0.21), (225, (0.24, 0.5), 0.08), (88, (0.66, 0.98), 0.05), glow=25, k=1.0)}
M.SPECIES.update(NEW)
FOLK = {
    "wd_blott": one((262, (0.3, 0.62), 0.16), (42, (0.72, 0.98), 0.1), INK, hat="beret", fhair="bun", outfit="robe", glow=205),
    "wd_winter": one((205, (0.42, 0.9), 0.12), (200, (0.7, 0.98), 0.12), GREY, hat="hood", fhair="long", outfit="coat", glow=195),
}
M.NPCS.update(FOLK)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*NEW, *FOLK])
