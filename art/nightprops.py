"""A kitchen that opens at midnight: what one cooks with, what one cooks on, and what comes out of it. Registers into props.P after rumpprops.py."""
import sys

from rumpprops import *
from rumpprops import base, KModel, math, np

TAU = 2 * math.pi


# ---- raw things, each about as big as a head: fn(model, where, size)
def at(p, d):
    return (p[0] + d[0], p[1] + d[1], p[2] + d[2])


def mush(m, p, k=1.0):
    m.cyl(at(p, (0, 0, 0)), at(p, (0, 0.17 * k, 0)), 0.065 * k, "wall")
    m.ellipsoid(at(p, (0, 0.2 * k, 0)), (0.17 * k, 0.11 * k, 0.17 * k), "cloth")
    for a in (0.6, 2.2, 3.9, 5.2):
        m.sphere(at(p, (0.11 * k * math.cos(a), 0.255 * k, 0.11 * k * math.sin(a))), 0.03 * k, "wall")


def egg(m, p, k=1.0):
    m.ellipsoid(at(p, (0, 0.13 * k, 0)), (0.105 * k, 0.14 * k, 0.105 * k), "snow")


def fish(m, p, k=1.0):
    m.ellipsoid(at(p, (0, 0.11 * k, 0)), (0.2 * k, 0.09 * k, 0.075 * k), "slate")
    for s in (-1, 1):
        m.capsule(at(p, (-0.19 * k, 0.11 * k, 0)), at(p, (-0.3 * k, (0.11 + 0.08 * s) * k, 0)), 0.035 * k, None, "slate")
    m.sphere(at(p, (0.13 * k, 0.14 * k, 0.065 * k)), 0.022 * k, "dark")


def root(m, p, k=1.0):
    m.ellipsoid(at(p, (0, 0.13 * k, 0)), (0.13 * k, 0.13 * k, 0.13 * k), "rose")
    m.ellipsoid(at(p, (0, 0.07 * k, 0)), (0.09 * k, 0.1 * k, 0.09 * k), "wall")
    for a in (0, 2.1, 4.2):
        m.capsule(at(p, (0, 0.24 * k, 0)), at(p, (0.08 * k * math.cos(a), 0.38 * k, 0.08 * k * math.sin(a))), 0.026 * k, None, "leaf")


def leaf(m, p, k=1.0):
    for i in range(6):
        a = TAU * i / 6
        m.ellipsoid(at(p, (0.09 * k * math.cos(a), 0.1 * k, 0.09 * k * math.sin(a))), (0.1 * k, 0.09 * k, 0.1 * k), "leaf" if i % 2 else "lime")
    m.sphere(at(p, (0, 0.15 * k, 0)), 0.09 * k, "lime")


def flour(m, p, k=1.0):
    m.ellipsoid(at(p, (0, 0.13 * k, 0)), (0.15 * k, 0.16 * k, 0.12 * k), "straw")
    m.cyl(at(p, (0, 0.24 * k, 0)), at(p, (0, 0.3 * k, 0)), 0.09 * k, "straw", r2=0.11 * k)
    m.sphere(at(p, (0, 0.3 * k, 0)), 0.08 * k, "wall")


def milk(m, p, k=1.0):
    m.cyl(at(p, (0, 0, 0)), at(p, (0, 0.22 * k, 0)), 0.085 * k, "snow")
    m.cyl(at(p, (0, 0.22 * k, 0)), at(p, (0, 0.3 * k, 0)), 0.08 * k, "snow", r2=0.045 * k)
    m.cyl(at(p, (0, 0.3 * k, 0)), at(p, (0, 0.34 * k, 0)), 0.05 * k, "cyan")


def ember(m, p, k=1.0):
    q = [(0, 0.05), (0.09, 0.1), (0.15, 0.17), (0.17, 0.26)]
    for i in range(3):
        m.capsule(at(p, (q[i][0] * k - 0.08 * k, q[i][1] * k, 0)), at(p, (q[i + 1][0] * k - 0.08 * k, q[i + 1][1] * k, 0)), (0.075 - 0.012 * i) * k, None, "coral")
    m.capsule(at(p, (0.09 * k, 0.27 * k, 0)), at(p, (0.13 * k, 0.35 * k, 0)), 0.022 * k, None, "leaf")


