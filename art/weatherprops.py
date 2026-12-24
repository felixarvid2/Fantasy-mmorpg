"""Props for the Weather Orchard: trees that bear clouds, suns and storms, and what one needs to pick them.
Registers into props.P after cornerprops.py. `python weatherprops.py sheet [names]` writes a contact sheet."""
import sys

from cornerprops import *
from cornerprops import base, L, ringof, rng, DIAG, I3

base.RAMP.update(nimbus=(280, (0.24, 0.72), 0.05), sunny=(82, (0.56, 1.0), 0.15), hay=(88, (0.4, 0.86), 0.12), orbark=(300, (0.24, 0.62), 0.045), zap=(100, (0.6, 1.0), 0.17))
base.MATS.update({k: Material(k) for k in ("nimbus", "sunny", "hay", "orbark", "zap")})
base.RAMP.update({k: (v[0], 7, v[1], v[2]) for k, v in base.RAMP.items() if k in ("nimbus", "sunny", "hay", "orbark", "zap")})
TAU_ = 2 * math.pi


def trunk(m, g, h, mat="orbark", w=0.13):
    """A forked trunk that has been pruned, and gives the places where something may grow."""
    b = V(g.uniform(-0.08, 0.08), h, g.uniform(-0.08, 0.08))
    m.capsule((0, 0, 0), b, w * 1.25, w * 0.8, mat, k=0.05)
    for a in range(5):
        t = a * TAU_ / 5 + 0.4
        m.capsule((0, 0.08, 0), (0.3 * math.cos(t), -0.02, 0.3 * math.sin(t)), w * 0.6, 0.025, mat, k=0.06)
    ends = []
    for a in range(4):
        t = a * TAU_ / 4 + 0.75
        e = b + V(0.46 * math.cos(t), 0.4 + 0.12 * (a % 2), 0.46 * math.sin(t))
        m.capsule(b - V(0, 0.08, 0), e, w * 0.55, w * 0.3, mat, k=0.04)
        ends.append(e)
    return b, ends


def cloudblob(m, c, r, mat, seed, n=9):
    g = rng(seed)
    m.ellipsoid(c, (r * 0.86, r * 0.6, r * 0.86), mat, k=0.04)
    for q in range(n):
        t = q * TAU_ / n + g.uniform(-0.2, 0.2)
        rr = r * g.uniform(0.62, 0.8)
        m.sphere(c + V(rr * math.cos(t), r * g.uniform(-0.14, 0.18), rr * math.sin(t)), r * g.uniform(0.34, 0.46), mat, k=0.05)
    for q in range(4):
        t = q * TAU_ / 4 + 0.5
        m.sphere(c + V(0.34 * r * math.cos(t), r * g.uniform(0.38, 0.56), 0.34 * r * math.sin(t)), r * g.uniform(0.4, 0.5), mat, k=0.05)


def drop(m, p, s=0.07, mat="cyan"):
    m.sphere(p, s, mat)
    m.capsule(p, p + V(0, s * 2.1, 0), s * 0.8, 0.008, mat, k=0.02)


def bolt(m, p, s=0.3, mat="zap"):
    d = DIAG if isinstance(DIAG, np.ndarray) else V(0.7, 0, -0.7)
    a, b, c, e = p, p + V(0.35 * s, -0.42 * s, -0.35 * s), p + V(-0.05 * s, -0.45 * s, 0.05 * s), p + V(0.22 * s, -1.0 * s, -0.22 * s)
    m.capsule(a, b, 0.05, 0.045, mat)
    m.capsule(b, c, 0.045, 0.045, mat)
    m.capsule(c, e, 0.045, 0.006, mat)


def cloudtree(seed=1, h=1.0, r=0.72, mat="cloud"):
    m, g = KModel(), rng(seed)
    b, ends = trunk(m, g, h)
    cloudblob(m, b + V(0, 0.62, 0), r, mat, seed + 3)
    for q in range(6):
        t = q * TAU_ / 6 + seed
        p = b + V(r * 0.78 * math.cos(t), 0.1 + 0.08 * (q % 2), r * 0.78 * math.sin(t))
        m.capsule(p + V(0, 0.1, 0), p + V(0, 0.3, 0), 0.012, None, "vine")
        drop(m, p, 0.075)
    return m


