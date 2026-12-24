"""Props for the eight corners: a sphinx, the moon, three trains, a snow wall and what is left of a cake.
Registers into props.P after overprops.py. `python cornerprops.py sheet [names]` writes a contact sheet."""
import sys

from overprops import *
from overprops import base, L, ringof, rng, DIAG, I3

base.RAMP.update(moon=(95, 7, (0.62, 1.0), 0.03), moond=(95, 6, (0.5, 0.86), 0.035), ink2=(270, 5, (0.12, 0.42), 0.05))
base.MATS.update(moon=Material("moon", gain=0.62, bias=0.42), moond=Material("moond", gain=0.6, bias=0.36), ink2=Material("ink2", gain=0.8, bias=0.1))


def sphinx(mood="ask"):
    """Three thousand years on the same cushion. She sits towards +z."""
    m, R = KModel(), rot(yaw=-math.pi / 2)
    P = lambda s, y, f: V(s, y, f)
    m.box(P(0, 0.11, -0.1), (0.98, 0.11, 1.5), "stone", r=0.04)
    m.box(P(0, 0.26, -0.1), (0.88, 0.06, 1.38), "sand", r=0.03)
    for q in range(-3, 4):
        m.box(P(0.27 * q, 0.26, 1.29), (0.07, 0.035, 0.02), "cyan" if q % 2 else "gold", r=0.0)
    m.ellipsoid(P(0, 0.78, -0.72), (0.56, 0.52, 0.72), "sand", k=0.12)
    m.ellipsoid(P(0, 0.82, 0.05), (0.46, 0.46, 0.66), "sand", k=0.18)
    m.ellipsoid(P(0, 1.12, 0.42), (0.42, 0.6, 0.38), "sand", k=0.18)
    for s in (-1, 1):
        m.ellipsoid(P(0.52 * s, 0.62, -0.78), (0.22, 0.34, 0.44), "sand", k=0.08)
        m.capsule(P(0.56 * s, 0.4, -0.5), P(0.56 * s, 0.38, -0.05), 0.13, 0.12, "sand", k=0.05)
        m.capsule(P(0.29 * s, 0.76, 0.42), P(0.31 * s, 0.42, 0.86), 0.17, 0.14, "sand", k=0.1)
        m.capsule(P(0.31 * s, 0.42, 0.7), P(0.31 * s, 0.4, 1.12), 0.14, 0.15, "sand", k=0.05)
        for t in (-0.09, 0.0, 0.09):
            m.sphere(P(0.31 * s + t, 0.36, 1.24), 0.055, "sand", k=0.03)
        for y, r in ((0.98, 0.03), (0.86, 0.026)):
            m.torus(P(0.3 * s, y - 0.24, 0.6), 0.165, r, "gold", axis=(0, 0.6, 0.8))
        # wings, folded
        for q in range(6):
            a = P(0.42 * s, 1.24 - 0.03 * q, 0.18 - 0.05 * q)
            b = P((0.62 + 0.02 * q) * s, 1.62 - 0.17 * q, -0.86 - 0.09 * q)
            m.capsule(a, b, 0.085, 0.035, ("cyan", "salt", "gold")[q % 3], k=0.02)
    pts = [P(0.1, 0.62, -1.38), P(0.5, 0.5, -1.62), P(0.86, 0.72, -1.4), P(0.9, 1.06, -1.2)]
    for a, b in zip(pts, pts[1:]):
        m.capsule(a, b, 0.055, 0.05, "sand", k=0.04)
    m.sphere(pts[-1] + V(0, 0.08, 0), 0.12, "wood", k=0.03)
    # collar
    for q in range(3):
        m.torus(P(0, 1.42 - 0.07 * q, 0.47 + 0.035 * q), 0.27 + 0.045 * q, 0.045, ("gold", "cyan", "rose")[q], axis=(0, 0.92, 0.4))
    # head: a face that has just thought of something, and lost it
    dy, dz, tl = {"ask": (0, 0, 0), "think": (0.03, -0.03, 0.09)}[mood]
    H = P(0, 1.86 + dy, 0.56 + dz)
    m.ellipsoid(H, (0.29, 0.33, 0.29), "wall", k=0.0)
    m.ellipsoid(H + P(0, -0.16, 0.06), (0.21, 0.19, 0.21), "wall", k=0.06)
    m.ellipsoid(H + P(0, 0.09, -0.08), (0.36, 0.34, 0.33), "gold", k=0.0)
    for s in (-1, 1):
        for q in range(4):
            m.capsule(H + P((0.3 + 0.035 * q) * s, 0.12 - 0.15 * q, -0.04), H + P((0.33 + 0.035 * q) * s, 0.0 - 0.15 * q, 0.0), 0.095, 0.085, "navy" if q % 2 else "gold", k=0.01)
        m.ellipsoid(H + P(0.115 * s + tl * 0.2, 0.0, 0.265), (0.062, 0.05 if mood == "ask" else 0.018, 0.03), "salt")
        m.ellipsoid(H + P(0.115 * s + tl * 0.3, 0.0 + tl * 0.15, 0.29), (0.03, 0.042 if mood == "ask" else 0.014, 0.018), "ink2")
        m.capsule(H + P(0.055 * s, 0.085 + (0.03 if mood == "think" and s > 0 else 0), 0.28), H + P(0.19 * s, 0.1 + (0.05 if mood == "think" and s > 0 else 0), 0.24), 0.016, 0.012, "ink2")
        m.capsule(H + P(0.17 * s, -0.02, 0.26), H + P(0.25 * s, -0.01, 0.2), 0.012, 0.008, "ink2")
    m.capsule(H + P(0, -0.02, 0.3), H + P(0, -0.1, 0.33), 0.03, 0.036, "wall", k=0.03)
    if mood == "ask":
        m.capsule(H + P(-0.07, -0.185, 0.275), H + P(0.07, -0.185, 0.275), 0.02, None, "rose")
    else:
        m.ellipsoid(H + P(0.03, -0.19, 0.275), (0.032, 0.036, 0.02), "rose")
    m.box(H + P(0, 0.27, 0.14), (0.3, 0.045, 0.16), "navy", r=0.02)
    m.capsule(H + P(0, 0.26, 0.29), H + P(0, 0.46, 0.33), 0.035, 0.022, "gold")
    m.sphere(H + P(0, 0.48, 0.34), 0.045, "cyan")
    return m


