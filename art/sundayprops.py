"""The Sunday House: a playroom for a big one and a small one. Walls of building bricks that one can look over, plates and gates in three colours (and three
shapes, for those who do not see colours), mouse holes, railings, paper floor, and a tin cat. Registers into props.P after vaultprops.py."""
import sys

from vaultprops import *
from vaultprops import base, L, KModel, V, math, np, bx, TAU, sides

HUE = {"a": "rose", "b": "cyan", "c": "amber"}
DIM = {"a": "lower", "b": "upper", "c": "gold"}


def sign(m, c, at, r=0.12, flat=True, mat=None):
    """The mark of a colour: a ring, a square, or three balls."""
    x, y, z = at
    k = mat or HUE[c]
    if c == "a":
        m.torus((x, y, z), r, r * 0.3, k, axis=(0, 1, 0) if flat else (0.7, 0, 0.7))
    elif c == "b":
        m.box((x, y, z), (r * 0.95, r * 0.28 if flat else r * 0.95, r * 0.95), k, r=0.015)
    else:
        for i in range(3):
            a = i * TAU / 3 + math.pi / 4
            m.sphere((x + math.cos(a) * r * 0.8, y, z + math.sin(a) * r * 0.8), r * 0.5, k)


def bricks(v=0):
    """A wall made of what was in the box. Low enough to see over, for the big one."""
    m = KModel()
    sets = (("lower", "straw", "moss", "upper"), ("upper", "straw", "lower", "gold"), ("moss", "gold", "upper", "straw"), ("straw", "lower", "gold", "moss"))[v]
    n = 0
    for lay in range(2):
        y = 0.17 + 0.33 * lay
        for i in (-1, 1):
            c = (0, y, 0.25 * i) if (lay + v) % 2 else (0.25 * i, y, 0)
            h = (0.495, 0.16, 0.245) if (lay + v) % 2 else (0.245, 0.16, 0.495)
            m.box(c, h, sets[n % 4], r=0.03)
            n += 1
    if v == 1:
        m.sphere((0.2, 0.75, 0.2), 0.1, "chalk")
    if v == 3:
        m.box((-0.12, 0.78, 0.1), (0.13, 0.13, 0.13), "chalk", r=0.02)
    return m


def light(c, on):
    """For anybody. As big as a saucer."""
    m = KModel()
    y = 0.02 if on else 0.06
    m.cyl((0, 0, 0), (0, 0.02, 0), 0.38, "stone")
    m.cyl((0, y - 0.01, 0), (0, y + 0.03, 0), 0.3, HUE[c] if on else DIM[c])
    sign(m, c, (0, y + 0.05, 0), 0.14, mat="chalk")
    return m


def heavy(c, on):
    """For the big one. It has got rivets, and a foot on it."""
    m = KModel()
    y = 0.03 if on else 0.12
    m.box((0, 0.01, 0), (0.47, 0.02, 0.47), "stone", r=0.01)
    m.box((0, y, 0), (0.42, 0.045, 0.42), HUE[c] if on else DIM[c], r=0.02)
    for x in (-0.34, 0.34):
        for z in (-0.34, 0.34):
            m.sphere((x, y + 0.045, z), 0.045, "metal")
    m.box((0, y + 0.04, 0), (0.25, 0.012, 0.25), "metal", r=0.02)
    sign(m, c, (0, y + 0.075, 0), 0.15, mat="chalk")
    return m


def gate(c, up, turned=0):
    """Pegs that go up and down. The turned kind is made of iron, stands open, and shuts when somebody steps on the plate."""
    m = KModel()
    k = HUE[c]
    peg = "metal" if turned else "wood"
    if not up:
        m.box((0, 0.0, 0), (0.47, 0.015, 0.47), "metal" if turned else "wood", r=0.01)
        for x in (-0.3, 0, 0.3):
            for z in (-0.3, 0, 0.3):
                m.cyl((x, 0.01, z), (x, 0.035, z), 0.085, DIM[c])
        sign(m, c, (0, 0.06, 0), 0.13, mat=k)
        return m
    for x in (-0.3, 0, 0.3):
        for z in (-0.3, 0, 0.3):
            if abs(x) + abs(z) == 0:
                continue
            m.capsule((x, 0, z), (x, 0.62, z), 0.075, 0.07, peg)
            m.sphere((x, 0.68, z), 0.09, k)
    m.box((0, 0.36, 0), (0.4, 0.05, 0.4), DIM[c], r=0.02)
    m.capsule((0, 0.36, 0), (0, 0.8, 0), 0.07, None, peg)
    sign(m, c, (0, 0.95, 0), 0.17, mat=k)
    return m


