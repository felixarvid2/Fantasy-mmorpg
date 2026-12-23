"""Props for Lanternfall and the winter festival. Registers into props.P after village.py. `python lantern.py sheet [names]` writes a contact sheet."""
import sys

import village as V4
from village import *

base = V4.base
BULBS = ("amber", "rose", "cyan", "lime", "violet")


def strand(m, a, b, sag=0.3, n=9, r=0.05, off=0):
    """A sagging wire with coloured lamps."""
    pr = None
    for q in range(n + 1):
        u = q / n
        p = V(*a) * (1 - u) + V(*b) * u - V(0, sag * 4 * u * (1 - u), 0)
        if pr is not None:
            m.capsule(pr, p, 0.012, None, "dark")
        if 0 < q < n:
            m.sphere(p - V(0, 0.05, 0), r, BULBS[(q + off) % 5])
        pr = p


def gift(m, c, s, mat, rib, yaw=0.0, h=1.0):
    R = rot(yaw=yaw)
    c = V(*c) + V(0, s * h, 0)
    m.box(c, (s, s * h, s), mat, R=R, r=0.015)
    m.box(c, (s * 1.03, s * h * 1.02, s * 0.2), rib, R=R)
    m.box(c, (s * 0.2, s * h * 1.02, s * 1.03), rib, R=R)
    for z in (-1, 1):
        m.torus(c + R @ V(0, s * h + s * 0.22, s * 0.3 * z), s * 0.28, s * 0.1, rib, axis=R @ unit(V(1, 0.4 * z, 0)))
    m.sphere(c + V(0, s * h + s * 0.12, 0), s * 0.17, rib)


