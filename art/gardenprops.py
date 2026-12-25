"""A garden on the island: twelve kinds of flowers in eight colours, the beds that they stand in, a shed, and a maker of rockets with everything that belongs to one.
Every flower is also a firework (shared/garden.js, client/js/rockets.js), so their shapes are drawn to be recognised from far away.
Registers into props.P after sundayprops.py. `python gardenprops.py sheet [names]` writes a contact sheet."""
import sys

from sundayprops import *
from sundayprops import base, L, KModel, V, math, np, TAU
from caseprops import Q
from props import rng, unit

f32 = np.float32
# white, red, yellow, blue, orange, green, violet, and the one that has got stars in it: (hue, steps, (dark, light), chroma)
PETALS = [(95, 7, (0.62, 1.0), 0.02), (22, 7, (0.36, 0.76), 0.2), (98, 7, (0.6, 0.97), 0.17), (252, 7, (0.38, 0.82), 0.16), (55, 7, (0.52, 0.88), 0.18), (160, 7, (0.48, 0.92), 0.14), (308, 7, (0.38, 0.8), 0.18), (282, 7, (0.16, 0.5), 0.12)]
for i_, r_ in enumerate(PETALS):
    base.RAMP[f"gp{i_}"] = r_
    base.MATS[f"gp{i_}"] = base.Material(f"gp{i_}", gain=0.82, bias=0.18, spec=0.18, shine=14)
base.RAMP.update(soil=(48, 6, (0.17, 0.44), 0.05), mud=(42, 6, (0.12, 0.33), 0.05), stem=(138, 6, (0.3, 0.72), 0.13))
for k_ in ("soil", "mud", "stem"):
    base.MATS[k_] = base.Material(k_, gain=0.95, bias=0.05, bump=0.5 if k_ != "stem" else 0, bump_freq=14)

N = unit(Q(0, 0.62, 1))                # towards whoever is looking
E1 = unit(Q(1, 0, 0))
E2 = unit(np.cross(N, E1))
if E2[1] < 0:
    E2 = -E2
at = lambda c, x, y, z=0.0: c + E1 * x + E2 * y + N * z


def petal(m, c, d, l, w, mat, t=0.045, n=None):
    """A flat leaf that starts at c and goes l far in the direction d."""
    d = unit(d)
    s = unit(np.cross(d, N if n is None else n))
    m.ellipsoid(c + d * l * 0.5, (l * 0.55, t, w), mat, R=np.stack([d, unit(np.cross(s, d)), s], 1).astype(f32))


def way(a):
    return E1 * math.cos(a) + E2 * math.sin(a)


def stalk(m, h, lean=0.0, leaves=2, r=0.024):
    top = V(0, h, 0) + E1 * lean
    mid = V(0, h * 0.55, 0) - E1 * lean * 0.4
    m.capsule((0, 0, 0), mid, r, None, "stem")
    m.capsule(mid, top, r * 0.9, None, "stem")
    for i in range(leaves):
        s = -1 if i % 2 else 1
        petal(m, V(0, h * (0.16 + 0.17 * i), 0), E1 * s + V(0, 0.75, 0), 0.32, 0.075, "stem", 0.03)
    return top


def stars(m, c, r, n, seed=1):
    g = rng(seed)
    for _ in range(n):
        a, q = g.uniform(0, TAU), math.sqrt(g.uniform(0, 1)) * r
        m.sphere(at(c, math.cos(a) * q, math.sin(a) * q, 0.12), 0.021, "gleam" if g.uniform(0, 1) < 0.6 else "gold")


def sunpuff(p, v):
    m = KModel(); c = stalk(m, 0.62) + V(0, 0.17, 0); g = rng(3)
    m.sphere(c, 0.17, p)
    for i in range(46):
        y = 1 - 2 * (i + 0.5) / 46; a = i * 2.39996; r = math.sqrt(1 - y * y)
        d = V(r * math.cos(a), y, r * math.sin(a)); m.capsule(c + d * 0.14, c + d * (0.235 + 0.02 * (i % 2)), 0.028, 0.016, p)
        m.sphere(c + d * 0.25, 0.028, p)
    return m, c, 0.2


