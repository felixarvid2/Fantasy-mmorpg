"""What stands about where animals push each other over a rope: a small ring, a cup that somebody has moved into, a sandwich. Registers into props.P after hatprops.py."""
import sys

from hatprops import *
from hatprops import base, L, KModel, V, math, np

TAU = 2 * math.pi


def ring_(r=1.25, n=8):
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.05, 0), r + 0.08, "rose")
    m.cyl((0, 0, 0), (0, 0.075, 0), r, "sand")
    P = [(math.cos(a) * (r + 0.1), math.sin(a) * (r + 0.1)) for a in (TAU * (i + 0.5) / n for i in range(n))]
    for i, (x, z) in enumerate(P):
        m.capsule((x, 0, z), (x, 0.34, z), 0.045, None, "wood")
        m.sphere((x, 0.385, z), 0.062, "gold")
        u, v = P[(i + 1) % n]
        if i == 1:                                                           # the way in
            continue
        for q in range(4):
            f = lambda t: (x + (u - x) * t, 0.30 - 0.08 * math.sin(math.pi * t), z + (v - z) * t)
            m.capsule(f(q / 4), f(q / 4 + 0.25), 0.024, None, "wall" if i % 2 else "cloth")
    return m


def cup(nest=0):
    m = KModel()
    m.box((0, 0.14, 0), (0.42, 0.14, 0.42), "marble", r=0.03)
    m.cyl((0, 0.28, 0), (0, 0.36, 0), 0.26, "gold")
    m.cyl((0, 0.36, 0), (0, 0.6, 0), 0.075, "gold")
    m.sphere((0, 0.5, 0), 0.11, "gold")
    m.cyl((0, 0.6, 0), (0, 1.1, 0), 0.2, "gold", r2=0.42)
    m.torus((0, 1.1, 0), 0.41, 0.035, "gold")
    m.cyl((0, 1.08, 0), (0, 1.1, 0), 0.38, "dark")
    for s in (-1, 1):
        m.torus((0.42 * s, 0.88, -0.42 * s), 0.17, 0.04, "gold", axis=(0.7, 0, 0.7))
    if nest:
        r = np.random.default_rng(3)
        for i in range(40):
            a, b = r.random() * TAU, r.random() * 0.12
            x, z = math.cos(a) * (0.3 + b), math.sin(a) * (0.3 + b)
            m.capsule((x, 1.08 + b, z), (x + 0.2 * math.cos(a + 1.5), 1.14 + b * r.random(), z + 0.2 * math.sin(a + 1.5)), 0.018, None, "straw")
        for a in (0.4, 2.5, 4.4):
            m.ellipsoid((0.12 * math.cos(a), 1.16, 0.12 * math.sin(a)), (0.085, 0.11, 0.085), "wall")
    return m


def sandwich():
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.04, 0), 0.42, "wall")
    for y, c, h in ((0.08, "straw", 0.05), (0.15, "leaf", 0.025), (0.19, "amber", 0.02), (0.23, "cloth", 0.02), (0.30, "straw", 0.05)):
        m.box((0, y, 0), (0.24 if c != "leaf" else 0.27, h, 0.2 if c != "leaf" else 0.23), c, r=0.03)
    m.capsule((0.02, 0.3, 0), (0.02, 0.58, 0), 0.012, None, "wood")
    m.sphere((0.02, 0.42, 0), 0.06, "lime")
    return m


def scale_():
    """A weighing machine for animals, with a dial that has opinions."""
    m = KModel()
    m.box((0, 0.08, 0.1), (0.5, 0.08, 0.5), "metal", r=0.03)
    m.box((0, 0.17, 0.1), (0.42, 0.02, 0.42), "wood", r=0.01)
    m.capsule((-0.36, 0.1, -0.36), (-0.36, 1.25, -0.36), 0.06, None, "metal")
    m.cyl((-0.42, 1.4, -0.42), (-0.24, 1.4, -0.24), 0.32, "gold")
    m.cyl((-0.25, 1.4, -0.25), (-0.21, 1.4, -0.21), 0.26, "wall")
    m.capsule((-0.19, 1.4, -0.19), (-0.14, 1.57, -0.24), 0.02, None, "cloth")
    return m


NEW = {"rp_ring": (ring_, 150, 110, 46), "rp_cup": (cup, 84, 92, 26), "rp_cupnest": (lambda: cup(1), 84, 96, 26), "rp_sandwich": (sandwich, 52, 48, 18), "rp_scale": (scale_, 84, 108, 26)}
base.P.update(NEW)

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main(a[1:] or [*NEW] if a[:1] == ["sheet"] else a)
