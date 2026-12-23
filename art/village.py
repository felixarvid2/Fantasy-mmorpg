"""Props for Gloamwick. Registers into props.P after furniture.py. `python village.py sheet [names]` writes a contact sheet."""
import sys

import furniture as F3
import scenery as S
from scenery import *

base = S.base


def leaning(m, roll=0.0, pitch=0.0):
    """Tips a finished model a little, the way old houses settle."""
    R = rot(roll=roll, pitch=pitch)
    for p in m.prims:
        p.a = R @ np.asarray(p.a, f32)
        if p.b is not None:
            p.b = R @ np.asarray(p.b, f32)
        if p.kind in ("box", "ellipsoid"):
            p.R = R @ (np.eye(3) if p.R is None else p.R)
    return m


def crooked(roof="slate", glow="amber", floors=2, tower=True):
    """A tall narrow gothic house with a witch-hat turret, every window lit."""
    m = KModel()
    m.box((0, 0.12, 0), (1.22, 0.12, 1.22), "stone", r=0.03)
    y = 0.22
    for fl in range(floors):
        w = 1.02 + 0.09 * fl                                 # upper floors jut out
        m.box((0, y + 0.56, 0), (w, 0.56, w), "dark" if fl == 0 else "plank", r=0.015)
        for x in (-w, 0, w):
            for z in (-w, w):
                m.box((x, y + 0.56, z), (0.055, 0.57, 0.055), "bark", r=0.012)
                m.box((z, y + 0.56, x), (0.055, 0.57, 0.055), "bark", r=0.012)
        for z in (-w, w):
            m.box((0, y + 1.1, z), (w + 0.06, 0.06, 0.07), "bark", r=0.012)
            m.box((z, y + 1.1, 0), (0.07, 0.06, w + 0.06), "bark", r=0.012)
        for z in (-0.52, 0.52):
            if fl or z < 0:
                window(m, (w + 0.02, y + 0.66, z), "x", glow, 0.2, 0.28)
            window(m, (z, y + 0.66, w + 0.02), "z", glow, 0.2, 0.28)
        y += 1.14
    w = 1.02 + 0.09 * (floors - 1)
    for s in (-1, 1):                                      # steep roof, ridge along x, kicked eaves
        n = unit(V(0, 0.62, s * 1.0))
        F = np.stack([V(1, 0, 0), n, np.cross(V(1, 0, 0), n)], 1).astype(f32)
        m.box(V(0, y + 0.82, s * 0.6), (w + 0.2, 0.06, 1.1), roof, R=F, r=0.015)
        m.box(V(0, y - 0.05, s * (w + 0.16)), (w + 0.24, 0.05, 0.2), roof, R=rot(roll=0) @ np.stack([V(1, 0, 0), unit(V(0, 1, s * 0.55)), np.cross(V(1, 0, 0), unit(V(0, 1, s * 0.55)))], 1).astype(f32), r=0.015)
    for q in range(8):
        m.box((w - 0.02, y + 0.1 + 0.2 * q, 0), (0.05, 0.12, (w - 0.05) * (1 - q / 8.4)), "plank", r=0.01)
    window(m, (w + 0.05, y + 0.55, 0), "x", glow, 0.17, 0.24)
    m.capsule((-w - 0.2, y + 1.76, 0), (w + 0.2, y + 1.76, 0), 0.06, None, "metal")
    for q in range(9):
        m.capsule((-w + q * w / 4, y + 1.78, 0), (-w + q * w / 4, y + 1.95, 0), 0.022, 0.006, "metal")
    m.box((w0 := 1.06, 0.62, 0.52), (0.05, 0.44, 0.24), "bark", r=0.06)
    m.box((w0 + 0.02, 0.6, 0.52), (0.05, 0.4, 0.19), "roof2", r=0.05)
    m.sphere((w0 + 0.09, 0.6, 0.38), 0.03, "gold")
    m.box((w0 + 0.18, 0.08, 0.52), (0.2, 0.08, 0.34), "stone_l", r=0.02)
    pumpkin(m, V(w0 + 0.26, 0.26, 0.98), 0.17, True)
    m.box((-0.5, y + 1.3, -0.5), (0.15, 0.75, 0.15), "brick", R=rot(roll=0.1), r=0.015)
    m.box((-0.58, y + 2.06, -0.5), (0.19, 0.05, 0.19), "stone_l", R=rot(roll=0.1), r=0.015)
    if tower:                                              # turret on the front corner
        c = V(w - 0.05, 0, -w + 0.05)
        top = y + 0.75
        m.cyl(c + V(0, y - 1.35, 0), c + V(0, y - 0.95, 0), 0.12, "bark", r2=0.42)
        m.cyl(c + V(0, y - 0.95, 0), c + V(0, top, 0), 0.42, "plank")
        for yy in (y - 0.92, top - 0.03):
            m.torus(c + V(0, yy, 0), 0.42, 0.045, "bark")
        for d in (V(1, 0, 0), V(0, 0, 1), unit(V(1, 0, 1)), V(0, 0, -1), unit(V(1, 0, -1))):
            m.box(c + d * 0.42 + V(0, y - 0.05, 0), (0.03, 0.3, 0.11), glow, R=frame_from(d), r=0.03)
        m.cyl(c + V(0, top, 0), c + V(0.02, top + 0.8, 0), 0.6, roof, r2=0.22)
        m.cyl(c + V(0.02, top + 0.78, 0), c + V(0.12, top + 1.5, 0.04), 0.225, roof, r2=0.05)
        m.capsule(c + V(0.12, top + 1.48, 0.04), c + V(0.27, top + 1.62, 0.08), 0.05, 0.02, roof, k=0.02)
        m.sphere(c + V(0.27, top + 1.64, 0.08), 0.05, "gold")
    return ruled(leaning(m, 0.025, 0.02), roofing({roof}), planks({"plank"}, 0.16), masonry({"brick"}, 0.2, 0.1))