def berry(m, p, k=1.0):
    for a, b, c in ((0, 0.07, 0.09), (0.1, 0.07, -0.05), (-0.1, 0.07, -0.05), (0, 0.17, 0)):
        m.sphere(at(p, (a * k, b * k, c * k)), 0.075 * k, "violet")
    m.capsule(at(p, (0, 0.22 * k, 0)), at(p, (0.05 * k, 0.31 * k, 0)), 0.018 * k, None, "leaf")


def ice(m, p, k=1.0):
    m.box(at(p, (0, 0.11 * k, 0)), (0.11 * k, 0.11 * k, 0.11 * k), "cyan", r=0.02)
    m.box(at(p, (0.12 * k, 0.06 * k, 0.12 * k)), (0.06 * k, 0.06 * k, 0.06 * k), "cyan", r=0.015)


RAW = {"mush": mush, "egg": egg, "fish": fish, "root": root, "leaf": leaf, "flour": flour, "milk": milk, "ember": ember, "berry": berry, "ice": ice}
HUE = {"mush": ("cloth", "wall"), "fish": ("slate", "rose"), "root": ("rose", "wall"), "leaf": ("leaf", "lime"), "ember": ("coral", "amber")}


def raw(k):
    m = KModel()
    RAW[k](m, (0, 0, 0), 1.25)
    return m


def crate(k):
    m = KModel()
    m.box((0, 0.22, 0), (0.4, 0.22, 0.4), "dark", r=0.02)
    for y in (0.08, 0.22, 0.36):
        for s in (-1, 1):
            m.box((0.41 * s, y, 0), (0.025, 0.055, 0.43), "wood", r=0.01)
            m.box((0, y, 0.41 * s), (0.43, 0.055, 0.025), "wood", r=0.01)
    r = np.random.default_rng(5)
    for x, z in ((-0.2, -0.2), (0.2, -0.2), (-0.2, 0.2), (0.2, 0.2), (0, 0)):
        RAW[k](m, (x + r.random() * 0.04, 0.4 + (0.1 if x == 0 else 0), z), 1.0)
    return m


def cubes(m, k, y=0.07, n=11, r=0.17, seed=2):
    g, (a, b) = np.random.default_rng(seed), HUE[k]
    for i in range(n):
        t, d = g.random() * TAU, math.sqrt(g.random()) * r
        m.box((d * math.cos(t), y + g.random() * 0.06, d * math.sin(t)), (0.042, 0.042, 0.042), a if i % 3 else b, r=0.01)


def chopped(k):
    m = KModel()
    m.box((0, 0.025, 0), (0.29, 0.025, 0.22), "wood", r=0.02)
    cubes(m, k)
    return m


# ---- what comes out of it
def bowl(m, fill, rim="snow"):
    m.cyl((0, 0, 0), (0, 0.17, 0), 0.13, rim, r2=0.27)
    m.torus((0, 0.17, 0), 0.265, 0.022, rim)
    m.cyl((0, 0.15, 0), (0, 0.165, 0), 0.245, fill)


def plate(m, rim="snow"):
    m.cyl((0, 0, 0), (0, 0.035, 0), 0.24, rim, r2=0.31)
    m.torus((0, 0.04, 0), 0.3, 0.016, rim)


def steam(m, c="wall"):
    for x, h in ((-0.08, 0.38), (0.09, 0.44)):
        m.capsule((x, h - 0.09, 0), (x + 0.05, h, 0), 0.018, None, c)
        m.capsule((x + 0.05, h, 0), (x, h + 0.09, 0), 0.014, None, c)


