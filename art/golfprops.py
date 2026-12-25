"""The Royal and Ancient Muddle: a mill that has never ground anything, planets, a cheese, two fans, and a clubhouse. Registers into props.P after museumprops.py.
`python golfprops.py sheet [names]` writes a contact sheet."""
import sys

from museumprops import *
from museumprops import base, KModel, math, np


def mill(ph):
    """Four sails; one picture for every eighth of a quarter turn."""
    m = KModel()
    for y0, y1, a, b, c in ((0.62, 1.5, 0.62, 0.5, "snow"), (1.5, 1.95, 0.5, 0.44, "snow")):
        m.cyl((0, y0, 0), (0, y1, 0), a, c, r2=b)
    for x in (-0.44, 0.44):                                   # it stands on legs, with room for a ball between them
        for z in (-0.44, 0.44):
            m.capsule((x, 0, z), (x * 0.9, 0.7, z * 0.9), 0.09, 0.08, "wood")
    m.torus((0, 0.64, 0), 0.6, 0.06, "wood"); m.torus((0, 1.5, 0), 0.5, 0.04, "wood")
    m.cyl((0, 1.95, 0), (0, 2.42, 0), 0.54, "roof2", r2=0.04); m.sphere((0, 2.46, 0), 0.07, "gold")
    m.box((0.46, 1.12, 0.18), (0.06, 0.15, 0.11), "wood", r=0.02); m.box((0.5, 1.12, 0.18), (0.04, 0.1, 0.07), "gold", r=0.01)
    c = np.array((0.38, 1.72, 0.38)); n = np.array((0.7071, 0, 0.7071)); u = np.array((0.7071, 0, -0.7071)); v = np.array((0, 1, 0)); c = c + n * 0.14
    m.capsule(tuple(c - n * 0.3), tuple(c + n * 0.06), 0.06, None, "wood"); m.sphere(tuple(c + n * 0.08), 0.1, "gold")
    for i in range(4):
        a = i * math.pi / 2 + ph * math.pi / 16; d = u * math.cos(a) + v * math.sin(a); e = -u * math.sin(a) + v * math.cos(a)
        m.capsule(tuple(c), tuple(c + d * 1.16), 0.035, None, "wood")
        for q in range(6):
            s = c + d * (0.34 + q * 0.15); m.capsule(tuple(s + e * 0.03), tuple(s + e * 0.28), 0.062, None, "roof2" if q % 2 else "snow")
    return m


def flag(c="roof2"):
    m = KModel(); m.capsule((0, 0, 0), (0, 1.75, 0), 0.028, None, "snow")
    for i in range(6):
        x = 0.06 + i * 0.1; h = 0.2 * (1 - i / 6.5)
        m.capsule((x, 1.55 + h, 0.05 * math.sin(i * 1.2)), (x, 1.55 - h, 0.05 * math.sin(i * 1.2 + 0.4)), 0.055, None, c)
    m.sphere((0, 1.79, 0), 0.05, "gold"); return m


def cheese():
    m = KModel(); m.cyl((0, 0, 0), (0, 0.42, 0), 0.43, "gold", r2=0.41); m.torus((0, 0.05, 0), 0.41, 0.045, "roof2"); m.cyl((0, 0.4, 0), (0, 0.46, 0), 0.38, "sand")
    for x, z, r in ((0.16, 0.1, 0.09), (-0.14, 0.16, 0.07), (-0.05, -0.17, 0.1), (0.22, -0.14, 0.05)):
        m.ellipsoid((x, 0.465, z), (r, 0.015, r), "copper")
    for a, y, r in ((0.3, 0.26, 0.08), (1.1, 0.18, 0.06), (1.9, 0.3, 0.05), (-0.5, 0.2, 0.06)):
        m.sphere((0.4 * math.cos(a), y, 0.4 * math.sin(a)), r, "copper")
    return m


