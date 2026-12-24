"""Presents Under the Ground: five rooms built for a child, so everything in them is built for somebody bigger. Walls in five kinds of paper,
doors, blocks, lamps, mirrors, saws, and boards that come and go. Registers into props.P after cheeseprops.py. `python vaultprops.py sheet [names]` writes a contact sheet."""
import sys

from cheeseprops import *
from cheeseprops import base, L, KModel, rot, V, math, np, F, Q, bx, face, f32, TAU, rng, ruled, planks

U = V(0, 1, 0)
SETS = {  # paper, stripe, skirting, trim
    1: ("navy", "upper", "wood", "gold"),
    2: ("cream", "lower", "wood", "gold"),
    3: ("plum2", "rose", "wood_l", "gold"),
    4: ("teal2", "teal2_l", "stone", "brass"),
    5: ("plank", "straw", "wood", "wood_l"),
}
HI = 0.86


def axes(a, n):
    """A frame whose first axis is `a`, whose second is up, and whose third is `n`."""
    return np.stack([a, U, n], 1).astype(f32)


def sides(m, f):
    """The same thing on the two sides that one can see."""
    for ax in ("x", "z"):
        p, q = face(ax, 0.5)
        f(p, q)


def paper(m, t, h=HI):
    a, b, sk, tr = SETS[t]
    m.box((0, h, 0), (0.5, h, 0.5), a, r=0.0)

    def one(p, q):
        if t == 1:
            for i in range(3):
                m.box(p(-0.34 + 0.34 * i, h + 0.08), q(0.035, h - 0.2, 0.006), b, r=0.0)
            for i, (u, y) in enumerate(((-0.17, 1.2), (0.17, 0.92), (-0.17, 0.62), (0.17, 1.42))):
                if y < 2 * h - 0.15:
                    m.sphere(p(u, y), 0.032, "gold" if i % 2 else "chalk")
        elif t == 2:
            for i in range(3):
                m.box(p(-0.34 + 0.34 * i, h + 0.06), q(0.085, h - 0.14, 0.008), b, r=0.0)
        elif t == 3:
            m.box(p(0, h + 0.06), q(0.36, h - 0.3, 0.012), "plum2_l", r=0.0)
            m.box(p(0, h + 0.06), q(0.32, h - 0.34, 0.018), "plum2", r=0.0)
            m.sphere(p(0, h + 0.06, 0.01), 0.06, "gold")
        elif t == 4:
            for i in range(2):
                for j in range(int(h / 0.22)):
                    m.box(p(-0.25 + 0.5 * i, 0.4 + 0.46 * j), q(0.225, 0.205, 0.01), "teal2_l" if (i + j) % 2 else "teal2", r=0.02)
        else:
            for i in range(4):
                m.box(p(-0.375 + 0.25 * i, h + 0.05), q(0.105, h - 0.1, 0.012), "plank" if i % 2 else "straw", r=0.0)
                m.sphere(p(-0.375 + 0.25 * i, 2 * h - 0.2, 0.012), 0.018, "dark")
        m.box(p(0, 0.12), q(0.5, 0.12, 0.035), sk, r=0.012)
        m.box(p(0, 0.25), q(0.5, 0.02, 0.045), tr, r=0.006)
    sides(m, one)
    m.box((0, 2 * h + 0.035, 0), (0.525, 0.04, 0.525), tr if t != 5 else "wood", r=0.012)
    m.box((0, 2 * h + 0.07, 0), (0.44, 0.02, 0.44), "dark", r=0.0)
    return m