def pumpkin(m, c, r, lit=False, mat="pumpkin"):
    c = np.asarray(c, f32)
    d = unit(V(1, 0, 1))
    s = V(-d[2], 0, d[0])
    for q in range(9):
        a = q * TAU / 9
        m.ellipsoid(c + V(0.4 * r * math.cos(a), 0, 0.4 * r * math.sin(a)), (0.62 * r, 0.8 * r, 0.62 * r), mat, k=0.01)
    m.capsule(c + V(0, 0.66 * r, 0), c + V(-0.14 * r, 1.1 * r, 0.1 * r), 0.13 * r, 0.09 * r, "bark")
    if lit:
        f = c + d * 0.95 * r
        for z in (-1, 1):
            m.capsule(f + s * 0.42 * r * z + V(0, 0.28 * r, 0), f + s * 0.2 * r * z + V(0, 0.1 * r, 0) + d * 0.05 * r, 0.12 * r, 0.08 * r, "amber")
        for a, b in (((-0.45, -0.16), (-0.2, -0.34)), ((-0.2, -0.34), (0, -0.24)), ((0, -0.24), (0.2, -0.36)), ((0.2, -0.36), (0.45, -0.16))):
            m.capsule(f + s * a[0] * r + V(0, a[1] * r, 0) - d * 0.12 * r * abs(a[0]) * 2, f + s * b[0] * r + V(0, b[1] * r, 0) - d * 0.12 * r * abs(b[0]) * 2, 0.085 * r, None, "amber")


