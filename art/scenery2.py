"""Props for the Sunken Choir, the Neon Warrens and the guild keep. Registers into props.P next to scenery.py."""
import sys

import scenery as S
from scenery import *

base = S.base


def glyph(m, c, axis, mat, seed, s=0.1):
    """An invented character made of a few neon strokes, on a sign facing +x or +z."""
    g = np.random.default_rng(seed)
    o = V(0, 0, 1) if axis == "x" else V(1, 0, 0)
    c = np.asarray(c, f32)
    P_ = lambda a, b: c + o * a * s + V(0, b * s, 0)
    rows = [(-1, y, 1, y) for y in (0.95, 0.0, -0.95)]
    cols = [(x, 1, x, -1) for x in (-0.8, 0.0, 0.8)]
    pickd = [rows[i] for i in g.permutation(3)[:2]] + [cols[i] for i in g.permutation(3)[:2 if seed % 3 else 1]]
    if seed % 2:
        pickd.append((-0.7, -0.2, 0.7, 0.6))
    for x0, y0, x1, y1 in pickd:
        m.capsule(P_(x0, y0), P_(x1, y1), 0.022, None, mat)


# ------------------------------------------------------------------ the Neon Warrens
def neonwall(kind=0, h=2.05):
    m = KModel()
    mat = ("dark", "slate", "dark")[kind % 3]
    m.box((0, h / 2, 0), (0.5, h / 2, 0.5), mat, r=0.012)
    m.box((0, h - 0.02, 0), (0.505, 0.05, 0.505), "slate_d", r=0.004)
    m.box((0.5, h - 0.06, 0), (0.035, 0.035, 0.51), ("rose", "cyan", "violet")[kind % 3], r=0.012)   # a lit cornice
    m.box((0, h - 0.06, 0.5), (0.51, 0.035, 0.035), ("rose", "cyan", "violet")[kind % 3], r=0.012)
    if kind == 0:                                         # what lives on the roofs
        m.box((-0.05, h + 0.12, 0.02), (0.24, 0.12, 0.2), "slate", r=0.02)
        m.cyl((-0.05, h + 0.23, 0.02), (-0.05, h + 0.27, 0.02), 0.14, "dark")
    if kind == 1:
        m.cyl((0.1, h, -0.12), (0.1, h + 0.16, -0.12), 0.07, "rust")
        m.cyl((-0.22, h, 0.2), (-0.22, h + 0.1, 0.2), 0.1, "slate")
    m.box((0, 0.07, 0), (0.525, 0.08, 0.525), "metal_d", r=0.015)
    if kind == 0:                                         # shutters and conduits
        for q in range(12):
            m.box((0.51, 0.24 + 0.085 * q, 0.02), (0.02, 0.03, 0.34), "metal", r=0.01)
            m.box((0.02, 0.24 + 0.085 * q, 0.51), (0.34, 0.03, 0.02), "metal", r=0.01)
        for z in (-0.42, 0.44):
            m.cyl((0.53, 0.1, z), (0.53, h, z), 0.035, "rust")
            m.cyl((z, 0.1, 0.53), (z, h, 0.53), 0.035, "copper")
        m.box((0.53, 1.4, 0), (0.02, 0.025, 0.36), "rose", r=0.01)
        m.box((0, 1.4, 0.53), (0.36, 0.025, 0.02), "rose", r=0.01)
        m.box((0.54, 1.68, 0.05), (0.08, 0.1, 0.16), "metal", r=0.02)
    if kind == 1:                                         # lit windows, many of them
        g = np.random.default_rng(3)
        for a in range(4):
            for y in range(7):
                k = ("cyan", "amber", "dark", "violet", "dark")[g.integers(5)]
                m.box((0.505, 0.3 + 0.24 * y, -0.33 + 0.22 * a), (0.015, 0.075, 0.07), k, r=0.008)
                k = ("cyan", "amber", "dark", "rose", "dark")[g.integers(5)]
                m.box((-0.33 + 0.22 * a, 0.3 + 0.24 * y, 0.505), (0.07, 0.075, 0.015), k, r=0.008)
    if kind == 2:                                         # upright signs
        for ax, c, k in (("x", (0.56, 1.2, 0.12), "rose"), ("z", (0.08, 1.2, 0.56), "cyan")):
            m.box(c, (0.045, 0.5, 0.17) if ax == "x" else (0.17, 0.5, 0.045), "dark", r=0.02)
            e = V(0.05, 0, 0) if ax == "x" else V(0, 0, 0.05)
            for q in range(3):
                glyph(m, V(*c) + e + V(0, 0.32 - 0.32 * q, 0), ax, k, 11 + q * 3 + (ax == "x") * 5, 0.1)
            r = (0.012, 0.5, 0.012)
            for z in (-0.17, 0.17):
                m.box(V(*c) + e + (V(0, 0, z) if ax == "x" else V(z, 0, 0)), r, "violet", r=0.005)
        m.box((0.53, 0.3, -0.3), (0.03, 0.16, 0.1), "metal", r=0.02)
        m.cyl((0.56, 0.3, -0.3), (0.58, 0.3, -0.3), 0.07, "dark")
    return m


