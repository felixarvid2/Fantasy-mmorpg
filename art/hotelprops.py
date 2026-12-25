"""The hotel that only goes down: its lift, its front desk, its keys, its corridors. Registers into props.P after chinaprops.py.
`python hotelprops.py sheet [names]` writes a contact sheet."""
import sys

from chinaprops import *
from chinaprops import base, KModel, math, np
from kit import Material

base.RAMP.update(plush2=(18, 7, (0.24, 0.7), 0.16), walnut=(42, 7, (0.2, 0.6), 0.08), brassy=(86, 7, (0.4, 0.96), 0.12), linen=(250, 6, (0.64, 1.0), 0.012), lamp2=(80, 5, (0.72, 1.0), 0.12), leaf2=(150, 7, (0.24, 0.72), 0.11), shaft=(280, 5, (0.08, 0.3), 0.04))
base.MATS.update(plush2=Material("plush2", gain=0.92, bias=0.06), walnut=Material("walnut", gain=0.92, bias=0.05, spec=0.35), brassy=Material("brassy", gain=0.95, bias=0.05, spec=0.9, shine=20), linen=Material("linen", gain=0.8, bias=0.2), lamp2=Material("lamp2", gain=0.3, bias=0.7), leaf2=Material("leaf2", gain=0.95, bias=0.04), shaft=Material("shaft", gain=0.8, bias=0.08))


def lift(op=0.0, dial=0.2):
    """A cage of brass. The dial over it has a great many numbers on it, and they are all to the left of nought."""
    m = KModel()
    for q in (-1, 1):
        m.box((0, 1.0, 0.86 * q), (0.2, 1.0, 0.16), "walnut", r=0.04); m.box((0.05, 0.12, 0.86 * q), (0.22, 0.12, 0.2), "brassy", r=0.03)
        m.cyl((0.22, 0.24, 0.86 * q), (0.22, 1.86, 0.86 * q), 0.05, "brassy")
    m.box((0, 2.12, 0), (0.22, 0.2, 1.06), "walnut", r=0.05); m.box((0.04, 1.93, 0), (0.22, 0.04, 1.02), "brassy", r=0.02)
    m.cyl((0.18, 2.26, 0), (0.28, 2.26, 0), 0.38, "brassy"); m.cyl((0.24, 2.26, 0), (0.31, 2.26, 0), 0.32, "linen")
    for q in range(7):
        t = math.pi * q / 6; m.sphere((0.31, 2.26 + 0.24 * math.sin(t), 0.24 * math.cos(t)), 0.03, "dark")
    t = math.pi * dial; m.capsule((0.33, 2.26, 0), (0.33, 2.26 + 0.24 * math.sin(t), 0.24 * math.cos(t)), 0.026, 0.012, "roof2"); m.sphere((0.33, 2.26, 0), 0.045, "roof2")
    m.box((-0.12, 0.96, 0), (0.05, 0.96, 0.74), "shaft" if op < 0.5 else "plush2", r=0.02)
    if op > 0.5:
        m.box((-0.05, 0.06, 0), (0.2, 0.05, 0.72), "plush2", r=0.02); m.sphere((-0.02, 1.72, 0), 0.1, "lamp2")
        for z in (-0.4, 0.4): m.box((-0.06, 1.0, z), (0.02, 0.7, 0.03), "brassy", r=0.01)
    for q in (-1, 1):                                                     # the gate folds away to either side
        w = 0.72 * (1 - op * 0.74)
        for k in range(6):
            z = q * (0.72 - w * k / 5.0); m.capsule((0.12, 0.1, z), (0.12, 1.86, z), 0.024, None, "brassy")
        for k in range(5):
            z0, z1 = q * (0.72 - w * k / 5.0), q * (0.72 - w * (k + 1) / 5.0)
            for y in (0.3, 0.8, 1.3): m.capsule((0.12, y, z0), (0.12, y + 0.4, z1), 0.017, None, "brassy"); m.capsule((0.12, y + 0.4, z0), (0.12, y, z1), 0.017, None, "brassy")
    return m


