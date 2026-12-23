"""Second set of world props: towns, coast, jungle dome, caverns, clockwork halls, the dream, and flat ground decals.

Run this file to render every prop (the base set in props.py plus these)."""
import sys

import props as base
from props import *

TAU = 2 * math.pi


def ring(n, r, off=0.0):
    return [(math.cos(off + i * TAU / n) * r, math.sin(off + i * TAU / n) * r) for i in range(n)]


# ------------------------------------------------------------------ buildings
def window(m, c, axis, glow="amber", w=0.2, h=0.24, arch=False):
    """A framed, lit window on a wall facing +x or +z."""
    x, y, z = c
    f = (lambda a, b, d: (d, b, a)) if axis == "x" else (lambda a, b, d: (a, b, d))
    m.box((x, y, z), f(w + 0.05, h + 0.05, 0.035), "wood", r=0.01)
    e = V(0.02, 0, 0) if axis == "x" else V(0, 0, 0.02)
    m.box(V(x, y, z) + e, f(w, h, 0.03), glow, r=0.01)
    m.box(V(x, y, z) + e * 1.6, f(0.016, h, 0.03), "wood_d", r=0.004)
    m.box(V(x, y, z) + e * 1.6, f(w, 0.016, 0.03), "wood_d", r=0.004)
    m.box(V(x, y - h - 0.07, z) + e * 2, f(w + 0.08, 0.03, 0.06), "stone_l", r=0.01)


def gable(m, w, d, y, roof, rise=0.8, over=0.16, cap="gold"):
    """Roof with its ridge along x over a w x d footprint starting at height y."""
    n_ = math.hypot(rise, 1.0)
    L = (d + over) * n_ / 2 * 1.02
    for s in (-1, 1):
        n = unit(V(0, 1.0, s * rise))
        F = np.stack([V(1, 0, 0), n, np.cross(V(1, 0, 0), n)], 1).astype(f32)
        mid = V(0, y + rise * d * 0.5 - rise * over * 0.1, s * (d * 0.5))
        m.box(mid, (w + over, 0.06, L), roof, R=F, r=0.015)
        m.box(mid + V(0, 0.01, 0) + V(w + over - 0.04, 0, 0), (0.05, 0.085, L), "wood", R=F, r=0.015)
    top = y + rise * d
    m.capsule((-(w + over) - 0.02, top + 0.06, 0), (w + over + 0.02, top + 0.06, 0), 0.065, None, cap)
    for q in range(8):                                    # the gable wall facing +x
        f = q / 8
        m.box((w - 0.05, y + rise * d * (f + 0.06), 0), (0.05, rise * d * 0.07, d * (1 - f) - 0.05), "wall", r=0.005)


def cottage(roof="roof", glow="amber", floors=1, chimney=True, dish=True, shop=None):
    m = KModel()
    H_ = 0.62 * floors
    m.box((0, 0.09, 0), (1.3, 0.1, 1.3), "brick", r=0.02)
    m.box((0, 0.12 + H_, 0), (1.14, H_, 1.14), "wall", r=0.015)
    m.box((0, 0.36, 0), (1.17, 0.2, 1.17), "brick", r=0.015)
    for fl in range(floors + 1):
        y = 0.14 + 1.24 * fl
        for z in (-1.15, 1.15):
            m.box((0, y, z), (1.2, 0.055, 0.055), "wood", r=0.012)
            m.box((z, y, 0), (0.055, 0.055, 1.2), "wood", r=0.012)
    for x in (-1.14, -0.02, 1.14):
        for z in (-1.14, 1.14):
            m.box((x, 0.12 + H_, z), (0.06, H_, 0.06), "wood", r=0.012)
            m.box((z, 0.12 + H_, x), (0.06, H_, 0.06), "wood", r=0.012)
    for s in (-1, 1):                                     # braces
        for fl in range(floors):
            y = 0.14 + 1.24 * fl
            m.capsule((1.17, y + 0.75, s * 1.05), (1.17, y + 1.2, s * 0.62), 0.035, None, "wood")
    gable(m, 1.24, 1.24, 0.12 + 2 * H_, roof)
    m.box((1.2, 0.52, 0.5), (0.05, 0.42, 0.25), "wood", r=0.02)
    m.box((1.22, 0.52, 0.5), (0.05, 0.36, 0.19), "wood_d", r=0.02)
    m.sphere((1.29, 0.52, 0.36), 0.035, "gold")
    m.box((1.36, 1.02, 0.5), (0.2, 0.03, 0.36), roof, R=rot(pitch=-0.35), r=0.01)
    m.box((1.42, 0.05, 0.5), (0.16, 0.05, 0.32), "stone_l", r=0.02)
    window(m, (1.17, 0.86, -0.52), "x", glow)
    for fl in range(floors):
        for x in (-0.56, 0.56):
            window(m, (x, 0.86 + 1.24 * fl, 1.17), "z", glow)
            m.box((x, 0.55 + 1.24 * fl, 1.28), (0.24, 0.05, 0.07), "wood", r=0.02)
            for q in range(5):
                m.sphere((x - 0.2 + 0.1 * q, 0.64 + 1.24 * fl, 1.29), 0.05, "lf" if q % 2 else ("rose" if glow == "amber" else "violet"))
        if fl:
            window(m, (1.17, 0.86 + 1.24 * fl, 0.0), "x", glow, 0.26)
            m.box((1.38, 0.5 + 1.24 * fl, 0.0), (0.2, 0.03, 0.55), "wood", r=0.01)
            for z in (-0.5, -0.25, 0, 0.25, 0.5):
                m.capsule((1.54, 0.5 + 1.24 * fl, z), (1.54, 0.75 + 1.24 * fl, z), 0.02, None, "wood")
            m.capsule((1.54, 0.75 + 1.24 * fl, -0.54), (1.54, 0.75 + 1.24 * fl, 0.54), 0.03, None, "wood")
    y = 0.12 + 2 * H_
    m.sphere((1.27, y + 0.48, 0), 0.12, glow)
    m.torus((1.27, y + 0.48, 0), 0.14, 0.03, "gold", axis=(1, 0, 0))
    if chimney:
        m.box((-0.62, y + 1.0, 0.45), (0.15, 0.5, 0.15), "brick", r=0.015)
        m.box((-0.62, y + 1.5, 0.45), (0.19, 0.05, 0.19), "stone_l", r=0.015)
    if dish:
        m.capsule((0.6, y + 0.85, 0.0), (0.6, y + 1.55, 0.0), 0.025, None, "metal")
        m.ellipsoid((0.62, y + 1.6, 0.05), (0.27, 0.27, 0.06), "metal", R=frame_from((0.3, 0.6, 1), (1, 0, 0)))
        m.sphere((0.7, y + 1.72, 0.26), 0.045, "cyan")
    if shop:                                              # hanging sign
        m.capsule((1.2, 1.35, 0.95), (1.7, 1.35, 0.95), 0.025, None, "gold")
        m.box((1.52, 1.12, 0.95), (0.14, 0.15, 0.025), "wood", r=0.03)
        m.sphere((1.52, 1.12, 0.98), 0.08, shop)
    return ruled(m, roofing({roof}), masonry({"brick"}, 0.3, 0.13), planks({"wood"}, 0.17))


def tower(roof="copper", glow="cyan", h=2.6):
    """A round watch or mage tower."""
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.22, 0), 0.98, "stone", r2=0.9)
    m.cyl((0, 0.15, 0), (0, h, 0), 0.8, "brick", r2=0.7)
    for y in (0.25, h * 0.5, h):
        m.torus((0, y, 0), 0.8 - 0.1 * y / h, 0.05, "stone_l")
    m.cyl((0, h, 0), (0, h + 0.45, 0), 0.86, "wall")
    for x, z in ring(10, 0.86, 0.3):
        m.box((x, h + 0.22, z), (0.045, 0.24, 0.045), "wood", r=0.01)
    m.cyl((0, h + 0.42, 0), (0, h + 1.65, 0), 1.08, roof, r2=0.03)
    m.sphere((0, h + 1.72, 0), 0.1, "gold")
    m.torus((0, h + 1.72, 0), 0.2, 0.025, "gold", axis=(0.3, 1, 0.2))
    d = unit(V(1, 0, 1))
    F = frame_from(d)
    for y, w in ((0.55, 0.24), (1.55, 0.13), (h + 0.22, 0.2)):
        c = d * (0.8 - 0.1 * y / h + (0.1 if y > h else 0)) + V(0, y, 0)
        m.box(c, (0.05, w * (1.7 if y < 1 else 1.1), w), "wood", R=F, r=0.05)
        m.box(c + d * 0.03, (0.04, w * (1.7 if y < 1 else 1.1) - 0.05, w - 0.05), glow if y > 1 else "wood_d", R=F, r=0.05)
    for x, z in ring(9, 0.85, 0.2):
        if x + z > -0.2:
            for q in range(4):
                m.sphere((x, 0.15 + 0.13 * q, z), 0.1 - 0.015 * q, "lf")
    return ruled(m, roofing({roof}, 0.14, 0.24), masonry({"brick", "stone"}, 0.32, 0.15))