def vending(glow="cyan", seed=0):
    m = KModel()
    m.box((0, 0.66, 0), (0.3, 0.64, 0.34), "roof2" if glow == "amber" else "cloth" if glow == "rose" else "roof", r=0.04)
    m.box((0.29, 0.8, -0.06), (0.03, 0.4, 0.22), "dark", r=0.02)
    g = np.random.default_rng(seed + 4)
    for r in range(4):
        m.box((0.315, 0.5 + 0.19 * r, -0.06), (0.02, 0.012, 0.21), glow, r=0.005)
        for q in range(4):
            k = ("rose", "lime", "amber", "cyan", "violet", "snow")[g.integers(6)]
            m.cyl((0.325, 0.515 + 0.19 * r, -0.21 + 0.1 * q), (0.325, 0.6 + 0.19 * r, -0.21 + 0.1 * q), 0.032, k)
    m.box((0.31, 0.85, 0.25), (0.02, 0.2, 0.06), glow, r=0.01)
    m.box((0.31, 0.27, -0.05), (0.02, 0.07, 0.2), "dark", r=0.01)
    m.box((0, 1.34, 0), (0.24, 0.06, 0.28), glow, r=0.02)
    for q in range(4):
        m.box((-0.1 + 0.06 * q, 0.7, 0.345), (0.014, 0.5, 0.01), "metal", r=0.004)
    return m


def neonsign(kind=0):
    m = KModel()
    c = ("rose", "cyan", "lime")[kind]
    m.box((0, 0.06, 0), (0.2, 0.06, 0.2), "metal", r=0.02)
    m.cyl((0, 0.05, 0), (0, 1.9, 0), 0.05, "metal")
    d = unit(V(1, 0, 1))
    if kind == 0:                                         # a paper lantern of light
        for s_, y in ((1, 1.75), (-1, 1.45)):
            e = d * 0 + V(-0.3, 0, 0.3) * s_ * -1
            m.capsule((0, y + 0.22, 0), e + V(0, y + 0.22, 0), 0.025, None, "metal")
            m.ellipsoid(e + V(0, y - 0.04, 0), (0.17, 0.2, 0.17), c)
            for q in (-0.2, 0.17):
                m.cyl(e + V(0, y - 0.04 + q, 0), e + V(0, y + q, 0), 0.09, "gold")
            m.capsule(e + V(0, y - 0.24, 0), e + V(0, y - 0.4, 0), 0.025, 0.012, "gold")
    elif kind == 1:                                       # stacked boards
        for q, (y, k) in enumerate(((1.72, "cyan"), (1.36, "violet"), (1.0, "cyan"))):
            m.box((0.05, y, 0), (0.04, 0.15, 0.36 - 0.05 * q), "dark", r=0.02)
            for z in (-0.18, 0.02, 0.2)[: 3 - (q == 2)]:
                glyph(m, (0.1, y, z), "x", k, 21 + q * 7 + int(z * 50), 0.075)
            m.box((0.0, y, 0.0), (0.3 - 0.04 * q, 0.13, 0.03), "dark", r=0.02)
            for x in (-0.16, 0.03, 0.2)[: 3 - (q == 2)]:
                glyph(m, (x, y, 0.045), "z", k, 31 + q * 7 + int(x * 50), 0.065)
    else:                                                 # an arrow that never stops pointing
        m.torus((0, 1.75, 0), 0.32, 0.035, "lime", axis=d)
        m.torus((0, 1.75, 0), 0.23, 0.03, "rose", axis=d)
        s_ = V(-1, 0, 1) / math.sqrt(2)
        m.capsule(V(0, 1.75, 0) - s_ * 0.13 + d * 0.04, V(0, 1.75, 0) + s_ * 0.13 + d * 0.04, 0.035, None, "amber")
        for y in (-0.1, 0.1):
            m.capsule(V(0, 1.75, 0) + s_ * 0.13 + d * 0.04, V(0, 1.75 + y, 0) + s_ * 0.02 + d * 0.04, 0.035, None, "amber")
    return m