def tidecup(p, v):
    m = KModel(); c = stalk(m, 0.5) + V(0, 0.02, 0)
    m.ellipsoid(c + V(0, 0.06, 0), (0.12, 0.09, 0.12), p)
    for i in range(6):
        a = i * TAU / 6 + 0.3; o = V(math.cos(a), 0, math.sin(a)); m.capsule(c + o * 0.07, c + o * 0.17 + V(0, 0.19, 0), 0.07, 0.06, p, k=0.02); m.capsule(c + o * 0.17 + V(0, 0.19, 0), c + o * 0.25 + V(0, 0.27, 0), 0.055, 0.02, p, k=0.02)
    m.sphere(c + V(0, 0.2, 0), 0.075, "gleam")
    return m, c + V(0, 0.16, 0), 0.15


def emberlily(p, v):
    m = KModel(); c = stalk(m, 0.64)
    for i in range(6):
        d = way(i * TAU / 6 + math.pi / 6); petal(m, c, d + N * 0.35, 0.3, 0.075, p); petal(m, c + unit(d + N * 0.35) * 0.27, d - N * 0.4, 0.13, 0.045, p)
    m.sphere(at(c, 0, 0, 0.06), 0.06, "gold")
    for i in range(5):
        d = way(i * TAU / 5 + 0.2); m.capsule(c + N * 0.05, c + N * 0.2 + d * 0.1, 0.012, None, "gold"); m.sphere(c + N * 0.21 + d * 0.105, 0.025, "amber")
    return m, c, 0.2


def moonthistle(p, v):
    m = KModel(); c = stalk(m, 0.52, leaves=3) + V(0, 0.08, 0); m.ellipsoid(c, (0.13, 0.13, 0.13), "stem")
    for i in range(20):
        a = i * 2.39996; o = V(math.cos(a), 0, math.sin(a)); y = -0.08 + 0.16 * (i / 20); m.capsule(c + o * 0.1 + V(0, y, 0), c + o * 0.17 + V(0, y + 0.03, 0), 0.016, 0.004, "stem")
    for i in range(26):
        a = i * 2.39996; r = 0.13 * math.sqrt(i / 26); o = V(math.cos(a), 0, math.sin(a)); m.capsule(c + o * r * 0.7 + V(0, 0.07, 0), c + o * r * 1.9 + V(0, 0.31 - r * 0.5, 0), 0.026, 0.008, p)
    return m, c + V(0, 0.2, 0), 0.13


def glimbell(p, v):
    m = KModel(); pts = [V(0, 0, 0), V(0, 0.42, 0) - E1 * 0.1, V(0, 0.76, 0) - E1 * 0.02, V(0, 0.84, 0) + E1 * 0.16, V(0, 0.74, 0) + E1 * 0.32]
    for a, b in zip(pts, pts[1:]):
        m.capsule(a, b, 0.022, None, "stem")
    petal(m, V(0, 0.1, 0), -E1 + V(0, 0.8, 0), 0.32, 0.08, "stem", 0.03); petal(m, V(0, 0.06, 0), E1 + V(0, 0.8, 0), 0.34, 0.08, "stem", 0.03)
    for q, s in ((pts[4], 1.0), (pts[3] + E1 * 0.0, 1.15), (pts[2] - E1 * 0.02, 1.0), (pts[1] + V(0, 0.16, 0), 0.8)):
        o = q + V(0, -0.05, 0) + N * 0.05
        m.capsule(q, o, 0.012, None, "stem"); m.cyl(o + V(0, -0.13 * s, 0), o, 0.1 * s, p, r2=0.05 * s, k=0.02); m.sphere(o, 0.055 * s, p, k=0.02); m.torus(o + V(0, -0.13 * s, 0), 0.095 * s, 0.02, p); m.sphere(o + V(0, -0.155 * s, 0), 0.032 * s, "gold")
    return m, pts[3] + V(0, -0.12, 0), 0.16