def lighthouse():
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.3, 0), 1.1, "stone", r2=1.0)
    for q in range(6):
        y0, y1 = 0.25 + 0.55 * q, 0.25 + 0.55 * (q + 1)
        m.cyl((0, y0, 0), (0, y1, 0), 0.8 - 0.05 * q, "roof2" if q % 2 else "marble", r2=0.75 - 0.05 * q)
    m.cyl((0, 3.5, 0), (0, 3.62, 0), 0.72, "wood")
    for x, z in ring(12, 0.68):
        m.capsule((x, 3.6, z), (x, 3.85, z), 0.02, None, "metal")
    m.torus((0, 3.86, 0), 0.68, 0.028, "metal")
    m.cyl((0, 3.6, 0), (0, 4.15, 0), 0.38, "amber")
    for x, z in ring(6, 0.4):
        m.capsule((x, 3.6, z), (x, 4.16, z), 0.035, None, "metal")
    m.cyl((0, 4.12, 0), (0, 4.6, 0), 0.52, "copper", r2=0.05)
    m.sphere((0, 4.66, 0), 0.09, "gold")
    m.box((0.62, 0.6, 0.62), (0.1, 0.35, 0.22), "wood", R=rot(yaw=-0.785), r=0.03)
    return ruled(m, masonry({"marble", "roof2", "stone"}, 0.4, 0.18), roofing({"copper"}, 0.12))


def observatory():
    """Skyharbor's star hall: a copper dome with an open slit and a brass telescope."""
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.2, 0), 1.75, "marble")
    m.cyl((0, 0.15, 0), (0, 1.15, 0), 1.45, "marble")
    for x, z in ring(12, 1.5, 0.26):
        m.cyl((x, 0.2, z), (x, 1.1, z), 0.1, "marble_l")
        m.box((x * 0.98, 0.65, z * 0.98), (0.03, 0.03, 0.03), "gold", r=0.01)
    m.torus((0, 1.17, 0), 1.48, 0.09, "gold")
    m.ellipsoid((0, 1.2, 0), (1.42, 1.3, 1.42), "copper")
    for a in range(8):
        t = a * TAU / 8
        for q in range(7):
            e0, e1 = q * 0.21, (q + 1) * 0.21
            p = lambda e: V(math.cos(t) * math.cos(e) * 1.43, 1.2 + math.sin(e) * 1.31, math.sin(t) * math.cos(e) * 1.43)
            m.capsule(p(e0), p(e1), 0.035, None, "gold")
    d = unit(V(1, 1.05, 0.9))
    for q in range(5):
        e = 0.35 + 0.2 * q
        c = V(math.cos(0.75) * math.cos(e) * 1.36, 1.2 + math.sin(e) * 1.26, math.sin(0.75) * math.cos(e) * 1.36)
        m.sphere(c, 0.22, "dark")
    m.cyl(V(0.35, 1.9, 0.32), V(0.35, 1.9, 0.32) + d * 1.3, 0.2, "brass", r2=0.17)
    m.torus(V(0.35, 1.9, 0.32) + d * 1.3, 0.17, 0.045, "gold", axis=d)
    m.sphere(V(0.35, 1.9, 0.32) + d * 1.28, 0.15, "cyan")
    q = unit(V(1, 0, 1))
    m.box(q * 1.46 + V(0, 0.5, 0), (0.06, 0.42, 0.3), "wood", R=frame_from(q), r=0.05)
    m.box(q * 1.6 + V(0, 0.08, 0), (0.25, 0.08, 0.45), "marble_l", R=frame_from(q), r=0.02)
    return ruled(m, masonry({"marble"}, 0.42, 0.2), roofing({"copper"}, 0.17, 0.34))


def greenhouse():
    """A glass biodome cell."""
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.3, 0), 1.5, "metal")
    m.torus((0, 0.3, 0), 1.5, 0.08, "brass")
    for q in range(6):
        e0, e1 = q * 0.26, (q + 1) * 0.26
        m.cyl((0, 0.3 + 1.35 * math.sin(e0), 0), (0, 0.3 + 1.35 * math.sin(e1), 0), 1.42 * math.cos(e0), "jungle", r2=max(0.02, 1.42 * math.cos(e1)))
    g = np.random.default_rng(4)
    for i in range(170):
        u, t = g.uniform(0.02, 1), g.uniform(0, TAU)
        w = math.sqrt(1 - u * u)
        d = V(math.cos(t) * w, u, math.sin(t) * w)
        m.ellipsoid(V(0, 0.3, 0) + d * V(1.4, 1.33, 1.4), (0.05, 0.11, 0.09), "lfj" if i % 9 else ("rose" if i % 2 else "amber"), R=frame_from(d, (0.2, 1, 0.1)))
    for a in range(10):
        t = a * TAU / 10
        p = lambda e: V(math.cos(t) * math.cos(e) * 1.52, 0.3 + math.sin(e) * 1.45, math.sin(t) * math.cos(e) * 1.52)
        for q in range(6):
            m.capsule(p(q * 0.26), p((q + 1) * 0.26), 0.04, None, "metal")
    for e in (0.42, 0.85, 1.2):
        m.torus((0, 0.3 + math.sin(e) * 1.45, 0), 1.52 * math.cos(e), 0.035, "metal")
    m.sphere((0, 1.8, 0), 0.14, "lime")
    q = unit(V(1, 0, 1))
    m.box(q * 1.42 + V(0, 0.42, 0), (0.2, 0.42, 0.32), "metal", R=frame_from(q), r=0.05)
    m.box(q * 1.6 + V(0, 0.4, 0), (0.05, 0.32, 0.22), "cyan", R=frame_from(q), r=0.03)
    return m


def airship():
    m = KModel()
    c = V(0, 2.9, 0)
    m.ellipsoid(c, (2.7, 0.95, 0.95), "roof2")
    for q in range(-3, 4):
        x = q * 0.7
        r = math.sqrt(1 - (x / 2.7) ** 2)
        m.torus(c + V(x, 0, 0), 0.96 * r, 0.05, "gold", axis=(1, 0, 0))
    for t in (0.5, 1.2, 1.9, 2.6):
        for q in range(12):
            a, b = -2.4 + q * 0.4, -2.0 + q * 0.4
            f = lambda x: c + V(x, math.sin(t) * 0.95 * math.sqrt(max(0, 1 - (x / 2.7) ** 2)), math.cos(t) * 0.95 * math.sqrt(max(0, 1 - (x / 2.7) ** 2)))
            m.capsule(f(a), f(b), 0.022, None, "roof2_d")
    m.sphere(c + V(2.7, 0, 0), 0.16, "gold")
    for s in (-1, 1):
        m.box(c + V(-2.35, 0, 0.55 * s), (0.42, 0.04, 0.5), "roof", R=rot(roll=0.2 * s), r=0.03)
    m.box(c + V(-2.35, 0.65, 0), (0.42, 0.5, 0.04), "roof", r=0.03)
    m.ellipsoid((0, 1.35, 0), (1.5, 0.45, 0.5), "wood")
    m.box((0, 1.55, 0), (1.35, 0.12, 0.46), "wood", r=0.05)
    m.box((0, 1.7, 0), (1.42, 0.04, 0.52), "gold", r=0.02)
    m.box((-0.8, 1.95, 0), (0.4, 0.25, 0.36), "wall", r=0.04)
    m.box((-0.8, 2.22, 0), (0.46, 0.05, 0.42), "roof", r=0.02)
    window(m, (-0.8, 1.95, 0.37), "z", "amber", 0.16, 0.11)
    window(m, (-0.4, 1.95, 0.0), "x", "amber", 0.16, 0.11)
    for x in (-1.1, -0.4, 0.4, 1.1):
        for z in (-0.45, 0.45):
            m.capsule((x, 1.7, z), (x * 1.1, 2.4, z * 1.25), 0.02, None, "sand")
    for z in (-0.65, 0.65):
        m.capsule((-0.3, 1.4, z * 0.7), (-0.3, 1.4, z), 0.05, None, "metal")
        m.cyl((-0.15, 1.4, z), (-0.5, 1.4, z), 0.15, "brass", r2=0.1)
        for a in range(3):
            t = a * TAU / 3
            m.capsule((-0.55, 1.4, z), (-0.55, 1.4 + 0.32 * math.cos(t), z + 0.32 * math.sin(t)), 0.05, 0.03, "metal")
    for z in (-0.3, 0.3):
        m.sphere((1.3, 1.45, z), 0.11, "amber")
    m.capsule((0.9, 1.1, 0.2), (1.1, 0.0, 0.5), 0.025, None, "sand")
    m.ellipsoid((1.1, 0.04, 0.5), (0.14, 0.06, 0.14), "metal")
    return ruled(m, planks({"wood"}, 0.12))


def arch(mat="marble", glow="cyan"):
    m = KModel()
    for s in (-1, 1):
        m.box((0, 0.12, 0.95 * s), (0.36, 0.12, 0.36), mat, r=0.03)
        m.box((0, 0.95, 0.95 * s), (0.24, 0.8, 0.24), mat, r=0.03)
        m.box((0, 1.72, 0.95 * s), (0.32, 0.08, 0.32), mat + "_l", r=0.02)
        m.box((0.25, 1.0, 0.95 * s), (0.02, 0.4, 0.05), glow, r=0.01)
    for q in range(9):
        t = math.pi * q / 8
        m.box((0, 1.8 + 0.72 * math.sin(t), 0.95 * math.cos(t)), (0.24, 0.17, 0.2), mat, R=rot(roll=t - math.pi / 2), r=0.03)
    m.box((0.02, 2.56, 0), (0.28, 0.2, 0.2), "gold", r=0.04)
    m.sphere((0.3, 2.56, 0), 0.09, glow)
    return ruled(m, masonry({mat}, 0.3, 0.2))


