"""Props for the edge of the map: Lastlight, the Leftover Days, the Nightglass Sea and the Hush.
Registers into props.P after countries.py. `python overprops.py sheet [names]` writes a contact sheet."""
import sys

from countries import *
from countries import base, L, ringof, rng, DIAG, SIDE

base.RAMP.update(nglass=(258, 8, (0.12, 0.66), 0.075), hush=(262, 7, (0.6, 1.0), 0.008), party=(350, 7, (0.4, 0.94), 0.15), cream=(80, 7, (0.6, 1.0), 0.05), icing=(200, 7, (0.6, 1.0), 0.05))
base.MATS.update(nglass=Material("nglass", gain=0.8, bias=0.08, spec=1.0, shine=26), hush=Material("hush", gain=0.62, bias=0.36), party=Material("party", gain=0.92, bias=0.08, spec=0.2, shine=12), cream=Material("cream", gain=0.86, bias=0.12), icing=Material("icing", gain=0.86, bias=0.12, spec=0.3, shine=14))
I3 = np.eye(3, dtype=f32)
FACE = np.stack([DIAG, V(0, 1, 0), np.cross(DIAG, V(0, 1, 0))], 1).astype(f32)
GAY = ("rose", "amber", "cyan", "violet", "leaf2")


def flame(m, p, s=1.0):
    m.capsule(p, p + V(0, 0.13 * s, 0), 0.05 * s, 0.008, "amber")
    m.sphere(p + V(0, 0.01, 0), 0.034 * s, "rose")


# ---------------------------------------------------------------- Lastlight
def biglight():
    """The last lamp there is. Everything beyond it is on trust."""
    m = KModel()
    for q in range(7):
        a, b = 0.72 - 0.052 * q, 0.72 - 0.052 * (q + 1)
        m.cyl((0, 0.42 * q, 0), (0, 0.42 * (q + 1), 0), a, "marble" if q % 2 else "navy", r2=b)
    for q, ca, sa in ringof(10):
        m.ellipsoid((0.86 * ca, 0.08, 0.86 * sa), (0.2, 0.16, 0.2), "stone")
    m.cyl((0, 2.94, 0), (0, 3.02, 0), 0.62, "metal")
    for q, ca, sa in ringof(12):
        m.capsule((0.6 * ca, 3.0, 0.6 * sa), (0.6 * ca, 3.24, 0.6 * sa), 0.014, None, "gold")
    m.torus((0, 3.24, 0), 0.6, 0.02, "gold")
    m.cyl((0, 3.02, 0), (0, 3.62, 0), 0.24, "amber")
    m.sphere((0, 3.32, 0), 0.3, "amber")
    for q, ca, sa in ringof(8):
        m.capsule((0.36 * ca, 3.02, 0.36 * sa), (0.36 * ca, 3.66, 0.36 * sa), 0.022, None, "metal")
    m.cyl((0, 3.66, 0), (0, 3.95, 0), 0.46, "roof2", r2=0.12)
    m.sphere((0, 4.02, 0), 0.09, "gold")
    m.capsule((0, 4.05, 0), (0, 4.4, 0), 0.014, 0.004, "gold")
    m.box(DIAG * 0.7 + V(0, 0.36, 0), (0.05, 0.34, 0.2), "wood", R=FACE, r=0.04)
    for y in (1.3, 2.1):
        m.box(DIAG * (0.72 - 0.12 * y) + V(0, y, 0), (0.04, 0.13, 0.1), "amber", R=FACE, r=0.03)
    return m


def cottage(coat="roof2", wall="cream"):
    """A house on stilts. The sea is not there any more, but one likes to be sure."""
    m = KModel()
    for a in (-0.55, 0.55):
        for b in (-0.55, 0.55):
            m.cyl((a, 0, b), (a, 0.5, b), 0.07, "wood")
    m.box((0, 0.5, 0), (0.82, 0.05, 0.82), "plank", r=0.01)
    m.box((0, 0.98, 0), (0.6, 0.46, 0.6), wall, r=0.02)
    for q in range(7):
        t = q / 6
        m.box((0, 1.44 + 0.5 * t, 0), (0.74 * (1 - t) + 0.03, 0.05, 0.76), coat if q % 2 else coat + "_d", r=0.01)
    for n, c in ((V(1, 0, 0), 0), (V(0, 0, 1), 1)):
        F = I3 if c == 0 else rot(yaw=-math.pi / 2)
        p = n * 0.61 + V(0, 1.0, 0)
        o = V(0, 0, 0.28) if c == 0 else V(0.28, 0, 0)
        m.box(p + o, (0.02, 0.13, 0.12), "amber", R=F, r=0.01)
        m.box(p - o - V(0, 0.12, 0), (0.025, 0.28, 0.14), "wood", R=F, r=0.02)
    for q in range(4):
        m.box((0.92 + 0.12 * q, 0.42 - 0.12 * q, -0.28), (0.07, 0.02, 0.18), "plank", r=0.0)
    m.cyl((-0.3, 1.6, -0.3), (-0.3, 2.15, -0.3), 0.1, "brick")
    m.torus((0.7, 0.86, 0.7), 0.14, 0.035, "rose", axis=DIAG)
    return m


