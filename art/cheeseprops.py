"""What a Cheese War needs: the cheese, seen from every side while it rolls, two gates, flags, benches, and four things to pick up.
Registers into props.P after villageprops.py. `python cheeseprops.py sheet [names]` writes a contact sheet."""
import sys

from villageprops import *
from villageprops import base, L, KModel, rot, V, math, np, F, Q, bx, face, f32, TAU, rng, ruled, planks

base.RAMP.update(rind=(45, 7, (0.3, 0.84), 0.16), curd=(88, 7, (0.52, 0.99), 0.1), wax=(22, 6, (0.26, 0.68), 0.18), upper=(245, 7, (0.26, 0.86), 0.12), lower=(25, 7, (0.28, 0.82), 0.16), geese=(80, 5, (0.62, 1.0), 0.015))
for k_, a_ in dict(rind=dict(gain=0.92, bias=0.06, bump=0.35, bump_freq=7), curd=dict(gain=0.74, bias=0.2, bump=0.15, bump_freq=6), wax=dict(gain=0.9, bias=0.08, spec=0.4, shine=16), upper=dict(gain=0.95, bias=0.06), lower=dict(gain=0.95, bias=0.06), geese=dict(gain=0.7, bias=0.28)).items():
    base.MATS[k_] = base.Material(k_, **a_)
    base.MATS[k_ + "_d"] = base.Material(k_, gain=0.62, bias=-0.04)
    base.MATS[k_ + "_l"] = base.Material(k_, gain=0.9, bias=0.22)
R0, HALF = 1.0, 0.42
SIDE = ("upper", "lower")


def cheese(i=0):
    """It looks the same after a third of a turn, so eight pictures are enough for ever."""
    m = KModel()
    t = -i / 8 * TAU / 3
    c = V(0, R0, 0)
    P = lambda a, r, z: c + V(math.cos(a + t) * r, math.sin(a + t) * r, z)
    m.cyl(c + V(0, 0, -HALF), c + V(0, 0, HALF), R0, "rind")
    for s in (-1, 1):
        m.torus(c + V(0, 0, s * (HALF - 0.05)), R0 - 0.05, 0.075, "rind", axis=(0, 0, 1))
        m.cyl(c + V(0, 0, s * (HALF - 0.02)), c + V(0, 0, s * (HALF + 0.05)), R0 - 0.12, "curd")
        m.cyl(c + V(0, 0, s * (HALF + 0.03)), c + V(0, 0, s * (HALF + 0.075)), 0.24, "wax")
        for q in range(3):
            a = q * TAU / 3
            for da, r, k in ((0.2, 0.62, 0.115), (0.85, 0.42, 0.075), (1.25, 0.7, 0.085), (1.7, 0.52, 0.05)):   # the holes
                m.cyl(P(a + da, r, s * (HALF + 0.045)), P(a + da, r, s * (HALF + 0.058)), k, "rind_d")
                m.torus(P(a + da, r, s * (HALF + 0.055)), k, 0.014, "curd_l", axis=(0, 0, 1))
            m.capsule(P(a, 0, s * (HALF + 0.085)), P(a, 0.15, s * (HALF + 0.085)), 0.03, None, "gold")
    for q in range(3):                                                                                   # three bands of wax round the rim
        a = q * TAU / 3 + 0.5
        d = V(math.cos(a + t), math.sin(a + t), 0)
        u = V(-math.sin(a + t), math.cos(a + t), 0)
        m.box(c + d * (R0 - 0.01), (0.035, 0.13, HALF - 0.06), "wax", R=np.stack([d, u, V(0, 0, 1)], 1).astype(f32), r=0.02)
        for z in (-0.2, 0.05, 0.24):
            p = c + V(math.cos(a + t + 1.0 + z), math.sin(a + t + 1.0 + z), 0) * (R0 - 0.01)
            m.sphere(p + V(0, 0, z), 0.05, "rind_d")
    return m