def fountain():
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.32, 0), 1.2, "marble")
    m.torus((0, 0.34, 0), 1.15, 0.09, "marble_l")
    m.cyl((0, 0.2, 0), (0, 0.33, 0), 1.06, "cyan")
    m.cyl((0, 0.2, 0), (0, 0.95, 0), 0.2, "marble", r2=0.14)
    m.cyl((0, 0.92, 0), (0, 1.08, 0), 0.3, "marble", r2=0.6)
    m.cyl((0, 1.05, 0), (0, 1.1, 0), 0.54, "cyan")
    m.capsule((0, 1.05, 0), (0, 1.5, 0), 0.09, 0.06, "gold")
    m.box((0, 1.66, 0), (0.12, 0.12, 0.12), "cyan", R=rot(yaw=0.7, pitch=0.7), r=0.02)
    for x, z in ring(6, 1, 0.3):
        for q in range(5):
            f0, f1 = q / 5, (q + 1) / 5
            p = lambda f: V(x * (0.5 + 0.38 * f), 1.08 - 0.75 * f * f, z * (0.5 + 0.38 * f))
            m.capsule(p(f0), p(f1), 0.035, 0.045, "snow")
        m.sphere((x * 0.88, 0.34, z * 0.88), 0.09, "snow")
    return ruled(m, masonry({"marble"}, 0.36, 0.16))


def statue(mat="stone", glow="cyan"):
    """A shield-bearer of the first watch."""
    m = KModel()
    m.box((0, 0.16, 0), (0.5, 0.17, 0.5), mat, r=0.03)
    m.box((0, 0.46, 0), (0.38, 0.18, 0.38), mat, r=0.03)
    m.box((0.39, 0.46, 0), (0.02, 0.09, 0.22), "gold", r=0.01)
    m.cyl((0, 0.64, 0), (0, 1.15, 0), 0.24, mat, r2=0.17)
    m.ellipsoid((0, 1.3, 0), (0.17, 0.24, 0.23), mat, k=0.04)
    m.sphere((0.02, 1.68, 0), 0.17, mat)
    m.torus((0.02, 1.72, 0), 0.17, 0.03, "gold")
    for s in (-1, 1):
        m.sphere((0, 1.45, 0.24 * s), 0.11, mat)
    m.capsule((0, 1.45, 0.25), (0.28, 1.28, 0.2), 0.07, 0.06, mat)
    m.capsule((0, 1.45, -0.25), (0.28, 1.25, -0.16), 0.07, 0.06, mat)
    m.box((0.33, 0.98, 0.18), (0.03, 0.42, 0.05), "metal", r=0.01)
    m.box((0.33, 1.34, 0.18), (0.035, 0.03, 0.15), "gold", r=0.01)
    m.ellipsoid((0.36, 1.05, -0.2), (0.05, 0.36, 0.26), mat)
    m.sphere((0.42, 1.08, -0.2), 0.07, glow)
    for i in range(7):
        t = i * 0.9
        m.sphere((0.5 * math.cos(t), 0.05, 0.5 * math.sin(t)), 0.13, "lf")
    return m


def bench():
    m = KModel()
    for z in (-0.4, 0.4):
        m.box((0, 0.14, z), (0.16, 0.14, 0.05), "metal", r=0.02)
        m.box((-0.17, 0.38, z), (0.03, 0.2, 0.04), "metal", r=0.02)
    for x in (-0.12, 0, 0.12):
        m.box((x, 0.29, 0), (0.05, 0.025, 0.55), "wood", r=0.01)
    for y in (0.42, 0.54):
        m.box((-0.19, y, 0), (0.025, 0.045, 0.55), "wood", r=0.01)
    return m


def signpost():
    m = KModel()
    m.capsule((0, 0, 0), (0, 1.15, 0), 0.055, None, "wood")
    m.sphere((0, 1.2, 0), 0.07, "gold")
    m.box((0.1, 0.98, 0.18), (0.3, 0.09, 0.03), "wood_l", R=rot(yaw=-0.6), r=0.01)
    m.box((0.05, 0.74, 0.12), (0.28, 0.09, 0.03), "wood_l", R=rot(yaw=0.5), r=0.01)
    for i in range(4):
        m.sphere((0.13 * math.cos(i * 1.6), 0.04, 0.13 * math.sin(i * 1.6)), 0.08, "lf")
    return m


def fence(mat="wood"):
    m = KModel()
    for z in (-0.42, 0.0, 0.42):
        m.box((0, 0.25, z), (0.045, 0.27, 0.05), mat, r=0.015)
        m.sphere((0, 0.54, z), 0.055, "gold" if mat == "marble" else mat)
    for y in (0.2, 0.4):
        m.box((0.02, y, 0), (0.025, 0.035, 0.5), mat, r=0.01)
    return m


def fence_x(mat="wood"):
    m = fence(mat)
    for p in m.prims:
        p.a = V(p.a[2], p.a[1], p.a[0])
        if p.kind == "box":
            p.r = (p.r[2], p.r[1], p.r[0])
    return m


def well():
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.45, 0), 0.52, "stone")
    m.torus((0, 0.47, 0), 0.47, 0.07, "stone_l")
    m.cyl((0, 0.4, 0), (0, 0.46, 0), 0.4, "dark")
    for z in (-0.48, 0.48):
        m.box((0, 0.85, z), (0.05, 0.5, 0.05), "wood", r=0.01)
    m.capsule((0, 1.05, -0.5), (0, 1.05, 0.5), 0.05, None, "wood")
    for s in (-1, 1):
        n = unit(V(s, 1.0, 0))
        F = np.stack([n, np.cross(V(0, 0, 1), n), V(0, 0, 1)], 1).astype(f32)
        m.box((0.25 * s, 1.5, 0), (0.04, 0.4, 0.68), "roof2", R=F, r=0.01)
    m.capsule((0, 1.76, -0.7), (0, 1.76, 0.7), 0.05, None, "gold")
    m.cyl((0, 0.7, 0), (0, 0.88, 0), 0.11, "wood", r2=0.13)
    return ruled(m, masonry({"stone"}, 0.26, 0.13), roofing({"roof2"}, 0.1, 0.2))


def cart():
    m = KModel()
    m.box((0, 0.5, 0), (0.62, 0.05, 0.4), "wood", r=0.02)
    for z in (-0.4, 0.4):
        m.box((0, 0.65, z), (0.62, 0.13, 0.03), "wood", r=0.01)
    for x in (-0.62, 0.62):
        m.box((x, 0.65, 0), (0.03, 0.13, 0.4), "wood", r=0.01)
    for x in (-0.3, 0.35):
        for z in (-0.5, 0.5):
            m.torus((x, 0.3, z), 0.26, 0.045, "metal", axis=(0, 0, 1))
            for a in range(4):
                t = a * TAU / 4 + 0.4
                m.capsule((x, 0.3, z), (x + 0.25 * math.cos(t), 0.3 + 0.25 * math.sin(t), z), 0.025, None, "wood")
    g = np.random.default_rng(3)
    for i in range(16):
        m.sphere((g.uniform(-0.5, 0.5), 0.74 + g.uniform(0, 0.12), g.uniform(-0.3, 0.3)), 0.11, ("rose", "amber", "lime")[i % 3])
    m.capsule((0.62, 0.5, 0.2), (1.1, 0.12, 0.2), 0.03, None, "wood")
    return m


def planter(mat="stone", kinds=("rose", "amber", "violet")):
    m = KModel()
    m.box((0, 0.14, 0), (0.42, 0.15, 0.42), mat, r=0.03)
    m.box((0, 0.27, 0), (0.45, 0.04, 0.45), mat + "_l", r=0.02)
    g = np.random.default_rng(len(kinds) + ord(kinds[0][0]))
    for i in range(26):
        x, z = g.uniform(-0.36, 0.36), g.uniform(-0.36, 0.36)
        y = 0.36 + g.uniform(0, 0.16)
        m.ellipsoid((x, y - 0.03, z), (0.1, 0.07, 0.1), "lf")
        if i % 2:
            m.sphere((x, y + 0.06, z), 0.06, kinds[i % len(kinds)])
    return ruled(m, masonry({mat}, 0.28, 0.14))


def board():
    """The contract board."""
    m = KModel()
    for z in (-0.5, 0.5):
        m.capsule((0, 0, z), (0, 1.25, z), 0.055, None, "wood")
    m.box((0.02, 0.85, 0), (0.04, 0.34, 0.52), "wood", r=0.01)
    for y, z, k in ((0.98, -0.3, "paper"), (0.96, 0.02, "paper"), (1.0, 0.32, "amber"), (0.68, -0.22, "paper"), (0.7, 0.14, "rose"), (0.68, 0.38, "paper")):
        m.box((0.07, y, z), (0.012, 0.11, 0.09), k, R=rot(roll=z * 0.2), r=0.003)
        m.sphere((0.085, y + 0.09, z), 0.018, "gold")
    for s in (-1, 1):
        n = unit(V(s * 0.8, 1.0, 0))
        F = np.stack([n, np.cross(V(0, 0, 1), n), V(0, 0, 1)], 1).astype(f32)
        m.box((0.1 * s, 1.34, 0), (0.03, 0.17, 0.68), "roof", R=F, r=0.01)
    return ruled(m, planks({"wood"}, 0.12))