def glasslamp():
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.1, 0), 0.16, "stone")
    m.capsule((0, 0.1, 0), (0, 1.1, 0), 0.04, 0.03, "metal")
    m.capsule((0, 1.1, 0), DIAG * 0.2 + V(0, 1.3, 0), 0.025, None, "metal")
    c = DIAG * 0.2 + V(0, 1.12, 0)
    m.cyl(c + V(0, 0.12, 0), c + V(0, 0.19, 0), 0.11, "metal", r2=0.03)
    m.sphere(c, 0.115, "cyan")
    m.sphere(c - V(0, 0.12, 0), 0.03, "gold")
    return m


def cabinet():
    """Room for two hundred and fifty. She has counted."""
    m, g = KModel(), rng(4)
    m.box((0, 1.0, 0), (0.2, 1.0, 0.95), "wood", R=FACE, r=0.02)
    P_ = lambda x, y, z: FACE @ V(x, 0, z) + V(0, y, 0)
    for r_ in range(4):
        for q in range(5):
            y, z = 0.3 + 0.45 * r_, -0.72 + 0.36 * q
            m.box(P_(0.17, y, z), (0.05, 0.18, 0.15), "dark", R=FACE, r=0.02)
            k = GAY[int(g.integers(5))]
            t = int(g.integers(4))
            p = P_(0.24, y - 0.05, z)
            if t == 0:
                m.capsule(p - V(0, 0.08, 0), p + V(0, 0.15, 0), 0.022, 0.012, "metal")
                m.capsule(p - SIDE * 0.05, p + SIDE * 0.05, 0.015, None, "gold")
            elif t == 1:
                m.torus(p + V(0, 0.02, 0), 0.07, 0.022, "gold", axis=DIAG)
                m.sphere(p + V(0, 0.1, 0), 0.03, k)
            elif t == 2:
                m.ellipsoid(p, (0.05, 0.1, 0.09), k)
            else:
                m.cyl(p - V(0, 0.09, 0), p + V(0, 0.07, 0), 0.06, k, r2=0.03)
    m.box((0, 2.05, 0), (0.27, 0.06, 1.05), "wood_l", R=FACE, r=0.02)
    m.sphere((0, 2.2, 0), 0.11, "gold")
    return m


def proscenium():
    """The curtain has gone up on everything at least once."""
    m = KModel()
    P_ = lambda x, y, z: FACE @ V(x, 0, z) + V(0, y, 0)
    m.box((0, 0.16, 0), (0.62, 0.16, 1.45), "wood", R=FACE, r=0.02)
    m.box(P_(-0.45, 1.0, 0), (0.06, 0.85, 1.3), "navy", R=FACE, r=0.01)
    for q in range(9):
        a = 1.1 * (q / 8 - 0.5) * 2
        m.sphere(P_(-0.36, 1.0 + 0.5 * math.cos(a * 1.3), a), 0.035, "amber")
    m.sphere(P_(-0.34, 1.35, -0.4), 0.17, "salt")
    for s in (-1, 1):
        m.box(P_(0.3, 1.05, 1.36 * s), (0.13, 0.9, 0.13), "gold", R=FACE, r=0.03)
        for q in range(5):
            m.capsule(P_(0.26, 1.85, (1.18 - 0.16 * q) * s), P_(0.3, 0.4 + 0.12 * q, (1.2 - 0.045 * q) * s), 0.09, 0.07, "rose" if q % 2 else "party")
        m.torus(P_(0.34, 0.75, 1.14 * s), 0.13, 0.03, "gold")
    m.box(P_(0.3, 2.0, 0), (0.15, 0.13, 1.5), "gold", R=FACE, r=0.03)
    for q in range(9):
        m.ellipsoid(P_(0.36, 1.82, -1.2 + 0.3 * q), (0.06, 0.12, 0.16), "rose", R=FACE)
    m.sphere(P_(0.42, 2.22, -0.14), 0.13, "salt")
    m.sphere(P_(0.42, 2.22, 0.18), 0.13, "dark_l")
    for q in range(6):
        m.sphere(P_(0.6, 0.36, -1.1 + 0.44 * q), 0.05, "amber")
    return m