def clockrose(p, v):
    m = KModel(); c = stalk(m, 0.6)
    for ring, (n, r, l, w, z) in enumerate(((7, 0.1, 0.17, 0.1, 0.0), (6, 0.05, 0.15, 0.085, 0.06), (5, 0.01, 0.11, 0.07, 0.11))):
        for i in range(n):
            d = way(i * TAU / n + ring * 0.5); petal(m, at(c, 0, 0, z) + d * r, d + N * (0.2 + 0.3 * ring), l, w, p, 0.03)
    m.sphere(at(c, 0, 0, 0.17), 0.05, p); m.capsule(at(c, 0, 0, 0.21), at(c, 0, 0.12, 0.21), 0.014, None, "gold"); m.capsule(at(c, 0, 0, 0.21), at(c, 0.08, -0.02, 0.21), 0.014, None, "gold"); m.sphere(at(c, 0, 0, 0.215), 0.022, "gold")
    return m, c, 0.2


def palmfern(p, v):
    m = KModel(); c = V(0, 0.6, 0); m.capsule((0, 0, 0), c, 0.04, 0.03, "stem")
    for i in range(9):
        a = i * TAU / 9 + 0.2; o = V(math.cos(a), 0, math.sin(a)); q = c
        for j in range(5):
            t = (j + 1) / 5; e = c + o * 0.4 * t + V(0, 0.34 * t - 0.62 * t * t, 0); m.capsule(q, e, 0.018, None, "stem"); m.sphere(e, 0.05 + 0.014 * (j % 2), p); q = e
    m.sphere(c + V(0, 0.07, 0), 0.08, p)
    return m, c + V(0, 0.05, 0), 0.24


def heartsease(p, v):
    m = KModel(); c = stalk(m, 0.56) + V(0, 0.16, 0)
    for s in (-1, 1):
        m.sphere(at(c, 0.1 * s, 0.07, 0.03), 0.125, p, k=0.03); m.capsule(at(c, 0.1 * s, 0.04, 0.03), at(c, 0, -0.19, 0.03), 0.11, 0.03, p, k=0.03)
    m.sphere(at(c, 0, -0.04, 0.12), 0.05, "gold"); m.capsule(at(c, 0, -0.2, 0.03), at(c, 0, -0.27, 0.03), 0.025, 0.01, "gold")
    return m, c, 0.15


def whistlepipe(p, v):
    m = KModel()
    for x, h, s in ((-0.17, 0.5, 0.85), (0.16, 0.62, 0.95), (0.0, 0.82, 1.1)):
        b, t = E1 * x * 0.3, E1 * x + V(0, h, 0); m.capsule(b, E1 * x + V(0, h * 0.4, 0), 0.022, 0.03, "stem"); m.cyl(E1 * x + V(0, h * 0.38, 0), t, 0.035 * s, p, r2=0.075 * s); m.cyl(t, t + V(0, 0.09, 0), 0.075 * s, p, r2=0.15 * s); m.torus(t + V(0, 0.09, 0), 0.145 * s, 0.022, p); m.ellipsoid(t + V(0, 0.085, 0), (0.12 * s, 0.012, 0.12 * s), "gold")
    return m, V(0, 0.72, 0), 0.12


def saturnia(p, v):
    m = KModel(); c = stalk(m, 0.58) + V(0, 0.17, 0); m.sphere(c, 0.17, p); ax = unit(V(0, 1, 0) + E1 * 0.35 + N * 0.25)
    m.torus(c, 0.3, 0.03, "gold", axis=ax); m.torus(c, 0.24, 0.018, p, axis=ax)
    return m, c, 0.14