def workbench():
    m = KModel()
    m.box((0, 0.46, 0), (0.36, 0.05, 0.7), "wood", r=0.02)
    for x in (-0.28, 0.28):
        for z in (-0.6, 0.6):
            m.box((x, 0.22, z), (0.05, 0.22, 0.05), "wood", r=0.01)
    m.box((-0.3, 0.85, 0), (0.04, 0.36, 0.7), "metal", r=0.02)
    for z in (-0.45, -0.2, 0.05):
        m.capsule((-0.24, 1.0, z), (-0.24, 0.75, z), 0.03, None, "brass")
        m.sphere((-0.24, 1.02, z), 0.055, "metal")
    m.box((-0.24, 0.95, 0.42), (0.02, 0.16, 0.18), "cyan", r=0.01)
    m.box((0.02, 0.56, -0.35), (0.14, 0.07, 0.16), "metal", r=0.02)
    m.cyl((0.05, 0.5, 0.1), (0.05, 0.72, 0.1), 0.08, "lime", r2=0.05)
    m.cyl((0.12, 0.5, 0.34), (0.12, 0.66, 0.34), 0.07, "rose", r2=0.04)
    m.torus((0.0, 0.54, 0.56), 0.09, 0.03, "brass")
    return ruled(m, planks({"wood"}, 0.13))


def forge():
    m = KModel()
    m.box((-0.15, 0.4, 0), (0.45, 0.4, 0.6), "brick", r=0.03)
    m.box((-0.2, 1.1, 0), (0.28, 0.5, 0.35), "brick", r=0.03)
    m.box((-0.2, 1.62, 0), (0.34, 0.06, 0.41), "stone_l", r=0.02)
    m.box((0.24, 0.5, 0), (0.1, 0.22, 0.32), "dark", r=0.05)
    m.box((0.3, 0.42, 0), (0.06, 0.12, 0.26), "amber", r=0.04)
    m.sphere((0.34, 0.5, 0.05), 0.09, "coral")
    m.box((0.85, 0.18, 0.1), (0.14, 0.18, 0.14), "wood", r=0.03)
    m.box((0.85, 0.44, 0.1), (0.13, 0.07, 0.26), "metal", r=0.03)
    m.cyl((0.85, 0.46, 0.34), (0.85, 0.46, 0.52), 0.07, "metal", r2=0.01)
    return ruled(m, masonry({"brick"}, 0.26, 0.13))


def chest(open_=False):
    m = KModel()
    m.box((0, 0.17, 0), (0.24, 0.17, 0.36), "wood", r=0.02)
    m.cyl((0, 0.32, -0.36), (0, 0.32, 0.36), 0.24, "wood")
    for z in (-0.33, 0, 0.33):
        m.torus((0, 0.32, z), 0.235, 0.03, "gold", axis=(0, 0, 1))
        m.box((0.24, 0.16, z), (0.02, 0.17, 0.035), "gold", r=0.01)
    m.box((0.27, 0.3, 0), (0.03, 0.07, 0.07), "gold", r=0.01)
    m.sphere((0.3, 0.29, 0), 0.03, "cyan")
    return m


# ------------------------------------------------------------------ plants
def palm(seed=0, h=1.9):
    m, g = KModel(), np.random.default_rng(seed)
    p = V(0, 0, 0)
    bend = V(g.uniform(-0.1, 0.25), 0, g.uniform(-0.2, 0.2))
    for q in range(8):
        n = V(0, 0, 0) + V(0, h * (q + 1) / 8, 0) + bend * ((q + 1) / 8) ** 2 * 1.6
        m.capsule(p, n, 0.13 - 0.007 * q, 0.105 - 0.007 * q, "bark")
        m.torus(n, 0.1 - 0.006 * q, 0.02, "bark_l", axis=unit(n - p))
        p = n
    for i in range(9):
        t = i * TAU / 9 + g.uniform(-0.2, 0.2)
        d, q0, ln = V(math.cos(t), 0, math.sin(t)), p, g.uniform(0.85, 1.1)
        for q in range(6):
            f = (q + 1) / 6
            q1 = p + d * ln * f + V(0, 0.36 * math.sin(f * 2.6) - 0.42 * f * f, 0)
            m.capsule(q0, q1, 0.03, 0.02, "lf")
            ax = unit(q1 - q0)
            side = unit(np.cross(ax, V(0, 1, 0)))
            for s in (-1, 1):
                w = 0.27 * math.sin(math.pi * (0.2 + 0.75 * f))
                for back in (0.0, 0.5):
                    o = q1 + (q0 - q1) * back
                    m.capsule(o, o + side * s * w + ax * 0.13 - V(0, 0.1, 0), 0.05, 0.012, "lf")
            q0 = q1
    for i in range(3):
        t = i * TAU / 3 + 0.5
        m.sphere(p + V(0.12 * math.cos(t), -0.1, 0.12 * math.sin(t)), 0.09, "bark")
    return m


def bigtree(mat="jungle", seed=2, h=2.6, r=1.15, vines=True, fruit="amber"):
    m, g = KModel(), np.random.default_rng(seed)
    b = V(0.05, h * 0.62, 0)
    m.capsule((0, 0, 0), b, 0.3, 0.19, "bark", k=0.05)
    for a in range(7):
        t = a * TAU / 7 + seed
        m.capsule((0, 0.35, 0), (0.62 * math.cos(t), -0.04, 0.62 * math.sin(t)), 0.13, 0.05, "bark", k=0.1)
    for a in range(5):
        t = a * TAU / 5 + seed
        m.capsule(b - V(0, 0.2, 0), b + V(0.7 * math.cos(t), 0.45, 0.7 * math.sin(t)), 0.11, 0.05, "bark", k=0.05)
    crown(m, b + V(0, 0.75, 0), r, mat, seed, n=11, squash=0.62, fruit=fruit, leaf=0.095)
    if vines:
        for i in range(10):
            t = g.uniform(-0.5, 2.1)
            c = b + V(math.sin(t) * r * 0.85, 0.42, math.cos(t) * r * 0.85)
            ln = g.uniform(0.4, 1.0)
            m.capsule(c, c - V(0, ln, 0), 0.022, None, "vine")
            for q in range(4):
                m.sphere(c - V(0, ln * (q + 1) / 4, 0), 0.045, "vine")
    return m


def fern(mat="lfj", seed=0, n=9, s=1.0):
    m, g = KModel(), np.random.default_rng(seed)
    for i in range(n):
        t = i * TAU / n + g.uniform(-0.2, 0.2)
        d, q0, ln = V(math.cos(t), 0, math.sin(t)), V(0, 0.04, 0), g.uniform(0.32, 0.46) * s
        for q in range(4):
            f = (q + 1) / 4
            q1 = d * ln * f + V(0, (0.4 * math.sin(f * 2.4) - 0.1 * f) * s, 0)
            m.capsule(q0, q1, 0.05 * s * (1.15 - f), 0.04 * s * (1.1 - f), mat)
            q0 = q1
    return m


def bigleaf(seed=1):
    m, g = KModel(), np.random.default_rng(seed)
    for i in range(6):
        t = i * TAU / 6 + 0.3
        d = V(math.cos(t), 0, math.sin(t))
        e = d * 0.35 + V(0, g.uniform(0.35, 0.6), 0)
        m.capsule((0, 0, 0), e, 0.03, 0.02, "vine")
        F = frame_from(unit(V(d[0] * 0.5, 1, d[2] * 0.5)), d)
        m.ellipsoid(e + d * 0.12, (0.03, 0.27, 0.18), "lfj", R=F)
        m.capsule(e - d * 0.1 + V(0, 0.03, 0), e + d * 0.34 - V(0, 0.09, 0), 0.014, None, "lime")
    m.sphere((0, 0.42, 0), 0.1, "rose")
    m.sphere((0, 0.53, 0), 0.06, "amber")
    return m


def coral(mat="coral", seed=0, s=1.0):
    m, g = KModel(), np.random.default_rng(seed)
    m.ellipsoid((0, 0.02, 0), (0.3 * s, 0.1, 0.3 * s), "stone")

    def grow(p, d, r, k):
        e = p + d * 0.26 * s * (0.8 + 0.2 * k)
        m.capsule(p, e, r, r * 0.8, mat, k=0.02)
        if k == 0:
            m.sphere(e, r * 1.1, "amber" if mat != "amber" else "rose")
            return
        for _ in range(2):
            grow(e, unit(d + V(g.uniform(-0.7, 0.7), g.uniform(0, 0.4), g.uniform(-0.7, 0.7))), r * 0.76, k - 1)
    for i in range(3):
        t = i * TAU / 3
        grow(V(0.1 * math.cos(t), 0.05, 0.1 * math.sin(t)) * s, unit(V(math.cos(t) * 0.5, 1, math.sin(t) * 0.5)), 0.07 * s, 2)
    return m


def shells():
    m = KModel()
    for x, z, k, s in ((0, 0, "rose", 1), (0.24, 0.12, "marble", 0.8), (-0.12, 0.26, "amber", 0.7)):
        for q in range(4):
            m.torus((x, 0.05 + 0.04 * q * s, z), (0.12 - 0.028 * q) * s, 0.032 * s, k)
        m.sphere((x, 0.2 * s, z), 0.03, k)
    return m


