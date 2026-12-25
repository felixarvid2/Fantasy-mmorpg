"""Tenth book of monsters: the staff of the Practice Yard. They are full of straw, they stand on one leg, and they have been hit by everybody worth mentioning.
`python yard.py [names]` renders, `python yard.py preview out.png sp:strawman:idle:0:2 ...` shows a few frames."""
import sys

import villagers  # noqa: F401  registers everything before it
import monsters as M
from bestiary import *
from frontier import ring as _ring

ring = lambda n, off=0.0: [(q, ca, sa) for q, (_, ca, sa) in enumerate(_ring(n, off))]


def dummy(s, kind=""):
    """A sack on a pole with a crossbar for arms. It hops."""
    m = KModel()
    col = kind == "colonel"
    big = 1.25 if kind == "big" else 1.0
    hop = 0.17 * abs(s.s) * s.walk
    fall = 1.45 * s.dead
    lean = 0.05 * s.s * s.idle - 0.35 * s.hurt - 0.12 * s.walk * s.c + 0.45 * s.atk - fall
    R = base_rot(-lean)
    P = frame(V(0, 0.05 + hop, 0), R)
    m.capsule(P(0, 0.0, 0), P(0, 0.42, 0), 0.05, 0.055, "b")
    m.ellipsoid(P(0, 0.02, 0), (0.12, 0.05, 0.12), "b", R=R)
    if not s.walk:
        m.cyl(V(0, 0, 0), V(0, 0.05, 0), 0.24, "b", r2=0.2)
    # the sack
    m.ellipsoid(P(0, 0.62, 0), (0.2 * big, 0.27, 0.23 * big), "a", R=R)
    m.ellipsoid(P(0, 0.45, 0), (0.17 * big, 0.12, 0.19 * big), "a", R=R)
    m.torus(P(0, 0.52, 0), 0.2 * big, 0.026, "b", axis=R @ V(0, 1, 0))
    for q, ca, sa in ring(9):                                             # straw comes out at the bottom
        m.capsule(P(0.1 * ca, 0.38, 0.1 * sa), P(0.2 * ca, 0.25, 0.2 * sa), 0.022, 0.008, "c")
    m.box(P(0.19 * big, 0.66, 0.07), (0.02, 0.06, 0.06), "c" if col else "b", R=R, r=0.01)
    # the arms: one stick, and what is left of two gloves
    a = 0.5 * s.atk
    for z in (-1, 1):
        S, H = P(0, 0.8, 0.12 * z), P(0.16 * max(a, 0) * 2.2 + 0.05 * abs(a), 0.78 + (0.12 if s.idle else 0) * 0.3 * s.s + 0.1 * a, 0.42 * z)
        m.capsule(S, H, 0.045, 0.04, "b")
        m.capsule(P(0, 0.8, 0.1 * z), S + (H - S) * 0.62, 0.085, 0.075, "a")
        for q in (-1, 0, 1):
            m.capsule(H, H + R @ V(0.05 * q, 0.02, 0.11 * z), 0.02, 0.008, "c")
    # the head, with buttons for eyes and a mouth that somebody has sewn on in a hurry
    C = P(0.02, 1.06, 0)
    m.ellipsoid(C, (0.19, 0.2, 0.19), "a", R=R)
    m.torus(P(0, 0.88, 0), 0.1, 0.03, "b", axis=R @ V(0, 1, 0))
    for z in (-1, 1):
        if s.dead or s.hurt:
            m.capsule(C + R @ V(0.165, 0.07, 0.03 * z), C + R @ V(0.17, 0.0, 0.11 * z), 0.018, None, "eye")
            m.capsule(C + R @ V(0.17, 0.0, 0.03 * z), C + R @ V(0.165, 0.07, 0.11 * z), 0.018, None, "eye")
        else:
            m.ellipsoid(C + R @ V(0.175, 0.04, 0.075 * z), (0.025, 0.045, 0.04), "eye", R=R)
            m.sphere(C + R @ V(0.198, 0.055, 0.065 * z), 0.013, "white")
    for q in range(-2, 3):
        m.capsule(C + R @ V(0.172 - 0.006 * q * q, -0.095, 0.035 * q), C + R @ V(0.172 - 0.006 * q * q, -0.055, 0.035 * q), 0.009, None, "eye")
    if not col and kind != "baker":
        for q, ca, sa in ring(7):
            m.capsule(C + R @ V(0, 0.16, 0), C + R @ V(0.1 * ca, 0.29, 0.1 * sa), 0.026, 0.008, "c")
    if kind == "flag":
        F = P(0.05 * a, 0.78, 0.46)
        m.capsule(F + R @ V(0, -0.2, 0), F + R @ V(0, 0.75, 0), 0.02, None, "b")
        for q in range(6):
            y = 0.6
            m.box(F + R @ V(-0.04 - 0.055 * q, y + 0.02 * math.sin(q + TAU * s.t), 0.012 * math.sin(q * 1.3 + TAU * s.t)), (0.034, 0.17, 0.016), "glow", R=R, r=0.006)
    if kind == "shield":
        F = P(0.33, 0.62, 0)
        m.ellipsoid(F, (0.05, 0.36, 0.33), "metal", R=R)
        m.ellipsoid(F + R @ V(0.045, 0, 0), (0.05, 0.1, 0.1), "gold", R=R)
        m.torus(F, 0.34, 0.03, "gold", axis=R @ V(1, 0, 0))
    if kind == "big":                                                     # it is carrying a mattress, nobody has asked why
        F = P(0.36, 0.72, 0)
        m.box(F, (0.09, 0.42, 0.4), "white", R=R, r=0.07)
        for y in (-0.22, 0.0, 0.22):
            m.box(F + R @ V(0.012, y, 0), (0.088, 0.045, 0.405), "glow", R=R, r=0.03)
    if kind == "spike":
        for y in (0.45, 0.62, 0.79):
            for q, ca, sa in ring(8, y * 2):
                m.cyl(P(0.17 * ca, y, 0.2 * sa), P(0.35 * ca, y + 0.03, 0.38 * sa), 0.045, "metal", r2=0.004)
    if kind == "baker":
        m.cyl(C + R @ V(0, 0.13, 0), C + R @ V(0, 0.28, 0), 0.15, "white", r2=0.17)
        for q, ca, sa in ring(6):
            m.sphere(C + R @ V(0.09 * ca, 0.33, 0.09 * sa), 0.1, "white")
        m.box(P(0.2, 0.55, 0), (0.02, 0.2, 0.15), "white", R=R, r=0.01)
        m.ellipsoid(P(0.05, 0.86, 0.46), (0.17, 0.05, 0.06), "c", R=R)       # a loaf
        m.capsule(C + R @ V(0.18, -0.03, 0), C + R @ V(0.17, -0.045, -0.1), 0.025, 0.01, "b")
        m.capsule(C + R @ V(0.18, -0.03, 0), C + R @ V(0.17, -0.045, 0.1), 0.025, 0.01, "b")
    if col:
        m.ellipsoid(C + R @ V(0, 0.15, 0), (0.24, 0.045, 0.24), "metal", R=R)
        m.ellipsoid(C + R @ V(-0.01, 0.24, 0), (0.17, 0.13, 0.17), "metal", R=R)
        m.torus(C + R @ V(0, 0.17, 0), 0.175, 0.022, "gold", axis=R @ V(0, 1, 0))
        m.sphere(C + R @ V(0.16, 0.24, 0), 0.04, "gold")
        for q in range(5):
            m.ellipsoid(C + R @ V(-0.05 - 0.05 * q, 0.36 + 0.05 * math.sin(q * 0.8), 0.0), (0.06, 0.07, 0.05), "glow")
        for z in (-1, 1):                                                 # epaulettes, and a moustache like a broom
            m.ellipsoid(P(0, 0.87, 0.2 * z), (0.11, 0.035, 0.09), "gold", R=R)
            for q in range(4):
                m.capsule(P(-0.06 + 0.04 * q, 0.86, 0.26 * z), P(-0.07 + 0.045 * q, 0.78, 0.29 * z), 0.014, None, "gold")
            m.capsule(C + R @ V(0.19, -0.03, 0.01 * z), C + R @ V(0.15, 0.0, 0.17 * z), 0.045, 0.012, "c")
        for q in range(3):
            m.sphere(P(0.21, 0.73 - 0.07 * q, -0.1), 0.028, "gold")
            m.box(P(0.2, 0.78 - 0.07 * q, -0.1), (0.012, 0.03, 0.02), "glow", R=R, r=0.004)
    return m