def butterfly(p, v):
    m = KModel(); c = stalk(m, 0.6) + V(0, 0.08, 0)
    for s in (-1, 1):
        petal(m, c, E1 * s + E2 * 0.75 + N * 0.2, 0.36, 0.14, p); petal(m, c, E1 * s - E2 * 0.75 + N * 0.2, 0.25, 0.1, p); m.sphere(at(c, 0.2 * s, 0.16, 0.12), 0.04, "gold"); m.sphere(at(c, 0.12 * s, -0.1, 0.09), 0.026, "gold"); m.capsule(at(c, 0, 0.12, 0.06), at(c, 0.09 * s, 0.32, 0.08), 0.012, None, "dark"); m.sphere(at(c, 0.09 * s, 0.33, 0.08), 0.022, "dark")
    m.capsule(at(c, 0, -0.14, 0.05), at(c, 0, 0.13, 0.05), 0.035, None, "dark")
    return m, at(c, 0, 0.06), 0.2


def goatsbeard(p, v):
    m = KModel(); c = stalk(m, 0.56) + V(0, 0.18, 0)
    m.ellipsoid(at(c, 0, 0.02), (0.15, 0.19, 0.13), p, R=np.stack([E1, E2, np.cross(E1, E2)], 1).astype(f32)); m.ellipsoid(at(c, 0, -0.09, 0.08), (0.085, 0.075, 0.075), "gp0" if p != "gp0" else "cream", R=np.stack([E1, E2, np.cross(E1, E2)], 1).astype(f32))
    for s in (-1, 1):
        petal(m, at(c, 0.12 * s, 0.07), E1 * s - E2 * 0.15, 0.17, 0.055, p); q = at(c, 0.07 * s, 0.17)
        for j in range(5):
            a = 0.25 + j * 0.62; e = at(c, s * (0.07 + 0.13 * math.sin(a)), 0.17 + 0.15 * (1 - math.cos(a)) * 0.8 + 0.03 * j - 0.05 * max(0, j - 3)); m.capsule(q, e, 0.04 - 0.005 * j, None, "straw"); q = e
        m.sphere(at(c, 0.065 * s, 0.05, 0.125), 0.028, "dark"); m.sphere(at(c, 0.03 * s, -0.08, 0.155), 0.012, "dark")
    for i in range(5):
        m.capsule(at(c, 0.02 * (i - 2), -0.15, 0.06), at(c, 0.012 * (i - 2), -0.3 + 0.02 * abs(i - 2), 0.06), 0.022, 0.006, "gp0" if p != "gp0" else "cream")
    return m, at(c, 0, 0.08), 0.12


KINDS = [sunpuff, tidecup, emberlily, moonthistle, glimbell, clockrose, palmfern, heartsease, whistlepipe, saturnia, butterfly, goatsbeard]


def bloom(k, c):
    m, mid, r = KINDS[k](f"gp{c}", c)
    if c == 7:
        stars(m, mid, r * 1.15, 13, k + 5)
    return m


def bed(wet):
    m = KModel(); g = rng(4)
    for s in (-1, 1):
        m.box((0.46 * s, 0.06, 0), (0.03, 0.08, 0.49), "wood", r=0.01); m.box((0, 0.06, 0.46 * s), (0.49, 0.08, 0.03), "wood_l", r=0.01)
    m.box((0, 0.04, 0), (0.44, 0.05, 0.44), "mud" if wet else "soil", r=0.02)
    for i in range(3):
        m.capsule((-0.36, 0.085, -0.27 + 0.27 * i), (0.36, 0.085, -0.27 + 0.27 * i), 0.045, None, "mud" if wet else "soil")
    for _ in range(9 if wet else 7):
        x, z = g.uniform(-0.36, 0.36), g.uniform(-0.36, 0.36); m.sphere((x, 0.12, z), 0.022 if wet else 0.026, "gleam" if wet else "stone")
    return m