def patch(seed=0):
    m, g = KModel(), rng(seed + 3)
    spots = [(0.12, 0.08, 0.27, 1), (-0.3, 0.3, 0.19, 0), (0.28, -0.36, 0.17, 0)] if seed == 0 else [(-0.05, 0.02, 0.36, 1), (0.36, 0.3, 0.15, 0), (-0.38, -0.32, 0.2, 0), (0.3, -0.34, 0.13, 0)]
    for x, z, r, l in spots:
        pumpkin(m, V(x, r * 0.72, z), r, bool(l))
    for q in range(7):
        a = q * TAU / 7 + seed
        p, e = V(0.25 * math.cos(a), 0.05, 0.25 * math.sin(a)), V(0.56 * math.cos(a + 0.4), 0.04, 0.56 * math.sin(a + 0.4))
        m.capsule(p, e, 0.03, 0.02, "moss")
        m.ellipsoid(e + V(0, 0.05, 0), (0.12, 0.02, 0.1), "leaf", R=rot(yaw=a, roll=g.uniform(-0.5, 0.5)))
    return m


def windmill():
    """The mill that kept turning after the wind stopped."""
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.5, 0), 1.12, "brick", r2=1.02)
    m.cyl((0, 0.5, 0), (0, 3.1, 0), 0.98, "plank", r2=0.66)
    for y, r in ((0.52, 1.02), (1.6, 0.88), (3.08, 0.7)):
        m.torus((0, y, 0), r, 0.06, "bark")
    m.cyl((0, 3.1, 0), (0, 4.15, 0), 0.86, "slate", r2=0.1)
    m.sphere((0, 4.2, 0), 0.09, "gold")
    d = unit(V(1, 0, 1))
    F = frame_from(d)
    s = V(-d[2], 0, d[0])
    m.box(d * 1.02 + V(0, 0.55, 0), (0.07, 0.5, 0.3), "bark", R=F, r=0.05)
    m.box(d * 1.05 + V(0, 0.53, 0), (0.06, 0.45, 0.24), "roof2", R=F, r=0.05)
    for y, r in ((1.55, 0.9), (2.3, 0.8)):
        for k in (-0.5, 0.5):
            e = unit(d + s * k)
            m.box(e * r + V(0, y, 0), (0.05, 0.2, 0.13), "bark", R=frame_from(e), r=0.03)
            m.box(e * (r + 0.02) + V(0, y, 0), (0.05, 0.16, 0.095), "amber", R=frame_from(e), r=0.03)
    hub = d * 1.05 + V(0, 2.95, 0)
    m.cyl(d * 0.5 + V(0, 2.95, 0), hub + d * 0.1, 0.1, "bark")
    m.sphere(hub + d * 0.12, 0.13, "gold")
    return ruled(m, planks({"plank"}, 0.16), masonry({"brick"}, 0.3, 0.15), roofing({"slate"}))


def sails(turn=0.0):
    """The mill's sails on their own, one frame of the turn; drawn over the mill by the client."""
    m = KModel()
    d = unit(V(1, 0, 1))
    s = V(-d[2], 0, d[0])
    hub = d * 1.05 + V(0, 2.95, 0)
    for q in range(4):
        a = q * TAU / 4 + turn
        u = s * math.cos(a) + V(0, math.sin(a), 0)
        v = -s * math.sin(a) + V(0, math.cos(a), 0)
        m.capsule(hub, hub + u * 1.72, 0.045, 0.03, "bark")
        for e in range(7):
            p = hub + u * (0.42 + 0.21 * e)
            m.capsule(p, p + v * 0.42, 0.02, None, "wood")
        m.capsule(hub + u * 0.42 + v * 0.42, hub + u * 1.68 + v * 0.42, 0.022, None, "wood")
        B = np.stack([u, v, d], 1).astype(f32)
        for lo, hi in ((0.44, 0.96), (1.06, 1.62)):
            m.box(hub + u * (lo + hi) / 2 + v * 0.22 - d * 0.02, ((hi - lo) / 2, 0.18, 0.012), "cloth", R=B, r=0.005)
    m.sphere(hub + d * 0.12, 0.13, "gold")
    return m