def noodlebar():
    m = KModel()
    m.box((0, 0.42, 0.05), (0.34, 0.42, 0.72), "wood", r=0.02)
    m.box((0.05, 0.87, 0.05), (0.46, 0.04, 0.8), "wood_l", r=0.02)
    for x, z in ((-0.36, -0.7), (-0.36, 0.8), (0.42, -0.7), (0.42, 0.8)):
        m.cyl((x, 0, z), (x, 1.75, z), 0.04, "metal")
    m.box((0.02, 1.82, 0.05), (0.56, 0.05, 0.9), "roof2", R=rot(pitch=0.1), r=0.02)
    for q in range(6):                                    # hanging cloth
        m.box((0.56, 1.55, -0.62 + 0.27 * q), (0.015, 0.17, 0.115), "cloth" if q % 2 else "roof2", r=0.01)
        if q % 2 == 0:
            glyph(m, (0.58, 1.55, -0.62 + 0.27 * q), "x", "snow", 41 + q, 0.07)
    for q in range(3):
        c = V(0.24, 0.95, -0.4 + 0.42 * q)
        m.cyl(c - V(0, 0.04, 0), c + V(0, 0.05, 0), 0.075, "snow", r2=0.12)
        m.ellipsoid(c + V(0, 0.05, 0), (0.1, 0.03, 0.1), "amber")
        m.capsule(c + V(0.02, 0.05, 0.0), c + V(0.14, 0.2, 0.05), 0.012, None, "wood")
        s = V(0.72, 0, -0.4 + 0.42 * q)
        m.cyl(s, s + V(0, 0.42, 0), 0.035, "metal")
        m.cyl(s + V(0, 0.4, 0), s + V(0, 0.48, 0), 0.14, "rose")
    m.cyl((-0.1, 0.9, 0.5), (-0.1, 1.2, 0.5), 0.17, "metal")
    m.torus((-0.1, 1.2, 0.5), 0.17, 0.025, "gold")
    for z in (-0.78, 0.9):
        m.ellipsoid((0.5, 1.5, z), (0.12, 0.15, 0.12), "amber")
        m.cyl((0.5, 1.64, z), (0.5, 1.68, z), 0.06, "gold")
    return m


def billboard():
    m = KModel()
    for z in (-0.7, 0.7):
        m.cyl((0, 0, z), (0, 1.5, z), 0.055, "metal")
        m.box((0, 0.05, z), (0.16, 0.06, 0.16), "metal", r=0.02)
    m.box((0, 1.85, 0), (0.09, 0.62, 1.0), "dark", r=0.03)
    m.box((0.08, 1.85, 0), (0.025, 0.54, 0.92), "violet", r=0.02)
    m.ellipsoid((0.11, 1.8, -0.4), (0.03, 0.3, 0.3), "rose")
    m.ellipsoid((0.125, 1.86, -0.4), (0.03, 0.19, 0.19), "snow")
    for z in (-0.47, -0.33):
        m.ellipsoid((0.155, 1.89, z), (0.012, 0.05, 0.025), "dark")
    for q in range(3):
        glyph(m, (0.12, 2.12 - 0.29 * q, 0.25), "x", "cyan", 51 + q, 0.1)
        glyph(m, (0.12, 2.12 - 0.29 * q, 0.6), "x", "amber", 61 + q, 0.1)
    for z in np.linspace(-0.9, 0.9, 7):
        m.capsule((0.05, 2.5, z), (0.22, 2.55, z), 0.018, None, "metal")
        m.sphere((0.24, 2.54, z), 0.04, "amber")
    return m


