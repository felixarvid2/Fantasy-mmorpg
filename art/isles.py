"""Props for the Kitefall Isles. Registers into props.P after stagecraft.py. `python isles.py sheet [names]` writes a contact sheet."""
import sys

import stagecraft as SC
from village import *

base = SC.village.base if hasattr(SC, "village") else base


def rope(m, a, b, sag=0.12, r=0.018, mat="wood", n=9):
    a, b = np.asarray(a, f32), np.asarray(b, f32)
    p = a
    for q in range(1, n + 1):
        u = q / n
        w = a * (1 - u) + b * u - V(0, sag * 4 * u * (1 - u), 0)
        m.capsule(p, w, r, None, mat)
        p = w


def bent(seed=1, big=1.0):
    """A pine that has leaned away from the wind for two hundred years."""
    m = KModel()
    g = rng(seed)
    p, d = V(-0.18, 0, 0), unit(V(0.1, 1, 0.04))
    pts = [p]
    for q in range(8):
        d = unit(d + V(0.085, 0.0, g.uniform(-0.05, 0.05)))
        n = p + d * 0.25 * big
        m.capsule(p, n, 0.115 * (1 - q * 0.085), 0.115 * (1 - (q + 1) * 0.085), "bark", k=0.02)
        p = n
        pts.append(p)
    for q in range(5):
        a = q * TAU / 5
        m.capsule(V(-0.18, 0.1, 0), V(-0.18 + 0.34 * math.cos(a), 0.0, 0.3 * math.sin(a)), 0.07, 0.02, "bark", k=0.03)
    for i, r in ((4, 0.34), (6, 0.42), (8, 0.46), (7, 0.3)):                # flat plates of needles
        c = pts[i] + V(0.1 + 0.04 * i, 0.06, g.uniform(-0.28, 0.28) * (i != 8)) * big
        m.capsule(pts[i], c, 0.035, 0.02, "bark")
        for w in range(int(30 * r / 0.3)):
            a, u = w * 2.4, math.sqrt((w + 0.5) / (30 * r / 0.3))
            s = c + V(r * 1.3 * u * math.cos(a) + 0.06, 0.05 * (1 - u) + g.uniform(-0.02, 0.03), r * u * math.sin(a)) * big
            m.ellipsoid(s, (0.095, 0.045, 0.075), "pine", R=rot(yaw=g.uniform(-0.5, 0.5), roll=g.uniform(-0.2, 0.2)))
            if w % 3 == 0:
                m.capsule(s, s + V(0.13, 0.02, 0), 0.026, 0.006, "pine")
    return m


def kitepole(k=0):
    """Somebody has tied a kite to it. Somebody always has."""
    m = KModel()
    m.capsule((0, 0, 0), (0.03, 1.15, 0), 0.045, 0.034, "wood")
    for y in (0.35, 0.8):
        m.torus((0.01, y, 0), 0.045, 0.018, "cloth")
    for q in range(5):
        a = q * TAU / 5
        m.sphere((0.14 * math.cos(a), 0.03, 0.14 * math.sin(a)), 0.08, "stone")
    c = V(0.75, 2.35, -0.55)
    rope(m, (0.03, 1.12, 0), c + V(0, -0.1, 0), 0.1, 0.011, "paper", 12)
    R = rot(yaw=-0.75, pitch=0.35)
    D = R @ rot(roll=math.pi / 4)
    A, B = (("rose", "amber"), ("cyan", "paper"), ("lime", "amber"))[k]
    for (y, z), mt in (((1, 0), A), ((-1, 0), A), ((0, 1), B), ((0, -1), B)):
        m.box(c + R @ V(0, 0.2 * y, 0.2 * z), (0.016, 0.142, 0.142), mt, R=D, r=0.006)
    m.capsule(c + R @ V(0.02, 0.42, 0), c + R @ V(0.02, -0.42, 0), 0.016, None, "wood")
    m.capsule(c + R @ V(0.02, 0, -0.42), c + R @ V(0.02, 0, 0.42), 0.016, None, "wood")
    p = c + R @ V(0, -0.42, 0)
    for q in range(6):
        n = c + R @ V(-0.05 * q, -0.5 - 0.1 * q, 0.07 * math.sin(q * 1.4))
        m.capsule(p, n, 0.012, None, "paper")
        if q % 2:
            for z in (-1, 1):
                m.capsule(n, n + R @ V(0, 0.02, 0.085 * z), 0.014, 0.04, B)
        p = n
    return m