def wall(t, v=0):
    m = paper(KModel(), t)

    def one(p, q):
        if v == 1:
            if t == 1:                                            # a window with a moon in it. There is nothing behind it
                m.box(p(0, 1.05), q(0.27, 0.33, 0.04), "wood", r=0.012)
                m.box(p(0, 1.05), q(0.22, 0.28, 0.046), "night2" if "night2" in base.MATS else "dark", r=0.0)
                m.sphere(p(0.06, 1.13, 0.01), 0.1, "gold")
                m.box(p(0, 1.05), q(0.016, 0.28, 0.056), "wood", r=0.0)
                m.box(p(0, 1.05), q(0.22, 0.016, 0.056), "wood", r=0.0)
            elif t == 2:                                          # a poster
                m.box(p(0, 1.0), q(0.29, 0.39, 0.03), "gold", r=0.01)
                m.box(p(0, 1.0), q(0.25, 0.35, 0.036), "sunny", r=0.0)
                m.sphere(p(0, 1.13, 0.0), 0.1, "crumb")
                for s in (-1, 1):
                    m.capsule(p(0, 1.09, 0.09), p(0.13 * s, 1.15, 0.06), 0.03, 0.008, "dark")
                    m.capsule(p(0.06 * s, 0.86, 0.03), p(0.17 * s, 1.0, 0.04), 0.045, None, "lower")
                m.capsule(p(-0.2, 1.26, 0.05), p(0.2, 1.26, 0.05), 0.02, None, "dark")
                for s in (-1, 1):
                    m.sphere(p(0.19 * s, 1.26, 0.05), 0.055, "dark")
            elif t == 3:                                          # an oval glass
                m.ellipsoid(p(0, 1.0), q(0.27, 0.42, 0.05), "gold")
                m.ellipsoid(p(0, 1.0, 0.022), q(0.21, 0.35, 0.045), "cyan")
                m.ellipsoid(p(-0.07, 1.13, 0.05), q(0.04, 0.12, 0.03), "chalk")
            elif t == 4:                                          # a clock. It is a quarter to
                n = p(0, 0, 1) - p(0, 0, 0)
                m.cyl(p(0, 1.05), p(0, 1.05) + n * 0.06, 0.31, "brass")
                m.cyl(p(0, 1.05), p(0, 1.05) + n * 0.075, 0.25, "chalk")
                m.capsule(p(0, 1.05, 0.08), p(-0.19, 1.05, 0.08), 0.022, None, "dark")
                m.capsule(p(0, 1.05, 0.08), p(0.09, 1.17, 0.08), 0.026, None, "dark")
                for i in range(4):
                    m.sphere(p(math.cos(i * TAU / 4) * 0.2, 1.05 + math.sin(i * TAU / 4) * 0.2, 0.075), 0.02, "lower")
            else:                                                 # a drawing of what it was going to be
                m.box(p(0, 1.0), q(0.32, 0.26, 0.02), "upper", R=None, r=0.0)
                for u, y, w, k in ((-0.08, 1.07, 0.1, 0.008), (-0.08, 0.97, 0.1, 0.008), (0.14, 1.02, 0.008, 0.14), (0.05, 0.86, 0.2, 0.008)):
                    m.box(p(u, y), q(w, k, 0.028), "chalk", r=0.0)
                m.sphere(p(0.3, 1.23, 0.02), 0.03, "lower")
        elif v == 2:
            if t == 1:                                            # a coat hook, as high as a church
                m.box(p(0, 1.3), q(0.3, 0.06, 0.05), "wood", r=0.02)
                for u in (-0.17, 0.17):
                    m.capsule(p(u, 1.28, 0.04), p(u, 1.16, 0.17), 0.03, None, "brass")
                    m.sphere(p(u, 1.2, 0.2), 0.045, "brass")
            elif t == 2:
                for i in range(4):
                    m.box(p(-0.36 + 0.24 * i, 1.42), q(0.1, 0.14, 0.03), ("upper", "gold", "lower", "gold")[i], r=0.03)
            elif t == 3:                                          # a mask that has been hung up for the night
                m.ellipsoid(p(0, 1.05), q(0.2, 0.27, 0.09), "chalk")
                for s in (-1, 1):
                    m.ellipsoid(p(0.08 * s, 1.1, 0.08), q(0.045, 0.03, 0.02), "dark")
                m.capsule(p(-0.07, 0.95, 0.075), p(0.07, 0.95, 0.075), 0.018, None, "lower")
            elif t == 4:
                n = p(0, 0, 1) - p(0, 0, 0)
                for u, y, r in ((-0.1, 0.85, 0.22), (0.2, 1.2, 0.15)):
                    m.cyl(p(u, y), p(u, y) + n * 0.06, r, "brass")
                    m.cyl(p(u, y), p(u, y) + n * 0.075, r * 0.35, "dark")
                    for i in range(8):
                        a = i / 8 * TAU
                        m.sphere(p(u + math.cos(a) * r, y + math.sin(a) * r, 0.03), 0.04, "brass")
            else:                                                 # a coat on a nail
                m.sphere(p(0, 1.45, 0.03), 0.03, "metal")
                m.ellipsoid(p(0, 1.0, 0.04), q(0.2, 0.42, 0.08), "hide" if "hide" in base.MATS else "wood")
                for s in (-1, 1):
                    m.capsule(p(0.13 * s, 1.3, 0.04), p(0.23 * s, 0.86, 0.06), 0.06, 0.05, "hide" if "hide" in base.MATS else "wood")
    if v:
        sides(m, one)
    return m


def low(t):
    m = paper(KModel(), t, 0.2)
    return m


def mid(t):
    return paper(KModel(), t, 0.42)