def dumpster():
    m = KModel()
    m.box((0, 0.36, 0), (0.3, 0.28, 0.5), "copper", r=0.03)
    m.box((0, 0.66, 0), (0.34, 0.03, 0.54), "dark", R=rot(pitch=0.08), r=0.01)
    for z in (-0.42, 0, 0.42):
        m.box((0.31, 0.36, z), (0.02, 0.26, 0.025), "copper", r=0.01)
    for x in (-0.22, 0.22):
        for z in (-0.4, 0.4):
            m.sphere((x, 0.06, z), 0.07, "dark")
    m.ellipsoid((0.42, 0.13, 0.35), (0.16, 0.15, 0.17), "dark")
    m.ellipsoid((0.5, 0.1, 0.08), (0.13, 0.12, 0.13), "slate")
    m.box((-0.1, 0.76, 0.2), (0.13, 0.09, 0.14), "sand", R=rot(yaw=0.5), r=0.01)
    return m


def cablepole():
    m = KModel()
    m.cyl((0, 0, 0), (0, 2.2, 0), 0.07, "wood")
    m.box((0, 1.95, 0), (0.05, 0.04, 0.5), "wood", r=0.01)
    m.box((0.02, 1.65, 0), (0.05, 0.035, 0.38), "wood", r=0.01)
    for z in (-0.42, -0.16, 0.16, 0.42):
        m.cyl((0, 1.98, z), (0, 2.1, z), 0.035, "snow")
        p = V(0, 2.08, z)
        for q in range(1, 7):
            t = q / 6
            n = V(0.75 * t, 2.08 - 0.5 * math.sin(t * 2.2), z + 0.15 * t)
            m.capsule(p, n, 0.014, None, "dark")
            p = n
    m.box((0.1, 1.2, 0), (0.09, 0.2, 0.14), "metal", r=0.02)
    m.box((0.2, 1.24, 0), (0.01, 0.05, 0.05), "lime", r=0.005)
    m.cyl((-0.08, 1.35, 0.12), (-0.08, 1.75, 0.12), 0.1, "metal")
    return m