def rubber(c="roof2"):
    """Everything in this drawer bounces."""
    m = KModel(); m.cyl((0, 0, 0), (0, 0.12, 0), 0.4, "dark", r2=0.36); m.cyl((0, 0.12, 0), (0, 0.3, 0), 0.26, "snow"); m.torus((0, 0.22, 0), 0.32, 0.1, c); m.ellipsoid((0, 0.42, 0), (0.4, 0.16, 0.4), c); m.torus((0, 0.42, 0), 0.38, 0.03, "snow"); m.ellipsoid((0, 0.55, 0), (0.17, 0.07, 0.17), "gold")
    return m


def planet(k):
    m = KModel(); r = 0.62 if k == 0 else 0.78; c = (0, r + 0.12, 0)
    m.sphere(c, r, "teal" if k == 0 else "roof2")
    if k == 0:
        for a, b, s in ((0.5, 0.4, 0.24), (1.6, -0.1, 0.3), (0.1, -0.4, 0.2), (2.6, 0.5, 0.22), (1.1, 0.75, 0.2)):
            p = (r * 0.93 * math.cos(b) * math.cos(a), c[1] + r * 0.93 * math.sin(b), r * 0.93 * math.cos(b) * math.sin(a)); m.sphere(p, s * 0.6, "leaf")
        m.sphere((0.62, 1.42, 0.5), 0.11, "snow")
    else:
        for y, w in ((-0.36, 0.07), (0.05, 0.09), (0.4, 0.06)):
            m.torus((0, c[1] + y, 0), math.sqrt(r * r - y * y) - 0.02, w, "sand")
        m.torus(c, 1.12, 0.05, "gold", axis=(0.35, 1, 0.1)); m.torus(c, 1.26, 0.03, "snow", axis=(0.35, 1, 0.1))
    return m


def fan(ph):
    """Something that somebody had left over from a ship."""
    m = KModel(); m.cyl((0, 0, 0), (0, 0.1, 0), 0.34, "dark"); m.capsule((0, 0.1, 0), (0, 0.62, 0), 0.07, None, "metal"); c = np.array((0, 1.1, 0)); n = np.array((0, 0, 1.0))
    m.torus(tuple(c), 0.56, 0.05, "gold", axis=(0, 0, 1)); m.torus(tuple(c - n * 0.12), 0.5, 0.03, "metal", axis=(0, 0, 1)); m.sphere(tuple(c + n * 0.08), 0.13, "roof2"); m.capsule(tuple(c), tuple(c - n * 0.26), 0.15, 0.11, "metal")
    for i in range(5):
        a = i * math.tau / 5 + ph * math.tau / 10
        for q in range(1, 4):
            m.sphere((c[0] + math.cos(a + q * 0.1) * q * 0.14, c[1] + math.sin(a + q * 0.1) * q * 0.14, 0.03), 0.09 + q * 0.014, "snow")
    return m


def burrow():
    m = KModel(); m.torus((0, 0.03, 0), 0.36, 0.11, "bark"); m.ellipsoid((0, 0.02, 0), (0.33, 0.03, 0.33), "dark")
    for i in range(9):
        a = i * 0.7; m.capsule((0.42 * math.cos(a), 0.06, 0.42 * math.sin(a)), (0.47 * math.cos(a), 0.17, 0.47 * math.sin(a)), 0.03, 0.012, "leaf")
    return m


def nest():
    m = KModel()
    for i in range(16):
        a = i * math.tau / 16; m.capsule((0.36 * math.cos(a), 0.05 + 0.04 * (i % 2), 0.36 * math.sin(a)), (0.4 * math.cos(a + 0.6), 0.12, 0.4 * math.sin(a + 0.6)), 0.05, 0.03, "sand" if i % 3 else "wood")
    m.ellipsoid((0, 0.03, 0), (0.32, 0.03, 0.32), "sand"); return m


def clockpost():
    m = KModel(); m.cyl((0, 0, 0), (0, 0.32, 0), 0.2, "gold", r2=0.14); m.sphere((0, 0.42, 0), 0.17, "roof2"); m.sphere((0, 0.62, 0), 0.06, "gold"); return m