def tearoff(big=1.0, page="paper"):
    """A calendar as tall as a door. Some of the days have never been torn off, because they never came."""
    m = KModel()
    P_ = lambda x, y, z: (FACE @ V(x, 0, z) + V(0, y, 0)) * big
    for s in (-1, 1):
        m.capsule(P_(-0.1, 0, 0.62 * s), P_(-0.04, 2.1, 0.52 * s), 0.05 * big, None, "wood")
    m.box(P_(0, 1.2, 0), (0.05 * big, 0.72 * big, 0.55 * big), page, R=FACE, r=0.01)
    m.box(P_(0.03, 1.76, 0), (0.06 * big, 0.17 * big, 0.56 * big), "rose", R=FACE, r=0.01)
    for s in (-1, 1):
        m.torus(P_(0.03, 1.95, 0.26 * s), 0.07 * big, 0.02 * big, "gold", axis=SIDE)
    for a, b in ((0.18, -0.2), (0.18, 0.02), (0.18, 0.2)):                 # a very large question of a number
        pass
    for p, q in (((1.42, -0.2), (1.42, 0.14)), ((1.42, 0.14), (1.18, 0.16)), ((1.18, 0.16), (1.06, -0.02)), ((1.06, -0.02), (0.94, -0.02))):
        m.capsule(P_(0.06, p[0], p[1]), P_(0.06, q[0], q[1]), 0.045 * big, None, "navy")
    m.sphere(P_(0.07, 0.76, -0.02), 0.055 * big, "navy")
    m.ellipsoid(P_(0.09, 0.56, 0.42), (0.02, 0.1 * big, 0.16 * big), page, R=FACE @ rot(pitch=0.5))
    m.sphere(P_(0, 2.2, 0), 0.08 * big, "cyan")
    return m


def glassheap(seed=0, n=9):
    m, g = KModel(), rng(seed)
    for q in range(n):
        a, r = g.uniform(0, TAU), g.uniform(0, 0.34)
        p = V(r * math.cos(a), 0, r * math.sin(a))
        h = g.uniform(0.2, 0.62) * (1.2 - r)
        m.capsule(p, p + V(g.uniform(-0.16, 0.16), h, g.uniform(-0.16, 0.16)), 0.085, 0.02, "cyan" if q % 3 else "salt")
    return m


# ---------------------------------------------------------------- the Leftover Days
def cake(tiers=4, s=1.0, lit=True):
    """Nobody came, so it went on growing."""
    m = KModel()
    y = 0.0
    cols = ("cream", "party", "icing", "cream", "party")
    for t in range(tiers):
        r, h = (0.72 - 0.145 * t) * s, 0.42 * s
        m.cyl((0, y, 0), (0, y + h, 0), r, cols[t])
        for q, ca, sa in ringof(14 - 2 * t, t):
            m.ellipsoid((r * ca, y + h - 0.02, r * sa), (0.09 * s, 0.1 * s + 0.05 * s * (q % 3), 0.09 * s), "salt")
            if q % 2:
                m.sphere((r * 1.02 * ca, y + h * 0.36, r * 1.02 * sa), 0.045 * s, GAY[(q + t) % 5])
        y += h
    n = 5
    for q, ca, sa in ringof(n):
        c = V(0.16 * s * ca, y, 0.16 * s * sa)
        m.cyl(c, c + V(0, 0.26 * s, 0), 0.028 * s, GAY[q % 5])
        if lit:
            flame(m, c + V(0, 0.29 * s, 0), s)
    return m


def balloons(seed=0, n=9, h=1.9):
    m, g = KModel(), rng(seed)
    m.cyl((0, 0, 0), (0, 0.1, 0), 0.1, "gold", r2=0.04)
    for q in range(n):
        a = q * 2.4
        r = 0.16 + 0.34 * math.sqrt(q / n)
        c = V(r * math.cos(a), h - 0.4 * q / n + g.uniform(-0.08, 0.1), r * math.sin(a))
        m.capsule((0, 0.1, 0), c - V(0, 0.22, 0), 0.007, None, "salt")
        m.ellipsoid(c, (0.17, 0.21, 0.17), GAY[q % 5])
        m.cyl(c - V(0, 0.24, 0), c - V(0, 0.2, 0), 0.035, GAY[q % 5], r2=0.01)
        m.sphere(c + V(0.08, 0.09, 0.08), 0.03, "salt")
    return m