def moon(eyes="open"):
    """It has nobody to play with."""
    m, g = KModel(), rng(4)
    c, r = V(0, 1.55, 0), 1.08
    n = unit(V(1, 0.82, 1))
    a, b = unit(np.cross(V(0, 1, 0), n)), None
    b = unit(np.cross(n, a))
    m.sphere(c, r, "moon")
    at = lambda u, v, d=0.0: c + unit(n + a * u + b * v) * (r + d)
    for u, v, s in ((-0.85, 0.5, 0.2), (0.72, 0.72, 0.15), (0.95, -0.4, 0.17), (-0.95, -0.5, 0.13), (0.2, 1.0, 0.11), (-0.4, 0.95, 0.09), (0.55, -0.9, 0.1)):
        p = at(u, v)
        F = np.stack([unit(np.cross(unit(p - c), V(0, 1, 0.1))), unit(p - c), np.cross(unit(np.cross(unit(p - c), V(0, 1, 0.1))), unit(p - c))], 1).astype(f32)
        m.ellipsoid(p, (s, 0.02, s), "moond", R=F)
    for s in (-1, 1):
        p = at(0.3 * s, 0.1, -0.01)
        if eyes == "open":
            m.sphere(p, 0.1, "ink2")
            m.sphere(at(0.3 * s - 0.035, 0.15, 0.08), 0.032, "salt")
        else:
            for q in range(5):
                m.sphere(at(0.3 * s + (q - 2) * 0.05, 0.08 + 0.018 * (q - 2) ** 2, 0.01), 0.03, "ink2")
        m.ellipsoid(at(0.5 * s, -0.14, -0.02), (0.1, 0.06, 0.1), "rose")
    for q in range(7):
        t = (q - 3) / 3
        m.sphere(at(0.13 * t, -0.2 + 0.05 * t * t, 0.005), 0.024, "ink2")
    for q in range(5):
        an = q * 1.31
        p = V(1.2 * math.cos(an), 0.35 + 2.3 * g.random(), 1.2 * math.sin(an))
        m.sphere(p, 0.04, "amber")
    return m