def suntree(seed=4, h=0.95):
    m, g = KModel(), rng(seed)
    b, ends = trunk(m, g, h, "bark")
    for q, e in enumerate(ends):
        m.ellipsoid(e + V(0, 0.08, 0), (0.36, 0.2, 0.36), "leaf", k=0.1)
    m.ellipsoid(b + V(0, 0.66, 0), (0.5, 0.3, 0.5), "leaf", k=0.12)
    spots = [e + V(0.16 * math.cos(q * 1.57 + 0.75), 0.02, 0.16 * math.sin(q * 1.57 + 0.75)) for q, e in enumerate(ends)] + [b + V(0.1, 1.02, 0.1), b + V(0.42, 0.6, 0.42)]
    for i, p in enumerate(spots):
        rr = 0.17 if i > 3 else 0.14
        m.sphere(p, rr, "sunny")
        for q in range(8):
            t = q * TAU_ / 8 + i
            u, w = V(0.707, 0, -0.707), V(-0.35, 0.87, -0.35)
            d = u * math.cos(t) + w * math.sin(t)
            m.capsule(p + d * rr, p + d * (rr + 0.12), 0.034, 0.006, "amber")
    return m


def stormtree(seed=6, h=1.1):
    m, g = KModel(), rng(seed)
    b, ends = trunk(m, g, h, "dark", 0.15)
    cloudblob(m, b + V(0, 0.62, 0), 0.76, "nimbus", seed)
    for q in range(5):
        t = q * TAU_ / 5 + 0.3
        bolt(m, b + V(0.6 * math.cos(t), 0.28, 0.6 * math.sin(t)), 0.34 + 0.1 * (q % 2))
    return m


def snowtree(seed=9, h=0.9):
    m, g = KModel(), rng(seed)
    b, ends = trunk(m, g, h, "marble", 0.11)
    cloudblob(m, b + V(0, 0.55, 0), 0.56, "icing", seed)
    for q in range(6):
        t = q * TAU_ / 6 + 0.2
        c = b + V(0.62 * math.cos(t), 0.14 + 0.1 * (q % 2), 0.62 * math.sin(t))
        for a in range(3):
            d = V(0.707 * math.cos(a * 1.047), math.sin(a * 1.047), -0.707 * math.cos(a * 1.047)) * 0.12
            m.capsule(c - d, c + d, 0.02, None, "salt")
        m.capsule(c + V(0, 0.1, 0), c + V(0, 0.26, 0), 0.01, None, "vine")
    return m


def rainbow(r=1.5):
    """Both ends of it. Somebody has already taken the gold."""
    m = KModel()
    for i, mat in enumerate(("rose", "amber", "sunny", "lime", "cyan", "violet")):
        rr = r - 0.115 * i
        pts = [V(rr * math.cos(a) * 0.707, rr * math.sin(a) * 1.05, -rr * math.cos(a) * 0.707) for a in np.linspace(0.02, math.pi - 0.02, 19)]
        for a, b in zip(pts, pts[1:]):
            m.capsule(a, b, 0.062, None, mat)
    for s in (-1, 1):
        cloudblob(m, V(s * (r - 0.3) * 0.707, 0.13, -s * (r - 0.3) * 0.707), 0.46, "cloud", 3 + s, 7)
    return m