def dish(k):
    m = KModel()
    if k == "soup":
        bowl(m, "straw"); mush(m, (0.05, 0.13, 0.04), 0.6); mush(m, (-0.1, 0.12, -0.02), 0.5); steam(m)
    elif k == "chow":
        bowl(m, "wall", "cyan"); fish(m, (0.02, 0.12, 0.03), 0.8); steam(m)
    elif k == "stew":
        bowl(m, "wood", "wood"); cubes(m, "root", 0.18, 8, 0.16); cubes(m, "leaf", 0.18, 5, 0.17, 7); steam(m)
    elif k == "curry":
        bowl(m, "coral", "dark"); cubes(m, "root", 0.18, 6, 0.15); ember(m, (0.04, 0.14, 0), 0.75); steam(m, "amber")
    elif k == "tea":
        m.cyl((0, 0, 0), (0, 0.24, 0), 0.13, "wall", r2=0.19); m.torus((0.2, 0.13, 0), 0.08, 0.025, "wall", axis=(0, 0, 1)); m.cyl((0, 0.21, 0), (0, 0.225, 0), 0.165, "lime"); steam(m)
    elif k == "omelette":
        plate(m); m.ellipsoid((0, 0.09, 0), (0.24, 0.07, 0.15), "amber"); mush(m, (0.12, 0.08, 0.08), 0.5)
    elif k == "pancake":
        plate(m)
        for i in range(5):
            m.cyl((0, 0.05 + i * 0.055, 0), (0, 0.092 + i * 0.055, 0), 0.2 - 0.008 * (i % 2), "straw")
        m.box((0.02, 0.36, 0), (0.05, 0.03, 0.05), "amber", r=0.01)
    elif k == "fishcake":
        plate(m)
        for x, z in ((-0.1, 0.05), (0.1, 0.06), (0, -0.09)):
            m.cyl((x, 0.05, z), (x, 0.12, z), 0.1, "amber")
        leaf(m, (0.02, 0.12, 0.02), 0.5)
    elif k == "fritter":
        plate(m, "leaf")
        for i in range(5):
            a = TAU * i / 5; m.ellipsoid((0.12 * math.cos(a), 0.1, 0.12 * math.sin(a)), (0.08, 0.06, 0.08), "lime" if i % 2 else "straw")
    elif k == "pie":
        m.cyl((0, 0, 0), (0, 0.12, 0), 0.2, "metal", r2=0.28); m.ellipsoid((0, 0.12, 0), (0.27, 0.09, 0.27), "straw")
        for a in (0, TAU / 4):
            m.capsule((0.22 * math.cos(a), 0.17, 0.22 * math.sin(a)), (-0.22 * math.cos(a), 0.17, -0.22 * math.sin(a)), 0.025, None, "wood")
        for a in (0.8, 2.4, 3.9, 5.5):
            m.sphere((0.14 * math.cos(a), 0.2, 0.14 * math.sin(a)), 0.045, "violet")
    elif k == "bun":
        plate(m, "dark"); m.ellipsoid((0, 0.13, 0), (0.2, 0.13, 0.2), "amber")
        for s in (-1, 1):
            m.capsule((0.08 * s, 0.22, 0.05), (0.13 * s, 0.32, 0.05), 0.025, None, "coral"); m.sphere((0.07 * s, 0.17, 0.17), 0.025, "dark")
    elif k == "bread":
        m.ellipsoid((0, 0.12, 0), (0.29, 0.13, 0.16), "straw")
        for x in (-0.14, 0, 0.14):
            m.capsule((x - 0.04, 0.23, -0.07), (x + 0.04, 0.23, 0.07), 0.02, None, "wood")
    elif k == "cake":
        plate(m, "rose"); m.cyl((0, 0.04, 0), (0, 0.17, 0), 0.22, "straw"); m.cyl((0, 0.17, 0), (0, 0.21, 0), 0.23, "wall"); m.cyl((0, 0.21, 0), (0, 0.32, 0), 0.15, "straw"); m.cyl((0, 0.32, 0), (0, 0.35, 0), 0.16, "rose"); m.sphere((0, 0.39, 0), 0.05, "cloth")
    elif k == "salad":
        bowl(m, "leaf", "wood"); leaf(m, (0, 0.13, 0), 1.1); cubes(m, "root", 0.24, 5, 0.13)
    elif k == "sorbet":
        m.cyl((0, 0, 0), (0, 0.02, 0), 0.13, "snow"); m.cyl((0, 0, 0), (0, 0.12, 0), 0.03, "snow"); m.cyl((0, 0.12, 0), (0, 0.24, 0), 0.08, "snow", r2=0.18)
        m.sphere((-0.05, 0.29, 0), 0.1, "violet"); m.sphere((0.07, 0.28, 0.03), 0.09, "rose"); m.sphere((0.01, 0.4, 0.01), 0.08, "violet")
    elif k == "icecream":
        m.cyl((0, 0, 0), (0, 0.26, 0), 0.02, "straw", r2=0.13); m.sphere((0, 0.32, 0), 0.14, "snow"); m.sphere((0, 0.47, 0), 0.1, "rose"); m.sphere((0, 0.58, 0), 0.035, "cloth")
    elif k == "sushi":
        m.box((0, 0.03, 0), (0.29, 0.03, 0.17), "dark", r=0.02)
        for x in (-0.17, 0, 0.17):
            m.ellipsoid((x, 0.1, 0), (0.07, 0.05, 0.11), "snow"); m.ellipsoid((x, 0.15, 0), (0.07, 0.03, 0.12), "slate" if x else "rose")
    else:                                                                    # nobody ordered this
        plate(m, "metal"); m.ellipsoid((0, 0.09, 0), (0.19, 0.09, 0.17), "dark"); m.sphere((0.07, 0.14, 0.09), 0.03, "coral")
        for x, h in ((-0.09, 0.32), (0.06, 0.38)):
            m.capsule((x, h - 0.1, 0), (x + 0.05, h, 0), 0.04, None, "dark")
    return m