def gate(k=0):
    """An arch over the road, with a cheese on top that nobody has ever won."""
    m = KModel()
    c = SIDE[k]
    for z in (-2.15, 2.15):
        m.box((0, 0.16, z), (0.3, 0.16, 0.3), "stone", r=0.05)
        m.box((0, 1.45, z), (0.17, 1.3, 0.17), "wood", r=0.03)
        for i in range(5):
            m.box((0, 0.5 + i * 0.5, z), (0.182, 0.12, 0.182), c if i % 2 == 0 else "chalk", r=0.02)
        m.sphere((0, 2.95, z), 0.19, "gold")
    n = 14
    pt = lambda i: V(0, 2.55 + 0.5 * math.sin(i / n * math.pi), -2.15 + 4.3 * i / n)
    for i in range(n):
        m.capsule(pt(i), pt(i + 1), 0.13, None, c if i % 2 else "chalk")
        q = (pt(i) + pt(i + 1)) / 2
        m.box(q + V(0, -0.27, 0), (0.02, 0.14, 0.09), ("sunny", c, "chalk")[i % 3], r=0.02)
    y = 3.35
    m.cyl((-0.16, y, 0), (0.16, y, 0), 0.36, "rind")
    for s in (-1, 1):
        m.cyl((s * 0.14, y, 0), (s * 0.19, y, 0), 0.3, "curd")
        for a, r, h in ((0.4, 0.17, 0.05), (2.2, 0.15, 0.07), (4.3, 0.18, 0.045)):
            m.cyl((s * 0.18, y + math.sin(a) * r, math.cos(a) * r), (s * 0.2, y + math.sin(a) * r, math.cos(a) * r), h, "rind_d")
    return m


def flag(k=0):
    m = KModel()
    c = SIDE[k]
    m.cyl((0, 0, 0), (0, 0.12, 0), 0.2, "stone")
    m.capsule(Q(0, 0), Q(0, 2.5), 0.05, 0.035, "wood")
    m.sphere(Q(0, 2.56), 0.08, "gold")
    for i in range(9):
        x = 0.06 + i * 0.11
        w = 0.05 * math.sin(i * 0.9)
        h = 0.36 - (0.0 if i < 7 else 0.09 * (i - 6))
        bx(m, x + 0.05, 2.06 - 0.012 * i, w, 0.062, h, 0.018, c, r=0.01)
    m.cyl(Q(0.45, 2.04, -0.08), Q(0.45, 2.04, 0.1), 0.2, "curd")
    for x, y, r in ((0.38, 2.1, 0.05), (0.52, 2.0, 0.06), (0.43, 1.94, 0.035)):
        m.cyl(Q(x, y, 0.09), Q(x, y, 0.115), r, "rind_d")
    return m


def stand():
    """Three rows of benches. Everybody has sat in the same place since they were small."""
    m = KModel()
    for i in range(3):
        y, z = 0.3 + 0.42 * (2 - i), -0.75 + i * 0.62
        m.box((0, y, z), (3.0, 0.05, 0.27), "plank", r=0.02)
        m.box((0, y - 0.2, z + 0.24), (3.0, 0.16, 0.03), "upper" if i % 2 else "lower", r=0.01)
        for x in (-2.8, -1.4, 0, 1.4, 2.8):
            m.box((x, y / 2, z), (0.06, y / 2, 0.2), "wood", r=0.02)
    return ruled(m, planks({"plank"}, 0.2))


def mustard():
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.5, 0), 0.26, "gold", r2=0.29)
    m.cyl((0, 0.13, 0), (0, 0.37, 0), 0.285, "chalk", r2=0.293)
    m.cyl((0, 0.5, 0), (0, 0.56, 0), 0.24, "sunny")
    m.sphere(Q(0, 0.25, 0.27), 0.09, "lower")
    m.capsule(Q(0.05, 0.5), Q(0.24, 0.96), 0.03, None, "wood_l")
    m.sphere(Q(0.26, 0.98), 0.07, "wood_l")
    return m


