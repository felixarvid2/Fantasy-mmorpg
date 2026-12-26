"""Icons for the skills of the later forms, put together from glyphs: "sword.gold.amber star.amber@.5,.5*.4^.3" reads
a gold sword, and a small star up and to the right (y, z), at 0.4 of its size, turned by 0.3. icons.py adds them to its sheet."""
import dataclasses
import re

import icons as I
from kit import *

P, V3 = I.P, lambda *a: np.array(a, f32)
TAU = 2 * math.pi


# ---- a few more things to draw
def card(m, a="white", b="rose"):
    m.box((0, 0, 0), (0.05, 0.72, 0.48), a, r=0.05)
    m.box((0.05, 0, 0), (0.03, 0.3, 0.05), b, R=I.roll(0.785), r=0.02)
    m.box((0.05, 0, 0), (0.03, 0.05, 0.3), b, R=I.roll(0.785), r=0.02)
    for s in (1, -1):
        m.sphere((0.06, 0.52 * s, -0.3 * s), 0.08, b)


def cards(m, a="white", b="rose", n=3):
    for i in range(int(n)):
        t = (i - (int(n) - 1) / 2) * 0.42
        place(m, lambda q: card(q, a, b), 0.1 * math.cos(t) * 2 - 0.2, math.sin(t) * 0.62, 0.78, -t, 0.08 * i)


def fan(m, a="rose", b="gold"):
    for i in range(7):
        t = 0.35 + i * 0.41
        m.capsule(V3(0.02 * i, -0.62, 0), np.add(P(1.15, t, 0.02 * i), (0, -0.62, 0)), 0.05, 0.19, a if i % 2 else "white")
    for i in range(7):
        t = 0.35 + i * 0.41
        m.sphere(np.add(P(1.18, t, 0.12), (0, -0.62, 0)), 0.08, b)
    m.sphere((0.1, -0.64, 0), 0.15, b)


def petals(m, a="pink", n=5):
    for i in range(int(n)):
        t = i * TAU / int(n) + 0.3
        c = P(0.62, t, 0.04 * i)
        m.ellipsoid(c, (0.09, 0.15, 0.27), a, R=I.roll(t + 0.6))


def mask(m, a="white", b="rose"):
    m.ellipsoid((0, 0, 0), (0.3, 0.75, 0.55), a)
    for s in (1, -1):
        m.capsule((0.26, 0.16, 0.12 * s), (0.2, 0.24, 0.34 * s), 0.08, 0.05, "dark")
        m.sphere((0.28, -0.12, 0.3 * s), 0.09, b)
    m.capsule((0.27, -0.36, -0.14), (0.27, -0.36, 0.14), 0.05, None, b)


def flask(m, a="lime", b="steel"):
    m.sphere((0, -0.28, 0), 0.52, a)
    m.cyl((0, 0.1, 0), (0, 0.6, 0), 0.17, b)
    m.torus((0, 0.62, 0), 0.19, 0.06, b)
    m.sphere((0.4, -0.12, -0.16), 0.13, "white")
    m.sphere((0, 0.78, 0), 0.15, "wood")


def bird(m, a="wood", b="gold"):
    m.ellipsoid((0, -0.05, 0), (0.2, 0.2, 0.42), a, R=I.roll(-0.4))
    m.sphere((0.05, 0.16, -0.42), 0.21, a)
    m.cyl((0.08, 0.14, -0.55), (0.08, 0.04, -0.86), 0.1, b, r2=0.01)
    m.sphere((0.22, 0.2, -0.46), 0.06, "white")
    for i, (t, L) in enumerate(((1.0, 1.0), (0.72, 1.05), (0.44, 0.95))):
        m.capsule((0.1 - 0.05 * i, 0.0, 0.02), np.add(P(L, t, 0.1 - 0.05 * i), (0, -0.05, 0)), 0.15, 0.06, a if i else "straw")
    m.capsule((0, -0.15, 0.3), (0, -0.5, 0.78), 0.13, 0.1, a)


def boat(m, a="wood", b="amber"):
    I.crescent(m, a, 0.78, math.pi + 0.15, TAU - 0.15, 0.26, (0, 0.25, 0))
    m.capsule((0, -0.4, 0.62), (0, 0.55, 0.62), 0.05, None, "dark")
    m.sphere((0.05, 0.42, 0.62), 0.19, b)
    m.capsule((0.12, 0.65, -0.62), (0.12, -0.85, -0.2), 0.05, None, "gold")


def coin(m, a="gold", b="amber"):
    m.cyl((-0.1, 0, 0), (0.1, 0, 0), 0.6, a)
    m.torus((0.1, 0, 0), 0.5, 0.06, b, axis=(1, 0, 0))
    I.star(m, 0.36, b, (0.12, 0, 0), 4)


def cone(m, a="violet", b="gold"):  # a pointed hat
    m.cyl((0, -0.4, 0), (0, 0.85, 0.22), 0.45, a, r2=0.03)
    m.ellipsoid((0, -0.45, 0), (0.7, 0.1, 0.88), a)
    m.torus((0, -0.32, 0), 0.44, 0.08, b)


def crown(m, a="gold", b="violet"):
    m.torus((0, -0.35, 0), 0.6, 0.13, a)
    for i in range(7):
        t = i * TAU / 7 + 0.22
        c = V3(0.6 * math.cos(t), -0.3, 0.6 * math.sin(t))
        m.cyl(c, c + V3(0.06 * math.cos(t), 0.75, 0.06 * math.sin(t)), 0.17, a, r2=0.02)
        m.sphere(c + V3(0.08 * math.cos(t), 0.76, 0.08 * math.sin(t)), 0.09, b)


def door(m, a="wood", b="gold"):
    m.box((-0.08, 0, 0), (0.08, 0.85, 0.62), "steel", r=0.05)
    m.box((0.04, -0.05, 0), (0.08, 0.72, 0.46), a, r=0.04)
    for y in (-0.45, 0.4):
        m.box((0.14, y, 0), (0.04, 0.07, 0.46), b, r=0.02)
    m.sphere((0.2, -0.05, 0.3), 0.1, b)


def wall(m, a="steel", b="cyan"):
    for r in range(4):
        for q in range(3):
            z = -0.55 + q * 0.5 + (0.25 if r % 2 else 0) - 0.08
            if abs(z) < 0.72:
                m.box((0, -0.62 + 0.38 * r, z), (0.2, 0.16, 0.21), b if (r * 3 + q) % 5 == 2 else a, r=0.05)
    for z in (-0.5, 0, 0.5):
        m.box((0, 0.8, z), (0.2, 0.12, 0.13), a, r=0.04)


def snow(m, a="cyan"):
    for i in range(6):
        t = i * TAU / 6 + math.pi / 2
        m.capsule((0, 0, 0), P(0.85, t), 0.08, 0.06, a)
        for s in (0.5, -0.5):
            m.capsule(P(0.5, t), np.add(P(0.5, t), P(0.26, t + s * 1.6)), 0.06, 0.04, "white")
    m.sphere((0.05, 0, 0), 0.16, "white")


def sun(m, a="amber", b="gold"):
    m.sphere((0, 0, 0), 0.42, a)
    for i in range(8):
        t = i * TAU / 8
        m.cyl(P(0.5, t), P(0.98 if i % 2 == 0 else 0.8, t), 0.14, b, r2=0.01)


def moon(m, a="straw"):
    I.crescent(m, a, 0.58, 0.9, 5.0, 0.26)


def cloud(m, a="white"):
    for y, z, r in ((-0.1, -0.45, 0.33), (0.12, -0.05, 0.45), (-0.05, 0.42, 0.36), (-0.22, 0, 0.36)):
        m.sphere((0, y, z), r, a)


def lamp(m, a="gold", b="amber"):
    m.sphere((0, -0.12, 0), 0.38, b)
    for t in (0, 1):
        m.torus((0, -0.12, 0), 0.44, 0.05, a, axis=(t, 0, 1 - t))
    m.cyl((0, -0.62, 0), (0, -0.48, 0), 0.36, a)
    m.cyl((0, 0.3, 0), (0, 0.55, 0), 0.34, a, r2=0.08)
    m.torus((0, 0.72, 0), 0.17, 0.05, a, axis=(1, 0, 0))