def hole(ax):
    """A mouse hole. Somebody has painted a front door round it."""
    m = KModel()
    y = 0.44
    side = (lambda a, h, d: V(d, h, a)) if ax == "x" else (lambda a, h, d: V(a, h, d))
    size = (lambda a, h, d: tuple(side(a, h, d)))
    for s in (-1, 1):
        m.box(side(0.36 * s, 0.33, 0), size(0.135, 0.33, 0.49), "straw", r=0.03)
    m.box(side(0, 0.56, 0), size(0.49, 0.1, 0.49), "lower", r=0.03)
    m.box(side(0, 0.2, 0), size(0.23, 0.2, 0.4), "dark", r=0.0)
    for s in (-1, 1):
        m.capsule(side(0.23 * s, 0, 0.5), side(0.23 * s, 0.34, 0.5), 0.035, None, "chalk")
    m.capsule(side(-0.23, 0.36, 0.5), side(0.23, 0.36, 0.5), 0.04, None, "chalk")
    m.sphere(side(0, y + 0.09, 0.5), 0.05, "gold")
    m.capsule(side(0.3, 0.66, 0), side(0.3, 0.9, 0), 0.05, None, "stone")
    return m


def rail(ax):
    """Too high for stepping over. One can be thrown."""
    m = KModel()
    P = (lambda a, y: (0, y, a)) if ax == "x" else (lambda a, y: (a, y, 0))
    for a in (-0.42, -0.14, 0.14, 0.42):
        m.capsule(P(a, 0), P(a, 0.5), 0.045, None, "chalk")
        m.sphere(P(a, 0.56), 0.06, "gold")
    for y in (0.18, 0.42):
        m.capsule(P(-0.49, y), P(0.49, y), 0.035, None, "chalk")
    return m


def sheet_():
    """Newspaper, and nothing under it."""
    m = KModel()
    m.box((0, 0.0, 0), (0.48, 0.012, 0.48), "chalk", r=0.0)
    for i in range(6):
        m.box((-0.22, 0.014, -0.36 + 0.13 * i), (0.17, 0.003, 0.028), "stone", r=0.0)
        if i != 1 and i != 2:
            m.box((0.22, 0.014, -0.36 + 0.13 * i), (0.17, 0.003, 0.028), "stone", r=0.0)
    m.box((0.22, 0.014, -0.165), (0.16, 0.004, 0.095), "dark", r=0.0)
    m.capsule((-0.47, 0.012, 0.1), (0.1, 0.014, 0.46), 0.008, None, "stone_l")
    return m


def mat_(on=0):
    """The way out: a door mat, with two pairs of feet on it."""
    m = KModel()
    m.box((0, 0.01, 0), (0.46, 0.025, 0.46), "gold" if on else "moss", r=0.02)
    m.box((0, 0.025, 0), (0.39, 0.02, 0.39), "amber" if on else "straw", r=0.02)
    for x, r in ((-0.17, 0.075), (0.0, 0.075), (0.18, 0.045), (0.28, 0.045)):
        m.ellipsoid((x, 0.05, 0.02), (r, 0.015, r * 2.1), "wood")
    return m