# ------------------------------------------------------------------ the Sunken Choir
def reefwall(kind=0, h=1.4):
    """Cathedral masonry the sea has been furnishing for a few centuries."""
    m, g = KModel(), np.random.default_rng(kind + 71)
    m.box((0, h / 2, 0), (0.5, h / 2, 0.5), "copper", r=0.02)
    m.box((0, h, 0), (0.54, 0.06, 0.54), "marble", r=0.02)
    m.box((0, h + 0.05, 0), (0.44, 0.03, 0.44), "copper_d", r=0.01)
    for i in range(5):
        m.ellipsoid((g.uniform(-0.36, 0.36), h + 0.07, g.uniform(-0.36, 0.36)), (g.uniform(0.05, 0.14), 0.035, g.uniform(0.05, 0.12)), "moss" if i % 2 else "copper")
    m.box((0, 0.09, 0), (0.54, 0.1, 0.54), "marble", r=0.02)
    if kind != 1:
        for x, z in ((0.5, 0.5), (0.5, -0.5), (-0.5, 0.5)):
            m.cyl((x, 0.1, z), (x, h, z), 0.09, "marble")
    if kind == 1:                                         # stained glass
        for ax in ("x", "z"):
            f = (lambda a, y, d: V(d, y, a)) if ax == "x" else (lambda a, y, d: V(a, y, d))
            n = V(1, 0, 0) if ax == "x" else V(0, 0, 1)
            m.box(f(0, 0.62, 0.5), (0.03, 0.4, 0.27) if ax == "x" else (0.27, 0.4, 0.03), "marble", r=0.02)
            m.cyl(f(0, 1.0, 0.47), f(0, 1.0, 0.53), 0.27, "marble")
            for i, (a, y, r, k) in enumerate(((0, 1.0, 0.1, "amber"), (-0.13, 0.86, 0.08, "rose"), (0.13, 0.86, 0.08, "violet"), (0, 0.78, 0.09, "cyan"), (-0.14, 0.62, 0.09, "cyan"), (0.14, 0.62, 0.09, "amber"), (0, 0.55, 0.08, "rose"), (-0.13, 0.4, 0.09, "violet"), (0.13, 0.4, 0.09, "cyan"), (0, 0.33, 0.07, "lime"))):
                m.ellipsoid(f(a, y, 0.54), (0.025, r, r * 0.8) if ax == "x" else (r * 0.8, r, 0.025), k)
    for i in range(7 if kind != 1 else 3):
        face, a, y = g.random() < 0.5, g.uniform(-0.4, 0.4), g.uniform(0.15, h * 0.9) if kind != 1 else g.uniform(0.05, 0.2)
        c = V(0.52, y, a) if face else V(a, y, 0.52)
        k = ("coral", "moss", "violet", "coral", "rose")[g.integers(5)]
        m.ellipsoid(c, (0.09, 0.08, 0.1), k, k=0.02)
        if k == "coral":
            for q in range(3):
                e = c + V(g.uniform(0.02, 0.16), g.uniform(0.1, 0.22), g.uniform(-0.12, 0.12))
                m.capsule(c, e, 0.035, 0.02, "coral")
    if kind == 2:
        for i in range(3):
            c = V(g.uniform(-0.3, 0.3), h + 0.05, g.uniform(-0.3, 0.3))
            for q in range(4):
                m.capsule(c, c + V(g.uniform(-0.2, 0.2), g.uniform(0.2, 0.45), g.uniform(-0.2, 0.2)), 0.04, 0.02, "coral")
    return ruled(m, masonry({"copper"}, 0.34, 0.2))


def kelp(seed=0, h=1.6, glow="lime"):
    m, g = KModel(), np.random.default_rng(seed + 5)
    for s_ in range(4):
        x, z = g.uniform(-0.2, 0.2), g.uniform(-0.2, 0.2)
        hh, ph = h * g.uniform(0.6, 1.0), g.uniform(0, 6)
        p = V(x, 0, z)
        for q in range(1, 10):
            t = q / 9
            n = V(x + 0.13 * math.sin(ph + t * 5) * t, hh * t, z + 0.13 * math.cos(ph + t * 4) * t)
            m.capsule(p, n, 0.028 * (1 - 0.5 * t), None, "vine")
            for side in (-1, 1):
                a = ph + q * 1.3 + (side > 0) * 3.14
                d = V(math.cos(a), 0.55, math.sin(a))
                m.ellipsoid(n + unit(d) * 0.1, (0.13, 0.014, 0.045), "jungle" if (q + s_) % 3 else "moss", R=frame_from(unit(d)))
            if q % 4 == 2:
                m.sphere(n + V(0.04, 0.02, 0.03), 0.035, glow)
            p = n
    return m


def pew():
    m = KModel()
    m.box((0, 0.28, 0), (0.17, 0.03, 0.62), "wood", r=0.01)
    m.box((-0.18, 0.5, 0), (0.03, 0.24, 0.62), "wood", R=rot(pitch=0.12), r=0.01)
    for z in (-0.58, 0.58):
        m.box((-0.04, 0.32, z), (0.2, 0.32, 0.035), "wood_l", r=0.02)
        m.sphere((-0.18, 0.72, z), 0.05, "wood_l")
    for q in range(4):
        m.ellipsoid((0.05 - 0.09 * (q % 2), 0.33, -0.4 + 0.26 * q), (0.07, 0.04, 0.08), ("moss", "coral", "rose", "moss")[q])
    m.capsule((0.05, 0.33, 0.12), (0.12, 0.55, 0.16), 0.03, 0.018, "coral")
    m.capsule((0.05, 0.33, 0.12), (0.0, 0.5, 0.05), 0.03, 0.018, "coral")
    return ruled(m, planks({"wood"}, 0.1))