DISHES = "soup chow stew curry tea omelette pancake fishcake fritter pie bun bread cake salad sorbet icecream sushi ash".split()


# ---- what one works at
def counter(m, top="marble"):
    m.box((0, 0.24, 0), (0.45, 0.24, 0.45), "wood", r=0.02)
    m.box((0, 0.51, 0), (0.49, 0.04, 0.49), top, r=0.02)
    for s in (-1, 1):
        m.box((0.2 * s, 0.25, 0.46), (0.17, 0.16, 0.012), "bark", r=0.01); m.sphere((0.07 * s, 0.3, 0.475), 0.022, "gold")
        m.box((0.46, 0.25, 0.2 * s), (0.012, 0.16, 0.17), "bark", r=0.01); m.sphere((0.475, 0.3, 0.07 * s), 0.022, "gold")


def stove(m):
    m.box((0, 0.27, 0), (0.46, 0.27, 0.46), "dark", r=0.03)
    m.box((0, 0.55, 0), (0.48, 0.02, 0.48), "metal", r=0.01)
    m.box((0.465, 0.24, 0), (0.012, 0.14, 0.26), "coral", r=0.01); m.box((0, 0.24, 0.465), (0.26, 0.14, 0.012), "coral", r=0.01)
    for q in (-0.16, 0, 0.16):
        m.box((0.48, 0.24, q), (0.012, 0.15, 0.02), "dark"); m.box((q, 0.24, 0.48), (0.02, 0.15, 0.012), "dark")
    m.torus((0, 0.58, 0), 0.26, 0.03, "coral")