# ---------------------------------------------------------------- doors
def door(side, kind):
    """North and west doors stand in the tall wall and look at you. South and east ones are low, or they would be in the way."""
    m = KModel()
    back = side in "nw"
    ax = "z" if side in "ns" else "x"
    A = V(1, 0, 0) if ax == "z" else V(0, 0, 1)
    N = V(0, 0, 1) if ax == "z" else V(1, 0, 0)
    P = lambda a, y, o=0.0: A * a + U * y + N * o
    B = lambda a, h, d: tuple(np.abs(A) * a + U * h + np.abs(N) * d)
    h = 1.55 if back else 0.5
    col = {"open": "wood", "key": "wood", "big": "dark", "shut": "metal"}[kind]
    for s in (-1, 1):
        m.box(P(0.43 * s, h / 2), B(0.09, h / 2, 0.2 if back else 0.14), "stone_l", r=0.02)
        m.sphere(P(0.43 * s, h + 0.06), 0.1, "gold" if kind == "big" else "brass")
    if back:
        m.box(P(0, h + 0.02), B(0.5, 0.09, 0.2), "stone_l", r=0.03)
        m.box(P(0, 0.72, -0.18), B(0.36, 0.72, 0.02), "dark", r=0.0)
    if kind == "open":
        if back:                                                   # light comes out of it
            m.box(P(0, 0.62, -0.15), B(0.3, 0.6, 0.02), "amber", r=0.1)
        m.box(P(0, 0.03), B(0.34, 0.03, 0.3), "rose", r=0.01)
        return m
    y = h * 0.47
    z = 0.02 if back else 0.0
    m.box(P(0, y, z), B(0.35, y, 0.05), col, r=0.02)
    if kind == "shut":                                             # bars that go down into the floor
        for i in range(5):
            m.capsule(P(-0.26 + 0.13 * i, 0.04, z + 0.06), P(-0.26 + 0.13 * i, h * 0.93, z + 0.06), 0.03, None, "steel" if "steel" in base.MATS else "metal")
        for k in ((0.35, 0.72) if back else (0.6,)):
            m.box(P(0, h * k, z + 0.07), B(0.34, 0.035, 0.03), "lower", r=0.01)
    else:
        for k in ((0.22, 0.75) if back else (0.72,)):
            m.box(P(0, h * k, z + 0.05), B(0.35, 0.04, 0.02), "gold" if kind == "big" else "brass", r=0.01)
        c = P(0.0, h * 0.5, z + 0.07)
        r = 0.17 if kind == "big" else 0.11
        m.box(c, B(r * 0.9, r, 0.05), "gold", r=0.03)
        if kind == "big":                                          # it has got a face. It is smiling
            for s in (-1, 1):
                m.sphere(c + A * 0.06 * s + U * 0.06 + N * 0.05, 0.024, "dark")
            for i in range(5):
                a = (i - 2) / 2 * 1.0
                m.sphere(c + A * math.sin(a) * 0.09 - U * (0.0 + math.cos(a) * 0.075) + N * 0.05, 0.02, "dark")
        else:
            m.sphere(c + U * 0.025 + N * 0.045, 0.035, "dark")
            m.capsule(c + N * 0.055, c - U * 0.06 + N * 0.055, 0.016, None, "dark")
    return m


# ---------------------------------------------------------------- things that one pushes, pulls, lights and turns
def block():
    """A building block. There is a letter on it, and it is always O."""
    m = KModel()
    m.box((0, 0.42, 0), (0.42, 0.42, 0.42), "straw", r=0.05)

    def one(p, q):
        for s in (-1, 1):
            m.box(p(0, 0.42 + 0.36 * s, -0.075), q(0.41, 0.05, 0.02), "lower", r=0.01)
            m.box(p(0.36 * s, 0.42, -0.075), q(0.05, 0.41, 0.02), "lower", r=0.01)
        n = p(0, 0, 1) - p(0, 0, 0)
        m.torus(p(0, 0.42, -0.075), 0.17, 0.045, "upper", axis=tuple(n))
    sides(m, one)
    m.torus((0, 0.845, 0), 0.17, 0.04, "moss")
    return m


def tin():
    m = KModel()
    m.box((0, 0.42, 0), (0.42, 0.42, 0.42), "metal", r=0.04)

    def one(p, q):
        for a in (-1, 1):
            for b in (-1, 1):
                m.sphere(p(0.32 * a, 0.42 + 0.32 * b, -0.07), 0.045, "brass")
        m.box(p(0, 0.42, -0.075), q(0.24, 0.05, 0.02), "lower", r=0.01)
        m.box(p(0, 0.42, -0.075), q(0.05, 0.24, 0.02), "lower", r=0.01)
    sides(m, one)
    m.box((0, 0.85, 0), (0.3, 0.02, 0.3), "metal_l" if "metal_l" in base.MATS else "metal", r=0.01)
    m.torus((0, 0.93, 0), 0.12, 0.035, "brass", axis=(1, 0, 1))
    return m


def ring_():
    m = KModel()
    m.box((0, 0.1, 0), (0.34, 0.1, 0.34), "stone", r=0.04)
    m.cyl((0, 0.18, 0), (0, 0.72, 0), 0.15, "stone_l", r2=0.12)
    m.sphere((0, 0.8, 0), 0.15, "brass")
    m.torus((0, 1.02, 0), 0.23, 0.055, "lower", axis=(1, 0, 1))
    for a in (0, 2.1, 4.2):
        d = (V(1, 0, -1) * math.cos(a) / 1.414 + U * math.sin(a)) * 0.23
        m.sphere(V(0, 1.02, 0) + d, 0.07, "metal")
    return m