def cat(d=0):
    """A tin cat on a stand, with a key in its back. It looks at one thing."""
    m = KModel()
    f = (V(1, 0, 0), V(0, 0, 1), V(-1, 0, 0), V(0, 0, -1))[d]
    s = V(-f[2], 0, f[0])
    Y = V(0, 1, 0)
    m.cyl((0, 0, 0), (0, 0.12, 0), 0.4, "lower")
    m.cyl((0, 0.12, 0), (0, 0.16, 0), 0.34, "gold")
    m.ellipsoid(Y * 0.44 - f * 0.05, (0.25, 0.3, 0.25), "metal")
    m.sphere(Y * 0.84 + f * 0.1, 0.24, "metal")
    for q in (-1, 1):
        m.cyl(Y * 0.98 + f * 0.06 + s * 0.14 * q, Y * 1.2 + f * 0.05 + s * 0.17 * q, 0.09, "metal", r2=0.01)
        m.sphere(Y * 0.88 + f * 0.3 + s * 0.1 * q, 0.06, "lime")
        m.sphere(Y * 0.88 + f * 0.35 + s * 0.1 * q, 0.026, "dark")
        m.capsule(Y * 0.16 + f * 0.18 + s * 0.13 * q, Y * 0.42 + f * 0.16 + s * 0.13 * q, 0.07, None, "metal")
        for k in (-1, 1):
            m.capsule(Y * 0.79 + f * 0.31 + s * 0.05 * q, Y * (0.79 + 0.04 * k) + f * 0.33 + s * 0.24 * q, 0.012, None, "chalk")
    m.sphere(Y * 0.8 + f * 0.34, 0.035, "rose")
    m.capsule(Y * 0.3 - f * 0.25, Y * 0.72 - f * 0.42, 0.05, 0.035, "metal")
    m.capsule(Y * 0.5 - f * 0.25, Y * 0.5 - f * 0.42, 0.03, None, "gold")
    m.torus(Y * 0.5 - f * 0.45 + s * 0.08, 0.07, 0.025, "gold", axis=tuple(f))
    m.torus(Y * 0.5 - f * 0.45 - s * 0.08, 0.07, 0.025, "gold", axis=tuple(f))
    return m


def look_():
    """What the cat is looking at."""
    m = KModel()
    for x in (-0.3, 0, 0.3):
        for z in (-0.3, 0, 0.3):
            if (x == 0) == (z == 0):
                m.cyl((x, 0, z), (x, 0.012, z), 0.07, "lime")
    return m


def lands():
    """Where the small one comes down."""
    m = KModel()
    for i in range(4):
        a = i * TAU / 4
        c, s = math.cos(a), math.sin(a)
        m.capsule((c * 0.42, 0.01, s * 0.42), (c * 0.2, 0.012, s * 0.2), 0.03, 0.05, "chalk")
    m.torus((0, 0.01, 0), 0.13, 0.03, "gold")
    return m


SUN = {f"vdbrick{i}": (L(bricks, i), 76, 74, 22) for i in range(4)}
for c_ in "abc":
    for o_ in (0, 1):
        SUN[f"v_dl_{c_}{o_}"] = (L(light, c_, o_), 70, 50, 24)
        SUN[f"v_dh_{c_}{o_}"] = (L(heavy, c_, o_), 74, 52, 24)
    for t_ in (0, 1):
        SUN[f"vdgate_{c_}{t_}"] = (L(gate, c_, 1, t_), 72, 84, 22)
        SUN[f"v_dg_{c_}{t_}"] = (L(gate, c_, 0, t_), 72, 48, 22)
SUN.update({"vdhole_x": (L(hole, "x"), 76, 80, 22), "vdhole_y": (L(hole, "y"), 76, 80, 22), "vdrail_x": (L(rail, "x"), 76, 64, 22), "vdrail_y": (L(rail, "y"), 76, 64, 22), "v_dnews": (sheet_, 76, 50, 24),
            "v_dmat0": (L(mat_, 0), 74, 50, 24), "v_dmat1": (L(mat_, 1), 74, 50, 24), "v_dlook": (look_, 70, 48, 24), "v_dland": (lands, 72, 48, 24), **{f"vdcat{i}": (L(cat, i), 76, 104, 22) for i in range(4)}})
base.P.update(SUN)

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main(a[1:] or [*SUN] if a[:1] == ["sheet"] else a)