def flags():
    """Two poles and a string of wishes, some of them granted."""
    m = KModel()
    a, b = V(-0.85, 0, 0.55), V(0.85, 0, -0.55)
    for p in (a, b):
        m.capsule(p, p + V(0, 1.42, 0), 0.05, 0.036, "wood")
        m.sphere(p + V(0, 1.46, 0), 0.06, "gold")
        for q in range(4):
            m.sphere(p + V(0.12 * math.cos(q * 1.57), 0.02, 0.12 * math.sin(q * 1.57)), 0.075, "stone")
    A, B = a + V(0, 1.38, 0), b + V(0, 1.38, 0)
    rope(m, A, B, 0.2, 0.012, "paper", 14)
    d = unit(b - a)
    F = np.stack([d, V(0, 1, 0), np.cross(d, V(0, 1, 0))], 1).astype(f32)
    for q in range(9):
        u = (q + 0.7) / 9.4
        w = A * (1 - u) + B * u - V(0, 0.2 * 4 * u * (1 - u) + 0.14, 0)
        m.box(w + V(0.03, 0, 0.03), (0.07, 0.125, 0.012), ("rose", "amber", "lime", "cyan", "violet")[q % 5], R=F @ rot(pitch=0.12 * math.sin(q * 2.1), yaw=0.25), r=0.004)
    return m


def sock():
    m = KModel()
    m.capsule((0, 0, 0), (0, 1.85, 0), 0.05, 0.04, "metal")
    m.box((0, 0.06, 0), (0.2, 0.06, 0.2), "stone", r=0.02)
    p, d = V(0.05, 1.78, 0), unit(V(1, 0.06, 0.55))
    m.torus(p + d * 0.06, 0.15, 0.022, "metal", axis=d)
    for q in range(6):
        n = p + d * 0.2 + V(0, -0.012 * q * q, 0)
        m.cyl(p, n, 0.15 - 0.014 * q, "rose" if q % 2 == 0 else "paper", r2=0.136 - 0.014 * q)
        p = n
    return m


def mooring():
    """Every island is tied to at least one of these."""
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.1, 0), 0.34, "stone", r2=0.3)
    m.cyl((0, 0.08, 0), (0, 0.52, 0), 0.15, "metal", r2=0.13)
    m.cyl((0, 0.5, 0), (0, 0.6, 0), 0.22, "metal", r2=0.19)
    m.torus((0, 0.3, 0), 0.17, 0.045, "wood")
    m.torus((0, 0.22, 0), 0.18, 0.045, "wood")
    m.torus((0, 0.38, 0), 0.165, 0.042, "wood")
    rope(m, (0.12, 0.3, 0.12), (0.95, 0.03, 0.62), 0.02, 0.042, "wood", 8)
    m.torus((-0.42, 0.03, 0.26), 0.2, 0.045, "wood")
    m.torus((-0.42, 0.1, 0.26), 0.17, 0.045, "wood")
    m.sphere((0, 0.63, 0), 0.05, "amber")
    return m