def lamp(on=0):
    """A night lamp on a leg. It is as tall as you are."""
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.08, 0), 0.25, "wood", r2=0.2)
    m.capsule((0, 0.08, 0), (0, 0.62, 0), 0.055, 0.045, "wood")
    m.sphere((0, 0.36, 0), 0.085, "brass")
    m.cyl((0, 0.6, 0), (0, 0.66, 0), 0.16, "brass")
    if on:
        m.ellipsoid((0, 0.86, 0), (0.17, 0.2, 0.17), "amber")
        m.ellipsoid((0, 0.88, 0), (0.09, 0.13, 0.09), "gold_l" if "gold_l" in base.MATS else "gold")
    else:
        m.ellipsoid((0, 0.86, 0), (0.17, 0.2, 0.17), "slate")
        m.capsule((0, 0.7, 0), (0, 0.8, 0), 0.015, None, "chalk")
    for i in range(4):
        a = i * TAU / 4 + 0.4
        m.capsule((math.cos(a) * 0.17, 0.66, math.sin(a) * 0.17), (math.cos(a) * 0.12, 1.06, math.sin(a) * 0.12), 0.018, None, "brass")
    m.cyl((0, 1.04, 0), (0, 1.16, 0), 0.17, "brass", r2=0.05)
    m.sphere((0, 1.2, 0), 0.04, "brass")
    return m


CLOCK = ((12, 0), (9, 0), (8, 0), (6, 0))


def clock(i=0):
    m = KModel()
    m.box(Q(0, 0.12), (0.26, 0.12, 0.26), "wood", r=0.04)
    m.cyl(Q(0, 0.7, -0.12), Q(0, 0.7, 0.1), 0.43, "brass")
    m.cyl(Q(0, 0.7, 0.05), Q(0, 0.7, 0.13), 0.36, "chalk")
    for h in range(12):
        a = -h / 12 * TAU
        m.sphere(Q(math.sin(a) * 0.3, 0.7 + math.cos(a) * 0.3, 0.13), 0.034 if h % 3 == 0 else 0.018, "lower" if h % 3 == 0 else "dark")
    m.capsule(Q(0, 0.7, 0.15), Q(0, 0.95, 0.15), 0.024, None, "dark")
    a = -CLOCK[i][0] / 12 * TAU
    m.capsule(Q(0, 0.7, 0.17), Q(math.sin(a) * 0.17, 0.7 + math.cos(a) * 0.17, 0.17), 0.04, 0.03, "lower")
    for s in (-1, 1):
        m.sphere(Q(0.24 * s, 1.14), 0.13, "brass")
    m.sphere(Q(0, 1.2), 0.05, "metal")
    return m


def lever(on=0):
    m = KModel()
    m.box((0, 0.1, 0), (0.3, 0.1, 0.3), "stone", r=0.04)
    m.box((0, 0.21, 0), (0.2, 0.03, 0.2), "brass", r=0.01)
    s = 1 if on else -1
    m.capsule(Q(0, 0.2), Q(0.34 * s, 0.82), 0.045, 0.04, "metal")
    m.sphere(Q(0.36 * s, 0.86), 0.11, "moss" if on else "lower")
    return m


def axle(on=0):
    m = KModel()
    m.box((0, 0.14, 0), (0.32, 0.14, 0.32), "wood", r=0.03)
    m.box(Q(0, 0.6, -0.1), (0.12, 0.5, 0.12), "wood_l", r=0.02)
    m.cyl(Q(0, 0.82, -0.05), Q(0, 0.82, 0.2), 0.055, "metal")
    if on:
        m.cyl(Q(0, 0.82, 0.06), Q(0, 0.82, 0.14), 0.32, "straw")
        for i in range(8):
            a = i / 8 * TAU
            m.box(Q(math.cos(a) * 0.35, 0.82 + math.sin(a) * 0.35, 0.1), (0.055, 0.055, 0.055), "straw", r=0.01)
        m.cyl(Q(0, 0.82, 0.14), Q(0, 0.82, 0.17), 0.1, "lower")
    return m


def switch(k=0):
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.16, 0), 0.32, "stone", r2=0.27)
    m.cyl((0, 0.16, 0), (0, 0.24, 0), 0.2, "brass")
    m.sphere((0, 0.52, 0), 0.27, "upper" if k else "lower")
    m.sphere(Q(-0.08, 0.62, 0.2), 0.05, "chalk")
    m.torus((0, 0.3, 0), 0.22, 0.03, "brass")
    return m


def bars(c, up):
    m = KModel()
    mat = "lower" if c == "r" else "upper"
    if not up:
        for x in (-0.25, 0, 0.25):
            for z in (-0.25, 0, 0.25):
                m.cyl((x, 0.005, z), (x, 0.03, z), 0.075, mat)
        return m
    for x in (-0.25, 0, 0.25):
        for z in (-0.25, 0, 0.25):
            m.capsule((x, 0, z), (x, 0.56, z), 0.07, 0.065, mat)
            m.sphere((x, 0.6, z), 0.08, "chalk")
    return m


def sun(d=1):
    """The light comes out on one side."""
    m = KModel()
    a = (V(1, 0, 0), V(0, 0, 1), V(-1, 0, 0), V(0, 0, -1))[d - 1]
    m.box((0, 0.12, 0), (0.36, 0.12, 0.36), "stone", r=0.04)
    m.cyl((0, 0.24, 0), (0, 0.78, 0), 0.26, "brass")
    m.cyl((0, 0.78, 0), (0, 0.98, 0), 0.3, "lower", r2=0.08)
    m.sphere((0, 1.03, 0), 0.06, "gold")
    m.cyl(V(0, 0.5, 0) + a * 0.18, V(0, 0.5, 0) + a * 0.42, 0.13, "gold", r2=0.2)
    m.cyl(V(0, 0.5, 0) + a * 0.36, V(0, 0.5, 0) + a * 0.44, 0.17, "amber")
    return m