def bell():
    m = KModel()
    m.cyl((0, 0.1, 0), (0, 0.55, 0), 0.34, "gold", r2=0.2)
    m.torus((0, 0.12, 0), 0.34, 0.05, "gold")
    m.ellipsoid((0, 0.55, 0), (0.2, 0.09, 0.2), "gold")
    m.sphere((0, 0.05, 0), 0.09, "dark")
    m.torus(Q(0, 0.72), 0.14, 0.045, "lower", axis=tuple(Q(0, 0, 1)))
    m.sphere(Q(0, 0.36, 0.29), 0.06, "chalk")
    return m


def cracker():
    m = KModel()
    g = rng(4)
    for i in range(4):
        a = g.uniform(0, 1.5)
        R = rot(yaw=a)
        y = 0.07 + i * 0.12
        x, z = g.uniform(-0.05, 0.05, 2)
        m.box((x, y, z), (0.3, 0.045, 0.3), "crumb" if i % 2 else "crust", R=R, r=0.03)
        for p in (-0.15, 0, 0.15):
            for q in (-0.15, 0, 0.15):
                m.sphere(V(x, y + 0.045, z) + R @ V(p, 0, q), 0.02, "rind_d")
    m.box((0, 0.6, 0), (0.2, 0.08, 0.16), "curd", R=rot(yaw=0.5), r=0.03)
    return m


def fondue():
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.05, 0), 0.24, "dark")
    m.sphere((0, 0.12, 0), 0.08, "amber")
    for i in range(3):
        a = i * TAU / 3
        m.capsule((math.cos(a) * 0.3, 0, math.sin(a) * 0.3), (math.cos(a) * 0.26, 0.3, math.sin(a) * 0.26), 0.025, None, "dark")
    m.cyl((0, 0.26, 0), (0, 0.56, 0), 0.3, "lower", r2=0.38)
    m.torus((0, 0.56, 0), 0.37, 0.035, "lower")
    m.cyl((0, 0.52, 0), (0, 0.575, 0), 0.34, "curd")
    m.capsule(Q(0.3, 0.5, 0.1), Q(0.36, 0.3, 0.13), 0.05, 0.035, "curd")
    m.capsule(Q(-0.1, 0.55), Q(-0.35, 1.0), 0.02, None, "metal")
    m.capsule(Q(-0.29, 0.9), Q(-0.4, 1.08), 0.035, None, "wood_l")
    return m


def ladder():
    """It has been lent since 1902."""
    m = KModel()
    for x in (-0.22, 0.22):
        m.capsule(Q(x, 0, 0.3), Q(x, 1.9, -0.1), 0.04, None, "wood")
    for i in range(6):
        t = (i + 0.7) / 6.6
        m.capsule(Q(-0.22, 1.9 * t, 0.3 - 0.4 * t), Q(0.22, 1.9 * t, 0.3 - 0.4 * t), 0.03, None, "wood_l")
    return m


CHEESE = {
    **{f"cw_c{i}": (L(cheese, i), 150, 140, 40) for i in range(8)}, "cw_gate0": (L(gate, 0), 240, 260, 80), "cw_gate1": (L(gate, 1), 240, 260, 80), "cw_flag0": (L(flag, 0), 110, 140, 24), "cw_flag1": (L(flag, 1), 110, 140, 24), "cw_stand": (stand, 270, 210, 84),
    "cw_mustard": (mustard, 60, 70, 20), "cw_bell": (bell, 64, 64, 22), "cw_cracker": (cracker, 64, 64, 24), "cw_fondue": (fondue, 80, 84, 26), "cw_ladder": (ladder, 70, 120, 26),
}
base.P.update(CHEESE)

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main(a[1:] or [*CHEESE] if a[:1] == ["sheet"] else a)