def partytable():
    """Laid for twelve. The jelly has gone a funny colour."""
    m, g = KModel(), rng(8)
    m.box((0, 0.42, 0), (0.44, 0.03, 1.1), "salt", r=0.01)
    for q in range(11):
        for s in (0,):
            m.box((0.45, 0.3, -1.0 + 0.2 * q), (0.015, 0.11, 0.095), "party" if q % 2 else "salt", r=0.0)
    for x in (-0.36, 0.36):
        for z in (-0.95, 0.95):
            m.cyl((x, 0, z), (x, 0.4, z), 0.035, "wood")
    m.ellipsoid((0, 0.55, -0.6), (0.17, 0.14, 0.17), "leaf2")
    m.cyl((0, 0.45, 0.05), (0, 0.6, 0.05), 0.2, "party")
    m.cyl((0, 0.6, 0.05), (0, 0.73, 0.05), 0.13, "cream")
    flame(m, V(0, 0.84, 0.05), 0.9)
    m.capsule((0, 0.73, 0.05), (0, 0.84, 0.05), 0.015, None, "cyan")
    for q in range(8):
        x, z = (0.3 if q % 2 else -0.3), -0.9 + 0.25 * q
        m.cyl((x, 0.45, z), (x, 0.46, z), 0.08, "icing")
        m.cyl((x * 0.55, 0.45, z + 0.1), (x * 0.55, 0.54, z + 0.1), 0.035, GAY[q % 5])
    for q in range(3):
        c = V(0.1, 0.47, 0.55 + 0.17 * q)
        m.cyl(c, c + V(0, 0.22, 0), 0.07, GAY[q], r2=0.005)
    return m