def raked():
    """Ground that has not been dug yet."""
    m = KModel()
    for sx in (-1, 1):
        for sz in (-1, 1):
            m.cyl((0.42 * sx, 0, 0.42 * sz), (0.42 * sx, 0.16, 0.42 * sz), 0.025, "wood_l")
    for s in (-1, 1):
        m.capsule((0.42 * s, 0.13, -0.42), (0.42 * s, 0.13, 0.42), 0.008, None, "chalk"); m.capsule((-0.42, 0.13, 0.42 * s), (0.42, 0.13, 0.42 * s), 0.008, None, "chalk")
    return m


def seedling(n):
    m = KModel()
    if n == 0:
        m.ellipsoid((0, 0.02, 0), (0.13, 0.05, 0.13), "soil"); m.cyl(E1 * 0.2, E1 * 0.2 + V(0, 0.26, 0), 0.014, "wood_l"); m.box(E1 * 0.2 + V(0, 0.27, 0), (0.07, 0.05, 0.07), "chalk", r=0.01)
    elif n == 1:
        m.capsule((0, 0, 0), (0, 0.13, 0), 0.02, None, "stem")
        for s in (-1, 1):
            petal(m, V(0, 0.12, 0), E1 * s + V(0, 0.7, 0), 0.17, 0.055, "stem", 0.028)
    else:
        c = stalk(m, 0.46, leaves=4) + V(0, 0.06, 0); m.ellipsoid(c, (0.085, 0.13, 0.085), "stem")
        for i in range(4):
            a = i * TAU / 4 + 0.4; m.capsule(c + V(math.cos(a) * 0.07, -0.06, math.sin(a) * 0.07), c + V(math.cos(a) * 0.03, 0.13, math.sin(a) * 0.03), 0.022, 0.01, "leaf")
        m.sphere(c + V(0, 0.13, 0), 0.03, "gleam")
    return m


def shed():
    """The shed. Smaller than a house, larger than a hat. The roof has got a garden of its own."""
    m = KModel(); g = rng(9)
    m.box((0, 0.42, 0), (0.5, 0.42, 0.4), "wood_l", r=0.01)
    for i in range(6):
        for f in ((lambda u, y: (u, y, 0.405), (0.006, 0.4, 0.006)),):
            m.box(f[0](-0.4 + 0.16 * i, 0.42), f[1], "wood", r=0.0)
    for s in (-1, 1):
        m.box((0, 0.98, 0.24 * s), (0.6, 0.035, 0.33), "wood_l", R=tilt("x", 0.62 * s), r=0.01)
    for _ in range(64):
        x, z = g.uniform(-0.55, 0.55), g.uniform(-0.42, 0.42); y = 1.17 - abs(z) * 0.72; m.sphere((x, y, z), g.uniform(0.05, 0.1), "lf" if _ % 3 else "lf2")
    for i in range(12):
        x, z = g.uniform(-0.5, 0.5), g.uniform(0.0, 0.4); m.sphere((x, 1.26 - abs(z) * 0.72, z), 0.042, f"gp{i % 7}")
    m.box((-0.12, 0.36, 0.41), (0.17, 0.33, 0.02), "wood", r=0.01); m.sphere((0.0, 0.36, 0.44), 0.025, "gold"); m.box((0.29, 0.52, 0.41), (0.1, 0.1, 0.015), "amber", r=0.01); m.box((0.29, 0.52, 0.425), (0.012, 0.1, 0.008), "wood", r=0); m.box((0.29, 0.52, 0.425), (0.1, 0.012, 0.008), "wood", r=0)
    m.box((0.29, 0.36, 0.46), (0.14, 0.05, 0.05), "wood_l", r=0.01)
    for i in range(3):
        m.sphere((0.2 + 0.09 * i, 0.46, 0.47), 0.05, f"gp{(1, 2, 3)[i]}")
    return m