def driftwood():
    m = KModel()
    m.capsule((-0.5, 0.08, 0.1), (0.4, 0.14, -0.1), 0.1, 0.07, "bark_l", k=0.02)
    m.capsule((0.1, 0.12, -0.03), (0.35, 0.42, 0.15), 0.06, 0.02, "bark_l", k=0.02)
    m.capsule((-0.2, 0.1, 0.05), (-0.35, 0.34, -0.2), 0.05, 0.015, "bark_l", k=0.02)
    return m


def shipwreck():
    m = KModel()
    R = rot(roll=0.28, pitch=0.1)
    P = lambda *o: V(0, 0.35, 0) + R @ V(*o)
    m.ellipsoid(P(0, 0.35, 0), (1.95, 0.8, 0.8), "wood", R=R)
    m.ellipsoid(P(0, 0.85, 0), (1.75, 0.45, 0.62), "dark", R=R)
    for q in range(7):
        x = -1.5 + 0.5 * q
        r = 0.8 * math.sqrt(1 - (x / 2.0) ** 2)
        for s in (-1, 1):
            m.capsule(P(x, 0.35, r * s), P(x, 0.95 + (0.25 if q in (1, 4) else 0), r * s * 0.98), 0.055, 0.045, "wood")
    for s in (-1, 1):
        for q in range(6):
            x0, x1 = -1.5 + 0.5 * q, -1.0 + 0.5 * q
            f = lambda x: P(x, 0.9, 0.8 * math.sqrt(1 - (x / 2.0) ** 2) * s)
            if not (s > 0 and q == 3):
                m.capsule(f(x0), f(x1), 0.05, None, "gold")
    m.capsule(P(0.2, 0.4, 0), P(0.35, 2.6, -0.1), 0.09, 0.06, "wood")
    m.capsule(P(0.33, 1.9, -0.75), P(0.33, 2.05, 0.6), 0.05, None, "wood")
    m.box(P(0.36, 1.45, 0.1), (0.03, 0.45, 0.42), "paper", R=R @ rot(yaw=0.1), r=0.01)
    m.capsule(P(1.8, 0.6, 0), P(2.5, 1.0, 0), 0.07, 0.03, "wood")
    m.box(P(0.55, 0.3, 0.76), (0.25, 0.2, 0.09), "dark", R=R, r=0.06)
    for i in range(14):
        t = i * 0.6
        m.ellipsoid((1.85 * math.cos(t), 0.0, 0.85 * math.sin(t)), (0.42, 0.13, 0.32), "sand", k=0.08)
    for i in range(7):
        m.sphere(P(-1.4 + 0.45 * i, 0.12, 0.72), 0.1, "moss" if i % 2 else "cyan")
    return ruled(m, planks({"wood"}, 0.13))


# ------------------------------------------------------------------ dungeon walls
def rockwall(mat="stone", top="moss", seed=0, glow=None, h=1.25):
    m, g = KModel(), np.random.default_rng(seed + 11)
    m.box((0, h * 0.45, 0), (0.5, h * 0.45, 0.5), mat, r=0.03)
    for i in range(9):
        x, z = g.uniform(-0.34, 0.34), g.uniform(-0.34, 0.34)
        if i < 6:
            x, z = (0.42, g.uniform(-0.38, 0.38)) if i % 2 else (g.uniform(-0.38, 0.38), 0.42)
        y = g.uniform(0.2, h * 0.75)
        m.box((x, y, z), (g.uniform(0.12, 0.2), g.uniform(0.16, 0.34), g.uniform(0.12, 0.2)), mat, R=rot(yaw=g.uniform(0, 1), pitch=g.uniform(-0.2, 0.2), roll=g.uniform(-0.2, 0.2)), r=0.04)
    for i in range(5):
        m.ellipsoid((g.uniform(-0.3, 0.3), h * 0.9 + g.uniform(-0.03, 0.06), g.uniform(-0.3, 0.3)), (0.26, 0.12, 0.26), top or mat, k=0.03)
    if glow:
        for i in range(5):
            x, z = (0.55, g.uniform(-0.35, 0.35)) if i % 2 else (g.uniform(-0.35, 0.35), 0.55)
            y = g.uniform(0.2, 0.9)
            m.ellipsoid((x, y, z), (0.12, 0.04, 0.12), glow)
            m.capsule((x * 0.9, y - 0.08, z * 0.9), (x, y, z), 0.03, None, "wall")
    return m


def brasswall(kind=0, h=1.3):
    m = KModel()
    m.box((0, h / 2, 0), (0.5, h / 2, 0.5), "brick", r=0.012)
    m.box((0, h - 0.03, 0), (0.53, 0.06, 0.53), "brass", r=0.015)
    m.box((0, h + 0.01, 0), (0.44, 0.04, 0.44), "dark", r=0.015)
    m.box((0, 0.08, 0), (0.53, 0.09, 0.53), "brass_d", r=0.015)
    for x, z in ((0.5, 0.5), (0.5, -0.5), (-0.5, 0.5)):
        m.cyl((x, 0.05, z), (x, h, z), 0.06, "brass")
    if kind == 1:                                         # turning gears behind glass
        for ax, c in ((V(1, 0, 0), V(0.53, 0.68, 0.0)), (V(0, 0, 1), V(0.0, 0.68, 0.53))):
            m.cyl(c - ax * 0.03, c + ax * 0.02, 0.3, "dark")
            m.torus(c, 0.3, 0.045, "gold", axis=ax)
            m.cyl(c, c + ax * 0.06, 0.18, "brass")
            for a in range(8):
                t = a * TAU / 8
                o = V(0, math.cos(t), math.sin(t)) if ax[0] else V(math.cos(t), math.sin(t), 0)
                m.box(c + ax * 0.03 + o * 0.19, (0.035, 0.035, 0.035), "brass", r=0.01)
            m.sphere(c + ax * 0.06, 0.06, "amber")
    if kind == 2:                                         # a wall of books
        g = np.random.default_rng(8)
        for face in range(2):
            for row in range(4):
                y = 0.24 + 0.25 * row
                s = (0.02, 0.02, 0.42) if face == 0 else (0.42, 0.02, 0.02)
                m.box((0.53, y - 0.1, 0) if face == 0 else (0, y - 0.1, 0.53), s, "wood", r=0.005)
                x = -0.38
                while x < 0.36:
                    w = g.uniform(0.025, 0.05)
                    hh = g.uniform(0.07, 0.1)
                    k = ("roof", "roof2", "copper", "cloth", "brass")[g.integers(5)]
                    m.box((0.52, y - 0.08 + hh, x + w) if face == 0 else (x + w, y - 0.08 + hh, 0.52), (0.03, hh, w * 0.9) if face == 0 else (w * 0.9, hh, 0.03), k, r=0.005)
                    x += 2 * w
    return ruled(m, masonry({"brick"}, 0.3, 0.15))


def dreamwall(kind=0, h=1.3):
    m = KModel()
    m.box((0, h / 2, 0), (0.5, h / 2, 0.5), "dream", r=0.05)
    m.box((0, h, 0), (0.46, 0.06, 0.46), "dream_l", r=0.03)
    for face in range(2):
        for q in range(3):
            t = 0.3 + q * 0.33
            c = (0.5, t, 0.22 * math.sin(q * 2 + kind)) if face == 0 else (0.22 * math.cos(q * 2 + kind), t, 0.5)
            m.torus(c, 0.13, 0.025, "violet" if kind else "dream_l", axis=(1, 0, 0) if face == 0 else (0, 0, 1))
        if kind == 1:
            c = V(0.5, 0.72, 0) if face == 0 else V(0, 0.72, 0.5)
            m.ellipsoid(c, (0.05, 0.16, 0.24) if face == 0 else (0.24, 0.16, 0.05), "marble")
            m.sphere(c + (V(0.03, 0, 0) if face == 0 else V(0, 0, 0.03)), 0.1, "violet")
            m.sphere(c + (V(0.09, 0, 0) if face == 0 else V(0, 0, 0.09)), 0.05, "dark")
    return m


# ------------------------------------------------------------------ set pieces
def gearstack(s=1.0):
    m = KModel()
    for c, r, ax, k in ((V(0, 0.55, 0), 0.5, V(1, 0, 0.6), "brass"), (V(0.35, 0.3, 0.5), 0.3, V(1, 0, 0.6), "copper"), (V(-0.2, 0.1, 0.45), 0.34, V(0, 1, 0.1), "metal")):
        ax = unit(ax)
        F = frame_from(ax)
        m.cyl(c * s - ax * 0.06, c * s + ax * 0.06, r * s, k)
        m.torus(c * s + ax * 0.05, r * 0.72 * s, 0.03, k + "_l" if k != "copper" else k, axis=ax)
        n = int(r * 24)
        for a in range(n):
            t = a * TAU / n
            o = F @ V(0, math.cos(t), math.sin(t))
            m.box(c * s + o * r * s, (0.06, 0.06, 0.05), k, R=np.stack([ax, o, np.cross(ax, o)], 1).astype(f32), r=0.01)
        m.sphere(c * s + ax * 0.08, 0.09 * s, "gold")
    return m