def weatherworks():
    """Where the weather is sorted, washed and labelled. The big wheel is only for show."""
    m = KModel()
    m.box((0, 0.12, 0), (1.15, 0.12, 1.1), "stone", r=0.03)
    m.box((0, 0.95, 0), (0.92, 0.75, 0.88), "wall", r=0.03)
    for x in (-1, 1):
        for z in (-1, 1):
            m.box((0.9 * x, 0.95, 0.86 * z), (0.06, 0.76, 0.06), "wood", r=0.01)
    m.cyl((0, 1.7, 0), (0, 2.35, 0), 1.2, "roof", r2=0.34)
    m.cyl((0, 2.3, 0), (0, 2.8, 0), 0.3, "brass", r2=0.24)
    m.torus((0, 2.8, 0), 0.25, 0.05, "copper")
    cloudblob(m, V(0.05, 3.15, 0.05), 0.42, "cloud", 5, 7)
    m.box((0.94, 0.62, 0.0), (0.03, 0.42, 0.26), "navy", r=0.04)
    m.sphere((0.99, 0.6, 0.17), 0.035, "gold")
    for z in (-0.55, 0.55):
        m.box((0.94, 1.12, z), (0.03, 0.18, 0.15), "cyan", r=0.03)
    c = V(0.05, 1.18, 0.93)                                                 # the dial: sun, cloud, rain, storm
    m.cyl(c, c + V(0, 0, 0.05), 0.46, "salt")
    m.torus(c + V(0, 0, 0.05), 0.46, 0.045, "gold", axis=(0, 0, 1))
    m.sphere(c + V(-0.24, 0.16, 0.06), 0.085, "sunny")
    m.sphere(c + V(0.2, 0.18, 0.06), 0.07, "cloud")
    m.sphere(c + V(0.27, 0.16, 0.06), 0.06, "cloud")
    drop(m, c + V(-0.23, -0.2, 0.07), 0.05)
    m.capsule(c + V(0.24, -0.08, 0.08), c + V(0.17, -0.19, 0.08), 0.03, None, "amber")
    m.capsule(c + V(0.17, -0.19, 0.08), c + V(0.25, -0.3, 0.08), 0.03, 0.006, "amber")
    m.capsule(c + V(0, 0, 0.09), c + V(0.13, 0.27, 0.09), 0.026, 0.012, "rose")
    m.sphere(c + V(0, 0, 0.09), 0.045, "gold")
    for q in range(3):                                                    # pipes: hot, cold, and drizzle
        z, mat = -0.6 + 0.24 * q, ("rose", "cyan", "brass")[q]
        m.capsule((0.98, 0.2, z), (0.98, 1.5 + 0.1 * q, z), 0.045, None, mat)
        m.capsule((0.98, 1.5 + 0.1 * q, z), (0.6, 2.0 + 0.06 * q, z * 0.7), 0.045, None, mat)
    return ruled(m, roofing({"roof"}))


def windsock(seed=0):
    m = KModel()
    m.capsule((0, 0, 0), (0, 2.1, 0), 0.045, 0.032, "wood")
    m.sphere((0, 2.14, 0), 0.06, "gold")
    m.box((0, 0.05, 0), (0.18, 0.05, 0.18), "stone", r=0.02)
    p, d = V(0.03, 1.94, -0.03), V(0.7, -0.02, -0.7)
    for q in range(6):
        a, b = p + d * 0.17 * q + V(0, -0.018 * q * q, 0), p + d * 0.17 * (q + 1) + V(0, -0.018 * (q + 1) ** 2, 0)
        m.capsule(a, b, 0.155 - 0.017 * q, 0.14 - 0.017 * q, "rose" if q % 2 == 0 else "salt")
    return m