def pipes():
    """What is left of the great organ."""
    m = KModel()
    m.box((0, 0.3, 0), (0.42, 0.3, 0.9), "wood", r=0.03)
    m.box((0, 0.63, 0), (0.48, 0.04, 0.96), "gold", r=0.02)
    m.box((0.45, 0.42, 0), (0.1, 0.03, 0.4), "snow", r=0.01)
    for r in range(2):
        n = 9 - r
        for q in range(n):
            z = (q - (n - 1) / 2) * 1.75 / n
            h = (1.0 + 0.5 * r) * (0.55 + 0.45 * abs(2 * q / (n - 1) - 1)) + 0.1
            x = 0.18 - 0.34 * r
            lean = 0.06 * ((q * 7) % 3 - 1)
            m.cyl((x, 0.65, z), (x, 0.65 + h, z + lean), 0.075, "brass" if (q + r) % 2 else "gold")
            m.torus((x, 0.65 + h, z + lean), 0.07, 0.018, "gold", axis=(0, 1, lean))
            m.sphere((x, 0.66 + h, z + lean), 0.05, "dark")
            m.box((x + 0.07, 0.8, z), (0.012, 0.05, 0.03), "dark", r=0.005)
    for z in (-0.95, 0.95):
        for q in range(4):
            m.capsule((0.2, 0.05, z), (0.2 + 0.1 * (q - 1.5), 0.35 + 0.1 * (q % 2), z * (1 + 0.06 * q)), 0.05, 0.025, "coral")
    return ruled(m, planks({"wood"}, 0.12))


def bell():
    m = KModel()
    R = rot(roll=0.5, pitch=0.3)
    c = V(0, 0.42, 0)
    Q = lambda *o: c + R @ V(*o)
    m.cyl(Q(0, -0.3, 0), Q(0, 0.02, 0), 0.46, "brass", r2=0.31)
    m.cyl(Q(0, 0.0, 0), Q(0, 0.32, 0), 0.31, "brass", r2=0.2, k=0.03)
    m.torus(Q(0, -0.3, 0), 0.45, 0.05, "gold", axis=R @ V(0, 1, 0))
    m.torus(Q(0, -0.02, 0), 0.32, 0.025, "gold", axis=R @ V(0, 1, 0))
    m.sphere(Q(0, 0.34, 0), 0.13, "brass")
    m.torus(Q(0, 0.5, 0), 0.09, 0.03, "gold", axis=R @ V(0, 0, 1))
    for q in range(6):
        a = q * 1.1
        m.ellipsoid(Q(0.36 * math.cos(a), -0.12 + 0.05 * (q % 3), 0.36 * math.sin(a)), (0.07, 0.06, 0.07), "moss" if q % 2 else "coral")
    m.ellipsoid((0, 0.02, 0), (0.6, 0.06, 0.5), "sand")
    return m


def giantshell():
    m = KModel()
    for s_, tilt in ((0, 0.0), (1, 0.75)):
        R = rot(pitch=tilt)
        h = V(-0.35, 0.12, 0)
        for q in range(9):
            z = (q - 4) / 4
            L = 0.85 * math.cos(z * 0.95)
            k = "marble" if q % 2 else "rose"
            b, e = h + R @ V(L * 0.55, 0.12 if s_ else -0.04, 0.38 * z), h + R @ V(L, 0.0, 0.5 * z)
            m.capsule(h + R @ V(0, 0, 0.08 * z), b, 0.05, 0.095, k, k=0.02)
            m.capsule(b, e, 0.095, 0.05, k, k=0.02)
    m.sphere((0.08, 0.27, 0), 0.17, "cyan")
    return m