def train(coat="rose", load="coal"):
    """Towards +x. What it is carrying is on the back, so that one can tell from a long way off."""
    m, g = KModel(), rng(3)
    m.box((0, 0.3, 0), (1.5, 0.07, 0.46), "metal", r=0.02)
    for x in (-1.15, -0.72, 0.1, 0.55, 1.0):
        for s in (-1, 1):
            r = 0.2 if x < 0.9 else 0.15
            m.cyl((x, r, 0.42 * s), (x, r, 0.53 * s), r, "metal")
            m.cyl((x, r, 0.53 * s), (x, r, 0.56 * s), r * 0.5, "gold")
    m.capsule((0.1, 0.22, 0.58), (0.55, 0.22, 0.58), 0.03, None, "gold")
    # the engine
    m.cyl((0.02, 0.74, 0), (1.22, 0.74, 0), 0.36, coat)
    for x in (0.2, 0.62, 1.04):
        m.cyl((x - 0.03, 0.74, 0), (x + 0.03, 0.74, 0), 0.375, "gold")
    m.cyl((1.22, 0.74, 0), (1.3, 0.74, 0), 0.31, "metal")
    m.sphere((1.32, 0.74, 0), 0.13, "amber")
    m.cyl((0.95, 1.05, 0), (0.95, 1.42, 0), 0.1, "metal", r2=0.17)
    m.cyl((0.95, 1.42, 0), (0.95, 1.48, 0), 0.19, "gold")
    m.sphere((0.42, 1.12, 0), 0.13, "gold")
    m.box((-0.22, 0.95, 0), (0.26, 0.55, 0.42), coat, r=0.03)
    m.box((-0.22, 1.14, 0.42), (0.15, 0.15, 0.02), "amber", r=0.01)
    m.box((0.045, 1.14, 0.0), (0.02, 0.15, 0.24), "amber", r=0.01)
    m.box((-0.22, 1.54, 0), (0.36, 0.05, 0.5), "navy", r=0.02)
    for q in range(5):
        m.capsule((1.44, 0.28, -0.32 + 0.16 * q), (1.66, 0.06, -0.24 + 0.12 * q), 0.03, None, coat)
    # what is behind it
    m.box((-1.02, 0.6, 0), (0.5, 0.24, 0.44), coat, r=0.02)
    if load == "coal":
        for q in range(26):
            m.box((-1.02 + g.uniform(-0.4, 0.4), 0.84 + 0.2 * g.random(), g.uniform(-0.34, 0.34)), (0.09, 0.08, 0.09), "ink2" if q % 3 else "metal", R=rot(yaw=q), r=0.02)
    elif load == "tea":
        m.ellipsoid((-1.02, 1.06, 0), (0.36, 0.3, 0.34), "salt")
        m.cyl((-1.02, 1.32, 0), (-1.02, 1.38, 0), 0.14, coat)
        m.sphere((-1.02, 1.43, 0), 0.05, "gold")
        m.capsule((-0.72, 1.02, 0), (-0.48, 1.26, 0), 0.07, 0.04, "salt")
        m.torus((-1.4, 1.08, 0), 0.14, 0.035, "salt", axis=(0, 0, 1))
        for q, ca, sa in ringof(6):
            m.sphere((-1.02 + 0.33 * ca, 1.04, 0.32 * sa), 0.05, coat)
    else:
        m.box((-1.02, 1.36, 0), (0.54, 0.04, 0.48), "navy", r=0.02)
        for x in (-1.44, -1.02, -0.6):
            m.capsule((x, 0.84, 0.4), (x, 1.34, 0.4), 0.022, None, "gold")
            m.capsule((x, 0.84, -0.4), (x, 1.34, -0.4), 0.022, None, "gold")
        for q, (x, c) in enumerate(((-1.24, "rose"), (-0.82, "cyan"), (-1.02, "leaf2"))):
            z = 0.2 if q < 2 else -0.2
            m.ellipsoid((x, 0.9, z), (0.12, 0.16, 0.11), c)
            m.sphere((x, 1.12, z), 0.1, "wall")
            m.ellipsoid((x, 1.2, z), (0.11, 0.06, 0.11), "wood" if q % 2 else "navy")
    return m