def eye(on=0):
    """It wants the light. It has got its mouth open for it."""
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.14, 0), 0.32, "stone", r2=0.28)
    m.capsule((0, 0.14, 0), (0, 0.34, 0), 0.08, None, "moss")
    n = 9
    for i in range(n):
        a = i / n * TAU
        r = 0.31 if on else 0.18
        y = 0.62 if on else 0.72
        m.ellipsoid((math.cos(a) * r, y, math.sin(a) * r), (0.13, 0.05 if on else 0.13, 0.13), "gold" if on else "plum2", k=0.02)
    m.ellipsoid((0, 0.62, 0), (0.18, 0.13, 0.18), "amber" if on else "plum2")
    if on:
        for s in (-1, 1):
            m.sphere(Q(0.07 * s, 0.68, 0.15), 0.028, "dark")
        m.capsule(Q(-0.05, 0.6, 0.18), Q(0.05, 0.6, 0.18), 0.014, None, "dark")
    return m


def glass(lean=1, fixed=0, hand=0):
    """A mirror. The line on the turntable shows which way it stands."""
    m = KModel()
    a = V(1, 0, -1 if lean else 1) / 1.414
    n = V(1, 0, 1 if lean else -1) / 1.414
    R = axes(a, n)
    fr = "rose" if hand else "metal" if fixed else "gold"
    if hand:
        m.cyl((0, 0, 0), (0, 0.05, 0), 0.3, "plum2")
    else:
        m.cyl((0, 0, 0), (0, 0.12, 0), 0.4, "stone" if fixed else "wood")
        m.cyl((0, 0.12, 0), (0, 0.15, 0), 0.36, "dark" if fixed else "brass")
    m.box((0, 0.16 if not hand else 0.06, 0), (0.37, 0.02, 0.07), "cyan", R=R, r=0.01)
    y = 0.62 if not hand else 0.56
    if hand:
        m.capsule((0, 0.05, 0), (0, 0.3, 0), 0.055, 0.045, fr)
        for s in range(-3, 4):
            w = math.sqrt(1 - (s / 3.6) ** 2)
            m.box(U * (y + s * 0.085) + a * 0, (0.3 * w, 0.045, 0.055), fr, R=R, r=0.01)
            m.box(U * (y + s * 0.075), (0.235 * w, 0.04, 0.068), "cyan", R=R, r=0.0)
    else:
        m.box(U * y, (0.4, 0.42, 0.075), fr, R=R, r=0.02)
        m.box(U * y, (0.33, 0.35, 0.09), "cyan", R=R, r=0.0)
        for s in (-1, 1):
            m.box(U * (y + 0.05) + a * 0.12 * s + n * 0.0, (0.03, 0.2, 0.094), "chalk", R=R, r=0.0)
            m.sphere(U * (y + 0.44) + a * 0.38 * s, 0.06, fr)
        if fixed:
            m.sphere(U * (y + 0.47), 0.08, "metal")
    return m


def gift(open_=0):
    m = KModel()
    h = 0.27
    m.box((0, h, 0), (0.36, h, 0.36), "lower", r=0.02)
    sides(m, lambda p, q: m.box(p(0, h, -0.135), q(0.07, h, 0.01), "gold", r=0.0))
    if open_:
        m.box((0, 2 * h, 0), (0.31, 0.012, 0.31), "dark", r=0.0)
        m.box(Q(-0.5, 0.3, -0.05), (0.4, 0.05, 0.4), "lower", R=rot(roll=1.1, yaw=0.5), r=0.02)
        for i in range(4):
            m.capsule(Q(-0.2 + 0.13 * i, 0.55, 0.1), Q(-0.24 + 0.17 * i, 0.72, 0.16), 0.03, 0.01, "chalk")
        return m
    m.box((0, 2 * h + 0.05, 0), (0.4, 0.07, 0.4), "lower", r=0.02)
    m.box((0, 2 * h + 0.055, 0), (0.41, 0.071, 0.075), "gold", r=0.0)
    m.box((0, 2 * h + 0.055, 0), (0.075, 0.071, 0.41), "gold", r=0.0)
    for s in (-1, 1):
        m.torus(Q(0.13 * s, 0.76), 0.1, 0.04, "gold", axis=tuple(Q(0.25 * s, 0.2, 1)))
    m.sphere(Q(0, 0.7), 0.06, "gold")
    return m