def bigpin():
    """An anchor the size of a house door, driven into the rock."""
    m = KModel()
    R = rot(roll=0.2, pitch=-0.14)
    P = lambda *o: V(0, 0.1, 0) + R @ V(*o)
    m.capsule(P(0, 0.1, 0), P(0, 1.65, 0), 0.115, 0.09, "metal")
    p = None
    for q in range(13):
        a = math.pi * (0.08 + 0.84 * q / 12)
        n = P(0, 0.6 - 0.62 * math.sin(a), 0.7 * math.cos(a))
        if p is not None:
            m.capsule(p, n, 0.1, None, "metal", k=0.01)
        p = n
    for z in (-1, 1):
        t = P(0, 0.55, 0.7 * z)
        m.capsule(t, P(0, 0.86, 0.6 * z), 0.1, 0.012, "rust", k=0.01)
        m.capsule(t, P(0, 0.58, 0.94 * z), 0.085, 0.016, "rust", k=0.01)
        m.sphere(P(0, 1.42, 0.5 * z), 0.1, "rust")
    m.capsule(P(0, 1.42, -0.5), P(0, 1.42, 0.5), 0.065, None, "wood")
    m.torus(P(0, 1.8, 0), 0.15, 0.045, "metal", axis=(1, 0, 0.2))
    g = rng(3)
    for q in range(12):
        a = q * TAU / 12
        m.ellipsoid((0.42 * math.cos(a) * g.uniform(0.8, 1.2), 0.05, 0.62 * math.sin(a)), (0.17, g.uniform(0.09, 0.2), 0.16), "stone")
    for q in range(7):
        z = -0.5 + q * 0.16
        m.sphere(P(0.09, 0.14 + 0.6 * abs(z) ** 1.7, z), 0.075, "moss", k=0.02)
    rope(m, P(0, 1.8, 0), (1.0, 0.05, -0.75), 0.12, 0.04, "wood", 10)
    return m


def cairn(seed=2):
    m = KModel()
    g = rng(seed)
    y = 0
    for q, r in enumerate((0.36, 0.3, 0.25, 0.2, 0.14, 0.09)):
        h = 0.07 + 0.035 * g.random()
        m.ellipsoid((g.uniform(-0.05, 0.05), y + h, g.uniform(-0.05, 0.05)), (r, h * 1.15, r * g.uniform(0.8, 0.98)), "stone" if q % 2 else "marble", R=rot(yaw=g.uniform(0, 3), roll=g.uniform(-0.09, 0.09)))
        y += h * 1.8
    m.capsule((0, y - 0.05, 0), (0.0, y + 0.42, 0), 0.014, None, "wood")
    m.box((0.12, y + 0.33, 0.05), (0.13, 0.075, 0.01), "rose", R=rot(yaw=-0.4), r=0.004)
    return m


def crag(seed=5, h=1.0):
    """Pale rock, cut into shelves by the wind."""
    m = KModel()
    g = rng(seed)
    for q in range(6):
        u = q / 5
        w = 0.62 * (1 - 0.6 * u) * (1.1 if q % 2 else 0.92)
        c = V(0.12 * u + g.uniform(-0.05, 0.05), 0.16 * h + u * 0.95 * h, g.uniform(-0.07, 0.07))
        m.box(c, (w, 0.11 * h, w * g.uniform(0.7, 0.9)), "marble" if q % 2 else "stone", R=rot(yaw=g.uniform(-0.5, 0.5), roll=g.uniform(-0.07, 0.07)), r=0.06)
    for q in range(8):
        a = q * 2.4
        m.ellipsoid((0.5 * math.cos(a), 0.05, 0.45 * math.sin(a)), (0.17, 0.1, 0.15), "stone")
    for q in range(9):
        a = q * 2.4
        m.ellipsoid((0.12 + 0.2 * math.cos(a) * (q / 9), 1.2 * h + 0.02, 0.17 * math.sin(a) * (q / 9)), (0.11, 0.05, 0.1), "moss")
    return m