def clocktower():
    m = KModel()
    m.box((0, 0.12, 0), (0.62, 0.12, 0.62), "stone", r=0.02)
    m.box((0, 1.1, 0), (0.42, 1.0, 0.42), "brick", r=0.02)
    for x, z in ((0.42, 0.42), (0.42, -0.42), (-0.42, 0.42)):
        m.cyl((x, 0.2, z), (x, 2.1, z), 0.07, "brass")
    m.box((0, 2.3, 0), (0.52, 0.42, 0.52), "wood", r=0.03)
    m.box((0, 2.74, 0), (0.6, 0.05, 0.6), "brass", r=0.02)
    m.cyl((0, 2.76, 0), (0, 3.5, 0), 0.66, "slate", r2=0.02)
    m.sphere((0, 3.56, 0), 0.08, "gold")
    for ax, c in ((V(1, 0, 0), V(0.54, 2.3, 0)), (V(0, 0, 1), V(0, 2.3, 0.54))):
        m.cyl(c - ax * 0.02, c + ax * 0.02, 0.33, "paper")
        m.torus(c + ax * 0.02, 0.34, 0.045, "gold", axis=ax)
        o = V(0, 0, 1) if ax[0] else V(1, 0, 0)
        m.capsule(c + ax * 0.04, c + ax * 0.04 + V(0, 0.22, 0), 0.02, None, "dark")
        m.capsule(c + ax * 0.04, c + ax * 0.04 + o * 0.15 + V(0, 0.05, 0), 0.022, None, "dark")
        m.sphere(c + ax * 0.05, 0.035, "gold")
        for q in range(12):
            t = q * TAU / 12
            m.sphere(c + ax * 0.03 + V(0, math.cos(t) * 0.27, 0) + o * math.sin(t) * 0.27, 0.015, "dark")
    m.box((0.44, 0.55, 0), (0.03, 0.32, 0.2), "wood", r=0.03)
    window(m, (0.43, 1.45, 0), "x", "amber", 0.12, 0.2)
    window(m, (0, 1.45, 0.43), "z", "amber", 0.12, 0.2)
    return ruled(m, masonry({"brick", "stone"}, 0.28, 0.14), roofing({"slate"}, 0.12, 0.22))


def tank(glow="lime"):
    """A stasis tank with something in it."""
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.25, 0), 0.42, "metal")
    m.torus((0, 0.26, 0), 0.38, 0.05, "brass")
    m.cyl((0, 0.25, 0), (0, 1.3, 0), 0.34, glow)
    m.cyl((0, 1.28, 0), (0, 1.5, 0), 0.4, "metal")
    m.torus((0, 1.3, 0), 0.38, 0.05, "brass")
    for x, z in ring(4, 0.36, 0.785):
        m.capsule((x, 0.25, z), (x, 1.3, z), 0.03, None, "metal")
    d = unit(V(1, 0, 1)) * 0.3
    m.ellipsoid(d + V(0, 0.8, 0), (0.12, 0.17, 0.12), "dark")
    m.sphere(d + V(0, 1.02, 0), 0.1, "dark")
    m.capsule(d + V(0, 0.65, 0), d + V(0.02, 0.4, 0), 0.05, 0.02, "dark")
    m.capsule((0, 1.5, 0), (-0.2, 1.75, 0), 0.05, None, "rust")
    return m


def rack(glow="cyan"):
    m = KModel()
    m.box((0, 0.7, 0), (0.26, 0.7, 0.4), "metal", r=0.02)
    m.box((0.22, 0.72, 0), (0.06, 0.6, 0.34), "dark", r=0.01)
    for q in range(6):
        y = 0.24 + 0.19 * q
        m.box((0.28, y, 0), (0.02, 0.06, 0.3), "metal_d", r=0.01)
        for z in range(4):
            m.box((0.305, y, -0.21 + 0.14 * z), (0.01, 0.02, 0.03), (glow, "lime", "amber", glow)[(q + z * 2) % 4], r=0.004)
    m.capsule((-0.1, 1.4, 0.2), (-0.1, 1.55, 0.2), 0.05, None, "rust")
    return m


def holo(glow="cyan"):
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.16, 0), 0.36, "metal", r2=0.28)
    m.cyl((0, 0.15, 0), (0, 0.19, 0), 0.22, glow)
    m.sphere((0, 0.95, 0), 0.24, glow)
    m.torus((0, 0.95, 0), 0.36, 0.025, glow, axis=(0.3, 1, 0.1))
    m.torus((0, 0.95, 0), 0.44, 0.018, "marble", axis=(-0.4, 1, 0.3))
    m.sphere((0.32, 1.1, 0.24), 0.06, "amber")
    m.cyl((0, 0.2, 0), (0, 0.62, 0), 0.03, glow, r2=0.12)
    return m


def obelisk(mat="stone", glow="cyan"):
    m = KModel()
    m.box((0, 0.1, 0), (0.42, 0.1, 0.42), mat, r=0.03)
    m.box((0, 0.26, 0), (0.32, 0.08, 0.32), mat, r=0.03)
    m.cyl((0, 0.3, 0), (0, 1.75, 0), 0.27, mat, r2=0.17)
    m.cyl((0, 1.75, 0), (0, 2.05, 0), 0.2, "gold", r2=0.01)
    d = unit(V(1, 0, 1))
    for q in range(5):
        y = 0.5 + 0.24 * q
        r = 0.27 - 0.1 * (y - 0.3) / 1.45
        m.box(d * r + V(0, y, 0), (0.02, 0.07, 0.03 + 0.05 * (q % 2)), glow, R=frame_from(d), r=0.005)
    return m


def altar(mat="stone", glow="violet"):
    m = KModel()
    m.box((0, 0.07, 0), (0.75, 0.08, 0.9), mat, r=0.02)
    m.box((0, 0.36, 0), (0.4, 0.24, 0.6), mat, r=0.03)
    m.box((0, 0.62, 0), (0.5, 0.06, 0.72), mat + "_l" if mat + "_l" in MATS else mat, r=0.02)
    m.sphere((0, 0.88, 0), 0.17, glow)
    m.torus((0, 0.72, 0), 0.14, 0.04, "gold")
    for z in (-0.5, 0.5):
        m.cyl((0.2, 0.66, z), (0.2, 0.86, z), 0.05, "paper")
        m.sphere((0.2, 0.92, z), 0.045, "amber")
    m.box((0.41, 0.36, 0), (0.02, 0.12, 0.3), glow, r=0.01)
    return m


def tomb(seed=0, glow="cyan"):
    m = KModel()
    m.box((-0.05, 0.05, 0), (0.42, 0.06, 0.3), "moss", r=0.04)
    m.box((-0.3, 0.42, 0), (0.09, 0.36, 0.26), "stone", R=rot(roll=0.08 * (seed - 1)), r=0.02)
    m.cyl((-0.39, 0.76, 0), (-0.21, 0.76, 0), 0.26, "stone")
    m.box((-0.2, 0.6, 0), (0.015, 0.12, 0.03), glow, r=0.005)
    m.box((-0.2, 0.64, 0), (0.015, 0.03, 0.09), glow, r=0.005)
    for i in range(5):
        m.sphere((0.3 * math.cos(i * 1.3), 0.06, 0.3 * math.sin(i * 1.3)), 0.1, "moss")
    return m


def brazier(glow="amber"):
    m = KModel()
    for x, z in ring(3, 0.22, 0.4):
        m.capsule((x, 0, z), (x * 0.4, 0.62, z * 0.4), 0.035, None, "metal")
    m.cyl((0, 0.55, 0), (0, 0.78, 0), 0.16, "brass", r2=0.3)
    m.torus((0, 0.78, 0), 0.28, 0.035, "gold")
    for i, (x, z) in enumerate(ring(5, 0.14)):
        m.cyl((x, 0.76, z), (x * 0.5, 1.02 + 0.06 * (i % 2), z * 0.5), 0.12, glow, r2=0.01)
    m.cyl((0, 0.78, 0), (0.02, 1.26, 0), 0.13, "amber" if glow != "amber" else "coral", r2=0.01)
    return m


def stalagmite(mat="stone", seed=0, glow=None):
    m, g = KModel(), np.random.default_rng(seed)
    for i in range(5):
        t = i * TAU / 5 + 0.3
        c = V(0.26 * math.cos(t), 0, 0.26 * math.sin(t)) if i else V(0, 0, 0)
        h = g.uniform(0.4, 0.75) if i else 1.3
        m.cyl(c, c + V(g.uniform(-0.05, 0.05), h, 0), 0.2 if i else 0.27, mat, r2=0.02, k=0.05)
        if glow and i:
            m.sphere(c + V(0.12, 0.1, 0.12), 0.05, glow)
    return m


def shroomring(cap="cyan"):
    m, g = KModel(), np.random.default_rng(4)
    for i in range(8):
        t = i * TAU / 8 + g.uniform(-0.3, 0.3)
        r = g.uniform(0.12, 0.36)
        h = g.uniform(0.12, 0.34)
        p = V(r * math.cos(t), 0, r * math.sin(t))
        m.capsule(p, p + V(0, h, 0), 0.03, 0.025, "wall")
        m.ellipsoid(p + V(0, h, 0), (0.09, 0.06, 0.09), cap if i % 3 else "violet")
    return m


