"""Hats that do something: the work of Ottoline Crake. The part that moves by itself is drawn by the client (client/js/livehats.js), on top of these."""
import math
import numpy as np
from kit import rot

LIVE = "cloud tub camp bowl hive gramo jack jackx mill millb millc globe volc orr nest nestx pop tree treeb treec treed kettle kettlex boo boox brol brolx ufo felt".split()


def band(m, mat="wood", y=0.1, r=0.236):
    m.torus((-0.02, y, 0), r, 0.018, mat, axis=(0.03, 1, 0))


def live(m, n):
    if n == "cloud":
        for x, y, z, r in ((0.0, 0.45, 0.0, 0.15), (0.02, 0.41, 0.17, 0.115), (-0.02, 0.4, -0.18, 0.12), (0.12, 0.4, 0.06, 0.1), (-0.14, 0.41, 0.05, 0.11), (0.09, 0.39, -0.1, 0.09), (0.03, 0.49, -0.07, 0.1)):
            m.sphere((x, y, z), r, "storm", k=0.05)
        m.ellipsoid((0, 0.355, 0), (0.17, 0.035, 0.25), "navy", k=0.04)
    elif n == "tub":
        m.ellipsoid((-0.01, 0.27, 0), (0.21, 0.12, 0.29), "white")
        m.torus((-0.01, 0.315, 0), 0.21, 0.028, "gold", axis=(0, 1, 0))
        for x, z, r in ((0.05, 0.1, 0.08), (-0.08, 0.04, 0.09), (0.02, -0.08, 0.085), (-0.05, -0.17, 0.07), (0.1, 0.0, 0.065), (-0.04, 0.17, 0.07)):
            m.sphere((x, 0.345, z), r, "foam", k=0.02)
        for x in (-1, 1):
            for z in (-1, 1):
                m.sphere((0.1 * x, 0.165, 0.15 * z), 0.034, "gold")
        m.ellipsoid((0.03, 0.43, -0.02), (0.062, 0.05, 0.05), "amber")
        m.sphere((0.07, 0.495, -0.02), 0.042, "amber")
        m.capsule((0.1, 0.49, -0.02), (0.135, 0.488, -0.02), 0.018, 0.01, "fire")
        for s in (-1, 1):
            m.sphere((0.098, 0.507, -0.02 + 0.02 * s), 0.009, "dark")
        m.capsule((-0.17, 0.3, 0.0), (-0.17, 0.43, 0), 0.018, 0.018, "gold")
        m.capsule((-0.17, 0.43, 0), (-0.1, 0.44, 0), 0.018, 0.02, "gold")
    elif n == "camp":
        m.ellipsoid((-0.02, 0.17, 0), (0.24, 0.065, 0.24), "moss")
        for i in range(9):
            a = i / 9 * 2 * math.pi
            m.ellipsoid((-0.02 + 0.175 * math.cos(a), 0.225, 0.175 * math.sin(a)), (0.046, 0.04, 0.05), "steel" if i % 2 else "storm")
        for i in range(4):
            a = i / 4 * 2 * math.pi + 0.4
            m.capsule((-0.02 + 0.13 * math.cos(a), 0.23, 0.13 * math.sin(a)), (-0.02 - 0.02 * math.cos(a), 0.35, -0.02 * math.sin(a)), 0.026, 0.02, "wood")
        m.sphere((-0.02, 0.25, 0), 0.07, "fire")
        m.capsule((0.05, 0.21, 0.2), (0.0, 0.47, 0.09), 0.01, 0.008, "wood")
        m.ellipsoid((0.0, 0.47, 0.085), (0.03, 0.034, 0.03), "white")
    elif n == "bowl":
        m.ellipsoid((-0.01, 0.33, 0), (0.215, 0.185, 0.215), "water")
        m.torus((-0.01, 0.485, 0), 0.128, 0.022, "white", axis=(0, 1, 0))
        m.ellipsoid((-0.01, 0.215, 0), (0.15, 0.05, 0.15), "gold", k=0.01)
        m.capsule((-0.05, 0.22, 0.13), (-0.07, 0.36, 0.17), 0.016, 0.01, "lime")
        m.capsule((-0.09, 0.22, 0.1), (-0.12, 0.33, 0.12), 0.014, 0.01, "lime")
    elif n == "hive":
        for i, (y, r) in enumerate(((0.17, 0.215), (0.235, 0.21), (0.3, 0.185), (0.36, 0.145), (0.41, 0.095))):
            m.torus((-0.02, y, 0), r * 0.72, r * 0.3 + 0.012, "straw" if i % 2 else "amber", axis=(0, 1, 0))
            m.ellipsoid((-0.02, y, 0), (r * 0.8, 0.05, r * 0.8), "straw")
        m.sphere((-0.02, 0.45, 0), 0.036, "straw")
        m.ellipsoid((0.165, 0.225, 0), (0.05, 0.05, 0.052), "dark")
        m.box((0.2, 0.165, 0), (0.06, 0.012, 0.075), "wood", r=0.008)
        for p in ((0.12, 0.345, 0.1), (0.02, 0.4, -0.12)):
            m.ellipsoid(p, (0.028, 0.02, 0.02), "gold")
            m.sphere((p[0] + 0.008, p[1], p[2]), 0.0215, "dark")
    elif n == "gramo":
        m.box((-0.02, 0.2, 0), (0.18, 0.065, 0.18), "wood", r=0.02)
        m.box((-0.02, 0.145, 0), (0.2, 0.016, 0.2), "gold", r=0.01)
        m.cyl((-0.02, 0.265, 0), (-0.02, 0.285, 0), 0.15, "dark")
        m.cyl((-0.02, 0.285, 0), (-0.02, 0.292, 0), 0.05, "rose")
        m.capsule((-0.16, 0.25, -0.12), (-0.16, 0.42, -0.1), 0.02, 0.022, "gold")
        for i in range(6):
            a, b = i / 6, (i + 1) / 6
            P = lambda t: (-0.16 + 0.34 * t, 0.42 + 0.06 * math.sin(t * 2.6), -0.1 + 0.12 * t)
            m.capsule(P(a), P(b), 0.022 + 0.085 * a ** 2, 0.022 + 0.085 * b ** 2, "gold", k=0.01)
        m.cyl((0.15, 0.448, 0.01), (0.235, 0.47, 0.035), 0.1, "gold", r2=0.175)
        m.cyl((0.225, 0.468, 0.033), (0.242, 0.473, 0.038), 0.15, "rose", r2=0.155)
        m.sphere((0.2, 0.46, 0.028), 0.045, "dark")
        m.capsule((-0.02, 0.21, 0.19), (-0.02, 0.21, 0.26), 0.014, 0.014, "steel")
        m.capsule((-0.02, 0.21, 0.26), (0.03, 0.25, 0.26), 0.014, 0.018, "steel")
    elif n in ("jack", "jackx"):
        m.box((-0.02, 0.255, 0), (0.165, 0.125, 0.165), "rose", r=0.02)
        for s in (-1, 1):
            m.box((-0.02, 0.255 + 0.118 * s, 0), (0.175, 0.018, 0.175), "gold", r=0.01)
        for a in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            m.sphere((-0.02 + 0.15 * a[0], 0.255, 0.15 * a[1]), 0.062, "amber")
        m.capsule((-0.02, 0.25, 0.18), (-0.02, 0.25, 0.23), 0.013, 0.013, "steel")
        m.capsule((-0.02, 0.25, 0.23), (-0.02, 0.31, 0.24), 0.013, 0.022, "steel")
        if n == "jack":
            m.box((-0.02, 0.4, 0), (0.17, 0.02, 0.17), "cyan", r=0.01)
            m.sphere((-0.02, 0.43, 0), 0.03, "gold")
        else:
            m.box((-0.2, 0.52, 0), (0.02, 0.165, 0.17), "cyan", r=0.01, R=rot(pitch=0.35))
            for i in range(5):
                m.torus((-0.02 + 0.008 * i, 0.4 + i * 0.04, 0), 0.055, 0.015, "steel", axis=(0.1, 1, 0.1 * (-1) ** i))
            m.sphere((0.02, 0.64, 0), 0.085, "skin")
            m.ellipsoid((0.02, 0.6, 0), (0.12, 0.025, 0.12), "lime", k=0.01)
            for s in (-1, 1):
                m.capsule((0.0, 0.7, 0.03 * s), (-0.04, 0.73, 0.15 * s), 0.05, 0.02, "violet" if s > 0 else "rose", k=0.02)
                m.sphere((-0.04, 0.71, 0.17 * s), 0.026, "gold")
                m.sphere((0.095, 0.66, 0.032 * s), 0.014, "dark")
            m.sphere((0.108, 0.63, 0), 0.022, "rose")
    elif n.startswith("mill"):
        a0 = "abc".index((n + "a")[4]) * math.pi / 6
        m.ellipsoid((-0.03, 0.17, 0), (0.24, 0.07, 0.24), "lime")
        m.cyl((-0.04, 0.18, 0), (-0.04, 0.42, 0), 0.13, "white", r2=0.09)
        m.cyl((-0.04, 0.42, 0), (-0.04, 0.53, 0), 0.115, "rose", r2=0.02)
        m.box((0.075, 0.24, 0), (0.02, 0.055, 0.035), "wood", r=0.01)
        m.box((0.065, 0.36, 0), (0.02, 0.024, 0.024), "navy", r=0.006)
        m.capsule((0.0, 0.43, 0), (0.115, 0.43, 0), 0.02, 0.026, "wood")
        for i in range(4):
            a = a0 + i * math.pi / 2
            d = np.array([0, math.cos(a), math.sin(a)])
            e = np.array([0, -math.sin(a), math.cos(a)])
            c = np.array([0.115, 0.43, 0])
            m.capsule(c, c + d * 0.25, 0.012, 0.01, "wood")
            for q in (0.09, 0.14, 0.19, 0.235):
                m.capsule(c + d * q + e * 0.006, c + d * q + e * 0.07, 0.022, 0.022, "straw")
    elif n == "globe":
        m.cyl((-0.02, 0.14, 0), (-0.02, 0.22, 0), 0.2, "wood", r2=0.17)
        m.torus((-0.02, 0.215, 0), 0.17, 0.016, "gold", axis=(0, 1, 0))
        m.sphere((-0.02, 0.36, 0), 0.19, "water")
        m.ellipsoid((0.08, 0.285, 0), (0.11, 0.035, 0.12), "white")
        m.box((0.125, 0.345, 0.025), (0.055, 0.05, 0.05), "amber", r=0.008)
        for s in (-1, 1):
            m.box((0.13, 0.41, 0.025 + 0.03 * s), (0.06, 0.012, 0.045), "rose", r=0.006, R=rot(roll=-0.7 * s))
        m.cyl((0.1, 0.3, -0.085), (0.1, 0.43, -0.085), 0.05, "moss", r2=0.004)
        m.ellipsoid((-0.02, 0.535, 0), (0.06, 0.02, 0.06), "foam")
    elif n == "volc":
        m.ellipsoid((-0.02, 0.17, 0), (0.25, 0.06, 0.25), "moss")
        m.cyl((-0.02, 0.18, 0), (-0.02, 0.56, 0), 0.22, "rock", r2=0.075, k=0.03)
        for a, l in ((0.35, 0.21), (1.9, 0.13), (3.2, 0.24), (4.4, 0.17), (5.4, 0.1)):
            f = lambda t: (-0.02 + (0.078 + t * 0.38) * math.cos(a + 0.35 * math.sin(t * 26)), 0.56 - t, (0.078 + t * 0.38) * math.sin(a + 0.35 * math.sin(t * 26)))
            for i in range(5):
                m.capsule(f(i / 5 * l), f((i + 1) / 5 * l), 0.021 - i * 0.002, 0.019 - i * 0.002, "fire" if i else "amber")
        m.torus((-0.02, 0.56, 0), 0.066, 0.024, "rock", axis=(0, 1, 0))
        m.ellipsoid((-0.02, 0.568, 0), (0.055, 0.02, 0.055), "amber")
    elif n == "orr":
        band(m, "gold", 0.13, 0.225)
        for a in (0.5, 2.6, 4.7):
            m.capsule((-0.02 + 0.2 * math.cos(a), 0.14, 0.2 * math.sin(a)), (-0.02, 0.34, 0), 0.016, 0.018, "gold")
        m.capsule((-0.02, 0.33, 0), (-0.02, 0.45, 0), 0.02, 0.016, "gold")
        m.sphere((-0.02, 0.51, 0), 0.088, "amber")
        for i in range(8):
            a = i / 8 * 2 * math.pi
            m.capsule((-0.02 + 0.07 * math.cos(a), 0.51, 0.07 * math.sin(a)), (-0.02 + 0.13 * math.cos(a), 0.51, 0.13 * math.sin(a)), 0.02, 0.006, "gold")
    elif n in ("nest", "nestx"):
        m.cyl((-0.02, 0.15, 0), (-0.02, 0.29, 0), 0.18, "wood", r2=0.22)
        for y, r in ((0.17, 0.195), (0.28, 0.224)):
            m.torus((-0.02, y, 0), r, 0.018, "gold", axis=(0, 1, 0))
        m.cyl((-0.02, 0.292, 0), (-0.02, 0.296, 0), 0.2, "dark")
        m.capsule((-0.1, 0.27, 0), (-0.1, 0.7, 0), 0.018, 0.013, "wood")
        m.box((-0.18, 0.62, 0), (0.075, 0.05, 0.008), "dark", r=0.006)
        m.sphere((-0.18, 0.625, 0), 0.026, "white")
        up = 0.05 if n == "nestx" else 0
        m.ellipsoid((0.05, 0.37 + up, 0.0), (0.095, 0.075, 0.07), "navy")
        m.sphere((0.13, 0.455 + up, 0), 0.06, "navy", k=0.02)
        m.capsule((0.17, 0.45 + up, 0), (0.24, 0.44 + up, 0), 0.026, 0.008, "gold")
        for s in (-1, 1):
            m.sphere((0.165, 0.475 + up, 0.035 * s), 0.018, "white")
            m.sphere((0.18, 0.476 + up, 0.038 * s), 0.009, "dark")
            if n == "nestx":
                m.capsule((0.04, 0.42 + up, 0.06 * s), (0.0, 0.52 + up, 0.24 * s), 0.05, 0.022, "navy", k=0.01)
            else:
                m.ellipsoid((0.03, 0.375, 0.065 * s), (0.09, 0.05, 0.022), "dark")
        m.capsule((-0.02, 0.36 + up, 0), (-0.1, 0.34 + up, 0), 0.035, 0.02, "dark")
    elif n == "pop":
        for i in range(12):
            a = i / 12 * 2 * math.pi
            c, s = math.cos(a), math.sin(a)
            m.capsule((-0.02 + 0.135 * c, 0.15, 0.135 * s), (-0.02 + 0.185 * c, 0.36, 0.185 * s), 0.038, 0.05, "rose" if i % 2 else "white")
        m.cyl((-0.02, 0.15, 0), (-0.02, 0.34, 0), 0.13, "white", r2=0.17)
        rnd = np.random.default_rng(4)
        for i in range(34):
            a, r = rnd.uniform(0, 6.28), rnd.uniform(0, 0.2) ** 0.9
            m.sphere((-0.02 + r * math.cos(a), 0.45 - r * 0.42 + rnd.uniform(-0.015, 0.02), r * math.sin(a)), 0.044, "foam" if i % 4 else "straw", k=0.004)
    elif n.startswith("tree"):
        leaf = dict(a="pink", b="lime", c="fire", d="foam")[(n + "a")[4]]
        m.cyl((-0.02, 0.200, 0), (-0.02, 0.310, 0), 0.14, "rose", r2=0.19)
        m.torus((-0.02, 0.310, 0), 0.185, 0.022, "rose", axis=(0, 1, 0))
        m.cyl((-0.02, 0.312, 0), (-0.02, 0.320, 0), 0.17, "foam" if n[4:] == "d" else "wood")
        m.capsule((-0.02, 0.310, 0), (-0.04, 0.490, 0.02), 0.042, 0.03, "wood")
        for p in ((0.06, 0.590, 0.12), (-0.12, 0.610, -0.08), (0.05, 0.620, -0.13), (-0.1, 0.590, 0.14), (0.0, 0.690, 0.0)):
            m.capsule((-0.04, 0.470, 0.02), p, 0.024, 0.012, "wood")
            if n[4:] == "d":
                m.capsule((p[0], p[1] + 0.012, p[2]), (p[0] * 0.5 - 0.02, 0.545, p[2] * 0.5), 0.02, 0.012, "foam")
        if n[4:] != "d":
            for x, y, z, r in ((0.05, 0.610, 0.11, 0.1), (-0.12, 0.620, -0.08, 0.105), (0.05, 0.630, -0.12, 0.095), (-0.1, 0.620, 0.13, 0.09), (-0.02, 0.700, 0.0, 0.12), (0.1, 0.630, 0.0, 0.08)):
                m.sphere((x, y, z), r, leaf, k=0.015)
            if n[4:] == "b":
                for p in ((0.13, 0.590, 0.1), (0.14, 0.670, -0.05), (-0.03, 0.620, 0.21), (-0.05, 0.630, -0.2)):
                    m.sphere(p, 0.026, "rose")
    elif n in ("kettle", "kettlex"):
        x = n == "kettlex"
        R = rot(pitch=-0.55) if x else np.eye(3)
        o = np.array([-0.02, 0.3, 0])
        P = lambda *p: o + R @ np.array(p, float)
        m.ellipsoid(P(0, 0, 0), (0.18, 0.145, 0.18), "cyan", R=R)
        m.torus(P(0, 0.0, 0), 0.182, 0.012, "white", axis=R @ np.array([0, 1.0, 0]))
        m.ellipsoid(P(0, 0.13, 0), (0.09, 0.03, 0.09), "white", R=R)
        m.sphere(P(0, 0.175, 0), 0.028, "gold")
        m.capsule(P(0.14, -0.02, 0), P(0.24, 0.07, 0), 0.045, 0.03, "cyan", k=0.02)
        m.capsule(P(0.24, 0.07, 0), P(0.28, 0.11, 0), 0.028, 0.026, "gold")
        for i in range(6):
            a, b = -1.2 + i * 0.4, -0.8 + i * 0.4
            m.capsule(P(-0.17 - 0.1 * math.cos(a), 0.1 * math.sin(a), 0), P(-0.17 - 0.1 * math.cos(b), 0.1 * math.sin(b), 0), 0.02, 0.02, "gold")
        for a in (0.7, -0.7):
            m.sphere(P(0.135 * math.cos(a), 0.035, 0.135 * math.sin(a)), 0.05, "rose")
    elif n in ("boo", "boox"):
        if n == "boo":
            m.ellipsoid((-0.03, 0.36, 0), (0.14, 0.17, 0.15), "ghost")
            m.cyl((-0.03, 0.16, 0), (-0.03, 0.36, 0), 0.185, "ghost", r2=0.14, k=0.03)
            for i in range(7):
                a = i / 7 * 2 * math.pi
                m.sphere((-0.03 + 0.16 * math.cos(a), 0.165, 0.16 * math.sin(a)), 0.05, "ghost", k=0.02)
            for s in (-1, 1):
                m.ellipsoid((0.1, 0.39, 0.055 * s), (0.02, 0.034, 0.024), "dark")
                m.capsule((0.08, 0.3, 0.13 * s), (0.19, 0.27, 0.14 * s), 0.036, 0.026, "ghost", k=0.02)
                m.sphere((0.095, 0.335, 0.088 * s), 0.018, "pink")
            m.ellipsoid((0.112, 0.33, 0), (0.014, 0.016, 0.02), "dark")
        else:
            m.ellipsoid((-0.07, 0.25, 0), (0.15, 0.115, 0.15), "ghost")
            for s in (-1, 1):
                m.ellipsoid((0.045, 0.312, 0.052 * s), (0.02, 0.026, 0.022), "dark")
                m.ellipsoid((0.1, 0.235, 0.12 * s), (0.04, 0.032, 0.036), "ghost")
    elif n in ("brol", "brolx"):
        band(m, "dark", 0.12, 0.232)
        m.ellipsoid((-0.02, 0.18, 0), (0.18, 0.07, 0.18), "dark")
        m.capsule((-0.02, 0.2, 0), (-0.02, 0.66 if n == "brolx" else 0.5, 0), 0.014, 0.014, "wood")
        if n == "brolx":
            for i in range(8):
                a, b = i / 8 * 2 * math.pi, (i + 1) / 8 * 2 * math.pi
                c = "rose" if i % 2 else "white"
                for t in range(4):
                    q = a + (b - a) * (t + 0.5) / 4
                    for u in range(5):
                        r0, r1 = u / 5, (u + 1) / 5
                        f = lambda r: (-0.02 + 0.37 * r * math.cos(q), 0.65 - 0.17 * r ** 2, 0.37 * r * math.sin(q))
                        m.capsule(f(r0), f(r1), 0.024, 0.03, c)
            m.sphere((-0.02, 0.69, 0), 0.02, "gold")
        else:
            for i in range(8):
                a = i / 8 * 2 * math.pi
                m.capsule((-0.02 + 0.06 * math.cos(a), 0.27, 0.06 * math.sin(a)), (-0.02, 0.53, 0), 0.034, 0.012, "rose" if i % 2 else "white")
            m.sphere((-0.02, 0.56, 0), 0.02, "gold")
    elif n == "ufo":
        m.ellipsoid((0, 0.44, 0), (0.31, 0.062, 0.31), "storm")
        m.torus((0, 0.438, 0), 0.285, 0.022, "violet", axis=(0, 1, 0))
        m.ellipsoid((0, 0.48, 0), (0.17, 0.075, 0.17), "cyan")
        m.torus((0, 0.545, 0), 0.075, 0.018, "storm", axis=(0, 1, 0))
        m.ellipsoid((0.01, 0.615, 0), (0.072, 0.08, 0.085), "lime")
        for s in (-1, 1):
            m.ellipsoid((0.072, 0.625, 0.036 * s), (0.018, 0.03, 0.024), "dark")
            m.capsule((0, 0.68, 0.03 * s), (-0.01, 0.75, 0.06 * s), 0.01, 0.01, "lime")
            m.sphere((-0.01, 0.76, 0.062 * s), 0.02, "amber")
        for i in range(10):
            a = i / 10 * 2 * math.pi
            m.sphere((0.292 * math.cos(a), 0.425, 0.292 * math.sin(a)), 0.028, "amber" if i % 2 else "rose")
        m.ellipsoid((0, 0.385, 0), (0.12, 0.03, 0.12), "dark")
    elif n == "felt":  # it does nothing
        m.ellipsoid((-0.02, 0.135, 0), (0.33, 0.028, 0.31), "storm", R=rot(pitch=0.07))
        m.ellipsoid((-0.03, 0.2, 0), (0.228, 0.17, 0.215), "storm", k=0.03)
        m.ellipsoid((0.01, 0.37, 0), (0.12, 0.03, 0.05), "navy", k=0.05)
        m.torus((-0.025, 0.165, 0), 0.226, 0.026, "wood", axis=(0.05, 1, 0))
        m.capsule((-0.05, 0.17, 0.225), (-0.13, 0.4, 0.27), 0.03, 0.008, "amber")
        m.capsule((-0.03, 0.16, 0.23), (-0.11, 0.33, 0.25), 0.01, 0.006, "wood")