def desk():
    m = KModel()
    m.box((0, 0.42, 0), (0.3, 0.42, 1.15), "walnut", r=0.05); m.box((0, 0.88, 0), (0.4, 0.05, 1.25), "brassy", r=0.03); m.box((0, 0.94, 0), (0.37, 0.035, 1.22), "walnut", r=0.02)
    for q in range(4): m.box((0.3, 0.44, -0.84 + 0.56 * q), (0.03, 0.28, 0.21), "plush2", r=0.03)
    m.box((0.02, 0.06, 0), (0.33, 0.06, 1.2), "brassy", r=0.02)
    m.cyl((0.12, 0.97, 0.5), (0.12, 1.0, 0.5), 0.12, "dark"); m.ellipsoid((0.12, 1.0, 0.5), (0.11, 0.09, 0.11), "brassy"); m.sphere((0.12, 1.1, 0.5), 0.025, "brassy")
    m.box((0.05, 1.01, -0.1), (0.2, 0.03, 0.28), "linen", r=0.02); m.box((0.05, 1.04, -0.1), (0.2, 0.01, 0.012), "dark", r=0.005); m.capsule((0.0, 1.06, -0.3), (-0.1, 1.36, -0.24), 0.012, 0.04, "roof2")
    m.cyl((-0.05, 0.97, -0.85), (-0.05, 1.2, -0.85), 0.05, "brassy", r2=0.03); m.cyl((-0.05, 1.2, -0.85), (-0.05, 1.42, -0.85), 0.2, "leaf2", r2=0.11); m.sphere((-0.05, 1.2, -0.85), 0.08, "lamp2")
    return m


def keyrack():
    m = KModel(); m.box((0, 1.2, 0), (0.1, 0.62, 0.95), "walnut", r=0.04); m.box((0.02, 1.86, 0), (0.14, 0.06, 1.02), "brassy", r=0.02); m.box((0.0, 0.3, 0), (0.12, 0.3, 0.9), "walnut", r=0.03); g = np.random.default_rng(4)
    for j in range(3):
        for i in range(6):
            z, y = -0.75 + 0.3 * i, 0.82 + 0.36 * j; m.box((0.08, y, z), (0.05, 0.14, 0.12), "shaft", r=0.02); m.sphere((0.15, y + 0.1, z), 0.022, "brassy")
            if g.random() < 0.6: m.capsule((0.16, y + 0.08, z), (0.17, y - 0.06, z), 0.018, None, "brassy"); m.torus((0.17, y + 0.06, z), 0.035, 0.012, "brassy", axis=(1, 0, 0)); m.box((0.18, y - 0.1, z), (0.016, 0.045, 0.03), "roof2", r=0.01)
    return m


def room_door(c="plush2", ajar=0.0):
    m = KModel(); m.box((0, 0.98, 0), (0.1, 0.98, 0.56), "walnut", r=0.03); a = ajar; R = np.array(((math.cos(a), 0, math.sin(a)), (0, 1, 0), (-math.sin(a), 0, math.cos(a)))); h = V(0.09, 0, -0.44); B = lambda *o: tuple(h + R @ V(*o))
    if a: m.box((0.08, 0.94, 0), (0.03, 0.88, 0.44), "lamp2", r=0.01)
    m.box(B(0.03, 0.92, 0.44), (0.05, 0.88, 0.43), c, R=R, r=0.03)
    for y, s in ((1.36, 0.32), (0.52, 0.34)): m.box(B(0.08, y, 0.44), (0.02, s, 0.3), "walnut", R=R, r=0.02); m.box(B(0.095, y, 0.44), (0.02, s - 0.07, 0.23), c, R=R, r=0.02)
    m.sphere(B(0.13, 0.92, 0.78), 0.055, "brassy"); m.box(B(0.11, 1.5, 0.44), (0.015, 0.07, 0.12), "brassy", R=R, r=0.01); m.box((0.02, 2.0, 0), (0.14, 0.06, 0.64), "brassy", r=0.02); m.box((0.5, 0.02, 0), (0.26, 0.02, 0.42), "leaf2", r=0.01)
    return m