def station(k):
    m = KModel()
    if k == "pot":
        stove(m); m.cyl((0, 0.6, 0), (0, 0.95, 0), 0.28, "gold", r2=0.31); m.torus((0, 0.95, 0), 0.31, 0.03, "gold"); m.cyl((0, 0.9, 0), (0, 0.92, 0), 0.29, "dark")
        for s in (-1, 1):
            m.torus((0.35 * s, 0.82, -0.05 * s), 0.07, 0.025, "gold", axis=(0, 0, 1))
    elif k == "pan":
        stove(m); m.cyl((0, 0.6, 0), (0, 0.68, 0), 0.27, "metal", r2=0.33); m.cyl((0, 0.66, 0), (0, 0.685, 0), 0.29, "dark"); m.capsule((0.24, 0.67, 0.24), (0.52, 0.76, 0.52), 0.035, None, "wood")
    elif k == "oven":
        m.box((0, 0.2, 0), (0.48, 0.2, 0.48), "brick", r=0.03); m.ellipsoid((0, 0.42, 0), (0.47, 0.5, 0.47), "brick")
        m.cyl((-0.2, 0.75, -0.2), (-0.2, 1.3, -0.2), 0.11, "brick"); m.cyl((-0.2, 1.28, -0.2), (-0.2, 1.34, -0.2), 0.14, "dark")
        m.ellipsoid((0.3, 0.44, 0.3), (0.2, 0.2, 0.2), "coral"); m.torus((0.31, 0.44, 0.31), 0.22, 0.05, "wall", axis=(0.7, 0, 0.7))
    elif k == "bowl":
        counter(m, "cyan"); m.cyl((0, 0.55, 0), (0, 0.75, 0), 0.18, "cyan", r2=0.33); m.torus((0, 0.75, 0), 0.32, 0.025, "wall"); m.cyl((0, 0.71, 0), (0, 0.725, 0), 0.3, "wall")
        m.capsule((0.05, 0.72, 0), (0.24, 0.98, -0.14), 0.026, None, "wood")
    elif k == "board":
        counter(m); m.box((0, 0.57, 0), (0.33, 0.025, 0.25), "straw", r=0.02); m.box((0.1, 0.63, 0.02), (0.15, 0.045, 0.012), "metal", r=0.005); m.capsule((-0.06, 0.64, 0.02), (-0.22, 0.65, 0.02), 0.03, None, "dark")
    elif k == "shelf":
        counter(m); m.box((0, 0.56, 0), (0.3, 0.012, 0.3), "cloth", r=0.01)
    elif k == "bin":
        m.cyl((0, 0, 0), (0, 0.55, 0), 0.27, "metal", r2=0.32)
        for y in (0.16, 0.36):
            m.torus((0, y, 0), 0.29 + y * 0.05, 0.02, "dark")
        m.cyl((0, 0.53, 0), (0, 0.56, 0), 0.29, "dark"); m.ellipsoid((0.02, 0.56, 0), (0.2, 0.09, 0.2), "leaf"); fish(m, (0, 0.6, 0.05), 0.7)
    return m


def table(seventh=0):
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.05, 0), 0.24, "wood"); m.cyl((0, 0.03, 0), (0, 0.42, 0), 0.06, "wood")
    m.cyl((0, 0.42, 0), (0, 0.48, 0), 0.46, "cloth" if seventh else "wood")
    m.cyl((0, 0.48, 0), (0, 0.492, 0), 0.42, "wall" if seventh else "straw")
    if seventh:
        m.cyl((0, 0.49, 0), (0, 0.52, 0), 0.05, "gold"); m.cyl((0, 0.5, 0), (0, 0.72, 0), 0.035, "wall"); m.ellipsoid((0, 0.78, 0), (0.03, 0.06, 0.03), "amber")
        m.cyl((0.2, 0.49, 0.16), (0.2, 0.505, 0.16), 0.13, "wall"); m.box((-0.18, 0.5, 0.18), (0.09, 0.01, 0.06), "gold")
    else:
        m.cyl((-0.12, 0.49, -0.1), (-0.12, 0.6, -0.1), 0.05, "snow"); m.ellipsoid((-0.12, 0.6, -0.1), (0.025, 0.04, 0.025), "amber")
    return m


def sign():
    """A lantern in the shape of a spoon."""
    m = KModel()
    m.capsule((0, 0, 0), (0, 1.5, 0), 0.05, None, "wood"); m.capsule((0, 1.45, 0), (0.42, 1.45, 0), 0.035, None, "wood")
    m.capsule((0.42, 1.45, 0), (0.42, 1.0, 0), 0.03, None, "gold"); m.ellipsoid((0.42, 0.87, 0), (0.13, 0.18, 0.05), "amber")
    return m


N = {f"nk_{k}": ((lambda k=k: raw(k)), 46, 46, 16) for k in RAW}
N.update({f"nk_c_{k}": ((lambda k=k: crate(k)), 72, 74, 24) for k in RAW})
N.update({f"nk_x{k}": ((lambda k=k: chopped(k)), 48, 40, 16) for k in HUE})
N.update({f"nk_d_{k}": ((lambda k=k: dish(k)), 50, 52, 16) for k in DISHES})
N.update({f"nk_{k}": ((lambda k=k: station(k)), 84, h, 27) for k, h in dict(pot=92, pan=78, oven=112, bowl=88, board=76, shelf=70, bin=66).items()})
N.update({"nk_table": (table, 76, 70, 24), "nk_table7": (lambda: table(1), 76, 82, 24), "nk_sign": (sign, 72, 118, 14)})
base.P.update(N)

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main(a[1:] or [*N] if a[:1] == ["sheet"] else a)