def boltcrate(what="bolt"):
    m, g = KModel(), rng(3)
    m.box((0, 0.2, 0), (0.42, 0.2, 0.32), "plank", r=0.02)
    for y in (0.1, 0.3):
        m.box((0.0, y, 0.325), (0.44, 0.03, 0.02), "wood", r=0.005)
        m.box((0.425, y, 0.0), (0.02, 0.03, 0.34), "wood", r=0.005)
    if what == "bolt":
        for q in range(7):
            bolt(m, V(-0.28 + 0.09 * q, 0.68 + 0.08 * (q % 3), 0.18 - 0.17 * (q % 3)), 0.36)
    elif what == "sun":
        for q in range(8):
            p = V(-0.28 + 0.19 * (q % 4), 0.44 + 0.06 * (q % 2), -0.13 + 0.26 * (q // 4))
            m.sphere(p, 0.13, "sunny")
            for t in range(5):
                a = t * TAU_ / 5
                m.capsule(p, p + V(0.17 * math.cos(a), 0.09, 0.17 * math.sin(a)), 0.03, 0.006, "amber")
    else:
        cloudblob(m, V(0, 0.48, 0), 0.38, "cloud", 7, 7)
    return ruled(m, planks({"plank"}, 0.13))


def fogjar(mat="cloud"):
    """One pint of Tuesday morning."""
    m = KModel()
    m.cyl((0, 0.0, 0), (0, 0.05, 0), 0.26, "metal", r2=0.26)
    for q in range(4):
        t = q * TAU_ / 4
        m.capsule((0.24 * math.cos(t), 0.04, 0.24 * math.sin(t)), (0.21 * math.cos(t), 0.5, 0.21 * math.sin(t)), 0.022, None, "brass")
    cloudblob(m, V(0, 0.27, 0), 0.25, mat, 3, 6)
    m.torus((0, 0.52, 0), 0.2, 0.05, "brass")
    m.cyl((0, 0.52, 0), (0, 0.62, 0), 0.19, "wood", r2=0.17)
    m.box((0.19, 0.22, 0.19), (0.12, 0.07, 0.03), "paper", R=rot(yaw=-math.pi / 4), r=0.01)
    return m


def wateringcan():
    """It holds a small lake, and once it did."""
    m = KModel()
    m.cyl((0, 0.04, 0), (0, 0.95, 0), 0.52, "copper", r2=0.44)
    for y in (0.1, 0.5, 0.9):
        m.torus((0, y, 0), 0.53 - 0.085 * y, 0.03, "brass")
    m.ellipsoid((0, 0.95, 0), (0.42, 0.08, 0.42), "cyan")
    a, b = V(0.3, 0.3, -0.3), V(0.95, 1.15, -0.95)
    m.capsule(a, b, 0.11, 0.07, "copper")
    m.capsule(b - V(0.02, 0.02, -0.02), b + V(0.1, 0.13, -0.1), 0.06, 0.2, "brass")
    pts = [V(-0.3, 0.3, 0.3), V(-0.62, 0.5, 0.62), V(-0.6, 0.98, 0.6), V(-0.2, 1.28, 0.2), V(0.12, 1.2, -0.12), V(0.24, 0.96, -0.24)]
    for u, w in zip(pts, pts[1:]):
        m.capsule(u, w, 0.055, None, "brass", k=0.02)
    return m


def ladder():
    m = KModel()
    for z in (-0.17, 0.17):
        m.capsule((0.24, 0, z), (-0.02, 1.7, z * 0.7), 0.035, None, "wood")
        m.capsule((-0.36, 0, z), (-0.04, 1.66, z * 0.7), 0.028, None, "wood")
    for q in range(7):
        f = 0.1 + 0.13 * q
        x, w = 0.24 - 0.26 * f, 0.17 * (1 - 0.3 * f)
        m.capsule((x, 1.7 * f, -w), (x, 1.7 * f, w), 0.026, None, "hay")
    m.cyl((0.1, 1.42, 0.24), (0.1, 1.62, 0.24), 0.1, "metal", r2=0.13)
    return m


def scarestorm():
    """It is there to keep the storms off the vegetables. The storms think that it is charming."""
    m = KModel()
    m.capsule((0, 0, 0), (0, 1.45, 0), 0.045, None, "wood")
    m.capsule((-0.45, 1.08, 0.45), (0.45, 1.08, -0.45), 0.04, None, "wood")
    m.ellipsoid((0, 0.95, 0), (0.24, 0.36, 0.24), "navy", k=0.05)
    for s in (-1, 1):
        m.capsule((0.12 * s, 1.1, -0.12 * s), (0.4 * s, 1.06, -0.4 * s), 0.1, 0.12, "navy", k=0.04)
        for q in range(4):
            m.capsule((0.44 * s, 1.05, -0.44 * s), (0.53 * s + 0.03 * q, 0.86 + 0.02 * q, -0.53 * s + 0.03 * q), 0.022, 0.008, "hay")
    for q in range(8):
        t = q * TAU_ / 8
        m.capsule((0.16 * math.cos(t), 0.65, 0.16 * math.sin(t)), (0.25 * math.cos(t), 0.42, 0.25 * math.sin(t)), 0.035, 0.01, "hay")
    H = V(0.02, 1.52, 0.02)
    m.sphere(H, 0.21, "straw")
    for s in (-1, 1):
        m.sphere(H + V(0.14 + 0.07 * s, 0.03, 0.14 - 0.07 * s), 0.034, "dark")
    m.capsule(H + V(0.2, -0.08, 0.08), H + V(0.08, -0.08, 0.2), 0.016, None, "dark")
    m.cyl(H + V(0, 0.2, 0), H + V(0, 0.22, 0), 0.03, "metal")               # and an umbrella, just in case
    m.capsule(H + V(-0.02, 0.1, -0.02), H + V(-0.02, 0.5, -0.02), 0.02, None, "metal")
    for q in range(8):
        t = q * TAU_ / 8
        m.ellipsoid(H + V(0.21 * math.cos(t), 0.43, 0.21 * math.sin(t)), (0.16, 0.09, 0.16), "rose" if q % 2 else "salt", k=0.01)
    m.sphere(H + V(-0.02, 0.56, -0.02), 0.035, "gold")
    return m


def f_row(green=True):
    """A row of seed beds, drawn onto the ground."""
    m, g = KModel(), rng(5)
    for q in range(7):
        x = -0.72 + 0.24 * q
        m.ellipsoid((x, 0.0, 0), (0.15, 0.045, 0.2), "soil")
        if green:
            for t in range(4):
                a = t * 1.57 + q
                m.capsule((x, 0.03, 0), (x + 0.09 * math.cos(a), 0.12, 0.09 * math.sin(a)), 0.022, 0.006, "lime" if t % 2 else "leaf")
    return m


def autumnleaf():
    """One leaf, off a tree in the park: five points and a stalk, as big as a crab is afraid it is."""
    m, up = KModel(), V(0, 1, 0)
    side, c = V(1, 0, -1) / math.sqrt(2), V(0, 0.42, 0)
    for a, r in ((0, 0.4), (1.05, 0.36), (-1.05, 0.36), (2.1, 0.25), (-2.1, 0.25)):
        d = up * math.cos(a + 0.35) + side * math.sin(a + 0.35)
        m.capsule(c, c + d * r, 0.105, 0.03, "leaf2", k=0.05)
        m.capsule(c, c + d * r * 0.8 + V(0.075, 0.02, 0.075), 0.016, 0.012, "gold")
    m.capsule(c, c - (up * math.cos(0.35) + side * math.sin(0.35)) * 0.36, 0.03, 0.022, "orbark")
    return m


def solarsail():
    """A sail that has come off a satellite: twelve blue cells in a gold frame, standing on one corner in the dust."""
    m = KModel()
    u, w = V(1, 0, -1) / math.sqrt(2), V(0.16, 0.98, 0.16)
    o, n = V(0, 0.42, 0), V(0.68, -0.22, 0.68)
    at = lambda a, b: o + u * a + w * b
    for i in range(4):
        for j in range(3):
            a, b = -0.45 + 0.3 * i, -0.24 + 0.24 * j
            for q in (-0.07, 0.0, 0.07):
                m.capsule(at(a - 0.1, b + q), at(a + 0.1, b + q), 0.042, 0.042, "navy" if (i + j) % 3 else "cyan", k=0.02)
    for b in (-0.38, 0.38):
        m.capsule(at(-0.64, b), at(0.64, b), 0.035, 0.035, "gold")
    for a in (-0.64, 0.0, 0.64):
        m.capsule(at(a, -0.38), at(a, 0.38), 0.03, 0.03, "gold")
    m.capsule(at(0.64, 0.0), at(0.86, -0.06), 0.03, 0.02, "metal")
    m.sphere(at(0.88, -0.07), 0.05, "metal")
    return m


WEATHER = {
    "wo_sail": (solarsail, 130, 110, 34),
    "wo_leaf": (autumnleaf, 80, 90, 24),
    "wo_cloud": (cloudtree, 150, 170, 34), "wo_cloud2": (L(cloudtree, 5, 0.8, 0.58), 130, 140, 34), "wo_sun": (suntree, 140, 160, 34), "wo_sun2": (L(suntree, 8, 0.7), 140, 150, 34), "wo_storm": (stormtree, 150, 180, 34), "wo_snow": (snowtree, 140, 150, 34),
    "wo_bow": (rainbow, 240, 170, 50), "wo_works": (weatherworks, 200, 250, 62), "wo_sock": (windsock, 150, 150, 22), "wo_crate": (boltcrate, 90, 90, 28), "wo_crate2": (L(boltcrate, "sun"), 90, 90, 28), "wo_crate3": (L(boltcrate, "cloud"), 90, 90, 28),
    "wo_jar": (fogjar, 60, 70, 22), "wo_jar2": (L(fogjar, "nimbus"), 60, 70, 22), "wo_can": (wateringcan, 180, 140, 50), "wo_ladder": (ladder, 80, 130, 26), "wo_scare": (scarestorm, 110, 140, 24),
}
WFLAT = {"f_row": (f_row, 100, 60, 30), "f_row0": (L(f_row, False), 100, 60, 30)}
base.P.update(WEATHER)
base.P.update(WFLAT)
base.FLATS.update(WFLAT)

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main(a[1:] or [*WEATHER, *WFLAT] if a[:1] == ["sheet"] else a)