def can():
    m = KModel(); m.cyl((0, 0, 0), (0, 0.26, 0), 0.16, "teal2", r2=0.14); m.torus((0, 0.26, 0), 0.14, 0.018, "teal2"); m.capsule(E1 * 0.13 + V(0, 0.08, 0), E1 * 0.36 + V(0, 0.32, 0), 0.03, 0.024, "teal2"); m.cyl(E1 * 0.35 + V(0, 0.31, 0), E1 * 0.41 + V(0, 0.36, 0), 0.035, "brass", r2=0.06)
    for i in range(6):
        a, b = i / 6 * math.pi, (i + 1) / 6 * math.pi; m.capsule(V(0, 0.24 + 0.16 * math.sin(a), 0) - E1 * 0.13 * math.cos(a), V(0, 0.24 + 0.16 * math.sin(b), 0) - E1 * 0.13 * math.cos(b), 0.016, None, "brass")
    return m


def rocket(m, p, s, a, b, lean=0.0, stick=0.5):
    u = unit(V(0, 1, 0) + E1 * lean); m.capsule(p - u * stick * s, p + u * 0.1 * s, 0.018, None, "wood_l"); m.cyl(p, p + u * 0.42 * s, 0.085 * s, a); m.cyl(p + u * 0.14 * s, p + u * 0.2 * s, 0.09 * s, b); m.cyl(p + u * 0.42 * s, p + u * 0.6 * s, 0.115 * s, b, r2=0.008); return p + u * 0.6 * s


def rockets():
    """What Fuse Wetherby has got in the cart today."""
    m = KModel(); m.box((0, 0.36, 0), (0.62, 0.05, 0.36), "wood_l", r=0.01)
    for s in (-1, 1):
        m.box((0, 0.48, 0.34 * s), (0.62, 0.1, 0.025), "lower", r=0.01); m.box((0.6 * s, 0.48, 0), (0.025, 0.1, 0.34), "lower", r=0.01); m.torus((-0.05, 0.22, 0.42 * s), 0.2, 0.035, "gold", axis=(0, 0, 1)); m.sphere((-0.05, 0.22, 0.44 * s), 0.05, "gold")
        for i in range(4):
            a = i * math.pi / 4; m.capsule((-0.05 - 0.2 * math.cos(a), 0.22 - 0.2 * math.sin(a), 0.42 * s), (-0.05 + 0.2 * math.cos(a), 0.22 + 0.2 * math.sin(a), 0.42 * s), 0.014, None, "gold")
    m.capsule((0.6, 0.38, 0.2), (1.0, 0.28, 0.2), 0.025, None, "wood"); m.capsule((0.6, 0.38, -0.2), (1.0, 0.28, -0.2), 0.025, None, "wood")
    for i, (x, z, a, b, s, l) in enumerate(((-0.42, -0.16, "gp1", "gp2", 1.05, -0.12), (-0.18, -0.12, "gp3", "gp0", 1.25, 0.05), (0.1, -0.18, "gp6", "gp2", 1.1, 0.1), (0.4, -0.12, "gp5", "gp0", 1.0, 0.16), (-0.3, 0.14, "gp2", "gp1", 0.85, -0.1), (0.0, 0.16, "gp0", "gp1", 0.95, 0.0), (0.28, 0.16, "gp4", "gp3", 0.85, 0.12))):
        rocket(m, V(x, 0.62, z), s, a, b, l)
    return m


def mortar():
    m = KModel(); m.box((0, 0.06, 0), (0.34, 0.06, 0.34), "wood", r=0.02)
    for x, z, h, a in ((-0.15, -0.12, 0.42, "gp1"), (0.15, -0.12, 0.52, "gp3"), (0.0, 0.15, 0.36, "gp2")):
        m.cyl((x, 0.1, z), (x, 0.1 + h, z), 0.1, a); m.torus((x, 0.1 + h, z), 0.1, 0.02, "gold"); m.cyl((x, 0.1 + h - 0.01, z), (x, 0.105 + h, z), 0.08, "dark"); m.torus((x, 0.2, z), 0.102, 0.012, "gp0")
    return m


