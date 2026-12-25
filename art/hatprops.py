"""What belongs to somebody who makes hats that do something: a cart, stands, boxes, and an inspector's tape measure.
Registers into props.P after gardenprops.py. `python hatprops.py sheet [names]` writes a contact sheet."""
import sys

from gardenprops import *
from gardenprops import base, L, KModel, V, math, np, E1, N, at

for k_, r_ in dict(plum=(320, 8, (0.2, 0.62), 0.1), cream=(88, 7, (0.6, 0.97), 0.04), felt=(275, 7, (0.34, 0.68), 0.03), teal=(200, 7, (0.28, 0.72), 0.09)).items():
    if k_ not in base.RAMP:
        base.RAMP[k_] = r_
        base.MATS[k_] = base.Material(k_, gain=0.9, bias=0.1, spec=0.15, shine=12)


def felt(m, c, s=1.0, mat="felt", band="wood"):
    """The hat that does nothing."""
    m.ellipsoid(c + V(0, 0.0, 0), (0.24 * s, 0.022 * s, 0.22 * s), mat); m.ellipsoid(c + V(0, 0.07 * s, 0), (0.15 * s, 0.12 * s, 0.145 * s), mat, k=0.02); m.torus(c + V(0, 0.035 * s, 0), 0.152 * s, 0.017 * s, band)


def tophat(m, c, s=1.0, mat="plum", band="gold"):
    m.cyl(c, c + V(0, 0.02 * s, 0), 0.24 * s, mat); m.cyl(c, c + V(0, 0.26 * s, 0), 0.14 * s, mat, r2=0.165 * s); m.torus(c + V(0, 0.045 * s, 0), 0.145 * s, 0.018 * s, band)


def bowler(m, c, s=1.0, mat="dark", band="gp1"):
    m.torus(c, 0.19 * s, 0.03 * s, mat); m.ellipsoid(c + V(0, 0.05 * s, 0), (0.17 * s, 0.15 * s, 0.165 * s), mat); m.torus(c + V(0, 0.05 * s, 0), 0.165 * s, 0.016 * s, band)


def bonnet(m, c, s=1.0):
    m.ellipsoid(c + V(0, 0.05 * s, 0), (0.17 * s, 0.14 * s, 0.17 * s), "gp2"); m.torus(c, 0.18 * s, 0.035 * s, "gp0")
    for i in range(5):
        a = i * 1.257; m.sphere(c + V(math.cos(a) * 0.16 * s, 0.05 * s, math.sin(a) * 0.16 * s), 0.04 * s, f"gp{(1, 3, 6, 4, 5)[i]}")


def stand(m, x=0.0, z=0.0, h=0.62):
    m.cyl((x, 0, z), (x, 0.05, z), 0.17, "wood", r2=0.14); m.capsule((x, 0.05, z), (x, h - 0.12, z), 0.03, None, "wood_l"); m.torus((x, 0.2, z), 0.04, 0.02, "gold"); m.ellipsoid((x, h, z), (0.115, 0.15, 0.12), "cream")


def one(kind=None):
    m = KModel(); stand(m)
    if kind:
        kind(m, V(0, 0.68, 0))
    return m


def hatbox(m, c, r, h, a, b):
    m.cyl(c, c + V(0, h, 0), r, a); m.cyl(c + V(0, h - 0.05, 0), c + V(0, h + 0.015, 0), r + 0.02, b); m.torus(c + V(0, h * 0.45, 0), r + 0.004, 0.016, b)


def boxes():
    m = KModel(); hatbox(m, V(0, 0, 0), 0.32, 0.3, "gp0", "gp1"); hatbox(m, V(0.03, 0.31, 0.02), 0.26, 0.25, "teal", "gp2"); hatbox(m, V(-0.02, 0.57, 0), 0.2, 0.2, "plum", "gold"); m.sphere((-0.02, 0.81, 0), 0.05, "gold"); return m


def crate(open_=False):
    m = KModel(); hatbox(m, V(0, 0, 0), 0.34, 0.42, "plum", "gold")
    if open_:
        m.cyl((0, 0.4, 0), (0, 0.44, 0), 0.3, "dark"); m.cyl(V(0.42, 0.02, 0.26), V(0.5, 0.3, 0.42), 0.35, "gold")
    else:
        m.torus((0, 0.45, 0), 0.07, 0.025, "gold", axis=(1, 0, 0.3)); m.torus(V(0, 0.22, 0) + N * 0.34, 0.06, 0.02, "cream", axis=N); m.sphere(V(0, 0.13, 0) + N * 0.36, 0.022, "cream")
    return m