def pan(m, a="steel", b="wood"):
    m.cyl((-0.08, 0.15, 0.15), (0.12, 0.15, 0.15), 0.55, a)
    m.cyl((0.1, 0.15, 0.15), (0.16, 0.15, 0.15), 0.44, "dark")
    m.capsule((0, -0.25, -0.28), (0, -0.85, -0.88), 0.1, 0.12, b)


def lid(m, a="steel", b="wood"):
    m.cyl((-0.1, 0, 0), (0.1, 0, 0), 0.8, a, r2=0.62)
    m.torus((0.02, 0, 0), 0.74, 0.07, a, axis=(1, 0, 0))
    m.sphere((0.22, 0, 0), 0.18, b)
    I.star(m, 0.2, "cyan", (0.16, 0.38, 0.32), 4)


def stick(m, a="wood", b="lime"):
    m.capsule((0, -0.85, -0.7), (0, 0.6, 0.5), 0.1, 0.13, a)
    m.capsule((0, 0.1, 0.08), (0, 0.5, -0.2), 0.08, 0.05, a)
    m.ellipsoid((0.05, 0.62, -0.28), (0.06, 0.12, 0.2), b, R=I.roll(0.6))


def box(m, a="rose", b="white"):
    m.box((0, -0.15, 0), (0.4, 0.42, 0.68), a, r=0.1)
    m.box((0.03, 0.12, 0), (0.42, 0.07, 0.7), b, r=0.04)
    I.crescent(m, "gold", 0.4, 0, math.pi, 0.07, (0, 0.28, 0))
    I.heart(m, b, 0.3) if False else m.sphere((0.42, -0.2, 0), 0.14, b)


def rope(m, a="straw"):
    for i in range(3):
        m.torus((0.05 * i, -0.2 + 0.12 * i, -0.05), 0.5, 0.1, a, axis=(0.6, 1, 0.1 * i))
    m.capsule((0.2, 0.05, 0.42), (0, 0.85, 0.7), 0.09, None, a)
    m.torus((0, 0.78, 0.4), 0.24, 0.07, a, axis=(1, 0, 0))


def dice(m, a="white", b="rose"):
    for y, z, t in ((-0.25, -0.3, 0.2), (0.25, 0.32, -0.35)):
        m.box((0, y, z), (0.32, 0.33, 0.33), a, R=I.roll(t), r=0.09)
        for q in ((0, 0), (0.16, 0.16), (-0.16, -0.16)) if z > 0 else ((0.15, 0), (-0.15, 0)):
            m.sphere((0.33, y + q[0], z + q[1]), 0.07, b)


def soup(m, a="wood", b="amber"):
    m.ellipsoid((0, -0.3, 0), (0.7, 0.45, 0.75), a)
    m.cyl((0, -0.12, 0), (0, 0.0, 0), 0.74, a)
    m.cyl((0, 0.0, 0), (0, 0.04, 0), 0.62, b)
    for z in (-0.25, 0.05, 0.35):
        m.capsule((0.1, 0.2, z), (0.1, 0.5, z + 0.1), 0.06, 0.05, "white")
        m.capsule((0.1, 0.5, z + 0.1), (0.1, 0.8, z), 0.05, 0.03, "white")


def links(m, a="amber", n=4):
    pts = [(-0.7, -0.6), (0.1, -0.35), (-0.25, 0.15), (0.55, 0.35), (0.1, 0.78)][:int(n) + 1]
    for p, q in zip(pts, pts[1:]):
        m.capsule((0, *p), (0, *q), 0.07, None, a)
    for p in pts:
        m.sphere((0.06, *p), 0.16, "white")


def stone(m, a="steel"):
    m.ellipsoid((0, 0, 0), (0.45, 0.42, 0.56), a, R=I.roll(0.3))
    m.ellipsoid((0.2, 0.2, -0.15), (0.3, 0.26, 0.32), a)


def antlers(m, a="gold"):
    m.ellipsoid((0, -0.45, 0), (0.24, 0.36, 0.28), "white")
    for s in (1, -1):
        m.capsule((0, -0.15, 0.13 * s), (0, 0.35, 0.5 * s), 0.08, 0.07, a)
        m.capsule((0, 0.35, 0.5 * s), (0, 0.88, 0.42 * s), 0.07, 0.04, a)
        m.capsule((0, 0.1, 0.32 * s), (0, 0.42, 0.12 * s), 0.06, 0.04, a)
        m.capsule((0, 0.4, 0.5 * s), (0, 0.6, 0.82 * s), 0.06, 0.04, a)
        m.sphere((0.22, -0.38, 0.13 * s), 0.05, "dark")


def jar(m, a="lime", b="cyan"):
    m.cyl((0, -0.7, 0), (0, 0.1, 0), 0.5, b)
    m.torus((0, 0.1, 0), 0.46, 0.08, "steel")
    m.sphere((0, 0.38, 0), 0.4, a)
    for s in (1, -1):
        m.sphere((0.36, 0.42, 0.15 * s), 0.09, "dark")
    m.box((0.48, -0.32, 0), (0.05, 0.16, 0.26), "white", r=0.02)


def planet(m, a="cyan", b="amber"):
    m.sphere((0, 0, 0), 0.46, a)
    m.torus((0, 0, 0), 0.78, 0.07, b, axis=(0.35, 1, 0.35))


def drone(m, a="steel", b="cyan"):
    m.ellipsoid((0, -0.05, 0), (0.35, 0.28, 0.4), a)
    m.sphere((0.3, -0.05, 0), 0.16, b)
    for s in (1, -1):
        m.capsule((0, 0.05, 0.3 * s), (0, 0.3, 0.68 * s), 0.06, None, "dark")
        m.ellipsoid((0, 0.38, 0.68 * s), (0.3, 0.05, 0.32), "white")
        m.capsule((0, -0.25, 0.15 * s), (0, -0.55, 0.25 * s), 0.05, None, "dark")