def balloon(A="rose", B="paper"):
    """Moored for the night. The night was some time ago."""
    m = KModel()
    c = V(0, 3.05, 0)
    n = 16
    for q in range(n):
        a = q * TAU / n
        m.ellipsoid(c + V(0.42 * math.cos(a), 0, 0.42 * math.sin(a)), (0.62, 1.12, 0.62), A if q % 2 else B)
    m.cyl(c + V(0, -1.3, 0), c + V(0, -0.8, 0), 0.3, B, r2=0.66)
    m.torus(c + V(0, -1.3, 0), 0.3, 0.035, "gold")
    m.torus(c + V(0, -0.1, 0), 1.03, 0.035, "gold")
    m.sphere(c + V(0, 1.13, 0), 0.1, "gold")
    b = V(0, 0.42, 0)
    for q in range(4):
        a = q * TAU / 4 + TAU / 8
        d = V(math.cos(a), 0, math.sin(a))
        m.capsule(b + d * 0.4 + V(0, 0.3, 0), c + d * 0.3 + V(0, -1.3, 0), 0.016, None, "wood")
        rope(m, c + d * 1.0 + V(0, -0.35, 0), b + d * 0.42 + V(0, 0.32, 0), 0.0, 0.012, "wood", 4)
    m.box(b, (0.36, 0.3, 0.36), "wood", r=0.05)
    for y in (-0.16, 0.02, 0.2):
        for s in (-1, 1):
            m.box(b + V(0.365 * s, y, 0), (0.012, 0.035, 0.34), "straw", r=0.008)
            m.box(b + V(0, y, 0.365 * s), (0.34, 0.035, 0.012), "straw", r=0.008)
    m.box(b + V(0, 0.32, 0), (0.41, 0.045, 0.41), "bark", r=0.03)
    m.cyl(b + V(0, 0.36, 0), b + V(0, 0.95, 0), 0.05, "metal")
    m.cyl(b + V(0, 0.92, 0), b + V(0, 1.02, 0), 0.13, "gold", r2=0.09)
    m.ellipsoid(b + V(0, 1.16, 0), (0.07, 0.15, 0.07), "amber")
    for s in (-1, 1):
        m.ellipsoid(b + V(0.42, 0.08, 0.2 * s), (0.09, 0.14, 0.09), "sand")
        m.ellipsoid(b + V(0.2 * s, 0.08, 0.42), (0.09, 0.14, 0.09), "sand")
    rope(m, b + V(0.38, -0.1, 0.3), (0.98, 0.02, 0.7), 0.05, 0.022, "wood", 7)
    m.capsule((0.98, 0, 0.7), (0.96, 0.16, 0.68), 0.035, None, "metal")
    return m