def great_tree():
    """The tree the village is named after. Every lamp on it is somebody who got home."""
    m, g = KModel(), rng(12)
    m.cyl((0, 0, 0), (0, 0.9, 0), 0.34, "bark", r2=0.26)
    for q in range(6):
        a = q * TAU / 6
        m.capsule((0.2 * math.cos(a), 0.12, 0.2 * math.sin(a)), (0.6 * math.cos(a), 0.0, 0.6 * math.sin(a)), 0.13, 0.05, "bark", k=0.05)
    N = 7
    for q in range(N):
        y, r = 0.62 + q * 0.66, 1.62 - q * 0.215
        m.cyl((0, y, 0), (0, y + 0.95, 0), r, "pine", k=0.03, r2=r * 0.3)
        w = 9 + (N - q) * 2
        for z in range(w):
            a = z * TAU / w + q * 0.4
            e = V(r * 1.03 * math.cos(a), y - 0.03, r * 1.03 * math.sin(a))
            m.capsule((r * 0.72 * math.cos(a), y + 0.24, r * 0.72 * math.sin(a)), e, 0.14, 0.05, "pine", k=0.03)
            if (z + q) % 3 == 0:
                m.ellipsoid(e * V(0.86, 1, 0.86) + V(0, 0.17, 0), (0.2, 0.06, 0.2), "snow", k=0.02)
            elif (z + q) % 3 == 1:
                m.capsule(e, e - V(0, 0.1, 0), 0.01, None, "gold")
                m.sphere(e - V(0, 0.16, 0), 0.095, ("rose", "gold", "violet", "cyan")[(z // 3 + q) % 4])
            else:
                m.sphere(e + V(0, 0.05, 0), 0.055, "amber")
        n = 26 - q * 2                                     # a garland that winds up
        for z in range(n):
            a = z * TAU / n
            rr = r * 0.8 - 0.1 * r * math.sin(a * 0.5)
            m.sphere((rr * math.cos(a), y + 0.24 + 0.1 * math.sin(a * 0.5), rr * math.sin(a)), 0.044, BULBS[(z + q) % 5])
    T = V(0, 0.62 + N * 0.66 + 0.42, 0)
    m.sphere(T, 0.17, "amber")
    for q in range(5):
        a = q * TAU / 5 + math.pi / 2
        d = V(-0.707 * math.cos(a), math.sin(a), 0.707 * math.cos(a))
        m.capsule(T, T + d * 0.5, 0.13, 0.012, "gold", k=0.03)
    for q, (x, z, s, a, b) in enumerate(((1.35, 0.5, 0.2, "rose", "gold"), (1.0, 1.15, 0.26, "cyan", "snow"), (0.3, 1.5, 0.19, "violet", "gold"), (1.62, -0.25, 0.16, "lime", "rose"), (1.5, 0.98, 0.14, "gold", "rose"), (-0.35, 1.6, 0.23, "roof2", "snow"))):
        gift(m, (x, 0, z), s, a, b, q * 0.7, 0.8 + 0.3 * (q % 2))
    return m


def gingerhouse(kind=0):
    """Baked, not built."""
    m = KModel()
    w, d, h = (1.0, 0.85, 1.05) if kind == 0 else (0.85, 0.8, 1.5)
    m.box((0, h / 2, 0), (w, h / 2, d), "rust", r=0.05)
    m.box((0, 0.05, 0), (w + 0.12, 0.07, d + 0.12), "snow", r=0.06)
    S.gable(m, w, d, h, "snow", 0.95, 0.24, "rose")
    n_ = math.hypot(0.95, 1)
    for s in (-1, 1):                                      # sweets pressed into the icing
        for i in range(4):
            for j in range(3):
                u = (j + 0.5) / 3
                p = V(-w + (i + 0.5) * w / 2, h + 0.95 * d * (1 - u) + 0.07, s * d * u)
                m.sphere(p, 0.075, ("rose", "lime", "amber", "violet", "cyan")[(i * 2 + j) % 5])
        for i in range(9):                                 # icing drips along the eaves
            x = -w - 0.1 + i * (2 * w + 0.2) / 8
            y = h - 0.23
            m.capsule((x, y + 0.05, s * (d + 0.2)), (x, y - 0.1 - 0.07 * (i % 3), s * (d + 0.2)), 0.05, 0.022, "snow", k=0.02)
    for q in range(9):                                     # icing up the gable
        u = q / 8
        z = -d - 0.1 + u * (2 * d + 0.2)
        y = h + 0.95 * d * (1 - abs(2 * u - 1)) - 0.06
        m.sphere((w + 0.17, y, z), 0.075, "snow", k=0.02)
    m.box((w + 0.03, 0.36, 0.0), (0.05, 0.36, 0.23), "bark", r=0.05)
    m.sphere((w + 0.09, 0.36, 0.14), 0.035, "gold")
    for z in (-1, 1):                                      # candy canes by the door
        pr = V(w + 0.16, 0.0, 0.36 * z)
        for q in range(8):
            n = pr + V(0, 0.1, 0)
            m.capsule(pr, n, 0.05, None, "rose" if q % 2 else "snow")
            pr = n
        for q in range(4):
            a0, a1 = q * 0.8, (q + 1) * 0.8
            f = lambda a: pr + V(0, 0.09 * math.sin(a), -z * (0.09 - 0.09 * math.cos(a)))
            m.capsule(f(a0), f(a1), 0.05, None, "snow" if q % 2 else "rose")
        m.box((w + 0.02, 0.66, 0.6 * z), (0.05, 0.16, 0.13), "snow", r=0.03)
        m.box((w + 0.04, 0.66, 0.6 * z), (0.05, 0.12, 0.095), "amber", r=0.02)
    for x in ((-0.5, 0.45) if kind == 0 else (0,)):
        m.box((x, 0.62, d + 0.02), (0.2, 0.2, 0.05), "snow", r=0.03)
        m.box((x, 0.62, d + 0.045), (0.16, 0.16, 0.05), "amber", r=0.02)
        m.box((x, 0.62, d + 0.09), (0.16, 0.014, 0.012), "bark")
        m.box((x, 0.62, d + 0.09), (0.014, 0.16, 0.012), "bark")
        m.sphere((x, 0.32, d + 0.05), 0.06, "rose")
    if kind:
        m.sphere((w + 0.03, h + 0.28, 0), 0.2, "snow")
        m.sphere((w + 0.09, h + 0.28, 0), 0.155, "amber")
    ty = h + 0.95 * d
    m.box((-0.5, ty - 0.02, 0.32), (0.14, 0.36, 0.14), "bark", r=0.02)
    m.ellipsoid((-0.5, ty + 0.35, 0.32), (0.2, 0.09, 0.2), "snow")
    strand(m, (w + 0.24, h - 0.02, -d - 0.12), (w + 0.24, h - 0.02, d + 0.12), 0.09, 8, 0.05)
    strand(m, (w + 0.1, h - 0.24, d + 0.27), (-w - 0.1, h - 0.24, d + 0.27), 0.1, 9, 0.05, 2)
    return m


def gifts(seed=0):
    m = KModel()
    if seed == 0:
        gift(m, (0, 0, 0), 0.24, "rose", "gold", 0.3)
        gift(m, (-0.05, 0.5, 0.02), 0.15, "cyan", "snow", 1.0, 0.8)
        gift(m, (0.12, 0, 0.44), 0.16, "violet", "gold", 0.8, 0.8)
        gift(m, (0.42, 0, -0.1), 0.13, "lime", "rose", 0.1)
    else:
        gift(m, (0, 0, 0), 0.22, "lime", "rose", 0.2, 1.4)
        gift(m, (0.36, 0, 0.26), 0.17, "gold", "violet", 0.9, 0.7)
        gift(m, (-0.05, 0, 0.44), 0.13, "roof2", "snow", 0.5)
    return m


def snowman(seed=0):
    m = KModel()
    m.sphere((0, 0.32, 0), 0.38, "snow")
    m.sphere((0.01, 0.8, 0), 0.27, "snow", k=0.02)
    m.sphere((0.03, 1.16, 0), 0.2, "snow", k=0.02)
    m.torus((0.02, 0.99, 0), 0.19, 0.055, "rose" if seed == 0 else "cyan")
    m.capsule((0.14, 0.98, 0.14), (0.26, 0.7, 0.2), 0.055, 0.05, "rose" if seed == 0 else "cyan")
    d = unit(V(1, 0, 1))
    m.capsule(V(0.03, 1.16, 0) + d * 0.17, V(0.03, 1.14, 0) + d * 0.42, 0.045, 0.008, "pumpkin")
    for z in (-1, 1):
        sd = V(-0.7, 0, 0.7) * 0.075 * z
        m.sphere(V(0.03, 1.22, 0) + d * 0.17 + sd, 0.03, "dark")
        m.capsule((0, 0.86, 0.2 * z), (0.12, 1.12 if z > 0 else 0.98, 0.58 * z), 0.026, 0.018, "bark")
        for q in (-1, 1):
            m.capsule((0.12, 1.12 if z > 0 else 0.98, 0.58 * z), (0.16, 1.2 if z > 0 else 1.06, (0.62 + 0.06 * q) * z), 0.016, 0.01, "bark")
    for q in range(3):
        m.sphere(V(0, 0.92 - 0.13 * q, 0) + d * (0.25 + 0.03 * q), 0.03, "dark")
    if seed == 0:
        m.cyl((0.03, 1.31, 0), (0.03, 1.34, 0), 0.27, "dark")
        m.cyl((0.03, 1.33, 0), (0.0, 1.62, 0), 0.17, "dark", r2=0.19)
        m.torus((0.03, 1.38, 0), 0.172, 0.026, "rose")
    else:
        m.cyl((0.03, 1.28, 0), (0.03, 1.5, 0), 0.2, "metal", r2=0.24)
    return m


def cane(seed=0):
    """A candy-cane street lamp."""
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.12, 0), 0.24, "snow", r2=0.18)
    pr = V(0, 0.1, 0)
    for q in range(12):
        n = pr + V(0, 0.13, 0)
        m.capsule(pr, n, 0.07, None, "rose" if q % 2 else "snow")
        pr = n
    f = lambda a: pr + V(0.2 - 0.2 * math.cos(a), 0.2 * math.sin(a), 0.2 - 0.2 * math.cos(a)) * V(0.8, 1.1, 0.8)
    for q in range(6):
        m.capsule(f(q * 0.5), f((q + 1) * 0.5), 0.07, None, "snow" if q % 2 else "rose")
    e = f(3.0)
    m.capsule(e, e - V(0, 0.14, 0), 0.014, None, "dark")
    m.cyl(e - V(0, 0.14, 0), e - V(0, 0.2, 0), 0.05, "gold", r2=0.14)
    m.sphere(e - V(0, 0.3, 0), 0.125, "amber")
    m.torus((0, 0.95, 0), 0.085, 0.045, "pine")
    m.sphere((0.08, 0.93, 0.08), 0.045, "rose")
    return m


def litpine(seed=0):
    m = pine()
    for q in range(4):
        y, r = 0.44 + q * 0.42, 0.64 - q * 0.14
        n = 9 - q * 2
        for z in range(n):
            a = z * TAU / n + q * 0.5 + seed
            m.sphere((r * math.cos(a), y + 0.03, r * math.sin(a)), 0.055, BULBS[(z + q + seed) % 5])
    m.sphere((0, 2.2, 0), 0.09, "gold")
    return m


def sleigh():
    m = KModel()
    for z in (-1, 1):
        pr = V(-0.95, 0.06, 0.36 * z)
        for p in ((0.6, 0.06), (0.9, 0.16), (1.02, 0.36), (0.9, 0.5), (0.78, 0.42)):
            n = V(p[0], p[1], 0.36 * z)
            m.capsule(pr, n, 0.035, None, "gold")
            pr = n
        for x in (-0.55, 0.3):
            m.capsule((x, 0.06, 0.36 * z), (x, 0.34, 0.3 * z), 0.03, None, "gold")
        m.box((-0.1, 0.52, 0.42 * z), (0.66, 0.2, 0.05), "roof2", r=0.05)
        m.capsule((-0.76, 0.92, 0.42 * z), (0.55, 0.72, 0.42 * z), 0.045, None, "gold")
    m.box((-0.1, 0.36, 0), (0.68, 0.05, 0.4), "wood", r=0.03)
    m.box((-0.72, 0.66, 0), (0.06, 0.34, 0.42), "roof2", r=0.06)
    m.box((0.55, 0.54, 0), (0.06, 0.24, 0.42), "roof2", R=rot(pitch=0.3), r=0.06)
    m.box((-0.45, 0.52, 0), (0.22, 0.09, 0.36), "snow", r=0.05)
    gift(m, (0.05, 0.4, 0.15), 0.17, "lime", "rose", 0.3)
    gift(m, (0.2, 0.4, -0.18), 0.14, "cyan", "snow", 0.7)
    gift(m, (0.0, 0.74, 0.1), 0.11, "violet", "gold", 1.0)
    return m


def lightpost():
    """One half of a string of lights: a pole and the wire that reaches the next pole."""
    m = KModel()
    m.capsule((0, 0, 0), (0, 1.9, 0), 0.055, 0.045, "wood")
    m.ellipsoid((0, 0.04, 0), (0.2, 0.09, 0.2), "snow")
    m.sphere((0, 1.96, 0), 0.09, "gold")
    strand(m, (0, 1.85, 0), (0, 1.85, 3.0), 0.42, 11, 0.06)
    m.capsule((0, 0, 3.0), (0, 1.9, 3.0), 0.055, 0.045, "wood")
    m.ellipsoid((0, 0.04, 3.0), (0.2, 0.09, 0.2), "snow")
    m.sphere((0, 1.96, 3.0), 0.09, "gold")
    return m


def drift():
    m, g = KModel(), rng(3)
    for q in range(5):
        m.ellipsoid((g.uniform(-0.4, 0.4), 0.02, g.uniform(-0.4, 0.4)), (g.uniform(0.2, 0.4), g.uniform(0.08, 0.2), g.uniform(0.2, 0.4)), "snow", k=0.08)
    return m


def crackers():
    """Ornaments the tree has dropped."""
    m = KModel()
    for q, (x, z, r, c) in enumerate(((0, 0, 0.2, "rose"), (0.36, 0.2, 0.15, "cyan"), (-0.12, 0.4, 0.17, "gold"), (0.3, -0.22, 0.12, "violet"))):
        m.sphere((x, r, z), r, c)
        m.cyl((x, 2 * r - 0.02, z), (x + 0.02, 2 * r + 0.05, z), 0.045, "gold")
        m.torus((x, r, z), r, 0.018, "snow")
    return m


LANTERN = {
    "yl_tree": (great_tree, 250, 420, 92), "yl_house": (gingerhouse, 180, 200, 62), "yl_house2": (L(gingerhouse, 1), 170, 220, 60), "yl_gift": (gifts, 80, 78, 28), "yl_gift2": (L(gifts, 1), 76, 78, 28),
    "yl_snowman": (snowman, 80, 104, 26), "yl_snowman2": (L(snowman, 1), 80, 104, 26), "yl_cane": (cane, 70, 124, 22), "yl_pine": (litpine, 100, 130, 28), "yl_pine2": (L(litpine, 2), 100, 130, 28),
    "yl_sleigh": (sleigh, 130, 104, 46), "yl_drift": (drift, 90, 56, 28), "yl_balls": (crackers, 76, 60, 26),
}
base.P.update(LANTERN)

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main(a[1:] or [*LANTERN] if a[:1] == ["sheet"] else a)