def eggs(glow="violet"):
    m, g = KModel(), np.random.default_rng(6)
    for i in range(6):
        t = i * 1.1
        p = V(0.26 * math.cos(t), 0.16, 0.26 * math.sin(t)) if i else V(0, 0.26, 0)
        s = g.uniform(0.75, 1) if i else 1.35
        m.ellipsoid(p, (0.14 * s, 0.2 * s, 0.14 * s), "dream")
        m.sphere(p + V(0.09, 0.05, 0.09) * s, 0.05 * s, glow)
    m.ellipsoid((0, 0.02, 0), (0.46, 0.07, 0.46), "dark")
    return m


def lonedoor(mat="roof2", glow="amber"):
    """A door that stands by itself. The dream has many."""
    m = KModel()
    m.box((0, 0.06, 0), (0.4, 0.07, 0.62), "marble", r=0.02)
    for z in (-0.5, 0.5):
        m.box((0, 0.85, z), (0.11, 0.8, 0.08), "wood", r=0.02)
    m.box((0, 1.68, 0), (0.13, 0.09, 0.62), "wood", r=0.02)
    m.box((0, 0.85, 0), (0.04, 0.76, 0.43), mat, r=0.01)
    for y in (0.5, 1.15):
        for z in (-0.2, 0.2):
            m.box((0.04, y, z), (0.02, 0.22, 0.13), mat + "_l", r=0.01)
    m.sphere((0.07, 0.82, 0.3), 0.05, "gold")
    m.box((0.05, 1.42, 0), (0.02, 0.06, 0.2), glow, r=0.01)
    return m


def stairs():
    m = KModel()
    for q in range(6):
        m.box((0.7 - 0.25 * q, 0.13 + 0.24 * q, 0), (0.15, 0.05, 0.45), "marble", r=0.015)
        m.box((0.7 - 0.25 * q, 0.07 + 0.24 * q, 0), (0.1, 0.04, 0.38), "dream", r=0.015)
    m.sphere((-0.6, 1.75, 0), 0.14, "violet")
    return m


def meltclock():
    m = KModel()
    m.box((0, 0.3, 0), (0.26, 0.3, 0.26), "dream", r=0.05)
    m.ellipsoid((0.05, 0.63, 0.05), (0.4, 0.05, 0.4), "paper")
    m.torus((0.05, 0.63, 0.05), 0.4, 0.045, "gold")
    m.capsule((0.36, 0.6, 0.25), (0.44, 0.22, 0.3), 0.1, 0.05, "paper", k=0.05)
    m.capsule((0.1, 0.69, 0.1), (0.3, 0.69, 0.0), 0.02, None, "dark")
    m.capsule((0.1, 0.69, 0.1), (0.05, 0.69, 0.25), 0.02, None, "dark")
    return m


def asteroid(seed=0, glow="violet"):
    m, g = KModel(), np.random.default_rng(seed)
    m.ellipsoid((0, 0.95, 0), (0.5, 0.42, 0.5), "dark")
    for i in range(12):
        d = unit(g.normal(size=3))
        m.sphere(V(0, 0.95, 0) + V(*d) * V(0.42, 0.34, 0.42), g.uniform(0.12, 0.24), "dark", k=0.03)
    for i in range(5):
        d = unit(V(g.uniform(0, 1), g.uniform(-0.3, 1), g.uniform(0, 1)))
        m.sphere(V(0, 0.95, 0) + d * V(0.55, 0.47, 0.55), 0.06, glow)
    return m


def monolith(glow="violet"):
    m = KModel()
    m.box((0, 1.0, 0), (0.14, 1.0, 0.42), "dark", r=0.02)
    for i, (y, z) in enumerate(((1.6, -0.2), (1.6, 0.1), (1.35, 0.2), (1.2, -0.1), (0.95, 0.05), (0.7, -0.2), (0.5, 0.18))):
        m.box((0.15, y, z), (0.01, 0.03 + 0.05 * (i % 2), 0.05), glow, r=0.004)
    m.torus((0, 0.04, 0), 0.6, 0.04, glow)
    return m


def antenna():
    m = KModel()
    m.box((0, 0.12, 0), (0.3, 0.12, 0.3), "metal", r=0.03)
    for x, z in ring(3, 0.3, 0.2):
        m.capsule((x, 0.1, z), (0, 1.4, 0), 0.03, None, "metal")
    m.capsule((0, 1.2, 0), (0, 2.0, 0), 0.03, None, "metal")
    m.ellipsoid((0.1, 1.5, 0.1), (0.42, 0.42, 0.08), "metal", R=frame_from((0.7, 0.6, 1), (1, 0, 0)))
    m.sphere((0.3, 1.68, 0.35), 0.06, "rose")
    m.sphere((0, 2.05, 0), 0.05, "rose")
    return m


# ------------------------------------------------------------------ gathering nodes
def ore(glow="amber", seed=0, mat="stone"):
    m, g = KModel(), np.random.default_rng(seed)
    for i in range(6):
        c = V(g.uniform(-0.24, 0.24), 0.16 + g.uniform(0, 0.16), g.uniform(-0.24, 0.24))
        m.box(c, (g.uniform(0.15, 0.24),) * 3, mat, R=rot(yaw=g.uniform(0, 3), pitch=g.uniform(-0.4, 0.4)), r=0.04)
    for i in range(9):
        t = g.uniform(-0.4, 2.0)
        c = V(math.sin(t) * 0.38, g.uniform(0.15, 0.5), math.cos(t) * 0.38)
        m.box(c, (0.085, 0.07, 0.07), glow, R=rot(yaw=g.uniform(0, 3), pitch=0.6, roll=0.4), r=0.01)
    m.box((0.02, 0.56, 0.05), (0.09, 0.14, 0.09), glow, R=rot(yaw=0.6, pitch=0.2), r=0.01)
    return m


def herb(mat="lime", seed=0):
    m, g = KModel(), np.random.default_rng(seed)
    for i in range(7):
        t = i * TAU / 7
        d = V(math.cos(t), 0, math.sin(t))
        m.ellipsoid(d * 0.2 + V(0, 0.09, 0), (0.05, 0.2, 0.09), "lf", R=frame_from(unit(V(d[0], 1.4, d[2])), d))
    for i in range(4):
        t = i * TAU / 4 + 0.4
        e = V(0.12 * math.cos(t), 0.36 + 0.09 * (i % 2), 0.12 * math.sin(t))
        m.capsule((0, 0.05, 0), e, 0.018, None, "vine")
        for a in range(5):
            u = a * TAU / 5
            m.sphere(e + V(0.055 * math.cos(u), 0, 0.055 * math.sin(u)), 0.045, mat)
        m.sphere(e + V(0, 0.04, 0), 0.035, "gold")
    return m


# ------------------------------------------------------------------ flat decals (baked into the ground by the client)
def f_medallion(a="slate", b="gold", glow="cyan"):
    m = KModel()
    m.cyl((0, -0.1, 0), (0, 0.0, 0), 3.6, a)
    for r, k in ((3.5, b), (2.6, b), (1.3, glow)):
        m.torus((0, -0.02, 0), r, 0.05, k)
    for i in range(16):
        t = i * TAU / 16
        d = V(math.cos(t), 0, math.sin(t))
        m.box(d * 3.05, (0.3, 0.02, 0.07), glow if i % 2 else b, R=frame_from(d), r=0.005)
    for i in range(8):
        t = i * TAU / 8
        d = V(math.cos(t), 0, math.sin(t))
        m.cyl(d * 1.4, d * (2.5 if i % 2 == 0 else 2.0), 0.18 if i % 2 == 0 else 0.13, b if i % 2 == 0 else "marble", r2=0.005)
    return ruled(m, lambda P_, nr, names: [n + "_d" if n == a and (abs(math.hypot(p[0], p[2]) % 0.46) < 0.03 or (math.atan2(p[2], p[0]) * 12 / math.pi + (int(math.hypot(p[0], p[2]) / 0.46) % 2) * 0.5) % 1 < 0.035) else n for p, n in zip(P_, names)])


def f_scatter(kinds, n, r, seed, size=(0.04, 0.08), flat=0.02):
    m, g = KModel(), np.random.default_rng(seed)
    for i in range(n):
        q, t = r * math.sqrt(g.random()), g.uniform(0, TAU)
        a, b = g.uniform(*size), g.uniform(*size)
        m.ellipsoid((q * math.cos(t), 0, q * math.sin(t)), (a, flat, b), kinds[i % len(kinds)], R=rot(yaw=g.uniform(0, 3)))
    return m


def f_crack(mat="dark", seed=0, glow=None):
    m, g = KModel(), np.random.default_rng(seed)
    for a in range(4):
        t = a * TAU / 4 + g.uniform(-0.4, 0.4)
        p, w = V(0, 0, 0), 0.05
        for q in range(5):
            t += g.uniform(-0.6, 0.6)
            n = p + V(math.cos(t), 0, math.sin(t)) * g.uniform(0.14, 0.26)
            m.capsule(p - V(0, 0.02, 0), n - V(0, 0.02, 0), w, w * 0.75, mat)
            if glow:
                m.capsule(p, n, w * 0.4, w * 0.3, glow)
            p, w = n, w * 0.78
    return m