def roundhouse(roof="roof2", glow="amber", prop=True):
    """A stone drum of a house with a rope over the roof, in case."""
    m = KModel()
    for q in range(6):
        m.cyl((0, 0.02 + q * 0.2, 0), (0, 0.2 + q * 0.2, 0), 1.03 - 0.02 * q, "marble" if q % 2 else "stone")
    m.cyl((0, 1.18, 0), (0, 1.27, 0), 1.08, "bark")
    y0, y1 = 1.24, 2.15
    n = 7
    for q in range(n):                                                    # shingle courses
        u, v = q / n, (q + 1) / n
        r0, r1 = 1.24 * (1 - u) ** 0.86 + 0.05, 1.24 * (1 - v) ** 0.86 + 0.02
        m.cyl((0, y0 + (y1 - y0) * u, 0), (0, y0 + (y1 - y0) * v + 0.03, 0), r0, roof, r2=r1)
    for q in range(4):                                                    # the rope, weighted with stones
        a = q * TAU / 4 + 0.4
        d = V(math.cos(a), 0, math.sin(a))
        p = V(0, y1 + 0.02, 0)
        for w in range(1, 8):
            u = w / 7
            k = V(0, y1 - (y1 - y0) * u + 0.05, 0) + d * (1.24 * u ** 0.86 + 0.05)
            m.capsule(p, k, 0.024, None, "straw")
            p = k
        m.capsule(p, p + V(0, -0.36, 0), 0.02, None, "straw")
        m.ellipsoid(p + V(0, -0.44, 0), (0.11, 0.13, 0.11), "stone_l")
    m.cyl((0.0, 0.0, 0.92), (0.0, 0.0, 0.92), 0.01, "bark")
    m.box((1.0, 0.42, 0.18), (0.06, 0.42, 0.24), "bark", R=rot(yaw=-0.17), r=0.1)
    m.box((1.03, 0.4, 0.18), (0.05, 0.37, 0.18), roof, R=rot(yaw=-0.17), r=0.09)
    m.sphere((1.08, 0.4, 0.06), 0.032, "gold")
    for a in (1.0, 1.65, -0.45):
        d = V(math.cos(a), 0, math.sin(a))
        w = d * 0.99 + V(0, 0.74, 0)
        m.torus(w, 0.17, 0.045, "bark", axis=d)
        m.cyl(w - d * 0.03, w + d * 0.035, 0.15, glow)
        for t in (V(0, 1, 0), np.cross(d, V(0, 1, 0))):
            m.capsule(w + d * 0.045 - t * 0.15, w + d * 0.045 + t * 0.15, 0.014, None, "bark")
    m.box((-0.5, 1.95, -0.42), (0.13, 0.5, 0.13), "stone", r=0.02)
    m.box((-0.5, 2.46, -0.42), (0.17, 0.04, 0.17), "stone_l", r=0.015)
    if prop:                                                              # and a little propeller, for luck
        h = V(0, y1 + 0.38, 0)
        m.capsule((0, y1 - 0.05, 0), h, 0.04, 0.03, "metal")
        d = unit(V(1, 0.05, 0.8))
        m.sphere(h + d * 0.06, 0.07, "gold")
        e1 = unit(np.cross(d, V(0, 1, 0)))
        e2 = np.cross(e1, d)
        for q in range(4):
            a = q * TAU / 4 + 0.35
            b = h + d * 0.08 + (e1 * math.cos(a) + e2 * math.sin(a)) * 0.24
            F = np.stack([e1 * math.cos(a) + e2 * math.sin(a), d, np.cross(e1 * math.cos(a) + e2 * math.sin(a), d)], 1).astype(f32)
            m.box(b, (0.2, 0.014, 0.065), "cloth" if q % 2 else "paper", R=F, r=0.01)
    m.box((1.2, 0.05, 0.22), (0.18, 0.05, 0.28), "stone_l", r=0.02)
    return m