def arms(m, a="amber", n=6):
    m.sphere((0.1, -0.05, 0), 0.24, "white")
    for s in (1, -1):
        for i in range(int(n) // 2):
            t = -0.35 + i * 0.62
            e = P(0.55, t if s > 0 else math.pi - t)
            m.capsule((0, -0.05, 0), e, 0.09, 0.08, a)
            m.sphere(np.multiply(e, 1.45), 0.17, a)


def cat(m, a="dark", b="amber"):  # somebody in a mask, seen from the front
    m.sphere((0, 0, 0), 0.6, a)
    for s in (1, -1):
        m.cyl((0, 0.35, 0.36 * s), (0, 0.9, 0.5 * s), 0.24, a, r2=0.02)
        m.ellipsoid((0.5, 0.08, 0.22 * s), (0.1, 0.13, 0.17), b)


def gun(m, a="steel", b="wood"):  # a revolver, muzzle up and to the right
    R = I.roll(0.42)
    q = lambda y, z, x=0.0: (R @ V3(0, y, z)) + V3(x, 0, 0)
    m.capsule(q(0.28, -0.25), q(0.28, 0.88), 0.13, 0.11, a)
    m.box(q(0.2, -0.22), (0.13, 0.2, 0.3), a, R=R, r=0.05)
    m.capsule(q(0.18, -0.36, 0.06), q(0.18, 0.02, 0.06), 0.22, None, "gold" if a != "gold" else "white")
    m.capsule(q(0.05, -0.5), q(-0.62, -0.72), 0.17, 0.2, b)
    m.torus(q(-0.1, -0.2), 0.17, 0.05, a, axis=(1, 0, 0))
    m.sphere(q(0.46, 0.8), 0.07, "gold")
    m.sphere(q(0.3, 0.98, 0.06), 0.09, "dark")


def rifle(m, a="steel", b="wood"):
    m.capsule((0, -0.2, -0.2), (0, 0.86, 0.86), 0.09, 0.07, a)
    m.capsule((0, -0.12, -0.05), (0, 0.32, 0.4), 0.12, 0.09, b)
    m.capsule((0, -0.3, -0.3), (0, -0.78, -0.82), 0.14, 0.24, b)
    m.capsule((0.12, 0.02, -0.18), (0.12, 0.34, 0.14), 0.12, None, "dark")
    m.sphere((0.2, 0.4, 0.2), 0.11, "cyan")


def shell(m, a="gold", b="wood"):  # a round, standing up
    m.cyl((0, -0.65, 0), (0, 0.1, 0), 0.3, a)
    m.cyl((0, -0.75, 0), (0, -0.62, 0), 0.36, a)
    m.cyl((0, 0.1, 0), (0, 0.4, 0), 0.28, b, r2=0.22)
    m.sphere((0, 0.42, 0), 0.23, b)
    m.capsule((0.26, -0.45, -0.1), (0.26, 0.0, -0.1), 0.04, None, "white")


def tome(m, a="violet", b="gold"):  # an open book
    for s in (1, -1):
        T = I.roll(0.28 * s)
        m.box((0, -0.12, 0.42 * s), (0.08, 0.5, 0.44), a, R=T, r=0.04)
        m.box((0.09, -0.04, 0.4 * s), (0.06, 0.45, 0.39), "white", R=T, r=0.03)
        for i in range(3):
            m.capsule((0.18, 0.12 - 0.2 * i + 0.06, 0.2 * s), (0.18, 0.12 - 0.2 * i + 0.17, 0.62 * s), 0.035, None, "dark")
    m.capsule((0.1, -0.62, 0), (0.1, 0.3, 0), 0.06, None, b)
    m.capsule((0.2, -0.1, 0.05), (0.2, -0.85, 0.12), 0.05, None, "rose")


def ink(m, a="dark", b="violet"):  # a blot
    m.ellipsoid((0, 0, 0), (0.3, 0.46, 0.5), a, k=0.08)
    for i, r in enumerate((0.3, 0.2, 0.27, 0.18, 0.3, 0.2, 0.24)):
        t = i * 0.9 + 0.2
        m.capsule(P(0.3, t), P(0.56 + r, t), 0.14, 0.09 + r * 0.25, a, k=0.08)
    m.sphere((0.24, 0.18, -0.16), 0.12, b)


def page(m, a="white", b="dark"):
    R = I.roll(-0.14)
    m.box((0, 0, 0), (0.05, 0.78, 0.55), a, R=R, r=0.03)
    for i in range(5):
        e = R @ V3(0.08, 0.5 - i * 0.24, -0.38)
        f = R @ V3(0.08, 0.5 - i * 0.24, 0.36 - 0.3 * (i == 4))
        m.capsule(e, f, 0.045, None, b)


def quill(m, a="white", b="dark"):
    m.capsule((0, -0.85, -0.6), (0, 0.3, 0.2), 0.045, None, "gold")
    m.ellipsoid((0, 0.32, 0.24), (0.07, 0.62, 0.24), a, R=I.roll(-0.62))
    m.capsule((0.06, -0.1, -0.08), (0.06, 0.78, 0.55), 0.035, None, b)


def candle(m, a="white", b="gold"):
    m.cyl((0, -0.72, 0), (0, 0.18, 0), 0.26, a)
    m.cyl((0, -0.85, 0), (0, -0.7, 0), 0.6, b)
    m.torus((0, -0.72, 0.62), 0.16, 0.05, b, axis=(1, 0, 0))
    m.sphere((0, 0.42, 0), 0.2, "fire")
    m.cyl((0, 0.45, 0), (0, 0.9, 0), 0.17, "fire", r2=0.01)


def throne(m, a="gold", b="rose"):
    m.box((-0.12, 0.2, 0), (0.08, 0.68, 0.42), a, r=0.05)
    m.box((-0.02, 0.18, 0), (0.05, 0.5, 0.28), b, r=0.04)
    m.box((0.18, -0.38, 0), (0.32, 0.11, 0.46), b, r=0.05)
    for s in (1, -1):
        m.capsule((0.3, -0.45, 0.42 * s), (0.3, -0.9, 0.42 * s), 0.07, None, a)
        m.capsule((0.0, -0.08, 0.46 * s), (0.4, -0.08, 0.46 * s), 0.09, None, a)
        m.sphere((-0.1, 0.94, 0.4 * s), 0.12, a)


def drake(m, a="fire", b="amber"):  # a small dragon, from the front
    m.sphere((0, 0.05, 0), 0.5, a)
    m.ellipsoid((0.4, -0.22, 0), (0.3, 0.24, 0.32), a)
    for s in (1, -1):
        m.cyl((0, 0.35, 0.3 * s), (0, 0.95, 0.52 * s), 0.16, "white", r2=0.02)
        m.sphere((0.42, 0.18, 0.24 * s), 0.12, b)
        m.sphere((0.52, 0.18, 0.24 * s), 0.06, "dark")
        m.sphere((0.68, -0.18, 0.12 * s), 0.05, "dark")
        m.ellipsoid((-0.15, -0.05, 0.72 * s), (0.06, 0.4, 0.3), a, R=I.roll(0.7 * s))


def hat(m, a="wood", b="rose"):  # a wide one
    m.ellipsoid((0, -0.3, 0), (0.7, 0.12, 0.98), a)
    m.cyl((0, -0.3, 0), (0, 0.42, 0), 0.5, a, r2=0.42, k=0.06)
    m.ellipsoid((0, 0.42, 0), (0.36, 0.12, 0.42), a)
    m.torus((0, -0.14, 0), 0.48, 0.09, b)


def keg(m, a="wood", b="steel"):
    m.cyl((0, -0.65, 0), (0, 0.55, 0), 0.52, a)
    m.sphere((0, -0.05, 0), 0.6, a)
    for y in (-0.45, 0.35):
        m.torus((0, y, 0), 0.56, 0.07, b)
    m.capsule((0, 0.55, 0), (0, 0.85, 0.25), 0.05, None, "straw")


def bags(m, a="straw"):
    for y, z in ((-0.5, -0.45), (-0.5, 0.45), (-0.1, 0), (0.3, -0.4), (0.3, 0.4)):
        m.ellipsoid((0, y, z), (0.35, 0.22, 0.46), a)
        m.capsule((0.3, y, z - 0.1), (0.3, y, z + 0.1), 0.04, None, "wood")


def rips(m, a="steel", n=3):  # what a paw leaves behind
    n = int(n)
    for i in range(n):
        o = (i - (n - 1) / 2) * 0.42
        for q in (1, -1):
            m.capsule((0, o * 0.7, -o * 0.7), (0, o * 0.7 + 0.66 * q, -o * 0.7 + 0.5 * q), 0.13, 0.02, a, k=0.03)


def claw(m, a="steel", b="wood"):  # a glove that has got ideas
    m.ellipsoid((0, -0.34, -0.16), (0.24, 0.36, 0.4), b)
    m.cyl((0, -0.6, -0.3), (0, -0.92, -0.5), 0.3, b, r2=0.36)
    m.torus((0, -0.6, -0.3), 0.32, 0.07, "gold", axis=(0, 0.84, 0.54))
    for i, (y, z, l) in enumerate(((0.06, -0.42, 0.62), (0.12, -0.08, 0.76), (-0.02, 0.22, 0.62))):
        m.sphere((0.08, y - 0.12, z), 0.15, b)
        m.capsule((0.1, y, z), (0.1, y + l * 0.62, z + l * 0.28), 0.115, 0.08, a, k=0.03)
        m.capsule((0.1, y + l * 0.62, z + l * 0.28), (0.1, y + l * 0.8, z + l * 0.78), 0.08, 0.015, a, k=0.03)


def bell(m, a="gold", b="amber"):
    I.g_bell(m, a, b)


G = dict(rips=rips, claw=claw, card=card, cards=cards, fan=fan, petals=petals, mask=mask, flask=flask, bird=bird, boat=boat, coin=coin, cone=cone, crown=crown, door=door, wall=wall, snow=snow, sun=sun, moon=moon, cloud=cloud, lamp=lamp, pan=pan, lid=lid,
         stick=stick, box=box, rope=rope, dice=dice, soup=soup, links=links, stone=stone, antlers=antlers, jar=jar, planet=planet, drone=drone, arms=arms, cat=cat,
         gun=gun, rifle=rifle, shell=shell, tome=tome, ink=ink, page=page, quill=quill, candle=candle, throne=throne, drake=drake, hat=hat, keg=keg, bags=bags, turret=I.turret, magnet=I.magnet,
         sword=I.g_sword, dagger=I.g_dagger, staff=I.g_staff, mace=I.g_mace, hammer=I.g_hammer, bow=lambda m, a="wood", b="steel": I.g_bow(m, a, b), shield=I.g_shield, plate=I.g_plate, helm=I.g_helm, boots=I.g_boots, cloak=I.g_cloak, book=I.g_book, ring=I.g_ring,
         gear=I.g_gear, bolt=I.g_bolt, flame=I.g_flame, shard=I.g_shard, heart=I.heart, plus=I.plus, eye=I.eye, halo=lambda m, c="amber": I.halo(m, 0, 0.7, c), beam=I.beam, clock=I.clock, hood=I.hood, target=I.target, hole=I.hole, hand=I.hand,
         bomb=I.bomb, wrench=I.wrench, quake=I.quake, up=I.arrows_up, meteor=I.meteor, ghosts=I.ghosts, drop=I.drop, scythe=I.scythe, fist=I.fist, exo=I.exo, skull=lambda m, c="white": I.skull(m, 0.6, mat=c), note=I.note, waves=I.waves, paw=I.paw, beast=I.beast,
         arrow=lambda m, c="steel": I.g_arrow(m, head=c), star=lambda m, c="amber", n=5: I.star(m, 0.9, c, n=int(n)), arc=lambda m, c="cyan": I.crescent(m, c, 0.8, -0.3, 2.6, 0.17), swirl=lambda m, c="cyan": (I.crescent(m, c, 0.78, 0, 2.4, 0.15), I.crescent(m, c, 0.5, 2.6, 5.4, 0.14)),
         wings=lambda m, c="white": (I.wing(m, 1, c), I.wing(m, -1, c)), orb=lambda m, c="cyan": m.sphere((0, 0, 0), 0.6, c), hoop=lambda m, c="cyan": m.torus((0, 0, 0), 0.82, 0.08, c, axis=(1, 0, 0)), blade=lambda m, a="steel", b="rose": I.blade(m, (-0.7, -0.7), (0.55, 0.55), 0.15, a, edge=b),
         great=lambda m, a="steel", b="amber": (I.blade(m, (-0.25, -0.25), (0.62, 0.62), 0.25, a, edge=b), m.capsule((0.05, 0.02, -0.55), (0.05, -0.55, 0.02), 0.1, None, "gold"), m.capsule((0, -0.35, -0.35), (0, -0.88, -0.88), 0.08, None, "wood")), bell=bell, lute=I.g_lute, leather=I.g_leather, robe=I.g_robe, bracer=I.g_bracer, leaf=lambda m, c="lime": I.g_leaf(m, c), fish=lambda m, c="cyan": I.fish(m, c), silk=lambda m, c="violet": I.silk(m, c), cell=lambda m, c="cyan": I.g_cell(m, c))


def place(m, f, y=0.0, z=0.0, s=1.0, turn=0.0, x=0.0):
    q = KModel()
    f(q)
    T = I.roll(turn)
    for p in q.prims:
        tor = p.b is None or p.kind in ("box", "ell", "tor", "sph")
        kw = dict(a=(T @ np.asarray(p.a, f32)) * s + V3(x, y, z), r=tuple(v * s for v in p.r), k=p.k * s)
        if p.b is not None:
            kw["b"] = np.asarray(p.b, f32) * s if tor else (T @ np.asarray(p.b, f32)) * s + V3(x, y, z)
        if turn and p.kind in ("box", "ell", "tor"):
            kw["R"] = T @ (np.eye(3, dtype=f32) if p.R is None else p.R)
        m.prims.append(dataclasses.replace(p, **kw))


def draw(m, recipe):
    for i, tok in enumerate(recipe.split()):
        q = re.fullmatch(r"([a-z]+)((?:\.[a-z0-9]+)*?)(?:@(-?[\d.]+),(-?[\d.]+))?(?:\*([\d.]+))?(?:\^(-?[\d.]+))?", tok)
        assert q and q[1] in G, tok
        args = [a for a in q[2].split(".") if a]
        place(m, lambda k: G[q[1]](k, *args), float(q[3] or 0), float(q[4] or 0), float(q[5] or 1), float(q[6] or 0), 0.35 * i)


NEW = dict(
    # Vanguard
    gatecrash="door.wood.gold star.amber.6@.45,.5*.45", shieldtoss="shield.steel.cyan arc.amber*1.1 star.white.4@-.5,.5*.3", rampart="wall.steel.cyan", thickdoor="door.dark.gold", wallfall="wall.steel.amber^.5 star.fire.6@-.5,.5*.5", holddoor="door.steel.cyan hand.skin@-.2,.35*.6",
    worldwall="wall.gold.cyan planet.cyan.amber@.35,.4*.5", lastgate="door.gold.rose hoop.cyan", cometcut="great.steel.amber arc.cyan", cometleap="boots.steel.amber star.amber@.5,-.4*.45", openwound="blade.steel.rose drop.rose@-.35,.45*.6", twohands="great.steel.gold hand.skin@-.45,-.45*.45",
    thunderedge="great.white.amber bolt.amber@.1,.4*.7", stormeye="swirl.cyan bolt.amber*.6", bloodprice="great.steel.rose drop.rose@-.4,.45*.7", badtemper="mask.rose.dark flame.fire@.6,0*.5", sunder="shield.steel.cyan bolt.rose*1.05", faultline="quake bolt.fire@.1,0*.8",
    warcry="mask.gold.rose waves.rose@-.1,.5*.7", heavier="great.dark.rose up.amber@.35,-.5*.45", worldbreaker="great.gold.fire quake@-.45,.1*.6", hundredstorms="great.steel.cyan^.5 great.steel.amber^-.4 bolt.amber*.8", unbowed="plate.gold.rose flame.fire@.55,0*.5", argument="great.gold.rose star.white.4@.55,.55*.5",
    # Arcanist
    nebula="cloud.violet star.white.4@.3,.2*.35 star.amber.4@-.25,-.35*.3 star.rose.4@-.1,.5*.25", downward="hole up.rose*.6^3.14", collapse="orb.dark hoop.rose hoop.violet*.7 star.white.4*.35", borrowedgalaxy="swirl.violet star.white.4@.4,.4*.3 orb.amber*.3", closingtime="clock.violet hole@-.4,.4*.55", voidlance="blade.dark.violet hoop.rose@.1,.1*.55",
    crownnight="crown.dark.violet", alittlenothing="hoop.violet*.9 orb.dark*.7", emberburst="flame.fire*.75 star.amber.6*1.05", rimeline="shard.cyan arrow.cyan^-.2", warmcoat="cloak.steel.fire flame.fire@-.4,.45*.45", weatherglass="orb.cyan cloud.white*.6 hoop.gold",
    passingspark="links.amber bolt.amber@.45,-.4*.5", whiteout="snow.cyan cloud.white@-.5,.4*.5", reaction="flame.fire@0,-.4*.6 shard.cyan@0,.4*.6 star.white.6*.4", eyeforweather="eye.cyan bolt.amber@.6,.5*.4", prism="shard.white star.rose.4@.4,-.5*.3 star.amber.4@.5,.5*.35 star.lime.4@-.4,.55*.3", seaoffire="flame.fire@-.15,-.5*.6 flame.fire@0,0*.85 flame.fire@-.15,.5*.6",
    facets="shard.rose hoop.gold", refraction="eye.violet star.white.4@.5,.5*.4", oldweather="cone.navy.amber bolt.amber@-.1,.45*.7 cloud.white@-.55,-.2*.5", absolutezero="snow.cyan hoop.white*1.05", skyfall="meteor planet.fire.amber@-.3,-.3*.65", elderhat="cone.violet.gold star.amber@.0,.1*.35",
    # Changeling
    rake="rips.white.4 star.amber.4@.6,.6*.35", dogshape="beast.amber*.95", pounce="paw.amber@.2,0*.8 up.white@-.55,0*.5", thickhide="leather.wood shield.steel.amber@.35,-.35*.5", lickwounds="drop.rose@-.2,0*.8 plus.lime@.45,.4*.5", bristle="star.wood.10 eye.rose*.5",
    wolfshape="moon.straw@.3,.3*.8 beast.steel@-.2,-.2*.8", hamstring="boots.wood.dark rips.rose.2*.8", scent="cloud.lime@.35,-.35*.55 eye.amber@-.15,.15*.7", answermoon="moon.white*.9 waves.cyan@-.4,-.3*.5", worry="boots.rose.white@.1,0*.8 rips.steel.3*.7",
    bearshape="paw.wood*1.05", maul="paw.wood@-.15,.1*.75 rips.rose.3@.2,-.1*.85", winterfat="jar.amber.gold", whoseporridge="soup.wood.straw waves.rose@.6,0*.5", standup="paw.wood@.3,0*.7 quake",
    stagshape="antlers.white bolt.amber@-.4,0*.55", antlersdown="antlers.steel^3.14 star.amber.6@-.6,0*.45", skyhoof="bolt.amber@.35,-.45*.55 boots.wood.dark@0,.1*.75", underneath="mask.wood.dark@.25,-.25*.75 mask.white.rose@-.25,.3*.7", offwithit="cloak.wood.amber star.white.8@-.2,0*.55",
    oldanimal="antlers.gold@.3,0*.8 eye.amber@-.35,0*.65", firstroar="waves.amber sun.gold.amber@-.35,0*.5", everytooth="rips.white.5 drop.rose@-.55,.5*.4", fiveseasons="snow.cyan@.35,-.4*.45 petals.rose@.35,.4*.45 sun.amber.gold@-.4,-.4*.45 leaf.wood@-.4,.4*.45", alwayswas="paw.gold*.8 halo.amber",
    borrowshape="mask.white.rose target.rose*.95", sametoyou="mask.white.rose@0,-.4*.65 mask.violet.dark@0,.4*.65^3.14", quickhands="hand.skin coin.gold.amber@.45,.45*.4 arc.cyan", onlyabarrel="keg.wood.steel eye.amber@.1,0*.4", quickchange="boots.rose.white@.2,-.3*.65 swirl.white@-.2,.35*.65",
    wearagain="door.wood.gold mask.white.rose@0,0*.5", twoofme="hood.violet.white@.1,-.4*.7 hood.rose.white@-.1,.4*.7", pickpocketface="mask.white.dark@.15,-.2*.75 coin.gold.amber@-.4,.45*.5", bigwardrobe="cloak.rose.gold@0,-.45*.65 cloak.cyan.gold@0,.1*.65 cloak.lime.gold@0,.6*.6", trustme="heart.rose mask.white.dark*.55",
    threefaces="mask.amber.rose@.35,0*.6 mask.cyan.dark@-.3,-.45*.6 mask.rose.dark@-.3,.45*.6", standin="hood.steel.dark shield.rose.gold@-.3,.35*.55", impression="mask.gold.rose star.amber.8@.5,.5*.45", secondskin="cloak.skin.rose plus.lime@.4,.4*.45", turnedaround="swirl.rose mask.white.rose*.6^3.14",
    bossshape="mask.white.rose@-.2,0*.8 crown.gold.rose@.5,0*.55", crowdofme="hood.violet.white@.3,0*.6 hood.rose.white@-.25,-.45*.6 hood.cyan.white@-.25,.45*.6", whichone="mask.white.rose@0,-.5*.55 mask.white.rose@0,.5*.55 eye.amber@-.1,0*.45", madeyoulook="eye.cyan@.2,-.2*.8 mask.rose.dark@-.35,.45*.5", everybodyelse="mask.white.rose*.8 halo.white star.gold.8@-.6,0*.4",
    # Strider
    foundyou="target.cyan star.rose.4@.5,.5*.35", heavydraw="bow.gold.white star.amber.4@.4,.5*.4", fallingstars="star.amber@.4,-.4*.4 star.white@0,.1*.5 star.amber@-.45,.5*.4 arrow.steel@.1,0*.8^-1.6", steadyhand="hand.skin target.rose@.1,.1*.45", longshot="arrow.cyan*1.1 hoop.amber@.2,.2*.45 hoop.amber@-.3,-.3*.3", everyarrow="arrow.steel^.45 arrow.amber^.15 arrow.steel^-.15 arrow.amber^-.45",
    alreadyhappened="clock.gold arrow.rose*.8", patience="moon.straw arrow.steel*.7", callfalcon="bird.wood.gold", dive="bird.wood.gold^-.9 star.rose.4@-.55,-.5*.35", gustshot="arrow.cyan swirl.white*.8", quickstring="bow.wood.lime up.lime@.35,.5*.45",
    sixinair="arrow.lime@.2,-.25*.8 arrow.steel@0,0*.8 arrow.lime@-.2,.25*.8", smallcyclone="swirl.cyan swirl.white@-.4,0*.55", tailwind="wings.cyan boots.steel.lime*.6", featherstep="boots.wood.white wings.white@.2,0*.5", twohunters="bird.wood.gold@.2,-.2*.7 bow.wood.steel@-.2,.3*.6", harry="bird.wood.rose blade.steel.rose@-.3,.4*.5",
    weathertalons="bird.dark.amber bolt.amber@-.3,.45*.6", keenwind="arrow.steel swirl.lime*.7", everybird="bird.wood.gold@.4,-.35*.5 bird.dark.gold@-.05,.35*.55 bird.steel.amber@-.5,-.25*.5", downfromsun="sun.amber.gold bird.dark.gold@-.15,.1*.7", opensky="cloud.white@-.35,0*.8 sun.amber.gold@.4,.3*.55 bird.dark.gold@.3,-.4*.4", plumage="wings.straw bird.wood.gold@-.1,0*.6",
    # Shade
    harvest="scythe drop.rose@-.4,.55*.45", duskfall="moon.rose cloud.dark@-.4,0*.7", nightcoat="cloak.dark.violet star.white.4@.4,.45*.3", longevening="moon.straw target.rose*.5", twelfthstroke="clock.dark blade.steel.rose*.8", lastlight="lamp.dark.rose scythe*.95", itismidnight="moon.white clock.violet@-.35,.4*.5", nolight="eye.rose blade.dark.rose@-.3,0*.6",
    pickacard="cards.white.rose.3", lightfingers="hand.skin coin.gold.amber@.4,.4*.45", ontheblade="dagger.steel.lime drop.lime@-.45,0*.5", quickfeet="boots.dark.rose arc.rose*1.05", somebodylikeyou="mask.white.rose@.15,-.3*.75 mask.violet.dark@-.1,.35*.75", exitinsmoke="cloud.steel hood.dark.rose@.1,0*.6",
    doubledeal="cards.white.rose.2 dagger.steel.rose*.7", loadeddice="dice.white.rose", callingcard="card.white.dark star.rose@0,0*.4", fanofknives="blade.steel.rose^-.8 blade.steel.lime^0 blade.steel.rose^.8", thebigone="coin.gold.amber@-.3,-.35*.6 coin.gold.amber@-.3,.35*.6 coin.gold.amber@.25,0*.65", moonlit="moon.straw cat.dark.amber@-.2,.15*.6",
    nobodydidit="cat.dark.rose blade.steel.rose@-.2,.45*.55", fiftytwo="cards.white.rose.5", whowasthat="hood.dark.white star.amber.4@.5,.5*.3", untraceable="cat.dark.cyan arc.violet*1.05",
    # Acolyte
    goodmorning="sun.amber.gold plus.white*.5", sunspear="beam.amber*1.0^-.785 sun.amber.gold@.4,.4*.5", morningward="shield.white.amber sun.amber.gold*.45", gentlehands="hand.skin heart.rose@.1,.1*.5", alloflight="sun.white.amber*1.0 halo.gold*1.0", openhouse="door.white.gold halo.amber@.7,0*.7", smallmiracle="star.white.4 heart.rose*.5", halolight="book.white.amber halo.amber@.65,0*.6",
    openpalm="hand.skin star.amber.4@-.3,.1*.35", threereasons="fist.gold@.3,-.35*.5 fist.gold@.3,.35*.5 fist.amber@-.3,0*.55", palmofmercy="hand.gold plus.lime@-.25,0*.45", breathein="swirl.cyan heart.rose*.5", sevenstars="fist.gold*.8 star.amber@.6,-.55*.28 star.amber@.7,0*.28 star.amber@.6,.55*.28", onestep="boots.gold.white star.amber.4@-.4,-.55*.35",
    likeamountain="quake bird.cyan.gold@.5,.35*.4", innerquiet="orb.white*.6 hoop.amber", cometfist="fist.gold@-.2,.2*.8 meteor@.2,-.2*.6", waterfall="drop.cyan@.3,-.45*.6 drop.cyan@.3,.45*.6 hand.skin@-.2,0*.7", sharedbreath="waves.cyan@0,0*.9 heart.rose@0,.35*.5", calmhands="hand.skin@0,-.35*.65^-.3 hand.skin@0,.35*.65^.3",
    eightarms="arms.amber.8", morningcomes="arms.gold.6 sun.amber.gold@.2,0*.55", bethemorning="sun.gold.amber fist.gold*.55", patientfist="fist.steel clock.amber@.45,.45*.4",
    # Tinker
    colossuspunch="fist.steel*1.0 star.fire.6@.45,.5*.5", escortdrones="drone.steel.cyan@.25,-.25*.75 drone.steel.amber@-.3,.3*.75", pressurevalve="gear.steel.amber cloud.white@.55,.2*.5", overbuilt="exo gear.gold.amber@-.5,.5*.45", fullbattery="bomb@.2,-.35*.6 bomb@-.2,.35*.6 flame.fire@.5,.4*.4", wreckingball="bomb quake@-.55,0*.55", fortressmode="wall.dark.amber exo@.05,0*.7", teaandsteam="soup.white.fire",
    acidflask="flask.lime.steel", firebottle="flask.fire.steel flame.fire@.6,0*.4", catch="flask.rose.steel hand.skin@-.4,.3*.6", chemistry="flask.cyan.steel@0,-.3*.7 flask.violet.steel@0,.4*.6", homunculus="jar.lime.cyan", verysticky="drop.amber@.15,-.3*.8 drop.amber@-.2,.35*.7", growthserum="flask.lime.steel up.white@0,.2*.55", carefullabels="card.white.dark flask.amber.steel@-.1,.2*.55",
    liquidgold="flask.gold.white coin.gold.amber@-.4,.45*.45", goodsoup="soup.wood.amber", catalyst="flask.amber.gold bolt.white*.6", patentpending="book.white.gold gear.steel.amber@-.2,.3*.45", thereaction="flask.fire.steel star.amber.8*1.1", wholeshelf="flask.lime.steel@.35,-.4*.5 flask.fire.steel@.35,.4*.5 flask.violet.steel@-.4,-.4*.5 flask.cyan.steel@-.4,.4*.5", panacea="flask.white.gold plus.rose@-.2,0*.4", soupvictory="soup.gold.fire crown.gold.rose@.45,0*.45",
    # Minstrel
    fivepoints="star.amber note.rose@0,0*.6", supernovasolo="star.fire.8 note.amber*.7", overture="note.amber.x@0,0*.01 note.amber@.1,-.25*.8 note.rose@-.1,.35*.7", showmanship="star.amber@.1,0*.8 mask.white.rose@-.2,0*.55", oneperfectnote="note.white halo.gold@.5,0*.8", grandfinale="note.amber star.rose@.4,-.5*.4 star.cyan@-.3,-.6*.35 star.lime@.5,.6*.35", planetsong="planet.cyan.amber note.white@0,0*.6", harmony="waves.amber@0,0*.9 note.white@.1,.3*.7",
    fanstrike="fan.rose.gold", lookhere="eye.rose petals.pink.5", turnofveil="cloak.white.pink swirl.rose*.8", lightfeet="boots.white.rose petals.pink.4*.9", tidestep="boots.steel.cyan drop.cyan@-.35,.5*.5", petaldance="petals.pink.6 swirl.rose*.6", moonwaltz="moon.cyan petals.white.4*.9", goodrhythm="note.rose fan.cyan.gold@-.3,.3*.45",
    thunderfan="fan.amber.steel bolt.amber*.7", exitpursued="door.rose.gold@0,-.2*.85 boots.white.rose@-.3,.4*.5", changeofmask="mask.white.rose@.1,-.3*.75 mask.rose.dark@-.1,.35*.75", doublemask="mask.gold.dark fan.rose.gold@-.45,0*.5", thousandfans="fan.rose.gold@.1,-.4*.6 fan.amber.gold@.1,.4*.6 fan.white.rose@-.4,0*.65", lastdance="boots.rose.gold star.white.4@.45,.45*.4 petals.pink.5*.95", curtaincall="cloak.rose.gold@0,-.4*.75 cloak.rose.gold@0,.4*.75 star.amber@.1,0*.4", encoreplease="mask.gold.rose up.amber@.4,.5*.45",
    # Wildcaller
    callstag="antlers.gold", stampede="paw.lime@.45,-.4*.5 paw.white@.1,.3*.5 paw.amber@-.3,-.3*.5 paw.lime@-.6,.4*.45", standtogether="paw.white hoop.amber shield.steel.lime@-.4,.45*.4", shepherdseye="eye.lime antlers.gold@.5,0*.45", jointhedots="links.cyan star.amber@.55,-.5*.3", procession="beast.cyan@.25,-.3*.65 beast.white@-.25,.3*.65 star.amber.4@.55,.5*.3", wholenightsky="orb.navy*1.2 star.white.4@.3,.1*.35 star.amber.4@-.3,-.35*.3 star.white.4@-.2,.45*.25", keeperofstars="staff.gold.cyan star.amber@.4,-.45*.4",
    coldhand="hand.cyan snow.white@-.3,.1*.4", callsomebody="ghosts.cyan bell.gold.amber@-.4,.4*.45", lament="ghosts.violet drop.cyan@-.4,.4*.45", candleend="lamp.steel.amber*.9", asip="drop.rose*1.1 swirl.white*.6", smallcurse="skull.violet boots.wood.dark@-.5,.4*.4", lanternlight="lamp.gold.amber halo.amber*1.1", goodcompany="ghosts.white heart.rose@-.2,0*.45",
    gravetide="hand.cyan@-.1,-.4*.6 hand.violet@.1,0*.7 hand.cyan@-.1,.4*.6", fullhouse="door.dark.violet ghosts.white@-.1,.1*.6", deadlight="lamp.dark.violet skull.white@-.1,0*.35", longwick="lamp.gold.violet flame.fire@.5,.4*.4", lastboat="boat.dark.cyan", onecoineach="coin.gold.violet ghosts.cyan@-.35,.3*.5", bothways="boat.wood.amber arc.lime*1.05", quietwater="drop.cyan waves.cyan@-.4,0*.6",
    # Somebody without a calling
    whack="stick.wood.lime star.amber.6@.45,.5*.45", throwastone="stone.steel arc.white*1.05", firstaid="box.white.rose plus.rose@-.15,0*.35", keen="star.amber eye.cyan*.5", kitchensink="pan.steel.wood star.amber.6@.45,-.5*.4", potlid="lid.steel.wood", goodneighbours="hand.skin@0,-.35*.65^-.5 hand.wood@0,.35*.65^.5 heart.rose@-.35,0*.35", bitofeverything="sword.steel.cyan@.2,-.4*.5 bow.wood.steel@.2,.4*.5 book.steel.rose@-.45,-.35*.45 bell.gold.amber@-.45,.4*.45",
    allatonce="sword.steel.amber@0,0*.8 pan.steel.wood@.2,.3*.55 bow.wood.lime@-.2,-.35*.55", runup="boots.wood.amber cloud.white@-.55,-.5*.45", packedlunch="box.lime.white", stubborn="fist.skin*.9 quake@-.6,0*.5", afavour="hand.skin star.amber@.3,.3*.45 paw.lime@-.4,.45*.4", ropetrick="rope.straw", sundaybest="plate.white.amber star.amber@-.1,0*.35", nottoday="heart.rose bolt.white*.6",
    goodstick="stick.gold.lime star.white.4@.5,.45*.5", smallwish="star.amber*.95 star.white.4@.5,-.6*.3 star.white.4@-.5,.6*.3", everybodyplease="arms.lime.6 heart.rose@.1,0*.5", noneoftheabove="hoop.white*.95 stick.wood.lime*.75",
)
NEW["overture"] = "note.amber@.1,-.25*.8 note.rose@-.1,.35*.7"
# ten more for everybody, and all that the gunners and the summoners do
NEW.update(
    shieldrush="shield.steel.rose arc.amber@.2,-.2*.8 star.white.4@.45,.5*.4", stiffupperlip="helm.steel.gold up.cyan@.45,.5*.4", pinnail="sword.steel.gold^2.36 star.amber.6@-.6,0*.4", interpose="hand.skin@0,-.3*.75 shield.steel.cyan@0,.3*.65", drawbridge="door.wood.steel^1.2 links.steel.2@.3,.4*.6",
    fourwalls="wall.gold.cyan*.75 hoop.gold*1.1", headlong="helm.dark.rose swirl.white@-.4,-.3*.6", skysplit="great.steel.cyan cloud.steel@.55,-.3*.55 bolt.amber@-.3,.45*.5", rollingthunder="bolt.amber@0,-.5*.6 bolt.amber*.8 bolt.white@0,.5*.6", landslide="stone.wood@.4,-.4*.6 stone.steel@0,.1*.75 stone.wood@-.5,.5*.55",
    static="hand.skin bolt.cyan@.3,.3*.55", glassskin="cloak.white.cyan shard.cyan@-.1,.4*.5", pinhole="hole*.55 star.white.4*1.0", orbitals="planet.violet.rose*.6 orb.white@.55,-.4*.25 orb.amber@-.5,.5*.25 orb.cyan@.4,.6*.25", starfeed="orb.dark*.8 star.amber@.5,.5*.35 star.white@-.4,-.5*.35 star.rose@.55,-.4*.3",
    theedge="hole boots.dark.rose@.4,-.3*.5", threematches="stick.straw.fire@0,-.4*.65 stick.straw.fire*.65 stick.straw.fire@0,.4*.65", icestep="boots.white.cyan snow.cyan@-.4,.45*.45", balllightning="orb.amber*.8 bolt.white*.9", fourseasons="petals.pink.4@.4,-.4*.5 sun.amber.gold@.4,.4*.42 petals.fire.4@-.4,-.4*.5 snow.cyan@-.4,.4*.45",
    pinpoint="cloak.dark.rose arrow.steel*.9", trailmix="soup.wood.straw drop.rose@.5,.3*.25", splitwillow="arrow.lime@.25,.25*.8 arrow.steel@-.15,-.15*.8", ironrain="arrow.steel@.1,-.5*.75^-1.57 arrow.steel@-.1,0*.75^-1.57 arrow.steel@.1,.5*.75^-1.57", skewer="arrow.steel orb.lime@-.25,-.25*.3 orb.rose@.05,.05*.3", curvature="planet.cyan.amber@-.35,-.2*.7 arrow.amber@.4,.2*.7",
    peck="bird.dark.amber eye.rose@-.45,.35*.4", updraught="swirl.white@-.3,0*.8 bird.wood.gold@.4,0*.55", arrowwaltz="arrow.lime*.75^.0 arrow.steel*.75^1.57 arrow.lime*.75^3.14 arrow.steel*.75^4.71", kingofbirds="bird.gold.amber crown.gold.rose@.6,-.4*.4",
    pocketknife="dagger.steel.wood arc.white*1.05", slipaway="boots.dark.violet cloud.steel@-.4,-.4*.5", throughyou="ghosts.violet blade.steel.rose", nightshift="lamp.steel.dark moon.rose@.4,.5*.4", collectthedue="scythe coin.gold.amber@-.4,-.35*.5", onestroke="heart.rose*.85 blade.steel.white*1.05",
    marbles="orb.cyan@-.3,-.45*.4 orb.rose@.3,-.1*.45 orb.lime@-.35,.3*.4 orb.amber@.3,.55*.3", knockout="flask.violet.gold cloud.lime@.6,.2*.45", threecups="soup.gold.dark@-.2,-.55*.45^3.14 soup.gold.dark@.2,0*.45^3.14 soup.gold.dark@-.2,.55*.45^3.14", everybodysomebody="hand.skin@.1,-.3*.7^-1.2 mask.white.rose@0,.4*.6",
    smallcandle="candle.white.gold", tuckin="box.cyan.white@-.2,0*1.0 moon.straw@.55,.4*.4", windowlight="door.wood.gold sun.amber.gold@.1,0*.45", cleanpage="page.white.amber plus.lime@-.2,.3*.35", halothrow="halo.amber@.1,.1*1.1 star.white.4@-.45,-.45*.4", noonbell="bell.gold.amber sun.amber.gold@.55,.5*.4",
    knockknock="fist.gold@.1,-.3*.65 door.wood.gold@0,.4*.7", bowlofrice="soup.dark.white", cranekick="boots.white.rose@.1,.2*.7^.8 bird.white.rose@-.3,-.3*.6", mountaincame="quake star.white@.6,.1*.35",
    spanner="wrench star.amber.6@.5,.5*.45", oilcan="flask.steel.gold drop.dark@-.5,.5*.45", rivetgun="gun.gold.steel", steamwhistle="bell.gold.steel*.75 cloud.white@.55,.3*.6", drillhead="cone.steel.amber^2.6 gear.steel.amber@.5,-.4*.45", orbitalcrane="beam.amber*.8 magnet@-.3,.35*.6",
    fizz="flask.cyan.gold star.white.8@.55,0*.6", smellingsalts="flask.white.rose waves.lime@.4,.4*.5", shrinkingtonic="flask.violet.steel up.rose@0,.45*.45^3.14", philosophers="soup.gold.fire orb.gold@.5,0*.35",
    stringsnap="lute.steel.wood bolt.rose@.2,.4*.6", hum="note.cyan@.1,0*.75 cloud.white@-.45,-.3*.5", callandresponse="note.rose@.3,-.4*.7 note.cyan@-.3,.4*.7", basssolo="lute.dark.violet waves.rose@-.2,.4*.6", wrongkey="note.violet^3.14 skull.white@.4,.45*.35", encoreofstars="star.amber@.4,-.45*.4 star.white@.5,.4*.4 note.rose@-.2,0*.75",
    ribbonsnare="swirl.rose arc.pink*.7", spinout="swirl.pink fan.rose.gold*.6", falsebow="mask.white.rose@.3,-.2*.7 blade.steel.rose@-.2,.3*.6", showstopper="star.rose.8 hand.white*.7",
    nettles="petals.lime.6 drop.lime@0,0*.35", goodboy="paw.wood heart.rose@-.4,.4*.4", fetch="stick.wood.lime paw.cyan@.45,-.4*.4", antlerring="antlers.white hoop.gold*1.05", longhowl="beast.cyan@-.15,-.1*.85 moon.white@.5,.5*.45", skybear="beast.violet@-.1,0*.85 star.amber.4@.6,-.5*.35 star.white.4@.65,.5*.3",
    pennies="skull.white coin.gold.amber@.1,-.25*.3 coin.gold.amber@.1,.25*.3", chainrattle="links.steel.4 ghosts.cyan@-.3,.4*.45", graveside="petals.white.5@.3,0*.6 stone.steel@-.4,0*.75", tollbell="bell.dark.violet skull.white@-.05,0*.35",
    shoelace="boots.wood.white rope.straw@-.3,.3*.5", runforit="boots.wood.steel swirl.white@-.3,-.4*.6", borrowedspell="book.wood.fire flame.fire@.4,.4*.5", handyman="hammer.steel.wood*.8 wrench@0,.1*.8^1.57", dustpan="lid.steel.wood@-.3,-.3*.6 stick.wood.straw@.2,.2*.8", threejobs="hammer.steel.wood@.3,-.4*.55 pan.steel.wood@.3,.45*.55 book.steel.rose@-.4,0*.55",
    lostproperty="box.wood.gold boots.steel.rose@.45,-.35*.4 clock.cyan@.5,.4*.35", neighbourhoodwatch="lamp.gold.amber eye.cyan@-.45,.45*.4", oneoftheeach="sword.steel.gold@.3,-.4*.45 staff.steel.cyan@.3,.4*.45 bow.wood.steel@-.4,-.4*.45 lute.steel.wood@-.4,.4*.45", oldboots="boots.wood.straw heart.rose@.45,.5*.3",
    # Gunner
    quickshot="gun.steel.wood star.fire.6@.6,.62*.4", steadygrip="gun.steel.wood@.1,.1*.85 hand.skin@-.45,-.45*.5", legshot="boots.wood.dark target.rose@-.1,.1*.55", fanhammer="gun.steel.wood*.85 hand.skin@.4,-.45*.5", diveroll="swirl.straw hat.wood.rose@.3,.1*.55", powderkeg="keg.wood.steel flame.fire@.6,.3*.45",
    firstdraw="gun.gold.dark clock.white@-.4,.45*.45", ricochet="links.gold.3 star.amber.6@.55,-.4*.35", twoirons="gun.steel.wood@.1,.25*.75 gun.dark.rose@-.1,-.25*.75", coolhead="hat.dark.cyan snow.cyan@-.45,.4*.4", pocketsand="hand.skin@-.3,-.3*.7 cloud.straw@.35,.35*.6",
    bulletdance="shell.gold.wood@.35,-.4*.5^.6 shell.gold.wood@.35,.4*.5^-.6 shell.gold.wood@-.4,-.4*.5^2.5 shell.gold.wood@-.4,.4*.5^-2.5", slideshot="boots.wood.gold@-.3,-.2*.7^.6 gun.steel.wood@.3,.3*.6", emptyboth="gun.steel.wood@.2,.25*.7 gun.steel.wood@.2,-.35*.7 shell.gold.wood@-.6,-.1*.3^1.2 shell.gold.wood@-.55,.5*.3^.5", lightheels="boots.wood.gold star.white.4@-.3,-.55*.35", hotbarrels="gun.fire.dark flame.fire@.55,.6*.4",
    deadeyemark="eye.rose target.rose*.95", coinintheair="coin.gold.amber@.2,0*.8 up.white@-.55,0*.45", gunsmoke="cloud.steel@.4,.1*.7 gun.dark.wood@-.25,0*.7", shootout="gun.steel.wood@.4,.4*.45 gun.dark.wood@.4,-.4*.45^1.57 gun.steel.wood@-.4,-.4*.45^3.14 gun.dark.wood@-.4,.4*.45^4.71", steadyheart="heart.rose clock.white*.45",
    highnoon="sun.amber.gold gun.dark.wood@-.15,.05*.65", tenpaces="boots.wood.rose@.3,-.4*.5 boots.wood.rose@-.3,.4*.5^3.14", famouslast="gun.gold.rose@-.2,-.1*.8 cloud.white@.5,.4*.45", wantedposter="page.straw.wood skull.white@.1,0*.45", neverfirst="hat.white.gold star.gold@-.15,0*.4",
    aimedshot="target.cyan shell.gold.wood@0,0*.55^-.78", bayonet="rifle.steel.wood@-.2,-.2*.8 dagger.white.gold@.4,.4*.55", longbarrel="rifle.steel.wood up.lime@.35,-.4*.4", flare="star.fire.8@.4,.3*.55 gun.fire.steel@-.3,-.2*.65", scattergun="rifle.dark.wood star.fire.8@.55,.55*.5 star.amber.4@.7,-.1*.25 star.amber.4@-.05,.7*.25",
    oneshot="shell.gold.steel star.white.4@.5,.4*.4", nightscope="hoop.dark*.9 eye.lime*.75", quietround="shell.dark.violet moon.white@.4,.5*.4", tripwire="links.cyan.2 bomb@-.3,.35*.55", heldbreath="cloud.cyan clock.gold@-.1,0*.5", mortar="cone.dark.steel@-.2,-.2*.8^2.36 shell.gold.fire@.45,.4*.45^-.78", armourpiercing="plate.steel.cyan shell.gold.dark@.1,.1*.6^-.78", sandbags="bags.straw",
    suppressing="rifle.steel.dark hat.wood.lime@.45,-.4*.45", bigammunition="shell.gold.wood@0,-.4*.55 shell.gold.fire@0,.25*.95", lastround="shell.white.gold halo.amber*1.1", bombardment="shell.dark.fire@.35,-.4*.5^2.8 shell.dark.fire@.1,.1*.5^2.8 shell.dark.fire@.4,.5*.5^2.8 flame.fire@-.6,0*.5", bunker="bags.straw@-.35,0*.8 helm.steel.lime@.4,0*.55", tracerround="shell.fire.fire^-.78 arc.fire*.9", oneleft="shell.gold.rose*.8 hoop.gold",
    # Summoner
    quillbolt="quill.white.dark drop.dark@-.5,.4*.4", bookmark="book.steel.rose star.rose.4@.55,.4*.35", callfiend="mask.rose.amber flame.fire@.6,0*.5", goonthen="hand.skin^-.9 mask.rose.amber@.3,.45*.45", chalkcircle="hoop.white*1.05 star.white.5*.65", sharedsupper="soup.wood.fire heart.rose@.55,0*.35", calldoorstop="stone.steel eye.amber@.15,0*.4",
    smallprint="page.white.dark eye.violet@-.2,.3*.45", signature="page.white.steel quill.rose.dark@.1,.2*.7", redink="flask.rose.gold quill.white.rose@.35,.35*.6", emberseal="coin.fire.amber*1.15", calldrake="drake.fire.amber", drakebreath="drake.fire.amber@.2,-.25*.7 flame.fire@-.4,.4*.7^-2.3", borrowedscales="plate.fire.amber drake.fire.amber@.5,.45*.4",
    returntosender="page.white.violet arc.rose*1.1", longleash="links.gold.4 drake.fire.amber@.5,.5*.4", calleidolon="hood.white.amber crown.gold.cyan@.65,0*.4", royalorder="page.gold.dark crown.gold.rose@.45,.35*.5", renegotiate="hand.skin@0,-.35*.65^-.5 hand.rose@0,.35*.65^.5 page.white.dark@-.5,0*.35", thronefall="throne.gold.rose star.white.8@-.75,0*.4", crownclause="crown.gold.rose quill.white.dark@-.3,.3*.6",
    opendoor="door.dark.rose hoop.violet*1.1", callguest="hood.dark.violet door.wood.gold@-.4,.5*.45", finalclause="page.dark.rose blade.steel.rose*.9", mastersvoice="waves.violet mask.rose.amber@0,.45*.45", goodterms="hand.skin@0,-.35*.65^-.5 hand.violet@0,.35*.65^.5",
    callinklings="ink.dark.white@.2,-.35*.6 ink.violet.white@-.3,.35*.6", splash="ink.dark.violet drop.violet@.5,.5*.4", papercut="page.white.steel blade.white.rose*.8", crowdedmargin="page.white.dark ink.dark.white@.45,-.45*.35 ink.violet.white@-.45,.5*.35", blot="ink.dark.violet*1.15",
    callpaperguard="helm.white.dark page.white.dark@-.4,.4*.45", forwardmarch="boots.white.dark up.amber@.45,.4*.45", foldedwall="wall.white.straw", inkrain="drop.dark@.3,-.45*.55 drop.violet@-.1,0*.6 drop.dark@.3,.45*.55 cloud.dark@.65,0*.5", marginalia="tome.white.gold ink.dark.white@.45,.5*.3",
    callquillers="quill.white.rose@0,-.35*.8 quill.white.dark@0,.1*.8 quill.white.violet@0,.5*.8", endofchapter="tome.dark.rose star.violet.8*.45", rollcall="page.white.lime plus.lime@.4,.4*.4", rewrite="quill.white.dark arc.lime*1.1", tidyhand="hand.skin quill.white.dark@.2,.2*.7",
    callchapter="drake.violet.white tome.dark.gold@-.55,0*.6", wholelibrary="book.steel.rose@.4,-.4*.5 book.dark.cyan@.4,.4*.5 book.gold.lime@-.4,-.4*.5 book.wood.amber@-.4,.4*.5", theend="tome.dark.white hole*.6", readaloud="tome.violet.gold waves.amber@.35,.1*.6", overduebooks="book.steel.rose clock.white@-.35,.4*.45")