def chapel():
    """A roofless nave with one rose window still lit from the other side."""
    m = KModel()
    m.box((0, 0.08, 0), (1.35, 0.1, 1.2), "stone", r=0.03)
    m.box((-1.05, 1.3, 0), (0.2, 1.25, 1.05), "brick", r=0.02)
    for q in range(5):
        m.box((-1.05, 2.6 + 0.2 * q, 0), (0.2, 0.12, 1.02 - 0.22 * q), "brick", r=0.02)
    m.torus((-0.84, 1.9, 0), 0.5, 0.07, "stone_l", axis=(1, 0, 0))
    for q in range(8):
        a = q * TAU / 8
        e = V(-0.82, 1.9 + 0.29 * math.sin(a), 0.29 * math.cos(a))
        m.ellipsoid(e, (0.03, 0.15, 0.15), ("violet", "rose", "amber", "cyan")[q % 4])
        m.capsule((-0.8, 1.9, 0), (-0.8, 1.9 + 0.48 * math.sin(a + 0.39), 0.48 * math.cos(a + 0.39)), 0.022, None, "stone_l")
    m.sphere((-0.8, 1.9, 0), 0.11, "amber")
    for z in (-1.05, 1.05):
        for x, h in ((-0.35, 1.5), (0.35, 1.0 if z > 0 else 1.7), (1.05, 0.6 if z > 0 else 1.2)):
            m.box((x, h / 2, z), (0.16, h / 2, 0.15), "brick", r=0.02)
            m.box((x, h, z), (0.2, 0.05, 0.19), "stone_l", R=rot(roll=0.05), r=0.02)
        m.box((0.3, 0.3, z), (1.0, 0.22, 0.12), "brick", r=0.02)
    m.capsule((-1.05, 3.6, 0), (-1.05, 4.15, 0), 0.04, None, "metal")
    m.capsule((-1.05, 3.95, -0.2), (-1.05, 3.95, 0.2), 0.035, None, "metal")
    m.box((-0.3, 0.36, 0), (0.24, 0.26, 0.42), "marble", r=0.02)
    for q, z in enumerate((-0.3, -0.12, 0.08, 0.28)):
        h = (0.14, 0.22, 0.17, 0.1)[q]
        m.cyl((-0.3, 0.62, z), (-0.3, 0.62 + h, z), 0.045, "snow")
        m.ellipsoid((-0.3, 0.68 + h, z), (0.03, 0.06, 0.03), "amber")
    for q in range(8):
        a = q * 1.9
        m.ellipsoid((0.5 + 0.7 * math.cos(a), 0.18, 0.75 * math.sin(a)), (0.17, 0.05, 0.14), "moss")
    return ruled(m, masonry({"brick"}, 0.34, 0.17))


def ironfence():
    m = KModel()
    for z in (-0.46, 0.46):
        m.box((0, 0.36, z), (0.05, 0.36, 0.05), "dark", r=0.01)
        m.sphere((0, 0.77, z), 0.06, "metal")
    for y in (0.14, 0.55):
        m.box((0, y, 0), (0.02, 0.022, 0.48), "metal_d", r=0.005)
    for q in range(5):
        z = -0.31 + 0.155 * q
        m.capsule((0, 0.05, z), (0, 0.66, z), 0.018, None, "metal_d")
        m.cyl((0, 0.66, z), (0, 0.78, z), 0.035, "metal", r2=0.004)
    return m


def lamppost():
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.14, 0), 0.15, "dark", r2=0.09)
    m.capsule((0, 0.1, 0), (0.02, 1.35, 0), 0.042, 0.035, "metal_d")
    pr = V(0.02, 1.35, 0)
    for q in range(1, 8):
        a = math.pi * 0.95 * q / 7
        nx = V(0.02 + 0.22 - 0.22 * math.cos(a), 1.35 + 0.24 * math.sin(a), 0)
        m.capsule(pr, nx, 0.032, None, "metal_d")
        pr = nx
    c = pr + V(0, -0.24, 0)
    m.capsule(pr, c + V(0, 0.14, 0), 0.012, None, "metal")
    pumpkin(m, c, 0.17, True)
    m.torus((0.02, 1.0, 0), 0.055, 0.018, "gold")
    return m