def f_circle(glow="violet", r=1.1):
    m = KModel()
    for q, w in ((r, 0.035), (r * 0.82, 0.02), (r * 0.36, 0.025)):
        m.torus((0, 0, 0), q, w, glow)
    pts = ring(9, r * 0.82, 0.3)
    for i in range(9):
        a, b = pts[i], pts[(i + 3) % 9]
        m.capsule((a[0], 0, a[1]), (b[0], 0, b[1]), 0.02, None, glow)
        m.sphere((a[0], 0, a[1]), 0.06, glow)
    return m


def f_puddle(mat="cyan", seed=0):
    m, g = KModel(), np.random.default_rng(seed)
    for i in range(6):
        m.ellipsoid((g.uniform(-0.4, 0.4), 0, g.uniform(-0.3, 0.3)), (g.uniform(0.2, 0.4), 0.012, g.uniform(0.16, 0.3)), mat, k=0.05)
    return m


def f_rug():
    m = KModel()
    m.box((0, 0, 0), (0.95, 0.015, 1.4), "roof2", r=0.01)
    m.box((0, 0.005, 0), (0.8, 0.015, 1.25), "gold", r=0.01)
    m.box((0, 0.01, 0), (0.74, 0.015, 1.19), "roof2_l", r=0.01)
    for q in (-0.7, 0, 0.7):
        m.cyl((0, 0, q), (0, 0.03, q), 0.3, "gold")
        m.cyl((0, 0, q), (0, 0.035, q), 0.22, "roof")
        m.cyl((0, 0, q), (0, 0.04, q), 0.09, "gold")
    return m


def f_dock():
    m = KModel()
    for q in range(6):
        m.box((-0.42 + 0.167 * q, 0, 0), (0.075, 0.03, 0.5), "wood" if q % 2 else "wood_l", r=0.01)
        for z in (-0.4, 0.4):
            m.sphere((-0.42 + 0.167 * q, 0.03, z), 0.016, "dark")
    return m


FLAT = {
    "f_medal": (f_medallion, 480, 260, 130), "f_medal2": (lambda: f_medallion("dark", "gold", "violet"), 480, 260, 130),
    "f_leaves": (lambda: f_scatter(("lf2", "amber"), 26, 0.8, 1, (0.03, 0.07)), 110, 64, 32), "f_petals": (lambda: f_scatter(("lfp", "lfp", "snow"), 30, 0.85, 2, (0.025, 0.05)), 110, 64, 32),
    "f_stones": (lambda: f_scatter(("stone", "stone_l", "stone_d"), 16, 0.7, 3, (0.04, 0.12), 0.05), 110, 64, 32), "f_stones2": (lambda: f_scatter(("dark", "dark_l"), 16, 0.7, 5, (0.04, 0.12), 0.05), 110, 64, 32),
    "f_moss": (lambda: f_scatter(("moss", "moss", "lf"), 40, 0.75, 4, (0.05, 0.14), 0.02), 110, 64, 32), "f_shells": (lambda: f_scatter(("marble", "rose", "amber", "sand_l"), 14, 0.8, 6, (0.03, 0.06), 0.04), 110, 64, 32),
    "f_crack": (lambda: f_crack("dark", 1), 110, 64, 32), "f_crackv": (lambda: f_crack("dark", 2, "violet"), 110, 64, 32), "f_crackl": (lambda: f_crack("dark", 3, "amber"), 110, 64, 32), "f_cracki": (lambda: f_crack("cyan", 4, "snow"), 110, 64, 32),
    "f_circle": (f_circle, 130, 76, 38), "f_circlec": (lambda: f_circle("cyan"), 130, 76, 38), "f_puddle": (lambda: f_puddle("slate_l", 1), 90, 52, 26), "f_oil": (lambda: f_puddle("dark", 2), 90, 52, 26), "f_goo": (lambda: f_puddle("lime", 3), 90, 52, 26),
    "f_rug": (f_rug, 190, 104, 52), "f_dock": (f_dock, 70, 44, 22),
}
NEW = {
    "house_a": (lambda: cottage("roof", "amber"), 220, 220, 68), "house_b": (lambda: cottage("roof2", "amber", shop="cyan"), 220, 220, 68), "house_c": (lambda: cottage("copper", "cyan", 2, dish=False), 220, 270, 68), "house_d": (lambda: cottage("slate", "amber", 2, shop="rose"), 220, 270, 68), "house_e": (lambda: cottage("roof", "violet", 1, False, shop="lime"), 220, 220, 68),
    "tower_a": (lambda: tower(), 160, 250, 56), "tower_b": (lambda: tower("roof", "violet", 3.1), 160, 270, 56), "lighthouse": (lighthouse, 150, 270, 60), "observatory": (observatory, 200, 220, 72), "greenhouse": (greenhouse, 180, 170, 62), "airship": (airship, 290, 290, 74),
    "arch": (arch, 150, 190, 54), "fountain": (fountain, 140, 140, 48), "statue": (statue, 90, 116, 30), "bench": (bench, 80, 60, 24), "sign": (signpost, 60, 76, 16), "fence": (fence, 60, 60, 22), "fence_x": (fence_x, 60, 60, 22), "well": (well, 100, 120, 34), "cart": (cart, 130, 100, 40),
    "planter": (planter, 80, 64, 26), "planter_v": (lambda: planter("marble", ("violet", "cyan", "snow")), 80, 64, 26), "board": (board, 96, 104, 26), "workbench": (workbench, 110, 104, 34), "forge": (forge, 120, 120, 36), "chest": (chest, 70, 56, 22),
    "palm": (lambda: palm(1), 140, 150, 30), "palm_b": (lambda: palm(4, 1.5), 140, 130, 30), "jungle_a": (lambda: bigtree(), 190, 220, 46), "jungle_b": (lambda: bigtree("jungle", 5, 2.1, 0.95, True, "rose"), 170, 190, 46), "blossom_a": (lambda: tree(3, "blossom", None, 1.6, 0.85), 156, 170, 36), "blossom_b": (lambda: tree(7, "blossom", "snow", 1.3, 0.68), 134, 140, 34),
    "fern": (lambda: fern(), 64, 52, 20), "fern_g": (lambda: fern("cyan", 2, 7), 64, 52, 20), "bigleaf": (bigleaf, 80, 70, 24), "coral_a": (lambda: coral(), 84, 84, 22), "coral_b": (lambda: coral("violet", 3, 1.15), 90, 92, 24), "shells": (shells, 50, 40, 16), "driftwood": (driftwood, 84, 60, 22), "shipwreck": (shipwreck, 260, 210, 72),
    "wall_r": (lambda: rockwall(), 76, 96, 22), "wall_r2": (lambda: rockwall(seed=3, glow="cyan"), 76, 96, 22), "wall_r3": (lambda: rockwall(seed=6, glow="violet"), 76, 96, 22), "wall_g": (brasswall, 76, 96, 22), "wall_g2": (lambda: brasswall(1), 76, 96, 22), "wall_g3": (lambda: brasswall(2), 76, 96, 22), "wall_d": (dreamwall, 76, 96, 22), "wall_d2": (lambda: dreamwall(1), 76, 96, 22),
    "gears": (gearstack, 100, 90, 30), "clock": (clocktower, 120, 210, 42), "tank": (tank, 70, 106, 22), "tank_v": (lambda: tank("violet"), 70, 106, 22), "rack": (rack, 66, 96, 22), "holo": (holo, 70, 86, 20), "holo_a": (lambda: holo("rose"), 70, 86, 20), "obelisk": (obelisk, 76, 122, 24), "obelisk_v": (lambda: obelisk("dark", "violet"), 76, 122, 24), "altar": (altar, 130, 100, 40),
    "tomb": (tomb, 70, 76, 24), "brazier": (brazier, 56, 76, 16), "brazier_v": (lambda: brazier("violet"), 56, 76, 16), "stalag": (stalagmite, 70, 86, 22), "stalag_g": (lambda: stalagmite("stone", 4, "cyan"), 70, 86, 22), "shroomring": (shroomring, 64, 60, 22), "eggs": (eggs, 74, 62, 24),
    "door_a": (lonedoor, 90, 112, 28), "door_b": (lambda: lonedoor("roof", "cyan"), 90, 112, 28), "stairs": (stairs, 120, 130, 32), "meltclock": (meltclock, 70, 64, 22), "asteroid": (asteroid, 76, 86, 20), "monolith": (monolith, 86, 122, 28), "antenna": (antenna, 80, 122, 22),
    "ore_a": (lambda: ore("amber", 1), 70, 64, 24), "ore_b": (lambda: ore("lime", 2), 70, 64, 24), "ore_c": (lambda: ore("cyan", 3, "dark"), 70, 64, 24), "ore_d": (lambda: ore("violet", 4, "dream"), 70, 64, 24), "herb_a": (lambda: herb("rose", 1), 54, 50, 18), "herb_b": (lambda: herb("cyan", 2), 54, 50, 18), "herb_c": (lambda: herb("violet", 3), 54, 50, 18),
    "dream_a": (lambda: tree(5, "dreamleaf", "amber", 1.7, 0.85), 156, 180, 36),
}
base.RAMP["dreamleaf"] = (300, 7, (0.24, 0.8), 0.13)
base.MATS["dreamleaf"] = Material("dreamleaf", gain=1.0, bias=0.03)
base.LEAF["dreamleaf"] = "dreamleaf"
base.P.update(NEW)
base.P.update(FLAT)
base.FLATS.update(FLAT)

if __name__ == "__main__":
    base.main(sys.argv[1:])