def chute():
    """Laundry goes in at the top. Something else comes out at the bottom."""
    m = KModel(); m.box((0, 0.75, 0), (0.24, 0.75, 0.56), "brassy", r=0.05); m.cyl((0.12, 0.8, 0), (0.3, 0.8, 0), 0.44, "walnut"); m.cyl((0.2, 0.8, 0), (0.32, 0.8, 0), 0.36, "shaft")
    for q in range(9): t = q * T_ / 9; m.sphere((0.3, 0.8 + 0.4 * math.sin(t), 0.4 * math.cos(t)), 0.035, "brassy")
    for q, (a, y, z, r) in enumerate(((0.36, 0.52, 0.0, 0.2), (0.5, 0.3, 0.12, 0.2), (0.62, 0.14, -0.12, 0.22), (0.44, 0.1, 0.26, 0.17), (0.78, 0.09, 0.16, 0.15))): m.ellipsoid((a, y, z), (r, r * 0.7, r), ("linen", "blush", "linen", "icing", "linen")[q], k=0.04)
    for z in (-0.13, 0.13): m.sphere((0.34, 0.98, z), 0.045, "lamp2")
    return m


def cart(full=True):
    m = KModel(); m.box((0, 0.24, 0), (0.42, 0.05, 0.62), "plush2", r=0.03); m.torus((0, 0.24, 0), 0.0, 0.0, "brassy")
    for x in (-0.38, 0.38):
        for z in (-0.56, 0.56): m.torus((x, 0.1, z), 0.07, 0.035, "dark", axis=(0, 0, 1)); m.capsule((x, 0.24, z), (x, 1.5, z), 0.032, None, "brassy"); m.sphere((x, 1.52, z), 0.05, "brassy")
        m.capsule((x, 1.5, -0.56), (x, 1.5, 0.56), 0.032, None, "brassy")
    m.capsule((-0.38, 1.5, 0), (0.38, 1.5, 0), 0.03, None, "brassy")
    if full:
        for c, h, y, mt in (((0, 0.46, -0.1), (0.3, 0.17, 0.4), 0, "wood"), ((0.03, 0.76, 0.02), (0.25, 0.13, 0.32), 0, "leaf2"), ((-0.02, 1.0, -0.04), (0.2, 0.11, 0.24), 0, "roof2")):
            m.box(c, h, mt, r=0.04)
            for z in (-0.5, 0.5): m.box((c[0], c[1], c[2] + h[2] * z), (h[0] + 0.012, h[1] + 0.012, 0.03), "brassy", r=0.01)
    return m


def palm(s=0):
    m = KModel(); g = np.random.default_rng(s + 3); m.cyl((0, 0, 0), (0, 0.42, 0), 0.22, "brassy", r2=0.32); m.torus((0, 0.42, 0), 0.31, 0.04, "brassy"); m.cyl((0, 0.36, 0), (0, 0.42, 0), 0.28, "dark"); p = V(0, 0.4, 0)
    for q in range(5): n = p + V(0.03 * math.sin(q * 1.4 + s), 0.17, 0.03 * math.cos(q + s)); m.capsule(tuple(p), tuple(n), 0.065, 0.055, "wood"); p = n
    for q in range(9):
        t = q * T_ / 9 + g.uniform(-0.2, 0.2); L = g.uniform(0.55, 0.75); a = p
        for k in range(5): u = (k + 1) / 5; b = p + V(L * u * math.cos(t), 0.3 * math.sin(u * 2.4) - 0.22 * u * u, L * u * math.sin(t)); m.capsule(tuple(a), tuple(b), 0.075 * (1.1 - u * 0.8), 0.075 * (1.05 - u * 0.85), "leaf2"); a = b
    return m


def bed():
    m = KModel(); m.box((0, 0.2, 0), (0.95, 0.12, 0.62), "walnut", r=0.04); m.box((0, 0.38, 0), (0.9, 0.13, 0.58), "linen", r=0.07); m.box((0.24, 0.45, 0), (0.68, 0.1, 0.62), "plush2", r=0.06); m.box((-0.36, 0.53, 0), (0.12, 0.04, 0.6), "linen", r=0.03)
    for z in (-0.28, 0.28): m.ellipsoid((-0.66, 0.56, z), (0.2, 0.1, 0.24), "linen")
    m.box((-0.96, 0.62, 0), (0.07, 0.52, 0.66), "walnut", r=0.06); m.box((0.96, 0.32, 0), (0.05, 0.24, 0.64), "walnut", r=0.04)
    for z in (-0.64, 0.64): m.sphere((-0.96, 1.16, z), 0.075, "brassy"); m.sphere((0.96, 0.6, z), 0.06, "brassy")
    return m