def last(open_=0):
    """The big one. Somebody has used a whole roll of ribbon."""
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.1, 0), 0.72, "wood", r2=0.66)
    h = 0.42
    m.box((0, 0.1 + h, 0), (0.52, h, 0.52), "teal2", r=0.02)
    sides(m, lambda p, q: (m.box(p(0, 0.1 + h, 0.025), q(0.1, h, 0.01), "gold", r=0.0), [m.sphere(p(u, y, 0.02), 0.045, "chalk") for u, y in ((-0.32, 0.3), (0.32, 0.42), (-0.28, 0.66), (0.3, 0.76))]))
    y = 0.1 + 2 * h
    if open_:
        m.box((0, y, 0), (0.47, 0.012, 0.47), "amber", r=0.0)
        for i in range(7):
            a = i * TAU / 7
            m.capsule((math.cos(a) * 0.3, y, math.sin(a) * 0.3), (math.cos(a) * 0.5, y + 0.3, math.sin(a) * 0.5), 0.05, 0.015, "gold" if i % 2 else "chalk")
        return m
    m.box((0, y + 0.07, 0), (0.57, 0.09, 0.57), "teal2", r=0.02)
    m.box((0, y + 0.075, 0), (0.58, 0.092, 0.1), "gold", r=0.0)
    m.box((0, y + 0.075, 0), (0.1, 0.092, 0.58), "gold", r=0.0)
    for s in (-1, 1):
        m.torus(Q(0.2 * s, y + 0.27), 0.15, 0.06, "gold", axis=tuple(Q(0.25 * s, 0.2, 1)))
        m.capsule(Q(0.05 * s, y + 0.18, 0.1), Q(0.3 * s, y + 0.1, 0.36), 0.05, 0.03, "gold")
    m.sphere(Q(0, y + 0.2, 0.05), 0.09, "gold")
    return m


def note():
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.06, 0), 0.2, "wood")
    m.capsule((0, 0, 0), (0, 0.6, 0), 0.04, None, "wood")
    m.box(Q(0, 0.82, 0.03), (0.3, 0.24, 0.02), "chalk", R=axes(Q(1, 0) - Q(0, 0), Q(0, 0, 1) - Q(0, 0)), r=0.01)
    for i in range(4):
        m.capsule(Q(0.2, 0.95 - 0.08 * i, 0.06), Q((-0.2, -0.14, -0.2, -0.02)[i], 0.95 - 0.08 * i, 0.06), 0.012, None, "upper")
    m.sphere(Q(0, 1.05, 0.05), 0.04, "lower")
    return m


def mirror():
    """A looking glass on feet, for somebody twice as tall."""
    m = KModel()
    for s in (-1, 1):
        m.capsule(Q(0.4 * s, 0.05, 0.12), Q(0.4 * s, 0.05, -0.16), 0.05, None, "wood")
        m.capsule(Q(0.4 * s, 0.05, -0.04), Q(0.4 * s, 1.5, -0.04), 0.045, None, "wood")
        m.sphere(Q(0.4 * s, 1.56, -0.04), 0.075, "gold")
    R = axes(Q(1, 0) - Q(0, 0), Q(0, 0, 1) - Q(0, 0))
    m.box(Q(0, 0.88, -0.06), (0.34, 0.66, 0.04), "gold", R=R, r=0.03)
    m.box(Q(0, 0.88, -0.05), (0.28, 0.6, 0.045), "cyan", R=R, r=0.0)
    for x, y, h in ((-0.12, 1.12, 0.22), (-0.03, 1.2, 0.12)):
        m.box(Q(x, y, -0.045), (0.025, h, 0.045), "chalk", R=R, r=0.0)
    return m


def saw():
    m = KModel()
    c = V(0, 0.34, 0)
    ax = Q(0, 0, 1) - Q(0, 0)
    m.cyl(c - ax * 0.03, c + ax * 0.03, 0.33, "metal")
    for i in range(12):
        a = i / 12 * TAU
        p = Q(math.cos(a) * 0.33, 0.34 + math.sin(a) * 0.33)
        q = Q(math.cos(a + 0.2) * 0.46, 0.34 + math.sin(a + 0.2) * 0.46)
        m.capsule(p, q, 0.07, 0.01, "metal")
    m.cyl(c - ax * 0.07, c + ax * 0.07, 0.13, "lower")
    m.sphere(c + ax * 0.08, 0.05, "gold")
    return m


# ---------------------------------------------------------------- flat things
def plate(on=0):
    m = KModel()
    m.box((0, 0.015, 0), (0.44, 0.02, 0.44), "stone", r=0.01)
    y = 0.035 if on else 0.075
    m.box((0, y, 0), (0.36, 0.03, 0.36), "moss" if on else "gold", r=0.02)
    m.torus((0, y + 0.03, 0), 0.17, 0.025, "chalk" if on else "lower")
    return m


def board(k=1):
    m = KModel()
    if k == 0:                                                     # only the pegs that it hangs on
        for x in (-0.42, 0.42):
            for z in (-0.42, 0.42):
                m.sphere((x, 0, z), 0.045, "brass")
        return m
    for i in range(4):
        dx = 0.04 * ((-1) ** i) if k == 2 else 0
        m.box((dx, 0.0, -0.36 + 0.24 * i), (0.47, 0.04, 0.105), ("lower" if k == 2 else "straw") if i % 2 else ("straw" if k == 2 else "plank"), r=0.015)
    return m


def shy(on=0):
    """There after all."""
    m = KModel()
    if not on:
        m.sphere((0, 0, 0), 0.02, "navy")
        return m
    for i in range(4):
        m.box((0, 0, -0.36 + 0.24 * i), (0.46, 0.03, 0.1), "gold" if i % 2 else "amber", r=0.02)
    return m


def sunk(t=0):
    m = KModel()
    m.box((0, -0.03, 0), (0.47, 0.05, 0.47), "metal" if t else "straw", r=0.03)
    m.torus((0, 0.02, 0), 0.2, 0.03, "lower" if t else "moss")
    return m