def hut():
    """The clubhouse. It is a very small club."""
    m = KModel(); m.box((0, 0.08, 0), (1.12, 0.08, 0.92), "stone", r=0.03); m.box((0, 0.72, 0), (0.92, 0.6, 0.72), "wall", r=0.03)
    for x in (-0.92, 0.92):
        for z in (-0.72, 0.72):
            m.capsule((x, 0.1, z), (x, 1.34, z), 0.06, None, "wood")
    for i in range(9):
        t = i / 8; m.box((0, 1.4 + t * 0.62, 0), (1.12, 0.06, 0.98 * (1 - t) + 0.05), "moss" if i % 2 else "leaf2", r=0.03)
    m.box((0.94, 0.55, 0), (0.03, 0.4, 0.2), "roof2", r=0.03); m.sphere((0.99, 0.55, 0.12), 0.035, "gold"); m.torus((0.95, 1.12, 0), 0.15, 0.035, "gold", axis=(1, 0, 0)); m.sphere((0.96, 1.12, 0), 0.09, "snow")
    for x in (-0.45, 0.4):
        m.box((x, 0.75, 0.74), (0.2, 0.22, 0.02), "gold", r=0.01); m.box((x, 0.75, 0.765), (0.015, 0.22, 0.01), "wood"); m.box((x, 0.75, 0.765), (0.2, 0.015, 0.01), "wood"); m.box((x, 0.48, 0.8), (0.24, 0.05, 0.08), "wood", r=0.02)
        for q in range(4):
            m.sphere((x - 0.16 + q * 0.11, 0.57, 0.83), 0.06, "roof2" if q % 2 else "snow")
    m.capsule((-0.4, 1.7, -0.2), (-0.4, 2.35, -0.2), 0.1, None, "brick"); return m


def bag():
    m = KModel(); m.capsule((0, 0.15, 0), (0.08, 0.72, 0), 0.17, 0.19, "roof2"); m.torus((0.09, 0.78, 0), 0.18, 0.03, "gold", axis=(0.15, 1, 0)); m.sphere((0.2, 0.35, 0.05), 0.11, "wood")
    for i, (x, z, h) in enumerate(((0.02, 0.05, 1.28), (0.12, -0.07, 1.36), (0.16, 0.07, 1.2), (0.05, -0.04, 1.14))):
        m.capsule((x, 0.7, z), (x + 0.06, h, z), 0.02, None, "metal"); m.ellipsoid((x + 0.1, h + 0.03, z), (0.09, 0.05, 0.05), "metal" if i % 2 else "wood")
    return m


def sign():
    m = KModel(); m.capsule((0, 0, 0), (0, 1.0, 0), 0.05, None, "wood"); m.box((0.03, 1.1, 0), (0.04, 0.26, 0.36), "wood", r=0.03); m.box((0.07, 1.1, 0), (0.02, 0.2, 0.3), "leaf2", r=0.02); m.sphere((0.1, 1.12, -0.1), 0.07, "snow"); m.capsule((0.1, 1.24, 0.12), (0.1, 0.98, 0.12), 0.015, None, "snow"); m.capsule((0.1, 1.24, 0.12), (0.1, 1.17, 0.24), 0.02, None, "roof2"); return m


N = {f"gf_mill{i}": ((lambda i=i: mill(i)), 150, 170, 40) for i in range(8)}
N.update({f"gf_fan{i}": ((lambda i=i: fan(i)), 90, 110, 24) for i in range(3)})
N.update({"gf_flag": (flag, 80, 120, 14), "gf_cheese": (cheese, 80, 70, 30), "gf_rub0": (rubber, 80, 70, 30), "gf_rub1": ((lambda: rubber("teal")), 80, 70, 30), "gf_planet0": ((lambda: planet(0)), 110, 110, 40), "gf_planet1": ((lambda: planet(1)), 170, 130, 50),
          "h_burrow": (burrow, 80, 50, 24), "h_gnest": (nest, 80, 50, 24), "gf_clock": (clockpost, 60, 60, 20), "gf_hut": (hut, 190, 180, 62), "gf_bag": (bag, 60, 90, 16), "gf_sign": (sign, 64, 90, 18)})
base.P.update(N)
base.FLATS.update({"h_burrow", "h_gnest"})

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main(a[1:] or [*N] if a[:1] == ["sheet"] else a)