def seaarch():
    m = KModel()
    for x in (-0.95, 0.95):
        p = V(x * 0.7071, 0, -x * 0.7071)
        m.box(p + V(0, 0.12, 0), (0.24, 0.12, 0.24), "marble", r=0.03)
        m.cyl(p + V(0, 0.2, 0), p + V(0, 1.7, 0), 0.17, "copper")
        m.box(p + V(0, 1.72, 0), (0.23, 0.08, 0.23), "marble", r=0.03)
        for q in range(4):
            m.ellipsoid(p + V(0.15, 0.3 + 0.35 * q, 0.12), (0.07, 0.07, 0.07), "coral" if q % 2 else "moss")
    pr = None
    for q in range(13):
        a = math.pi * q / 12
        r = 0.95 * math.cos(a)
        n = V(r * 0.7071, 1.75 + 0.85 * math.sin(a) ** 0.8, -r * 0.7071)
        if pr is not None and q not in (8,):              # one stone has fallen out
            m.capsule(pr, n, 0.14, None, "copper" if q % 2 else "marble")
        pr = n
    m.sphere((0, 2.72, 0), 0.14, "gold")
    m.sphere((0.1, 2.72, 0.1), 0.09, "cyan")
    return m


# ------------------------------------------------------------------ Starfall Keep, and pedlars
def keepwall(kind=0, h=1.5):
    m = KModel()
    m.box((0, h / 2, 0), (0.5, h / 2, 0.5), "slate", r=0.012)
    m.box((0, 0.1, 0), (0.54, 0.12, 0.54), "stone", r=0.02)
    m.box((0, h, 0), (0.55, 0.07, 0.55), "stone", r=0.02)
    for x in (-0.36, 0.36):
        for z in (-0.36, 0.36):
            m.box((x, h + 0.2, z), (0.17, 0.17, 0.17), "slate", r=0.02)
            m.box((x, h + 0.38, z), (0.19, 0.03, 0.19), "stone", r=0.01)
    if kind == 1:                                         # banners
        for ax in ("x", "z"):
            c = (0.52, 0.92, 0) if ax == "x" else (0, 0.92, 0.52)
            m.box(c, (0.015, 0.42, 0.2) if ax == "x" else (0.2, 0.42, 0.015), "roof2", r=0.01)
            m.capsule((0.55, 1.34, -0.25) if ax == "x" else (-0.25, 1.34, 0.55), (0.55, 1.34, 0.25) if ax == "x" else (0.25, 1.34, 0.55), 0.025, None, "gold")
            e = V(0.54, 1.0, 0) if ax == "x" else V(0, 1.0, 0.54)
            m.sphere(e, 0.07, "gold")
            for q in range(6):
                a = q * TAU / 6
                o = V(0, math.cos(a), math.sin(a)) if ax == "x" else V(math.cos(a), math.sin(a), 0)
                m.capsule(e + o * 0.08, e + o * 0.15, 0.018, 0.006, "gold")
    if kind == 2:                                         # torches and an arrow slit
        for c, o in ((V(0.53, 0.95, 0.22), V(1, 0, 0)), (V(0.22, 0.95, 0.53), V(0, 0, 1))):
            m.capsule(c, c + o * 0.12 + V(0, 0.16, 0), 0.025, 0.04, "metal")
            m.ellipsoid(c + o * 0.13 + V(0, 0.24, 0), (0.06, 0.1, 0.06), "amber")
        m.box((0.51, 0.9, -0.15), (0.01, 0.22, 0.035), "dark", r=0.005)
        m.box((-0.15, 0.9, 0.51), (0.035, 0.22, 0.01), "dark", r=0.005)
    return ruled(m, masonry({"slate"}, 0.32, 0.19))