# ---------------------------------------------------------------- furniture, seen from below
def thing(t, v):
    m = KModel()
    if t == 1 and v == 1:                                          # a boot. It is as high as a house
        m.ellipsoid(Q(0.12, 0.2, 0.05), (0.36, 0.2, 0.3), "wood", k=0.05)
        m.cyl((0, 0.2, 0), (0, 0.95, 0), 0.27, "wood", r2=0.31)
        m.torus((0, 0.95, 0), 0.29, 0.05, "wood_l")
        for i in range(4):
            m.capsule(Q(-0.1, 0.42 + 0.14 * i, 0.27), Q(0.12, 0.47 + 0.14 * i, 0.27), 0.022, None, "gold")
        m.box((0, 0.03, 0), (0.33, 0.04, 0.33), "dark", r=0.02)
    elif t == 1:                                                   # a heap of coats, with an umbrella in it
        for i, (x, y, z, c) in enumerate(((0, 0.2, 0, "navy"), (0.16, 0.36, 0.05, "plum2"), (-0.14, 0.42, -0.05, "wood"), (0.02, 0.6, 0, "upper"))):
            m.ellipsoid((x, y, z), (0.36 - 0.04 * i, 0.19, 0.34 - 0.04 * i), c, k=0.05)
        m.capsule(Q(-0.2, 0.4), Q(0.3, 1.25), 0.04, None, "dark")
        m.torus(Q(0.36, 1.27), 0.09, 0.035, "wood_l", axis=tuple(Q(0, 0, 1) - Q(0, 0)))
    elif t == 2 and v == 1:                                        # two hundred kilos
        for s in (-1, 1):
            m.sphere(Q(0.4 * s, 0.3), 0.3, "dark")
            m.box(Q(0.4 * s, 0.32, 0.27), (0.1, 0.1, 0.03), "chalk", R=axes(Q(1, 0) - Q(0, 0), Q(0, 0, 1) - Q(0, 0)), r=0.02)
        m.capsule(Q(-0.3, 0.3), Q(0.3, 0.3), 0.06, None, "metal")
    elif t == 2:                                                   # a drum to stand on
        m.cyl((0, 0, 0), (0, 0.6, 0), 0.42, "upper", r2=0.36)
        for i in range(8):
            a = i / 8 * TAU
            m.sphere((math.cos(a) * 0.4, 0.3, math.sin(a) * 0.4), 0.07, "gold")
        m.torus((0, 0.58, 0), 0.36, 0.045, "lower")
        m.torus((0, 0.05, 0), 0.42, 0.045, "lower")
        m.cyl((0, 0.58, 0), (0, 0.62, 0), 0.33, "chalk")
    elif t == 3 and v == 1:                                        # a powder box
        m.cyl((0, 0, 0), (0, 0.4, 0), 0.4, "rose")
        m.torus((0, 0.4, 0), 0.4, 0.045, "gold")
        m.ellipsoid((0, 0.5, 0), (0.33, 0.22, 0.33), "chalk", k=0.05)
        m.sphere((0, 0.74, 0), 0.08, "gold")
    elif t == 3:                                                   # a lipstick, and a comb
        m.cyl((-0.1, 0, 0), (-0.1, 0.5, 0), 0.2, "gold")
        m.cyl((-0.1, 0.5, 0), (-0.1, 0.72, 0), 0.15, "metal")
        m.capsule((-0.1, 0.72, 0), (-0.1, 1.02, 0), 0.14, 0.09, "lower")
        for i in range(5):
            m.box(Q(0.3, 0.25 + 0.13 * i, 0.1), (0.13, 0.03, 0.04), "upper", R=axes(Q(1, 0) - Q(0, 0), Q(0, 0, 1) - Q(0, 0)), r=0.01)
        m.capsule(Q(0.44, 0.1, 0.1), Q(0.44, 0.9, 0.1), 0.05, None, "upper")
    elif t == 4 and v == 1:                                        # an hourglass
        for y in (0.05, 1.1):
            m.cyl((0, y - 0.05, 0), (0, y + 0.05, 0), 0.34, "wood")
        m.cyl((0, 0.1, 0), (0, 0.56, 0), 0.27, "cyan", r2=0.05)
        m.cyl((0, 0.56, 0), (0, 1.05, 0), 0.05, "cyan", r2=0.27)
        m.cyl((0, 0.1, 0), (0, 0.32, 0), 0.24, "gold", r2=0.13)
        for i in range(3):
            a = i * TAU / 3 + 0.5
            m.capsule((math.cos(a) * 0.3, 0.05, math.sin(a) * 0.3), (math.cos(a) * 0.3, 1.1, math.sin(a) * 0.3), 0.035, None, "wood_l")
    elif t == 4:                                                   # a soup spoon and a bowl
        m.cyl((0, 0.02, 0), (0, 0.3, 0), 0.2, "chalk", r2=0.44)
        m.torus((0, 0.3, 0), 0.43, 0.035, "upper")
        m.cyl((0, 0.24, 0), (0, 0.28, 0), 0.36, "amber")
        m.capsule(Q(0.1, 0.25), Q(0.62, 0.82), 0.035, 0.05, "metal")
    elif v == 1:                                                   # a pot of glue, and a brush that has stuck
        m.cyl((0, 0, 0), (0, 0.55, 0), 0.32, "stone_l", r2=0.34)
        m.torus((0, 0.55, 0), 0.34, 0.045, "metal")
        m.cyl((0, 0.5, 0), (0, 0.545, 0), 0.31, "crumb")
        m.capsule(Q(0, 0.5), Q(0.26, 1.2), 0.05, 0.035, "wood_l")
        m.capsule(Q(-0.2, 0.52, 0.27), Q(-0.2, 0.25, 0.33), 0.06, 0.03, "crumb")
    else:                                                          # a wooden arm. It was going to be the other one
        m.box((0, 0.13, 0), (0.42, 0.13, 0.42), "plank", r=0.02)
        m.capsule(Q(-0.36, 0.36), Q(0.05, 0.42), 0.12, 0.1, "straw")
        m.sphere(Q(0.08, 0.42), 0.12, "wood_l")
        m.capsule(Q(0.1, 0.42), Q(0.42, 0.62), 0.09, 0.08, "straw")
        for i in range(4):
            m.capsule(Q(0.42, 0.62), Q(0.5 + 0.03 * i, 0.86 - 0.07 * i, 0.05 * i), 0.035, 0.03, "straw")
    return m