def cloche(op=0):
    m = KModel(); m.box((0, 0.55, 0), (0.32, 0.04, 0.42), "linen", r=0.02); m.box((0, 0.34, 0), (0.3, 0.2, 0.4), "linen", r=0.04)
    for x in (-0.26, 0.26):
        for z in (-0.36, 0.36): m.torus((x, 0.08, z), 0.06, 0.03, "dark", axis=(0, 0, 1))
    m.capsule((-0.3, 0.75, -0.34), (-0.3, 0.75, 0.34), 0.03, None, "brassy"); y = 0.6; m.cyl((0, y, 0), (0, y + 0.03, 0), 0.3, "brassy")
    if op: m.sphere((0, y + 0.18, 0), 0.15, "lamp2"); m.torus((0, y + 0.06, 0), 0.2, 0.03, "leaf2"); m.ellipsoid((-0.05, y + 0.12, 0.44), (0.24, 0.07, 0.24), "brassy")
    else: m.ellipsoid((0, y + 0.03, 0), (0.26, 0.24, 0.26), "brassy"); m.sphere((0, y + 0.3, 0), 0.05, "brassy")
    return m


def sconce():
    m = KModel(); m.cyl((0, 0, 0), (0, 0.06, 0), 0.2, "brassy"); m.capsule((0, 0.05, 0), (0, 1.35, 0), 0.04, 0.03, "brassy"); m.torus((0, 0.7, 0), 0.05, 0.02, "brassy")
    for q in range(3): t = q * T_ / 3 + 0.4; c = V(0.24 * math.cos(t), 1.42, 0.24 * math.sin(t)); m.capsule((0, 1.25, 0), tuple(c - V(0, 0.08, 0)), 0.025, None, "brassy"); m.cyl(tuple(c - V(0, 0.08, 0)), tuple(c + V(0, 0.1, 0)), 0.07, "linen", r2=0.12); m.sphere(tuple(c + V(0, 0.08, 0)), 0.085, "lamp2")
    return m


def parcel(c="plush2", r="brassy"):
    m = KModel(); m.box((0, 0.24, 0), (0.24, 0.2, 0.24), c, r=0.05); m.box((0, 0.24, 0), (0.05, 0.215, 0.255), r, r=0.01); m.box((0, 0.24, 0), (0.255, 0.215, 0.05), r, r=0.01)
    for z in (-1, 1): m.ellipsoid((0, 0.5, 0.1 * z), (0.05, 0.07, 0.11), r)
    m.sphere((0, 0.48, 0), 0.05, r); return m


L_ = lambda f, *a: (lambda: f(*a))
H = {
    "ht_lift": (lift, 150, 190, 46), "ht_lift1": (L_(lift, 1.0, 0.55), 150, 190, 46), "ht_desk": (desk, 170, 140, 52), "ht_keys": (keyrack, 140, 150, 40),
    "ht_door": (room_door, 100, 150, 34), "ht_door2": (L_(room_door, "leaf2"), 100, 150, 34), "ht_door3": (L_(room_door, "plush2", 0.9), 130, 160, 44), "ht_chute": (chute, 120, 130, 42),
    "ht_cart": (cart, 110, 130, 34), "ht_cart2": (L_(cart, False), 110, 130, 34), "ht_palm": (palm, 110, 120, 30), "ht_palm2": (L_(palm, 4), 110, 120, 30), "ht_bed": (bed, 170, 130, 52), "ht_tray": (cloche, 80, 90, 24), "ht_tray1": (L_(cloche, 1), 90, 90, 28), "ht_sconce": (sconce, 60, 110, 18),
    "ht_gift": (parcel, 60, 60, 18), "ht_gift2": (L_(parcel, "leaf2"), 60, 60, 18), "ht_gift3": (L_(parcel, "linen", "roof2"), 60, 60, 18),
}
base.P.update(H)

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main(a[1:] or [*H] if a[:1] == ["sheet"] else a)