def base_rot(a):
    """Backwards or forwards, about the foot."""
    c, q = math.cos(a), math.sin(a)
    return np.array([[c, -q, 0.0], [q, c, 0.0], [0.0, 0.0, 1.0]])


SACK, POLE, HAY = (75, (0.42, 0.9), 0.06), (50, (0.24, 0.62), 0.08), (92, (0.52, 0.96), 0.13)
k = lambda kind: (lambda s: dummy(s, kind))
NEW = {
    "strawman": sp(k(""), SACK, POLE, HAY, glow=20),
    "strawflag": sp(k("flag"), SACK, POLE, HAY, glow=22),
    "strawshield": sp(k("shield"), (235, (0.34, 0.8), 0.06), POLE, HAY, glow=20),
    "strawspike": sp(k("spike"), (15, (0.34, 0.76), 0.13), POLE, HAY, glow=20, metal=30, mlight=(0.3, 0.92)),
    "strawbaker": sp(k("baker"), (55, (0.5, 0.95), 0.07), (45, (0.28, 0.66), 0.1), (68, (0.46, 0.88), 0.13), glow=20),
    "strawbig": sp(k("big"), (140, (0.38, 0.82), 0.07), POLE, HAY, glow=245, k=1.2),
    "colonel": sp(k("colonel"), (72, (0.4, 0.88), 0.07), POLE, HAY, glow=22, k=1.35, metal=265, mlight=(0.2, 0.62)),
}
M.SPECIES.update(NEW)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*NEW])