VAULT = {}
for t_ in SETS:
    VAULT.update({f"v{t_}_wall": (L(wall, t_, 0), 76, 120, 22), f"v{t_}_wall2": (L(wall, t_, 1), 84, 124, 24), f"v{t_}_wall3": (L(wall, t_, 2), 92, 126, 28), f"v{t_}_low": (L(low, t_), 76, 60, 22), f"v{t_}_mid": (L(mid, t_), 76, 84, 22),
                  f"v{t_}_thing1": (L(thing, t_, 1), 110, 100, 28), f"v{t_}_thing2": (L(thing, t_, 2), 110, 110, 28)})
for s_ in "nesw":
    for k_ in ("open", "key", "big", "shut"):
        VAULT[f"vdoor_{s_}_{k_}"] = (L(door, s_, k_), 80, 120 if s_ in "nw" else 80, 26)
VAULT.update({
    "vt_block": (block, 72, 84, 22), "vt_tin": (tin, 72, 92, 22), "vt_ring": (ring_, 70, 96, 22), "vt_lamp0": (L(lamp, 0), 50, 86, 20), "vt_lamp1": (L(lamp, 1), 50, 86, 20),
    **{f"vt_clock{i}": (L(clock, i), 70, 96, 22) for i in range(4)}, "vt_lever0": (L(lever, 0), 70, 76, 20), "vt_lever1": (L(lever, 1), 70, 76, 20), "vt_axle0": (L(axle, 0), 64, 90, 22), "vt_axle1": (L(axle, 1), 64, 100, 22),
    "vt_switch0": (L(switch, 0), 60, 66, 20), "vt_switch1": (L(switch, 1), 60, 66, 20), "vtbar_r": (L(bars, "r", 1), 64, 66, 22), "vtbar_b": (L(bars, "b", 1), 64, 66, 22), "v_bar_r": (L(bars, "r", 0), 64, 44, 22), "v_bar_b": (L(bars, "b", 0), 64, 44, 22),
    **{f"vt_sun{i}": (L(sun, i), 72, 90, 24) for i in (1, 2, 3, 4)}, "vt_eye0": (L(eye, 0), 70, 80, 22), "vt_eye1": (L(eye, 1), 70, 80, 22),
    "vt_glass0": (L(glass, 0), 76, 92, 24), "vt_glass1": (L(glass, 1), 76, 92, 24), "vt_glass0f": (L(glass, 0, 1), 76, 92, 24), "vt_glass1f": (L(glass, 1, 1), 76, 92, 24), "vt_hand0": (L(glass, 0, 0, 1), 60, 80, 20), "vt_hand1": (L(glass, 1, 0, 1), 60, 80, 20),
    "vt_gift0": (L(gift, 0), 70, 80, 22), "vt_gift1": (L(gift, 1), 100, 80, 28), "vt_last": (L(last, 0), 110, 130, 34), "vt_last1": (L(last, 1), 110, 130, 34), "vt_note": (note, 60, 80, 18), "vt_mirror": (mirror, 70, 110, 20), "vt_saw": (saw, 72, 72, 20),
    "v_plate0": (L(plate, 0), 70, 50, 24), "v_plate1": (L(plate, 1), 70, 50, 24), "v_board0": (L(board, 0), 74, 50, 24), "v_board1": (L(board, 1), 78, 54, 26), "v_board2": (L(board, 2), 80, 54, 26), "v_shy0": (L(shy, 0), 74, 50, 24), "v_shy1": (L(shy, 1), 74, 50, 24),
    "v_sunk": (L(sunk, 0), 74, 50, 24), "v_sunkt": (L(sunk, 1), 74, 50, 24),
})
base.P.update(VAULT)

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main(a[1:] or [*VAULT] if a[:1] == ["sheet"] else a)