def cart():
    """Cosimo Felt's cart: a striped roof, two shelves, and never quite enough hooks."""
    m = KModel(); m.box((0, 0.42, 0), (0.78, 0.06, 0.4), "wood", r=0.02); m.box((0, 0.2, 0), (0.66, 0.16, 0.32), "plum", r=0.03)
    for s in (-1, 1):
        m.torus((0.5 * s, 0.2, 0.44), 0.19, 0.035, "gold", axis=(0, 0, 1)); m.sphere((0.5 * s, 0.2, 0.46), 0.05, "gold")
        for i in range(3):
            a = i * math.pi / 3; m.capsule((0.5 * s - 0.18 * math.cos(a), 0.2 - 0.18 * math.sin(a), 0.44), (0.5 * s + 0.18 * math.cos(a), 0.2 + 0.18 * math.sin(a), 0.44), 0.014, None, "gold")
        for z in (-0.34, 0.34):
            m.capsule((0.72 * s, 0.45, z), (0.72 * s, 1.5, z), 0.03, None, "wood_l")
    m.box((0, 0.95, -0.24), (0.72, 0.025, 0.14), "wood_l", r=0.01); m.box((0, 0.75, -0.37), (0.72, 0.4, 0.02), "wood")
    for i in range(7):
        x = -0.78 + i * 0.26; m.capsule((x, 1.5, 0.46), (x, 1.74, -0.06), 0.11, None, "gp0" if i % 2 else "plum"); m.capsule((x, 1.74, -0.06), (x, 1.56, -0.42), 0.11, None, "gp0" if i % 2 else "plum"); m.sphere((x, 1.46, 0.5), 0.085, "gp0" if i % 2 else "plum")
    tophat(m, V(-0.48, 0.99, -0.22), 0.9); bonnet(m, V(-0.02, 1.0, -0.22), 0.95); bowler(m, V(0.46, 1.0, -0.22), 0.95)
    bowler(m, V(-0.5, 0.52, 0.12), 1.0, "gp3", "gp2"); tophat(m, V(0.5, 0.5, 0.14), 1.0, "teal", "gp1"); hatbox(m, V(0.02, 0.48, 0.1), 0.17, 0.2, "gp0", "gp1"); m.capsule((0.66, 1.42, 0.44), (0.66, 1.2, 0.46), 0.01, None, "gold"); felt(m, V(0.66, 1.1, 0.48), 0.7)
    return m


def curtain():
    m = KModel()
    for s in (-1, 1):
        m.cyl((0.8 * s, 0, 0), (0.8 * s, 0.06, 0), 0.14, "wood"); m.capsule((0.8 * s, 0, 0), (0.8 * s, 1.62, 0), 0.035, None, "gold"); m.sphere((0.8 * s, 1.66, 0), 0.06, "gold")
    m.capsule((-0.8, 1.55, 0), (0.8, 1.55, 0), 0.025, None, "gold")
    for i in range(11):
        x = -0.72 + i * 0.144; m.capsule((x, 1.5, 0.05 * (-1) ** i), (x, 0.1, 0.06 * (-1) ** i), 0.088, None, "gp1" if i % 2 else "plum")
    return m


def table():
    m = KModel(); m.box((0, 0.42, 0), (0.6, 0.04, 0.34), "wood_l", r=0.02); m.box((0, 0.33, 0), (0.56, 0.1, 0.3), "gp1", r=0.03)
    for a in (-1, 1):
        for b in (-1, 1):
            m.capsule((0.5 * a, 0, 0.25 * b), (0.5 * a, 0.3, 0.25 * b), 0.035, None, "wood")
    m.box((-0.2, 0.48, 0.05), (0.18, 0.015, 0.13), "cream", r=0.005); m.cyl((0.3, 0.46, 0.0), (0.3, 0.54, 0.0), 0.07, "gold"); m.capsule((0.3, 0.54, 0), (0.3, 0.68, 0), 0.02, None, "wood"); return m


HATTER = {"ht_cart": (cart, 180, 190, 40), "ht_boxes": (boxes, 80, 90, 24), "ht_box": (L(crate, False), 80, 80, 24), "ht_boxo": (L(crate, True), 100, 100, 34), "ht_stand": (one, 60, 80, 20), "ht_curtain": (curtain, 160, 170, 30), "ht_desk": (table, 110, 90, 30)}
base.P.update(HATTER)

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main(a[1:] or [*HATTER] if a[:1] == ["sheet"] else a)