def skyhulk():
    """What a corsair ship looks like after an argument with an island."""
    m = KModel()
    R = rot(roll=0.34, pitch=0.1)
    P = lambda *o: V(0, 0.22, 0) + R @ V(*o)
    for q in range(11):                                                   # ribs and planks of the hull
        x = -1.3 + 0.26 * q
        w = 0.62 * math.sqrt(max(0.03, 1 - (abs(x + 0.15) / 1.55) ** 2.4))
        pr = None
        for t in range(11):
            a = math.pi * (0.02 + 0.96 * t / 10)
            n = P(x, 0.5 - 0.62 * math.sin(a) * (0.6 + w * 0.6), w * math.cos(a))
            if pr is not None:
                m.capsule(pr, n, 0.05, None, "bark")
            pr = n
        if q < 10 and q not in (6, 7):
            for t in range(0, 11):
                a = math.pi * (0.04 + 0.92 * t / 10)
                if (q * 7 + t * 5) % 11 == 0:
                    continue
                n = P(x + 0.13, 0.5 - 0.62 * math.sin(a) * (0.6 + w * 0.6), w * math.cos(a) * 0.98)
                m.box(n, (0.14, 0.055, 0.055), "wood" if (t + q) % 3 else "plank", R=R @ rot(roll=-(a - math.pi / 2)), r=0.012)
    m.box(P(-0.75, 0.52, 0), (0.55, 0.03, 0.46), "wood", R=R, r=0.01)
    m.box(P(-1.1, 0.75, 0), (0.26, 0.24, 0.4), "roof2", R=R, r=0.02)
    for z in (-0.18, 0.18):
        m.box(P(-0.83, 0.77, z), (0.02, 0.1, 0.09), "amber", R=R, r=0.01)
    a, b = P(0.12, 0.1, 0), P(0.34, 1.75, -0.12)
    m.capsule(a, b, 0.07, 0.05, "wood")
    m.capsule(P(0.24, 1.3, -0.75), P(0.3, 1.42, 0.62), 0.04, None, "wood")
    g = rng(6)
    for q in range(7):                                                    # rags of a red sail
        z = -0.62 + 0.18 * q
        t = P(0.26, 1.33 + 0.012 * q, z)
        m.box(t - V(-0.05, 0.22 + 0.13 * g.random(), 0), (0.014, 0.2 + 0.1 * g.random(), 0.1), "cloth" if q % 3 else "rose", R=R @ rot(pitch=0.1 * math.sin(q)), r=0.008)
    m.capsule(P(1.25, 0.42, 0), P(1.85, 0.72, 0.02), 0.06, 0.03, "wood")
    c = P(-1.55, 0.45, 0)
    d = R @ V(1, 0, 0)
    m.sphere(c, 0.11, "brass")
    for q in range(3):                                                    # its one good propeller
        a = q * TAU / 3 + 0.3
        u = R @ V(0, math.cos(a), math.sin(a))
        F = np.stack([u, d, np.cross(u, d)], 1).astype(f32)
        m.box(c + u * 0.34, (0.28, 0.02, 0.09), "brass", R=F, r=0.03)
    for q in range(10):
        a = q * 2.4
        m.ellipsoid((1.2 * math.cos(a) * 0.8, 0.04, 0.62 * math.sin(a)), (0.2, 0.1, 0.17), "stone")
    return m


def turbine(i=0, rotor=True, tower=True):
    """White wings on a white stem. The Isles were tidy, once."""
    m = KModel()
    hub = V(0.22, 3.35, 0.22)
    if tower:
        m.cyl((0, 0, 0), (0, 0.16, 0), 0.4, "stone", r2=0.36)
        m.cyl((0, 0.12, 0), (0, 3.3, 0), 0.17, "snow", r2=0.085)
        m.torus((0, 0.7, 0), 0.165, 0.02, "cyan")
        m.torus((0, 1.9, 0), 0.128, 0.018, "cyan")
        m.box((0.04, 3.35, 0.04), (0.24, 0.11, 0.1), "snow", R=rot(yaw=-math.pi / 4), r=0.05)
        m.box((0.16, 0.36, 0.0), (0.04, 0.2, 0.1), "metal", r=0.02)
    if rotor:
        d = unit(V(1, 0, 1))
        e1, e2 = unit(np.cross(d, V(0, 1, 0))), V(0, 1, 0)
        m.sphere(hub, 0.1, "metal")
        m.capsule(hub, hub + d * 0.12, 0.08, 0.02, "metal")
        for q in range(3):
            a = q * TAU / 3 + i * TAU / 24
            u = e1 * math.cos(a) + e2 * math.sin(a)
            p = hub + d * 0.05
            for w in range(6):
                n = hub + d * 0.05 + u * (0.22 * (w + 1))
                m.capsule(p, n, 0.066 - 0.008 * w, 0.058 - 0.008 * w, "snow" if w != 4 else "rose", k=0.01)
                p = n
    return m