def tube(c):
    """One tube, one colour, large enough to be hit in a hurry."""
    m = KModel(); m.box((0, 0.05, 0), (0.26, 0.05, 0.26), "wood", r=0.02); m.cyl((0, 0.08, 0), (0, 0.62, 0), 0.17, f"gp{c}"); m.torus((0, 0.62, 0), 0.17, 0.035, "gold"); m.cyl((0, 0.61, 0), (0, 0.625, 0), 0.14, "dark"); m.torus((0, 0.22, 0), 0.172, 0.02, "gp0"); m.torus((0, 0.45, 0), 0.172, 0.02, "gp0")
    for s in (-1, 1):
        m.capsule(E1 * 0.24 * s + V(0, 0.08, 0), E1 * 0.15 * s + V(0, 0.34, 0), 0.025, None, "wood_l")
    return m


def bubble():
    """Mostly nothing."""
    m = KModel(); c = V(0, 0.55, 0); m.torus(c, 0.36, 0.028, "gp3", axis=N); m.torus(c + N * 0.01, 0.325, 0.014, "gp0", axis=N)
    for i in range(7):
        a = 1.7 + i * 0.2; m.sphere(c + way(a) * 0.24, 0.032, "gleam")
    for a, k in ((5.0, "gp6"), (5.3, "gp6"), (5.6, "gp5"), (5.9, "gp2"), (6.2, "gp1")):
        m.sphere(c + way(a) * 0.255, 0.024, k)
    return m


def oneleft(lit=False):
    """The one that does not want to. Taller than you are, blue, with a flowerpot for a foot."""
    m = KModel(); m.cyl((0, 0, 0), (0, 0.26, 0), 0.2, "crust", r2=0.27); m.torus((0, 0.26, 0), 0.27, 0.035, "crust"); m.cyl((0, 0.25, 0), (0, 0.27, 0), 0.24, "soil"); top = rocket(m, V(0, 0.42, 0), 1.75, "gp3", "gp0", stick=0.08)
    for s in (-1, 1):
        m.sphere(V(0, 0.89, 0) + E1 * 0.06 * s + N * 0.14, 0.032, "dark")
    m.torus(V(0, 0.82, 0) + N * 0.13, 0.03, 0.01, "dark", axis=N)
    petal(m, V(0, 0.26, 0) + E1 * 0.16, E1 + V(0, 1.1, 0), 0.3, 0.07, "stem", 0.03); petal(m, V(0, 0.26, 0) - E1 * 0.16, -E1 + V(0, 1.1, 0), 0.26, 0.07, "stem", 0.03); m.sphere(V(0, 0.5, 0) + E1 * 0.36, 0.06, "gp1")
    if lit:
        m.sphere(top, 0.05, "gleam")
    return m


GARDEN = {
    **{f"gd_{k}_{c}": (L(bloom, k, c), 84, 96, 22) for k in range(12) for c in range(8)},
    "gd_bed": (L(bed, 0), 90, 70, 28), "gd_bedw": (L(bed, 1), 90, 70, 28), "gd_raked": (raked, 90, 70, 28), "gd_s0": (L(seedling, 0), 60, 60, 20), "gd_s1": (L(seedling, 1), 60, 60, 20), "gd_s2": (L(seedling, 2), 70, 80, 20),
    "gd_shed": (shed, 130, 130, 40), "gd_can": (can, 70, 60, 20), "rk_cart": (rockets, 140, 120, 40), "rk_tube": (mortar, 80, 80, 26), **{f"rk_t{c}": (L(tube, c), 60, 70, 22) for c in (1, 2, 3)}, "rk_bubble": (bubble, 60, 70, 10), "rk_shy": (oneleft, 90, 130, 24), "rk_shy2": (L(oneleft, True), 90, 130, 24),
}
base.P.update(GARDEN)

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main(a[1:] or [*GARDEN] if a[:1] == ["sheet"] else a)