def candles():
    m, g = KModel(), rng(4)
    m.ellipsoid((0, 0.03, 0), (0.24, 0.045, 0.23), "wall")
    for q in range(9):
        a = q * 2.4
        r = 0.06 + 0.026 * q
        h = 0.1 + 0.3 * g.uniform(0.2, 1) * (1 - q / 14)
        p = V(r * math.cos(a), 0, r * math.sin(a))
        m.cyl(p, p + V(0, h, 0), 0.05, "wall", r2=0.045)
        m.ellipsoid(p + V(0, h + 0.06, 0), (0.028, 0.06, 0.028), "amber")
    return m


def cross(seed=0):
    m = KModel()
    R = rot(roll=0.1 * (1 - 2 * seed), pitch=0.08 * seed)
    m.box((0, 0.06, 0), (0.3, 0.08, 0.26), "soil", r=0.05)
    for a, b in (((0, 0, 0), (0.06, 0.52, 0.08)), ((0, 0.62, 0), (0.06, 0.07, 0.3))):
        m.box(R @ (np.asarray(a, f32) + V(-0.2, 0.42, 0)), b, "stone", R=R, r=0.02)
    m.torus(R @ V(-0.2, 1.04, 0), 0.17, 0.035, "stone_l", axis=R @ V(1, 0, 0))
    m.ellipsoid(R @ V(-0.18, 0.12, 0.1), (0.14, 0.08, 0.16), "moss")
    m.cyl((0.16, 0.1, -0.12), (0.16, 0.24, -0.12), 0.045, "snow")
    m.ellipsoid((0.16, 0.3, -0.12), (0.028, 0.055, 0.028), "amber")
    return m


def twisted(seed=0, face=False):
    """A bare tree that grew while looking over its shoulder."""
    m, g = KModel(), rng(seed + 40)
    p, pts = V(0, 0, 0), []
    for q in range(6):
        a = 0.9 * q + seed
        n = p + V(0.17 * math.cos(a), 0.33, 0.17 * math.sin(a))
        m.capsule(p, n, 0.22 - 0.026 * q, 0.194 - 0.026 * q, "bark", k=0.05)
        pts.append(n)
        p = n
    for q in range(6):
        a = q * TAU / 6
        m.capsule((0.05 * math.cos(a), 0.14, 0.05 * math.sin(a)), (0.42 * math.cos(a + 0.3), 0.0, 0.42 * math.sin(a + 0.3)), 0.1, 0.03, "bark", k=0.05)
    for n in pts[2:]:
        for s in range(2):
            t = g.uniform(0, TAU)
            e = n + V(0.42 * math.cos(t), 0.22, 0.42 * math.sin(t))
            f = e + V(0.3 * math.cos(t + 0.9), 0.24, 0.3 * math.sin(t + 0.9))
            m.capsule(n, e, 0.075, 0.045, "bark", k=0.03)
            m.capsule(e, f, 0.045, 0.012, "bark", k=0.02)
            m.capsule(e, e + V(0.22 * math.cos(t - 1), 0.2, 0.22 * math.sin(t - 1)), 0.032, 0.008, "bark")
            if g.uniform() < 0.55:
                for w in range(5):
                    m.ellipsoid(f + V(*g.uniform(-0.17, 0.17, 3)), (0.12, 0.045, 0.1), "gloam", R=rot(yaw=g.uniform(0, 3), roll=g.uniform(-0.5, 0.5)))
    if face:
        d, s = unit(V(1, 0, 1)), unit(V(-1, 0, 1))
        c = pts[1] * V(1, 0, 1) * 0.6 + V(0, 0.72, 0) + d * 0.165
        for z in (-1, 1):
            m.ellipsoid(c + s * 0.075 * z, (0.05, 0.065, 0.05), "dark")
            m.sphere(c + s * 0.075 * z + d * 0.045, 0.026, "amber")
        m.ellipsoid(c + V(0, -0.2, 0), (0.06, 0.1, 0.06), "dark")
    else:
        e = pts[3] + V(0.36, -0.1, 0.3)
        m.capsule(pts[3] + V(0.36, 0.2, 0.3), e, 0.01, None, "metal")
        m.capsule(pts[3], pts[3] + V(0.36, 0.2, 0.3), 0.05, 0.02, "bark", k=0.02)
        m.sphere(e, 0.075, "amber")
        m.cyl(e + V(0, 0.06, 0), e + V(0, 0.11, 0), 0.075, "metal", r2=0.02)
    return m