def wing(i):
    """The kite that carries you: a delta of cloth, a bar to hold on to and a tail with bows."""
    m = KModel()
    R = rot(yaw=-i * TAU / 8 + math.pi / 4)
    P = lambda *o: V(0, 1.0, 0) + R @ V(*o)
    nose, keel = P(0.62, 0.06, 0), P(-0.62, 0.02, 0)
    for s in (-1, 1):
        tip = P(-0.42, 0.16, 1.05 * s)
        n = 13
        for q in range(n):                                                # strips of sail from the leading edge back
            u = (q + 0.5) / n
            a = nose * (1 - u) + tip * u
            b = P(-0.62 + 0.24 * math.sin(u * math.pi) - 0.02 * u, 0.02 + 0.13 * u, 1.0 * u * s)
            m.capsule(a, b, 0.045, 0.04, ("rose", "rose", "paper", "amber", "amber", "paper", "rose")[q // 2], k=0.0)
        m.capsule(nose, tip, 0.032, 0.026, "wood")
        m.capsule(P(-0.05, -0.4, 0.2 * s), P(0.1, 0.08, 0.42 * s), 0.013, None, "paper")
        m.capsule(P(-0.05, -0.4, 0.2 * s), P(-0.4, 0.05, 0.3 * s), 0.013, None, "paper")
    m.capsule(nose, keel, 0.03, None, "wood")
    m.capsule(P(-0.05, -0.4, -0.24), P(-0.05, -0.4, 0.24), 0.03, None, "wood")
    m.sphere(nose, 0.055, "gold")
    p = keel
    for q in range(5):
        n_ = P(-0.78 - 0.17 * q, -0.02 - 0.05 * q, 0.07 * math.sin(q * 1.6))
        m.capsule(p, n_, 0.013, None, "paper")
        if q % 2:
            for s in (-1, 1):
                m.capsule(n_, n_ + R @ V(0, 0.02, 0.1 * s), 0.016, 0.045, "cyan")
        p = n_
    return m


def cumulus(seed, wide=1.0, tall=1.0):
    """A cloud from above: a crowd of round shoulders on a flat base."""
    m = KModel()
    g = rng(seed)
    n = int(26 * wide)
    for q in range(n):
        a, u = q * 2.39996 + g.uniform(-0.3, 0.3), math.sqrt((q + 0.5) / n)
        x, z = 1.75 * wide * u * math.cos(a), 1.75 * wide * u * math.sin(a)
        x, z = x * 1.0 + 0.45 * z * math.sin(seed), z
        r = (0.62 - 0.3 * u) * g.uniform(0.8, 1.15)
        m.ellipsoid((x, 0.1 + 0.62 * tall * (1 - u) ** 0.8 * g.uniform(0.6, 1.1), z), (r * 1.12, r * 0.82, r * 1.12), "cloud", k=0.1)
    for q in range(int(40 * wide)):                                       # smaller curls that catch the light
        a, u = q * 2.39996 + 1, math.sqrt((q + 0.5) / (40 * wide))
        r = g.uniform(0.14, 0.27)
        x, z = 1.7 * wide * u * math.cos(a), 1.7 * wide * u * math.sin(a)
        x += 0.45 * z * math.sin(seed)
        m.ellipsoid((x, 0.42 + 0.72 * tall * (1 - u) ** 0.8, z), (r, r * 0.85, r), "cloud", k=0.05)
    return m


def f_feather():
    m = KModel()
    for a, x, z in ((0.4, -0.3, 0.1), (2.2, 0.25, -0.2)):
        d = V(math.cos(a), 0, math.sin(a))
        s = np.cross(d, V(0, 1, 0))
        p = V(x, 0.015, z)
        m.capsule(p - d * 0.22, p + d * 0.3, 0.012, None, "paper")
        for q in range(9):
            w = p + d * (-0.1 + 0.045 * q)
            L_ = 0.1 * math.sin(math.pi * (q + 1) / 11)
            for t in (-1, 1):
                m.capsule(w, w + s * L_ * t + d * 0.05, 0.02, 0.01, "paper" if q % 3 else "cyan")
    return m


def f_rope():
    m = KModel()
    p = None
    for q in range(44):
        a = q * 0.36
        r = 0.06 + 0.0115 * q
        n = V(r * math.cos(a), 0.02, r * math.sin(a))
        if p is not None:
            m.capsule(p, n, 0.026, None, "wood" if q % 2 else "straw")
        p = n
    m.capsule(p, p + V(0.3, 0, 0.1), 0.026, None, "wood")
    return m


def f_gust():
    """A wind pad: four carved arrows chasing each other round a hole with nothing under it."""
    m = KModel()
    m.torus((0, 0.02, 0), 0.8, 0.075, "marble")
    m.torus((0, 0.02, 0), 0.38, 0.05, "gold")
    for q in range(16):
        a = q * TAU / 16
        m.box((0.8 * math.cos(a), 0.05, 0.8 * math.sin(a)), (0.09, 0.035, 0.02), "stone", R=rot(yaw=-a), r=0.008)
    for q in range(4):
        p = None
        for w in range(9):
            a = q * TAU / 4 + w * 0.13
            n = V((0.68 - 0.02 * w) * math.cos(a), 0.03, (0.68 - 0.02 * w) * math.sin(a))
            if p is not None:
                m.capsule(p, n, 0.03 + 0.006 * w, None, "cyan")
            p = n
        d = unit(V(-math.sin(a), 0, math.cos(a)))
        s_ = np.cross(d, V(0, 1, 0))
        for t in (-1, 1):
            m.capsule(p + d * 0.12, p - d * 0.06 + s_ * 0.13 * t, 0.035, 0.03, "cyan")
    return m


L = lambda f, *a: (lambda: f(*a))
ISLES = {
    "is_tree": (L(bent, 1), 170, 170, 34), "is_tree2": (L(bent, 8, 0.8), 150, 150, 30), "is_kite": (L(kitepole, 0), 130, 190, 30), "is_kite2": (L(kitepole, 1), 130, 190, 30), "is_kite3": (L(kitepole, 2), 130, 190, 30),
    "is_flags": (flags, 170, 130, 46), "is_sock": (sock, 120, 120, 24), "is_post": (mooring, 120, 80, 42), "is_pin": (bigpin, 170, 150, 50), "is_cairn": (cairn, 60, 90, 22), "is_crag": (crag, 110, 110, 34), "is_crag2": (L(crag, 11, 1.5), 116, 136, 34),
    "is_balloon": (balloon, 190, 260, 50), "is_balloon2": (L(balloon, "cyan", "paper"), 190, 260, 50), "is_house": (roundhouse, 200, 190, 68), "is_house2": (L(roundhouse, "slate", "amber", False), 200, 190, 68), "is_hulk": (skyhulk, 250, 190, 70),
    "cl_a": (L(cumulus, 1), 330, 220, 100), "cl_b": (L(cumulus, 2, 0.75, 1.3), 280, 200, 84), "cl_c": (L(cumulus, 3, 1.25, 0.8), 380, 240, 112), "cl_d": (L(cumulus, 4, 0.5, 1.1), 200, 150, 60), "cl_e": (L(cumulus, 5, 0.9, 1.5), 320, 220, 96), "cl_f": (L(cumulus, 6, 0.4, 0.8), 180, 130, 54),
    **{f"is_wing{i}": (L(wing, i), 190, 130, 40) for i in range(8)},
    "is_mill": (L(turbine, 0, False, True), 200, 250, 30), **{f"is_vane{i}": (L(turbine, i, True, False), 200, 250, 30) for i in range(8)},
}
FLAT5 = {"f_feather": (f_feather, 110, 64, 32), "f_rope": (f_rope, 110, 64, 32), "f_gust": (f_gust, 128, 76, 38)}
base.P.update(ISLES)
base.P.update(FLAT5)
base.FLATS.update(FLAT5)

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main(a[1:] or [*ISLES, *FLAT5] if a[:1] == ["sheet"] else a)