def snowfort(flag="cyan"):
    """Behind it there are forty people with very cold hands. It looks towards +x or -x, all the same."""
    m, g = KModel(), rng(9)
    for y in range(3):
        for q in range(7 - (y % 2)):
            m.box((g.uniform(-0.03, 0.03), 0.16 + 0.3 * y, -0.96 + 0.32 * q + 0.16 * (y % 2)), (0.2, 0.14, 0.15), "snow", r=0.05)
    for q in range(4):
        m.box((0, 1.06, -0.96 + 0.64 * q), (0.19, 0.13, 0.14), "snow", r=0.05)
    for q in range(5):
        z = -0.76 + 0.38 * q
        m.sphere((-0.1, 1.06 + 0.07 * (q % 2), z), 0.12, "wall")
        m.ellipsoid((-0.1, 1.17 + 0.07 * (q % 2), z), (0.14, 0.1, 0.14), flag)
        m.sphere((-0.1, 1.29 + 0.07 * (q % 2), z), 0.045, "salt")
    for q in range(6):
        m.sphere((0.34, 0.09 + 0.14 * (q > 3), -0.5 + 0.17 * (q % 4) + 0.08 * (q > 3)), 0.09, "snow")
    return m


def plate(what="crumbs"):
    m, g = KModel(), rng(2)
    m.cyl((0, 0.0, 0), (0, 0.04, 0), 0.44, "salt", r2=0.5)
    m.torus((0, 0.05, 0), 0.46, 0.028, "cyan")
    if what == "crumbs":
        for q in range(26):
            a, r = g.uniform(0, 6.28), 0.36 * math.sqrt(g.random())
            m.sphere((r * math.cos(a), 0.06, r * math.sin(a)), g.uniform(0.02, 0.045), ("cream", "party", "wood")[q % 3])
        m.box((0.12, 0.13, -0.1), (0.1, 0.08, 0.07), "cream", R=rot(yaw=0.6), r=0.02)
        m.ellipsoid((0.12, 0.23, -0.1), (0.11, 0.04, 0.08), "party")
        m.sphere((-0.2, 0.09, 0.14), 0.05, "rose")
    else:
        for q in range(4):
            z = -0.21 + 0.14 * q
            for t in range(5):
                x = -0.24 + 0.12 * t
                m.sphere((x, 0.12 + 0.05 * abs(t - 2) / 2, z), 0.065, "rust", k=0.05)
        m.capsule((0.0, 0.2, -0.2), (0.0, 0.2, 0.22), 0.02, None, "amber")
    return m


CORNER = {
    "cn_sphinx": (sphinx, 220, 220, 76), "cn_sphinx2": (L(sphinx, "think"), 220, 220, 76), "cn_moon": (moon, 150, 190, 44), "cn_moon2": (L(moon, "shut"), 150, 190, 44),
    "cn_train_r": (L(train, "rose", "coal"), 190, 160, 60), "cn_train_b": (L(train, "cyan", "tea"), 190, 160, 60), "cn_train_g": (L(train, "amber", "people"), 190, 160, 60),
    "cn_fort_l": (L(snowfort, "cyan"), 140, 130, 46), "cn_fort_r": (L(snowfort, "rose"), 140, 130, 46), "cn_plate": (plate, 70, 60, 26), "cn_sausage": (L(plate, "sausage"), 70, 60, 26),
}
base.P.update(CORNER)

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main(a[1:] or [*CORNER] if a[:1] == ["sheet"] else a)
