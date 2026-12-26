"""Thirteenth book: the Night Bus, the one who drove it, and a few who take it home.
`python busfolk.py [names]` renders, `python busfolk.py preview out.png sp:nightbus:idle:0:2 ...` shows a few frames."""
import sys

import digfolk  # noqa: F401  registers everything before it
import monsters as M
from bestiary import *
from folk import one, GREY, STRAW, RUST, INK, PLUM

UP = V(0, 1, 0)


def nightbus(s):
    """Number 0. It has got a face. It is a patient one."""
    m = KModel(); b = 0.035 * s.s * (1.6 if s.walk else 1); y = 0.34 + b - 0.12 * s.dead; R = rot(pitch=0.03 * s.c * s.walk - 0.05 * s.atk, roll=0.02 * s.s); P = frame(V(0.05 * s.atk, y, 0), R)
    B = lambda c, h, mat, r=0.05: m.box(P(*c), h, mat, R=R, r=r)                                                 # noqa: E731
    B((0, 0.2, 0), (1.12, 0.26, 0.5), "a", 0.13); B((0, 0.62, 0), (1.06, 0.26, 0.45), "eye", 0.09); B((0, 0.95, 0), (1.12, 0.1, 0.5), "c", 0.09); B((-0.02, 0.4, 0), (1.14, 0.045, 0.515), "b", 0.02)
    for z in (-1, 1):
        for q in range(5): B((-0.82 + 0.4 * q, 0.64, 0.44 * z), (0.15, 0.17, 0.03), "glow", 0.03)                 # it is light inside
        for q in range(6): B((-1.03 + 0.4 * q, 0.62, 0.455 * z), (0.035, 0.24, 0.03), "a", 0.01)
        B((0.72, 0.2, 0.505 * z), (0.15, 0.24, 0.02), "b", 0.02)
    B((1.04, 0.64, 0), (0.04, 0.18, 0.36), "glow", 0.03); B((-1.04, 0.64, 0), (0.04, 0.15, 0.3), "glow", 0.03); B((1.03, 0.93, 0), (0.09, 0.1, 0.3), "glow", 0.03)
    for z in (-1, 1): m.sphere(P(1.12, 0.22, 0.3 * z), 0.115, "glow"); m.torus(P(1.13, 0.22, 0.3 * z), 0.12, 0.03, "metal", axis=R @ V(1, 0, 0)); m.capsule(P(1.12, 0.4, 0.2 * z), P(1.1, 0.42, 0.4 * z), 0.026, 0.02, "eye")
    for q in range(6): t = -0.62 + 0.248 * q; m.sphere(P(1.15, 0.02 - 0.09 * math.cos(t * 1.8), 0.3 * math.sin(t * 1.5)), 0.035, "eye")
    B((1.1, -0.08, 0), (0.07, 0.05, 0.5), "metal", 0.03); B((-1.12, -0.08, 0), (0.05, 0.05, 0.5), "metal", 0.03)
    for x in (-0.68, 0.62):
        for z in (-1, 1):
            c = V(x, 0.2, 0.46 * z); m.cyl(c - V(0, 0, 0.09), c + V(0, 0, 0.09), 0.2, "eye"); m.cyl(c - V(0, 0, 0.1), c + V(0, 0, 0.1), 0.1, "metal")
            t = TAU * s.t * (1 if s.walk else 0); m.sphere(c + V(0.12 * math.cos(-t), 0.12 * math.sin(-t), 0.1 * z), 0.03, "c")
    m.cyl(P(-0.3, 1.02, 0), P(-0.3, 1.14, 0), 0.07, "metal"); m.sphere(P(-0.3, 1.2, 0), 0.085, "glow")            # the lamp on the roof
    for q in range(3): B((-0.75 + 0.2 * q, 1.12, -0.1 + 0.12 * (q % 2)), (0.09, 0.08 + 0.03 * (q == 1), 0.13), ("b", "a", "metal")[q], 0.03)
    m.hd, m.bk = (P(0.3, 1.1, 0), R, 0.24), (P(-0.6, 0.8, 0), R, 0.3)
    return m