def haystack():
    m, g = KModel(), rng(8)
    m.ellipsoid((0, 0.32, 0), (0.52, 0.42, 0.5), "straw")
    for q in range(46):
        a, h = g.uniform(0, TAU), g.uniform(0.1, 0.66)
        r = 0.5 * math.sqrt(max(0.05, 1 - ((h - 0.3) / 0.44) ** 2))
        p = V(r * math.cos(a), h, r * math.sin(a))
        m.capsule(p, p + V(0.1 * math.cos(a), g.uniform(-0.12, 0.05), 0.1 * math.sin(a)), 0.022, 0.008, "straw" if q % 3 else "gold")
    m.capsule((-0.05, 0.6, 0.1), (0.14, 1.12, 0.3), 0.025, None, "wood")
    pumpkin(m, V(0.36, 0.12, 0.4), 0.16)
    return m


def f_roots():
    m = KModel()
    for q in range(6):
        a = q * TAU / 6
        p = V(0.1 * math.cos(a), 0.01, 0.1 * math.sin(a))
        for w in range(3):
            n = p + V(0.24 * math.cos(a), 0, 0.24 * math.sin(a))
            m.capsule(p, n, 0.035 - 0.008 * w, None, "bark")
            p, a = n, a + (0.5 if (q + w) % 2 else -0.6)
    return m


def f_salt():
    """A warding ring of salt with candle stubs."""
    m = KModel()
    m.torus((0, 0.006, 0), 0.72, 0.028, "snow")
    for q in range(5):
        a, b = q * TAU / 5, (q + 2) * TAU / 5
        m.capsule((0.7 * math.cos(a), 0.006, 0.7 * math.sin(a)), (0.7 * math.cos(b), 0.006, 0.7 * math.sin(b)), 0.02, None, "snow")
        m.sphere((0.72 * math.cos(a), 0.03, 0.72 * math.sin(a)), 0.05, "amber")
    return m


L = lambda f, *a: (lambda: f(*a))
VILLAGE = {
    "gl_house": (crooked, 230, 330, 72), "gl_house2": (L(crooked, "roof2", "lime", 2, False), 230, 300, 72), "gl_house3": (L(crooked, "roof", "violet", 1, True), 230, 280, 72),
    "gl_mill": (windmill, 230, 330, 66), **{f"gl_sail{i}": (L(sails, i * TAU / 32), 230, 330, 66) for i in range(8)}, "gl_chapel": (chapel, 200, 280, 70), "gl_fence": (ironfence, 60, 70, 22), "gl_lamp": (lamppost, 70, 110, 18),
    "gl_pump": (patch, 90, 70, 32), "gl_pump2": (L(patch, 1), 96, 76, 34), "gl_candle": (candles, 60, 56, 22), "gl_cross": (cross, 66, 82, 24), "gl_cross2": (L(cross, 1), 66, 82, 24),
    "gl_tree": (L(twisted, 0), 150, 160, 34), "gl_tree2": (L(twisted, 3, True), 150, 160, 34), "gl_tree3": (L(twisted, 7), 150, 160, 34), "gl_hay": (haystack, 84, 82, 32),
}
FLAT4 = {"f_roots": (f_roots, 110, 64, 32), "f_salt": (f_salt, 110, 64, 32)}
base.P.update(VILLAGE)
base.P.update(FLAT4)
base.FLATS.update(FLAT4)

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main(a[1:] or [*VILLAGE, *FLAT4] if a[:1] == ["sheet"] else a)