def marquee():
    m = KModel()
    for q, ca, sa in ringof(8):
        m.cyl((0.95 * ca, 0, 0.95 * sa), (0.95 * ca, 1.05, 0.95 * sa), 0.03, "gold")
        a0, a1 = q * TAU / 8, (q + 1) * TAU / 8
        for j in range(4):
            a = a0 + (a1 - a0) * (j + 0.5) / 4
            d = V(math.cos(a), 0, math.sin(a))
            m.capsule(d * 0.98 + V(0, 1.06, 0), V(0, 2.0, 0) + d * 0.05, 0.1, 0.03, "salt" if (q * 4 + j) // 2 % 2 else "rose")
        a = (a0 + a1) / 2
        m.ellipsoid((1.0 * math.cos(a), 1.0, 1.0 * math.sin(a)), (0.13, 0.13, 0.13), "amber")
    m.sphere((0, 2.08, 0), 0.08, "gold")
    m.capsule((0, 2.1, 0), (0, 2.45, 0), 0.014, None, "gold")
    for q in range(3):
        m.box((0, 2.38 - 0.05 * q, 0.07 + 0.07 * q), (0.01, 0.07 - 0.02 * q, 0.04), "rose", r=0.0)
    m.cyl((0, 0, 0), (0, 0.3, 0), 0.4, "party")
    m.torus((0, 0.3, 0), 0.4, 0.03, "gold")
    return m


def tallcandle(seed=0, h=1.5):
    m, g = KModel(), rng(seed)
    m.cyl((0, 0, 0), (0, h, 0), 0.17, "icing" if seed % 2 else "cream")
    for q in range(10):
        a0, a1 = q * 0.9, (q + 1) * 0.9
        m.capsule((0.165 * math.cos(a0), h * q / 10, 0.165 * math.sin(a0)), (0.165 * math.cos(a1), h * (q + 1) / 10, 0.165 * math.sin(a1)), 0.035, None, "party")
    for q, ca, sa in ringof(5, seed):
        m.capsule((0.15 * ca, h, 0.15 * sa), (0.17 * ca, h - g.uniform(0.1, 0.4), 0.17 * sa), 0.04, 0.03, "salt")
    m.capsule((0, h, 0), (0, h + 0.1, 0), 0.014, None, "dark")
    flame(m, V(0, h + 0.13, 0), 1.9)
    return m


def pagedrift(seed=0, n=22):
    """Thursdays, mostly."""
    m, g = KModel(), rng(seed)
    for q in range(n):
        a, r = g.uniform(0, TAU), 0.5 * math.sqrt(g.random())
        y = 0.04 + 0.34 * (1 - r / 0.5) * g.random()
        F = rot(yaw=g.uniform(0, 3), pitch=g.uniform(-0.5, 0.5), roll=g.uniform(-0.5, 0.5))
        c = V(r * math.cos(a), y, r * math.sin(a))
        m.box(c, (0.12, 0.012, 0.15), "paper", R=F, r=0.0)
        m.box(c + F @ V(0, 0.006, 0.11), (0.12, 0.012, 0.04), "rose" if q % 3 else "navy", R=F, r=0.0)
    return m


def deckchair(col="cyan"):
    m = KModel()
    F = rot(yaw=-0.6)
    P_ = lambda x, y, z: F @ V(x, y, z)
    for s in (-1, 1):
        m.capsule(P_(-0.42, 0, 0.26 * s), P_(0.3, 0.42, 0.26 * s), 0.025, None, "wood")
        m.capsule(P_(0.42, 0, 0.23 * s), P_(-0.42, 0.86, 0.23 * s), 0.025, None, "wood")
    for q in range(8):
        t = q / 7
        c = P_(0.28 - 0.68 * t, 0.36 - 0.5 * t * (1 - t) + 0.46 * t * t, 0)
        m.box(c, (0.06, 0.015, 0.22), col if q % 2 else "salt", R=F, r=0.01)
    c = P_(-0.5, 0, -0.55)
    m.capsule(c, c + V(0, 1.5, 0), 0.022, None, "wood")
    for q, ca, sa in ringof(8):
        m.capsule(c + V(0, 1.55, 0), c + V(0.56 * ca, 1.24, 0.56 * sa), 0.04, 0.12, "salt" if q % 2 else col)
    return m


def balloonarch():
    m, g = KModel(), rng(3)
    for q in range(21):
        a = math.pi * q / 20
        c = SIDE * 1.0 * math.cos(a) + V(0, 0.18 + 1.75 * math.sin(a), 0)
        for j in range(2):
            m.ellipsoid(c + DIAG * (0.09 if j else -0.07) + V(0, g.uniform(-0.04, 0.04), 0), (0.15, 0.17, 0.15), GAY[(q + 2 * j) % 5])
    m.box(DIAG * 0.12 + V(0, 1.66, 0), (0.02, 0.13, 0.55), "salt", R=FACE, r=0.01)
    for q in range(7):
        m.box(DIAG * 0.15 + V(0, 1.66, 0) + SIDE * (0.4 - 0.13 * q), (0.01, 0.06 + 0.02 * (q % 2), 0.03), "rose", R=FACE, r=0.0)
    return m


# ---------------------------------------------------------------- the Nightglass Sea
def nightshard(seed=0, h=1.6, n=6):
    """A wave, as it was."""
    m, g = KModel(), rng(seed)
    for q in range(n):
        a = q * 2.4 + seed
        r = 0.34 * math.sqrt(q / n)
        p = V(r * math.cos(a), 0, r * math.sin(a))
        hh = h * (1 - 0.6 * q / n) * g.uniform(0.8, 1.05)
        t = p + V(0.26 * hh, hh, -0.1 * hh)
        m.capsule(p, t, 0.17 * (1 - 0.4 * q / n), 0.015, "nglass")
        m.capsule(p + V(0.03, 0.1, 0.03), t - V(0, 0.1, 0), 0.05, 0.01, "cyan" if q % 3 == 0 else "nglass")
        if q % 2 == 0:
            m.sphere(t + V(0, 0.02, 0), 0.03, "salt")
    return m


def lockedship():
    """She was only going round the point."""
    m = KModel()
    F = rot(yaw=-0.5, pitch=0.42, roll=0.12)
    c = V(-0.1, 0.35, 0)
    P_ = lambda x, y, z: c + F @ V(x, y, z)
    for q in range(9):
        t = q / 8
        w = 0.42 * math.sin(math.pi * min(1, 0.32 + 0.68 * (1 - t))) + 0.02
        for s in (-1, 1):
            m.capsule(P_(-0.9 + 2.0 * t, 0.42 + 0.1 * t * t, w * s), P_(-0.9 + 1.9 * t, -0.3, 0.12 * s * (1 - t)), 0.075, 0.07, "wood" if q % 2 else "wood_d")
    m.capsule(P_(1.0, 0.5, 0), P_(1.6, 0.8, 0), 0.04, 0.02, "wood_l")
    m.capsule(P_(0.2, 0.2, 0), P_(0.1, 1.9, 0), 0.05, 0.035, "wood")
    m.capsule(P_(0.13, 1.5, -0.55), P_(0.13, 1.4, 0.55), 0.03, None, "wood")
    for q in range(5):
        m.capsule(P_(0.13, 1.45, -0.44 + 0.22 * q), P_(0.24, 0.95 - 0.12 * (q % 2), -0.4 + 0.2 * q), 0.06, 0.03, "cloth")
    m.sphere(P_(1.1, 0.62, 0), 0.09, "amber")
    g = rng(2)
    for q in range(9):
        a = q * 0.7
        r = g.uniform(0.7, 1.0)
        m.capsule((r * math.cos(a), 0, r * math.sin(a)), (0.8 * r * math.cos(a), g.uniform(0.2, 0.5), 0.8 * r * math.sin(a)), 0.13, 0.02, "nglass")
    return m


def buoy():
    m = KModel()
    F = rot(pitch=0.28, roll=0.15)
    c = V(0, 0.16, 0)
    P_ = lambda x, y, z: c + F @ V(x, y, z)
    m.cyl(P_(0, -0.1, 0), P_(0, 0.16, 0), 0.36, "rose", r2=0.3)
    m.torus(P_(0, 0.04, 0), 0.34, 0.05, "salt", axis=F @ V(0, 1, 0))
    for q, ca, sa in ringof(4, 0.4):
        m.capsule(P_(0.24 * ca, 0.16, 0.24 * sa), P_(0.09 * ca, 0.9, 0.09 * sa), 0.024, None, "metal")
    m.cyl(P_(0, 0.9, 0), P_(0, 0.96, 0), 0.13, "metal")
    m.sphere(P_(0, 1.05, 0), 0.1, "amber")
    m.cyl(P_(0, 0.62, 0), P_(0, 0.44, 0), 0.05, "gold", r2=0.12)
    return m


def bottle():
    """The message says that everything is fine. It is dated tomorrow."""
    m = KModel()
    F = rot(yaw=-0.7, pitch=-0.18)
    c = V(0, 0.34, 0)
    P_ = lambda x, y, z: c + F @ V(x, y, z)
    m.capsule(P_(-0.42, 0, 0), P_(0.25, 0, 0), 0.32, None, "cyan")
    m.capsule(P_(0.25, 0, 0), P_(0.75, 0, 0), 0.24, 0.1, "cyan")
    m.cyl(P_(0.78, 0, 0), P_(0.95, 0, 0), 0.09, "wood")
    m.capsule(P_(-0.34, 0.03, 0.12), P_(0.2, 0.03, 0.12), 0.23, None, "paper")
    m.torus(P_(-0.05, 0.03, 0.13), 0.235, 0.025, "rose", axis=F @ V(1, 0, 0))
    m.capsule(P_(-0.4, 0.2, 0.2), P_(0.1, 0.22, 0.2), 0.03, 0.015, "salt")
    return m


def ribs():
    m = KModel()
    for q in range(5):
        x = -0.8 + 0.4 * q
        h = 1.25 - 0.13 * abs(q - 2) ** 1.4
        for s in (-1, 1):
            p = V(x, 0, 0.62 * s)
            for j in range(5):
                a, b = j / 5 * math.pi / 2, (j + 1) / 5 * math.pi / 2
                n = V(x + 0.1 * j / 5, h * math.sin(b), 0.62 * math.cos(b) * s)
                m.capsule(p, n, 0.06 - 0.006 * j, 0.055 - 0.006 * j, "salt")
                p = n
    m.capsule((-1.0, 1.16, 0), (1.05, 1.1, 0), 0.07, 0.04, "salt")
    m.sphere((0, 0.32, 0), 0.13, "cyan")
    return m


# ---------------------------------------------------------------- the Hush
def outlinetree(seed=0, h=1.7):
    """A tree that was planned."""
    m, g = KModel(), rng(seed)
    def limb(p, d, l, r, n):
        e = p + d * l
        m.capsule(p, e, r, r * 0.7, "hush")
        if n:
            for q in range(3 if n > 1 else 2):
                a = q * 2.1 + g.uniform(0, 1)
                limb(e, unit(d + 0.75 * V(math.cos(a), g.uniform(-0.1, 0.4), math.sin(a))), l * 0.66, r * 0.62, n - 1)
        else:
            m.torus(e + d * 0.09, 0.09, 0.012, "hush", axis=unit(V(0.6, 0.5, 0.6)))
    limb(V(0, 0, 0), V(0.03, 1, 0), h * 0.42, 0.075, 3)
    return m


def lonelydoor(open_=True):
    """There is a door. There is no house. The door is not surprised."""
    m = KModel()
    for s in (-1, 1):
        m.box(SIDE * 0.5 * s + V(0, 1.0, 0), (0.08, 1.0, 0.07), "hush", R=FACE, r=0.01)
    m.box((0, 2.03, 0), (0.1, 0.07, 0.62), "hush", R=FACE, r=0.01)
    m.box((0, 0.04, 0), (0.24, 0.04, 0.6), "stone", R=FACE, r=0.01)
    if open_:
        m.box((0, 1.0, 0), (0.02, 0.93, 0.43), "violet", R=FACE, r=0.0)
        c, F = SIDE * -0.43 + DIAG * 0.36 + V(0, 1.0, 0), rot(yaw=-0.785 + 1.35)
    else:
        c, F = V(0, 1.0, 0) + DIAG * 0.03, FACE
    m.box(c, (0.04, 0.92, 0.42), "hush", R=F, r=0.01)
    for y in (-0.45, 0.35):
        m.box(c + F @ V(0.03, y, 0), (0.025, 0.3, 0.28), "cloud", R=F, r=0.01)
    m.sphere(c + F @ V(0.07, -0.05, 0.33), 0.05, "gold")
    return m


def shusher():
    """She has got a finger on her lips. The finger was the last thing that they finished."""
    m = KModel()
    m.box((0, 0.14, 0), (0.36, 0.14, 0.36), "stone", r=0.03)
    m.cyl((0, 0.28, 0), (0, 1.15, 0), 0.33, "hush", r2=0.17)
    for q, ca, sa in ringof(9):
        m.capsule((0.32 * ca, 0.3, 0.32 * sa), (0.17 * ca, 1.12, 0.17 * sa), 0.035, 0.02, "hush")
    m.ellipsoid((0, 1.25, 0), (0.17, 0.2, 0.25), "hush", R=FACE)
    H = V(0, 1.64, 0)
    m.ellipsoid(H, (0.15, 0.19, 0.15), "hush")
    m.ellipsoid(H - DIAG * 0.05 + V(0, 0.05, 0), (0.18, 0.18, 0.19), "stone", R=FACE)
    e = SIDE * -0.3 + V(0, 1.12, 0) + DIAG * 0.14
    m.capsule(SIDE * -0.22 + V(0, 1.33, 0), e, 0.06, 0.05, "hush")
    m.capsule(e, H + DIAG * 0.17 - V(0, 0.12, 0), 0.05, 0.035, "hush")
    m.capsule(H + DIAG * 0.18 - V(0, 0.1, 0), H + DIAG * 0.17 + V(0, 0.03, 0), 0.02, None, "hush")
    m.capsule(SIDE * 0.24 + V(0, 1.3, 0), SIDE * 0.3 + V(0, 0.85, 0), 0.06, 0.04, "hush")
    return m


def emptyframe():
    m = KModel()
    R_ = FACE @ rot(roll=0.0, pitch=0.14)
    c = V(0, 0.72, 0)
    for s in (-1, 1):
        m.box(c + R_ @ V(0, 0, 0.56 * s), (0.06, 0.7, 0.07), "gold", R=R_, r=0.02)
        m.box(c + R_ @ V(0, 0.64 * s, 0), (0.06, 0.07, 0.6), "gold", R=R_, r=0.02)
        for t in (-1, 1):
            m.sphere(c + R_ @ V(0.03, 0.64 * s, 0.56 * t), 0.1, "gold")
    m.box(c - DIAG * 0.02, (0.015, 0.6, 0.52), "hush", R=R_, r=0.0)
    m.box(c + R_ @ V(0.05, -0.66, 0), (0.03, 0.035, 0.14), "brass", R=R_, r=0.0)
    return m


def nostairs():
    """Up. That is as far as they had got."""
    m = KModel()
    for q in range(7):
        m.box((-0.6 + 0.2 * q, 0.11 + 0.22 * q, 0), (0.12, 0.05, 0.42), "hush", r=0.01)
        if q < 5:
            m.box((-0.6 + 0.2 * q, 0.08 * q + 0.05, 0), (0.09, 0.09 * q + 0.05, 0.36), "cloud", r=0.01)
        m.capsule((-0.6 + 0.2 * q, 0.14 + 0.22 * q, -0.4), (-0.6 + 0.2 * q, 0.5 + 0.22 * q, -0.4), 0.018, None, "hush")
    m.capsule((-0.6, 0.5, -0.4), (0.6, 1.82, -0.4), 0.03, None, "hush")
    return m


def blocks(seed=0, n=6):
    m, g = KModel(), rng(seed)
    for q in range(n):
        s = g.uniform(0.14, 0.27)
        a = q * 2.0
        p = V(0.3 * math.cos(a), s, 0.3 * math.sin(a)) if q < n - 2 else V(0.05, 0.52 + 0.3 * (q - n + 2), 0)
        m.box(p, (s, s, s), "hush" if q % 2 else "cloud", R=rot(yaw=g.uniform(0, 1.5)), r=0.012)
    return m


def blanksign():
    m = KModel()
    m.capsule((0, 0, 0), (0, 1.25, 0), 0.045, None, "hush")
    for y, d in ((1.1, 1), (0.82, -1)):
        m.box(SIDE * 0.2 * d + V(0, y, 0) + DIAG * 0.05, (0.025, 0.1, 0.32), "cloud", R=FACE, r=0.01)
        m.capsule(SIDE * 0.52 * d + V(0, y, 0) + DIAG * 0.05, SIDE * 0.62 * d + V(0, y, 0) + DIAG * 0.05, 0.09, 0.01, "cloud")
    return m


# ---------------------------------------------------------------- things that lie on the ground
def f_confetti(seed=0):
    m, g = KModel(), rng(seed)
    for q in range(46):
        a, r = g.uniform(0, TAU), 0.8 * math.sqrt(g.random())
        m.box((r * math.cos(a), 0.008, r * math.sin(a)), (0.035, 0.006, 0.02), GAY[q % 5], R=rot(yaw=g.uniform(0, 3)), r=0.0)
    return m


def f_pages(seed=0):
    m, g = KModel(), rng(seed)
    for q in range(6):
        a, r = g.uniform(0, TAU), 0.62 * math.sqrt(g.random())
        F, c = rot(yaw=g.uniform(0, 3)), V(r * math.cos(a), 0.008 + 0.004 * q, r * math.sin(a))
        m.box(c, (0.13, 0.005, 0.16), "paper", R=F, r=0.0)
        m.box(c + F @ V(0, 0.003, 0.12), (0.13, 0.005, 0.04), "rose", R=F, r=0.0)
        m.sphere(c + F @ V(0, -0.02, -0.03), 0.035, "navy")
    return m


def f_starcrack(seed=0):
    m, g = KModel(), rng(seed)
    for q in range(6):
        a = q * TAU / 6 + g.uniform(-0.3, 0.3)
        p = V(0, 0.004, 0)
        for j in range(3):
            n = p + V(0.24 * math.cos(a), 0, 0.24 * math.sin(a))
            m.capsule(p, n, 0.013, 0.007, "cyan" if j else "salt")
            p, a = n, a + g.uniform(-0.6, 0.6)
    m.sphere((0, 0, 0), 0.05, "salt")
    return m


def f_outline():
    """Somebody was going to stand here."""
    m = KModel()
    pts = [(-0.9, 0.15), (-0.45, 0.12), (-0.1, 0.17), (0.0, 0.45), (0.16, 0.4), (0.12, 0.13), (0.42, 0.12), (0.5, 0.2), (0.68, 0.15), (0.74, 0.0)]
    pts = pts + [(x, -z) for x, z in reversed(pts[:-1])] + [(-0.9, -0.03), (-0.4, 0.0), (-0.9, 0.03)]
    for a, b in zip(pts, pts[1:] + pts[:1]):
        m.capsule((a[0], 0.004, a[1]), (b[0], 0.004, b[1]), 0.018, None, "salt")
    return m


OVER = {
    "ll_light": (biglight, 170, 300, 56), "ll_house": (cottage, 170, 170, 52), "ll_house2": (L(cottage, "slate", "icing"), 170, 170, 52), "ll_house3": (L(cottage, "copper", "cream"), 170, 170, 52), "ll_lamp": (glasslamp, 60, 110, 18), "ll_cab": (cabinet, 150, 180, 40), "ll_stage": (proscenium, 230, 210, 64), "ll_cal": (tearoff, 130, 170, 34), "ll_heap": (glassheap, 90, 70, 28), "ll_heap2": (L(glassheap, 3, 5), 80, 70, 26),
    "lo_cake": (cake, 130, 170, 44), "lo_cake2": (L(cake, 2, 0.8), 100, 100, 34), "lo_ball": (balloons, 100, 150, 20), "lo_ball2": (L(balloons, 5, 5, 1.3), 90, 120, 20), "lo_table": (partytable, 150, 100, 48), "lo_tent": (marquee, 190, 190, 60), "lo_candle": (tallcandle, 60, 130, 20), "lo_candle2": (L(tallcandle, 3, 0.9), 60, 100, 20), "lo_drift": (pagedrift, 110, 70, 36), "lo_chair": (deckchair, 120, 120, 36), "lo_chair2": (L(deckchair, "rose"), 120, 120, 36), "lo_arch": (balloonarch, 180, 150, 40), "lo_cal": (L(tearoff, 0.8), 110, 140, 30),
    "ng_wave": (nightshard, 120, 140, 30), "ng_wave2": (L(nightshard, 3, 1.0, 5), 100, 100, 28), "ng_wave3": (L(nightshard, 7, 2.4, 8), 160, 190, 36), "ng_ship": (lockedship, 230, 200, 70), "ng_buoy": (buoy, 80, 100, 28), "ng_bottle": (bottle, 120, 80, 38), "ng_ribs": (ribs, 180, 130, 54),
    "hu_tree": (outlinetree, 130, 150, 28), "hu_tree2": (L(outlinetree, 4, 1.3), 120, 130, 28), "hu_door": (lonelydoor, 120, 150, 36), "hu_door2": (L(lonelydoor, False), 110, 150, 34), "hu_shush": (shusher, 80, 140, 28), "hu_frame": (emptyframe, 100, 110, 28), "hu_stair": (nostairs, 130, 150, 40), "hu_block": (blocks, 90, 90, 30), "hu_block2": (L(blocks, 5, 4), 90, 80, 30), "hu_sign": (blanksign, 90, 100, 20),
}
FLAT8 = {"f_conf": (f_confetti, 90, 52, 26), "f_conf2": (L(f_confetti, 4), 90, 52, 26), "f_pages": (f_pages, 90, 52, 26), "f_starcrack": (f_starcrack, 90, 52, 26), "f_starcrack2": (L(f_starcrack, 5), 90, 52, 26), "f_outline": (f_outline, 100, 58, 28)}
base.P.update(OVER)
base.P.update(FLAT8)
base.FLATS.update(FLAT8)

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main(a[1:] or [*OVER, *FLAT8] if a[:1] == ["sheet"] else a)