def paperman(s):
    """He was a letter that nobody posted."""
    m = KModel(); w = 0.04 * s.s; y = 0.62 + (0.05 * abs(s.s) if s.walk else 0.02 * s.s) - 0.3 * s.dead; R = rot(pitch=0.05 + 0.2 * s.atk, yaw=0.12 * s.s * s.walk); P = frame(V(0, y, 0), R)
    m.box(P(0, 0.05, 0), (0.03, 0.34, 0.27), "a", R=R, r=0.01); m.box(P(0.03, 0.2, 0), (0.015, 0.16, 0.26), "c", R=R @ rot(pitch=0.12), r=0.01); m.sphere(P(0.06, 0.1, 0), 0.06, "b")
    H = P(0.02, 0.58, 0); m.box(H, (0.04, 0.18, 0.18), "a", R=R, r=0.02); m.box(H + V(0, 0.2, 0), (0.06, 0.03, 0.24), "b", R=R, r=0.01); m.box(H + V(-0.01, 0.28, 0), (0.05, 0.07, 0.14), "b", R=R, r=0.01)
    for z in (-1, 1): m.sphere(H + R @ V(0.05, 0.02, 0.08 * z), 0.03, "eye"); m.capsule(P(0, 0.26, 0.27 * z), P(0.12 * max(s.atk, 0), -0.02 + w * z, 0.42 * z), 0.03, 0.024, "a"); st = 0.14 * s.s * z * s.walk; m.capsule(P(0, -0.26, 0.12 * z), V(st, 0.05, 0.13 * z), 0.032, 0.03, "a"); m.ellipsoid((st + 0.06, 0.05, 0.13 * z), (0.1, 0.045, 0.06), "b")
    m.capsule(H + R @ V(0.05, -0.07, -0.05), H + R @ V(0.05, -0.07, 0.05), 0.012, 0.012, "eye"); m.hd, m.bk = (H + V(0, 0.2, 0), R, 0.2), (P(-0.1, 0.2, 0), R, 0.24); return m


NEW = {
    "nightbus": sp(nightbus, (22, (0.36, 0.76), 0.17), (88, (0.5, 0.92), 0.14), (85, (0.66, 0.97), 0.05), glow=88, k=1.26, metal=250, mlight=(0.34, 0.92)),
    "paperman": sp(paperman, (85, (0.68, 0.99), 0.03), (20, (0.4, 0.78), 0.16), (80, (0.58, 0.9), 0.05), glow=60, k=0.98),
}
M.SPECIES.update(NEW)
FOLK = {
    "nb_tick": one((262, (0.26, 0.6), 0.1), (88, (0.52, 0.92), 0.13), GREY, sex="m", hat="cap", outfit="coat", glow=88),
    "nb_dilly": one((230, (0.62, 0.96), 0.05), (330, (0.5, 0.88), 0.09), GREY, fhair="bun", outfit="coat", glow=230),
    "nb_insp": one((150, (0.22, 0.52), 0.06), (75, (0.5, 0.9), 0.1), INK, hat="cap", fhair="bob", outfit="coat", glow=80),
    "nb_cello": one((45, (0.4, 0.78), 0.12), (200, (0.44, 0.82), 0.1), RUST, sex="m", outfit="tunic", back="pack", glow=60),
    "nb_big": one((130, (0.34, 0.72), 0.1), (45, (0.5, 0.88), 0.14), STRAW, sex="m", hat="bandana", outfit="coat", glow=90),
    "nb_twin1": one((350, (0.42, 0.82), 0.15), (90, (0.6, 0.95), 0.08), PLUM, fhair="twin", outfit="robe", glow=0),
    "nb_twin2": one((195, (0.4, 0.8), 0.11), (90, (0.6, 0.95), 0.08), PLUM, fhair="twin", outfit="robe", glow=190),
    "nb_baker": one((78, (0.66, 0.98), 0.04), (25, (0.44, 0.82), 0.14), RUST, sex="m", hat="bandana", outfit="tunic", glow=60),
}
M.NPCS.update(FOLK)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*NEW, *FOLK])