def pedlar(k="roof2", lamp="amber"):
    """The folding shop an adventurer opens in the street."""
    m = KModel()
    m.box((0, 0.24, 0), (0.2, 0.04, 0.44), "wood", r=0.01)
    m.box((0.19, 0.13, 0), (0.02, 0.13, 0.44), k, r=0.01)
    for z in (-0.4, 0.4):
        m.cyl((-0.16, 0, z), (-0.16, 1.0, z), 0.024, "wood")
        m.cyl((0.18, 0, z), (0.18, 0.86, z), 0.024, "wood")
    for q in range(5):
        m.box((0.02, 0.99, -0.4 + 0.2 * q), (0.3, 0.025, 0.1), k if q % 2 == 0 else "snow", R=rot(pitch=-0.35), r=0.01)
    for q, (kk, x, z) in enumerate((("rose", 0.05, -0.3), ("cyan", 0.08, -0.16), ("gold", -0.02, 0.0), ("lime", 0.08, 0.14), ("violet", 0.0, 0.3))):
        if q % 2:
            m.sphere((x, 0.35, z), 0.055, kk)
            m.cyl((x, 0.39, z), (x, 0.45, z), 0.022, "wood")
        else:
            m.box((x, 0.33, z), (0.06, 0.05, 0.055), kk, r=0.015)
    m.ellipsoid((0.26, 0.74, -0.42), (0.055, 0.07, 0.055), lamp)
    return m


def f_glyphs():
    """A painted crossing that has mostly worn away."""
    m = KModel()
    for q in range(6):
        m.box((-0.75 + 0.3 * q, 0.004, 0), (0.09, 0.008, 0.62), "snow" if q % 4 else "wall", r=0.004)
    return m


def f_neon(k="rose"):
    m = KModel()
    m.torus((0, 0.008, 0), 0.72, 0.03, k)
    for q in range(3):
        a = q * TAU / 3 + 0.5
        b = a + TAU / 3
        m.capsule((0.7 * math.cos(a), 0.01, 0.7 * math.sin(a)), (0.7 * math.cos(b), 0.01, 0.7 * math.sin(b)), 0.022, None, k)
    return m


FLAT2 = {"f_glyphs": (f_glyphs, 130, 76, 38), "f_neon": (f_neon, 110, 64, 32), "f_neonc": (lambda: f_neon("cyan"), 110, 64, 32)}
NEW2 = {
    "wall_n": (lambda: neonwall(0), 80, 144, 24), "wall_n2": (lambda: neonwall(1), 80, 144, 24), "wall_n3": (lambda: neonwall(2), 80, 144, 24),
    "vend_a": (vending, 60, 92, 20), "vend_b": (lambda: vending("rose", 3), 60, 92, 20), "vend_c": (lambda: vending("amber", 6), 60, 92, 20),
    "sign_r": (lambda: neonsign(0), 80, 114, 18), "sign_c": (lambda: neonsign(1), 80, 114, 18), "sign_l": (lambda: neonsign(2), 70, 116, 18),
    "noodles": (noodlebar, 130, 150, 44), "billboard": (billboard, 120, 170, 38), "dumpster": (dumpster, 80, 72, 28), "cablepole": (cablepole, 96, 126, 22),
    "wall_c1": (lambda: reefwall(0), 84, 110, 26), "wall_c2": (lambda: reefwall(1), 84, 104, 26), "wall_c3": (lambda: reefwall(2), 84, 124, 26),
    "kelp": (lambda: kelp(1), 60, 92, 18), "kelp_b": (lambda: kelp(6, 1.15, "cyan"), 60, 76, 18), "pew": (pew, 84, 86, 28), "pipes": (pipes, 130, 156, 48),
    "wall_k": (lambda: keepwall(0), 84, 142, 26), "wall_k2": (lambda: keepwall(1), 84, 142, 26), "wall_k3": (lambda: keepwall(2), 84, 142, 26),
    "ped_a": (pedlar, 76, 92, 22), "ped_b": (lambda: pedlar("roof", "cyan"), 76, 92, 22), "ped_c": (lambda: pedlar("copper", "lime"), 76, 92, 22), "ped_d": (lambda: pedlar("cloth", "rose"), 76, 92, 22),
    "bell": (bell, 90, 80, 30), "shell_a": (giantshell, 96, 86, 32), "seaarch": (seaarch, 130, 170, 40),
}
base.P.update(NEW2)
base.P.update(FLAT2)
base.FLATS.update(FLAT2)

if __name__ == "__main__":
    base.main(sys.argv[1:])
