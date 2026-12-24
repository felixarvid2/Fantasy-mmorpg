"""Props for six new countries (Copperline, the Comb, the Mirror Flats, the Inkwood, Verdigris, the Morrow) and two guild halls.
Registers into props.P after watch.py. `python countries.py sheet [names]` writes a contact sheet."""
import sys

import watch as W_
from village import *
from isles import rope
from derby import base
from kit import Material

base.RAMP.update(redrock=(38, 8, (0.28, 0.8), 0.115), cactus=(145, 7, (0.28, 0.72), 0.11), wax=(82, 7, (0.46, 0.97), 0.125), honey=(66, 6, (0.5, 0.95), 0.165), ink=(285, 6, (0.09, 0.46), 0.05), liner=(235, 8, (0.38, 1.0), 0.018), navy=(262, 6, (0.2, 0.62), 0.12), salt=(245, 7, (0.6, 1.0), 0.016))
base.MATS.update(redrock=Material("redrock", gain=1.0, bias=0.03, bump=0.5, bump_freq=8), cactus=Material("cactus", gain=1.0, bias=0.04, bump=0.3, bump_freq=12), wax=Material("wax", gain=0.9, bias=0.08, spec=0.3, shine=14),
                 honey=Material("honey", gain=0.72, bias=0.26, spec=0.8, shine=18), ink=Material("ink", gain=0.9, bias=0.02, spec=0.9, shine=18), liner=Material("liner", gain=0.84, bias=0.12, spec=0.35, shine=16), navy=Material("navy", gain=1.0, bias=0.04), salt=Material("salt", gain=0.84, bias=0.14, bump=0.3, bump_freq=7))
rng, DIAG, SIDE = base.rng, unit(V(1, 0, 1)), unit(V(-1, 0, 1))


def ringof(n, off=0.0):
    return [(q, math.cos(q * TAU / n + off), math.sin(q * TAU / n + off)) for q in range(n)]


# ---------------------------------------------------------------- Copperline
def saguaro(seed=0, tall=1.0):
    m, g = KModel(), rng(seed)
    def limb(a, b, r):
        m.capsule(a, b, r, r * 0.9, "cactus", k=0.03)
        d = unit(b - a)
        for q, ca, sa in ringof(9):                       # ribs and spines
            o = frame_from(d, V(0.3, 0.2, 1)) @ V(0, ca, sa) * r * 0.97
            for e in range(5):
                m.capsule(a + (b - a) * (e + 0.5) / 5 + o, a + (b - a) * (e + 0.5) / 5 + o * 1.32, 0.012, 0.003, "wall")
    top = V(0.02, 1.5 * tall, 0)
    limb(V(0, 0, 0), top, 0.17)
    for s, y in ((1, 0.55), (-1, 0.82)):
        d = SIDE * s
        e = V(0, y * tall, 0) + d * 0.42
        limb(V(0, y * tall - 0.05, 0), e, 0.105)
        limb(e, e + V(0, 0.5 * tall + 0.1 * g.random(), 0), 0.105)
        m.sphere(e + V(0, 0.68 * tall, 0), 0.055, "rose")
    for q, ca, sa in ringof(4):
        m.sphere(top + V(0.09 * ca, 0.16, 0.09 * sa), 0.05, "rose" if q % 2 else "amber")
    return m


def mesa(seed=0, r=0.75, h=1.5, neck=0.7):
    """A tower of red rock that the wind has been licking for an age."""
    m, g = KModel(), rng(seed)
    y, x, z = 0.0, 0.0, 0.0
    n = 8
    for q in range(n):
        f = q / (n - 1)
        rr = r * (1 - (1 - neck) * math.sin(f * math.pi * 0.86) ** 1.5) * g.uniform(0.92, 1.06)
        hh = h / n * g.uniform(0.85, 1.15)
        for a, ca, sa in ringof(5, g.uniform(0, 1)):
            m.ellipsoid(V(x + rr * 0.42 * ca, y + hh * 0.55, z + rr * 0.42 * sa), (rr * 0.62, hh * 0.72, rr * 0.62), "redrock" if q % 3 else "sand", k=0.02)
        y += hh
        x, z = x + g.uniform(-0.04, 0.04), z + g.uniform(-0.04, 0.04)
    for a, ca, sa in ringof(6, 0.4):
        s = g.uniform(0.09, 0.2)
        m.ellipsoid(V(r * 1.05 * ca, s * 0.5, r * 1.05 * sa), (s, s * 0.7, s), "redrock")
    return m


def rockarch():
    m, g = KModel(), rng(3)
    for s in (-1, 1):
        for q in range(5):
            p = SIDE * s * (1.15 - 0.05 * q * q * 0.2) + V(0, 0.22 + 0.34 * q, 0)
            m.ellipsoid(p, (0.4 - 0.02 * q, 0.24, 0.4 - 0.02 * q), "redrock" if q % 2 else "sand", k=0.04)
    for q in range(9):
        a = math.pi * (q + 0.5) / 9
        m.ellipsoid(SIDE * (1.02 * math.cos(a)) + V(0, 1.75 + 0.42 * math.sin(a), 0), (0.32, 0.27, 0.32), "redrock" if q % 2 else "sand", k=0.05)
    for q in range(7):
        m.ellipsoid(SIDE * g.uniform(-1.6, 1.6) + DIAG * g.uniform(0.3, 0.6) + V(0, 0.05, 0), (0.13, 0.09, 0.13), "redrock")
    return m


def watertower():
    m = KModel()
    for x in (-1, 1):
        for z in (-1, 1):
            m.capsule((0.62 * x, 0, 0.62 * z), (0.45 * x, 1.75, 0.45 * z), 0.06, None, "wood")
        for y in (0.55, 1.15):
            w = 0.62 - 0.1 * y
            m.capsule((-w, y, w * x), (w, y + 0.4, w * x), 0.03, None, "wood")
            m.capsule((w * x, y, -w), (w * x, y + 0.4, w), 0.03, None, "wood")
    m.box((0, 1.78, 0), (0.72, 0.05, 0.72), "wood", r=0.01)
    m.cyl((0, 1.82, 0), (0, 2.75, 0), 0.66, "plank", r2=0.62)
    for y in (1.95, 2.3, 2.65):
        m.torus((0, y, 0), 0.655, 0.03, "metal")
    m.cyl((0, 2.75, 0), (0, 3.15, 0), 0.76, "roof2", r2=0.06)
    m.sphere((0, 3.18, 0), 0.06, "gold")
    m.capsule((0.45, 1.95, 0.45), (0.85, 1.55, 0.85), 0.06, 0.05, "metal")
    m.capsule((0.85, 1.55, 0.85), (0.85, 1.25, 0.85), 0.055, 0.075, "metal")
    return ruled(m, planks({"plank"}, 0.14), roofing({"roof2"}))


def saloon(sign="amber", coat="roof2"):
    """False front, true back. The doors swing even when nobody has been through them."""
    m = KModel()
    m.box((0, 0.1, 0), (1.45, 0.1, 1.3), "wood", r=0.02)
    m.box((-0.18, 0.95, 0), (1.05, 0.78, 1.2), "plank", r=0.02)
    m.box((0.9, 1.5, 0), (0.06, 1.25, 1.24), coat, r=0.02)              # the front that promises a second floor
    m.box((0.9, 2.78, 0), (0.09, 0.07, 1.32), "wood", r=0.02)
    m.box((0.9, 2.93, 0), (0.07, 0.13, 0.62), coat, r=0.03)
    m.box((-0.18, 1.78, 0), (1.12, 0.06, 1.26), "roof", r=0.02)
    m.box((1.0, 2.35, 0), (0.05, 0.24, 0.88), "wall", r=0.02)
    for q in range(5):
        m.box((1.05, 2.35, -0.62 + 0.31 * q), (0.03, 0.15, 0.09 if q % 2 else 0.11), "dark", r=0.02)
    for q in range(9):
        m.sphere((1.06, 2.64, -0.88 + 0.22 * q), 0.045, sign)
        m.sphere((1.06, 2.07, -0.88 + 0.22 * q), 0.045, sign)
    m.box((1.2, 1.62, 0), (0.36, 0.045, 1.32), "roof", R=rot(pitch=-0.12), r=0.01)   # porch
    for z in (-1.2, -0.5, 0.5, 1.2):
        m.capsule((1.45, 0.15, z), (1.45, 1.58, z), 0.045, None, "wood")
    for z in (-1, 1):
        m.box((0.98, 0.72, 0.17 * z), (0.03, 0.27, 0.15), "wood", r=0.02)
        m.box((1.0, 0.72, 0.17 * z), (0.03, 0.18, 0.09), coat, r=0.01)
        m.box((0.97, 0.95, 0.8 * z), (0.03, 0.3, 0.25), "wood", r=0.01)
        m.box((0.99, 0.95, 0.8 * z), (0.03, 0.25, 0.2), "amber", r=0.01)
        m.box((1.01, 0.95, 0.8 * z), (0.03, 0.25, 0.015), "wood", r=0.0)
        for q in range(4):
            m.capsule((1.45, 0.2, (0.6 + 0.17 * q) * z), (1.45, 0.52, (0.6 + 0.17 * q) * z), 0.02, None, "wall")
        m.capsule((1.45, 0.54, 0.5 * z), (1.45, 0.54, 1.2 * z), 0.03, None, "wood")
    m.box((0.95, 0.72, 0), (0.02, 0.5, 0.32), "dark", r=0.01)
    for q in range(2):
        m.box((-0.75 + 0.8 * q, 0.95, 1.2), (0.22, 0.26, 0.04), "wood", r=0.01)
        m.box((-0.75 + 0.8 * q, 0.95, 1.22), (0.17, 0.21, 0.04), "amber", r=0.01)
    m.cyl((-0.6, 1.8, 0.6), (-0.6, 2.5, 0.6), 0.09, "metal")
    m.cyl((1.3, 0.2, 1.05), (1.3, 0.5, 1.05), 0.13, "wood")
    return ruled(m, planks({"plank"}, 0.15), roofing({"roof"}))


def signal():
    """An arm that says no."""
    m = KModel()
    m.capsule((0, 0, 0), (0, 2.0, 0), 0.055, 0.045, "wall")
    m.cyl((0, 0, 0), (0, 0.12, 0), 0.16, "stone")
    m.box(V(0, 1.75, 0) + SIDE * 0.34, (0.36, 0.09, 0.025), "roof2", R=frame_from(SIDE), r=0.01)
    m.box(V(0, 1.75, 0) + SIDE * 0.55, (0.04, 0.09, 0.03), "wall", R=frame_from(SIDE), r=0.005)
    for y, c in ((1.52, "rose"), (1.32, "lime")):
        m.sphere(V(0, y, 0) + DIAG * 0.07 + SIDE * 0.08, 0.075, c)
        m.torus(V(0, y, 0) + DIAG * 0.05 + SIDE * 0.08, 0.085, 0.02, "metal", axis=DIAG)
    for q in range(6):
        m.capsule(V(0, 0.3 + 0.2 * q, 0) - SIDE * 0.1, V(0, 0.3 + 0.2 * q, 0) + SIDE * 0.1, 0.014, None, "metal")
    m.sphere((0, 2.05, 0), 0.06, "gold")
    return m


def boxcar(coat="roof2"):
    """A wagon that nobody came back for. Long along one axis so it sits on the rails."""
    m = KModel()
    for x in (-0.95, -0.55, 0.55, 0.95):
        for z in (-0.5, 0.5):
            m.cyl((x, 0.2, z), (x, 0.2, z + 0.07 * (1 if z > 0 else -1)), 0.2, "metal")
    m.box((0, 0.42, 0), (1.35, 0.07, 0.6), "dark", r=0.02)
    m.box((0, 1.02, 0), (1.3, 0.55, 0.58), coat, r=0.02)
    for q in range(8):
        m.box((-1.2 + 0.34 * q, 1.02, 0.585), (0.025, 0.54, 0.02), "wood", r=0.0)
    m.box((0.05, 0.98, 0.6), (0.36, 0.48, 0.03), "dark", r=0.01)
    m.box((0.5, 0.98, 0.63), (0.32, 0.48, 0.03), "wood", r=0.01)
    m.capsule((0.2, 0.98, 0.67), (0.8, 1.38, 0.67), 0.02, None, "metal")
    m.capsule((0.2, 1.38, 0.67), (0.8, 0.58, 0.67), 0.02, None, "metal")
    m.box((0, 1.62, 0), (1.38, 0.06, 0.66), "metal", r=0.03)
    for z in (-0.3, 0.3):
        for q in range(3):
            m.box((1.33, 0.7 + 0.3 * q, z), (0.03, 0.02, 0.14), "metal", r=0.0)
    m.capsule((1.32, 0.45, 0), (1.55, 0.45, 0), 0.05, None, "metal")
    return ruled(m, planks({coat}, 0.12))


def skull():
    m = KModel()
    m.ellipsoid((0, 0.18, 0), (0.24, 0.17, 0.19), "wall", R=rot(yaw=-0.6))
    m.capsule((0.1, 0.14, 0.06), (0.36, 0.07, 0.22), 0.11, 0.075, "wall", k=0.04)
    for s in (-1, 1):
        d = unit(V(-0.35, 0, 0.94)) * s
        a = V(-0.02, 0.26, 0) + d * 0.12
        m.capsule(a, a + d * 0.24 + V(0, 0.05, 0), 0.05, 0.04, "sand")
        m.capsule(a + d * 0.24 + V(0, 0.05, 0), a + d * 0.32 + V(0, 0.26, 0), 0.04, 0.008, "sand")
        m.sphere(V(0.17, 0.19, 0.08) + d * 0.1, 0.045, "dark")
    m.ellipsoid((-0.2, 0.03, 0.15), (0.3, 0.05, 0.2), "sand")
    return m


def oreheap():
    m, g = KModel(), rng(5)
    for q in range(26):
        r, a = 0.42 * math.sqrt(g.random()), g.random() * TAU
        s = g.uniform(0.07, 0.14)
        m.ellipsoid((r * math.cos(a), 0.36 * (1 - r / 0.44) + s * 0.4, r * math.sin(a)), (s, s * 0.8, s), ("rust", "redrock", "copper")[q % 3])
    for q in range(5):
        m.sphere((0.3 * math.cos(q * 1.3), 0.2 + 0.03 * q, 0.3 * math.sin(q * 1.3)), 0.045, "amber")
    return m


def tnt():
    m = KModel()
    for x, z in ((-0.1, -0.1), (0.1, -0.08), (0.0, 0.1)):
        m.cyl((x, 0, z), (x, 0.42, z), 0.09, "roof2")
    m.torus((0, 0.14, 0), 0.17, 0.02, "sand")
    m.torus((0, 0.3, 0), 0.17, 0.02, "sand")
    m.capsule((0, 0.42, 0.1), (0.1, 0.56, 0.14), 0.014, None, "wall")
    m.sphere((0.11, 0.59, 0.14), 0.035, "amber")
    return m


def headframe():
    """The mouth of a mine, and the wheel over it."""
    m = KModel()
    for s in (-1, 1):
        m.capsule(SIDE * 0.72 * s, SIDE * 0.42 * s + V(0, 1.15, 0), 0.075, None, "wood")
        m.capsule(SIDE * 0.62 * s + DIAG * -0.7, SIDE * 0.2 * s + V(0, 2.2, 0), 0.06, None, "wood")
        m.capsule(SIDE * 0.62 * s + DIAG * 0.1, SIDE * 0.2 * s + V(0, 2.2, 0), 0.06, None, "wood")
    m.capsule(SIDE * -0.6 + V(0, 1.15, 0), SIDE * 0.6 + V(0, 1.15, 0), 0.08, None, "wood")
    c = V(0, 2.2, 0)
    m.torus(c, 0.42, 0.045, "metal", axis=DIAG)
    for q, ca, sa in ringof(6):
        m.capsule(c, c + SIDE * 0.42 * ca + V(0, 0.42 * sa, 0), 0.02, None, "metal")
    m.ellipsoid(DIAG * -0.55 + V(0, 0.5, 0), (0.85, 0.72, 0.85), "redrock")
    m.ellipsoid(DIAG * 0.02 + V(0, 0.48, 0), (0.16, 0.56, 0.42), "dark", R=frame_from(DIAG))
    m.sphere(DIAG * 0.16 + SIDE * 0.5 + V(0, 0.95, 0), 0.08, "amber")
    for s in (-1, 1):
        m.capsule(DIAG * 0.1 + SIDE * 0.16 * s + V(0, 0.03, 0), DIAG * 1.0 + SIDE * 0.16 * s + V(0, 0.03, 0), 0.025, None, "metal")
    for q in range(4):
        m.capsule(DIAG * (0.25 + 0.2 * q) - SIDE * 0.26, DIAG * (0.25 + 0.2 * q) + SIDE * 0.26, 0.03, None, "wood")
    return m


def f_track(axis=0):
    """One tile of railway. axis 0 runs along x."""
    m = KModel()
    for q in range(3):
        t = -0.34 + 0.34 * q
        m.box((t, 0.012, 0) if not axis else (0, 0.012, t), (0.07, 0.014, 0.4) if not axis else (0.4, 0.014, 0.07), "wood", r=0.005)
    for s in (-0.24, 0.24):
        m.box((0, 0.035, s) if not axis else (s, 0.035, 0), (0.505, 0.018, 0.022) if not axis else (0.022, 0.018, 0.505), "metal", r=0.0)
    return m


# ---------------------------------------------------------------- the Comb
def hexwall(seed=0, h=1.5, wide=3):
    """A stand of wax cells on edge, some capped, some not."""
    m, g = KModel(), rng(seed)
    R = frame_from(DIAG, V(0, 1, 0))
    s = 0.24
    for i in range(-wide, wide + 1):
        top = int((h / s) * (1 - 0.1 * abs(i)) / 1.5 + g.integers(0, 2))
        for j in range(top):
            c = SIDE * i * s * 1.62 + V(0, s * (0.9 + 1.78 * j + 0.89 * (i % 2)), 0) - DIAG * 0.1
            for q in range(6):
                a0, a1 = q * TAU / 6, (q + 1) * TAU / 6
                p0, p1 = c + SIDE * s * math.cos(a0) + V(0, s * math.sin(a0), 0), c + SIDE * s * math.cos(a1) + V(0, s * math.sin(a1), 0)
                m.capsule(p0 + DIAG * 0.12, p1 + DIAG * 0.12, 0.05, None, "wax", k=0.01)
            k = g.random()
            m.cyl(c - DIAG * 0.16, c + DIAG * (0.12 if k > 0.72 else 0.02), s * 0.84, "wax" if k > 0.72 else "honey" if k > 0.3 else "dark")
    m.ellipsoid((0, 0.02, 0), (wide * 0.36, 0.1, wide * 0.3), "wax", R=frame_from(SIDE))
    return m


def waxpillar(seed=0, h=1.7):
    m, g = KModel(), rng(seed)
    m.capsule((0, 0, 0), (0, h, 0), 0.26, 0.17, "wax", k=0.05)
    m.ellipsoid((0, 0.05, 0), (0.46, 0.13, 0.46), "wax", k=0.06)
    for q, ca, sa in ringof(9, 0.3):
        y = g.uniform(0.35, h)
        ln = g.uniform(0.25, 0.7)
        r = 0.27 - 0.08 * y / h
        m.capsule((r * ca, y, r * sa), (r * 1.08 * ca, max(0.05, y - ln), r * 1.08 * sa), 0.05, 0.075, "honey" if q % 3 == 0 else "wax", k=0.02)
    m.ellipsoid((0, h + 0.06, 0), (0.2, 0.13, 0.2), "honey")
    return m


def honeypot(big=1.0):
    m = KModel()
    m.ellipsoid((0, 0.3 * big, 0), (0.32 * big, 0.31 * big, 0.32 * big), "brick")
    m.cyl((0, 0.52 * big, 0), (0, 0.62 * big, 0), 0.2 * big, "brick")
    m.torus((0, 0.62 * big, 0), 0.2 * big, 0.035 * big, "wall")
    m.ellipsoid((0, 0.62 * big, 0), (0.18 * big, 0.05 * big, 0.18 * big), "honey")
    for a, l in ((0.5, 0.3), (1.0, 0.18), (0.1, 0.12)):
        p = V(0.21 * math.cos(a), 0.62, 0.21 * math.sin(a)) * big
        m.capsule(p, p * V(1.45, 1, 1.45) - V(0, l * big, 0), 0.045 * big, 0.06 * big, "honey", k=0.02)
    m.capsule(V(0.0, 0.62, 0) * big, V(-0.22, 1.0, 0.1) * big, 0.022 * big, None, "wood")
    return m


def giantbloom(mat="rose", h=1.35, seed=0):
    """Flowers grow to suit their customers."""
    m, g = KModel(), rng(seed)
    p = V(0, 0, 0)
    for q in range(6):
        n = V(0.07 * math.sin(q * 0.9 + seed), h * (q + 1) / 6, 0.05 * math.cos(q))
        m.capsule(p, n, 0.06, 0.055, "vine")
        p = n
    for a in (0.4, 2.7, 4.4):
        d = V(math.cos(a), 0.55, math.sin(a))
        m.ellipsoid(V(0, h * 0.25, 0) + d * 0.32, (0.34, 0.03, 0.13), "leaf", R=frame_from(d, V(0, 1, 0)))
    n = unit(DIAG * 0.75 + V(0, 0.8, 0))
    F = frame_from(n, SIDE)
    for k_, (cnt, r, s) in enumerate(((9, 0.4, 0.21), (7, 0.24, 0.15))):
        for q, ca, sa in ringof(cnt, 0.3 * k_):
            d = F @ V(0.12 + 0.2 * k_, ca, sa)
            m.ellipsoid(p + d * r, (s, 0.035, s * 0.55), mat if k_ == 0 else "wall", R=frame_from(d, n))
    m.sphere(p + n * 0.07, 0.15, "amber")
    for q, ca, sa in ringof(8):
        m.sphere(p + n * 0.17 + F @ V(0, 0.09 * ca, 0.09 * sa), 0.035, "gold")
    return m


def throne():
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.2, 0), 1.05, "wax", r2=0.95)
    m.cyl((0, 0.2, 0), (0, 0.4, 0), 0.8, "honey", r2=0.72)
    m.ellipsoid((-0.05, 0.6, -0.05), (0.5, 0.26, 0.5), "roof2")
    for q in range(7):
        a = -1.2 + 0.4 * q
        d = -DIAG * math.cos(a) * 0.55 + SIDE * math.sin(a) * 0.7
        t = 1.25 + 0.75 * math.cos(a)
        m.capsule(d + V(0, 0.35, 0), d * 1.15 + V(0, t, 0), 0.13, 0.1, "wax", k=0.02)
        m.sphere(d * 1.16 + V(0, t + 0.16, 0), 0.1, "honey" if q % 2 else "gold")
    for s in (-1, 1):
        m.capsule(SIDE * 0.62 * s + V(0, 0.75, 0), SIDE * 0.55 * s + DIAG * 0.45 + V(0, 0.72, 0), 0.09, None, "gold")
    return m


def f_drip():
    m, g = KModel(), rng(2)
    for q in range(9):
        m.ellipsoid((g.uniform(-0.4, 0.4), 0.01, g.uniform(-0.4, 0.4)), (g.uniform(0.1, 0.3), 0.02, g.uniform(0.1, 0.3)), "honey", k=0.04)
    return m


# ---------------------------------------------------------------- the Mirror Flats
def saltspire(seed=0, h=1.4, col="salt"):
    m, g = KModel(), rng(seed)
    for q in range(7):
        a, t = q * 2.4 + seed, q / 7
        d = unit(V(0.45 * math.cos(a) * (q > 0), 1, 0.45 * math.sin(a) * (q > 0)))
        ln = h * (1 - 0.5 * t) * (1 if q == 0 else g.uniform(0.45, 0.8))
        b = V(0.2 * math.cos(a), 0, 0.2 * math.sin(a)) * (q > 0)
        R = frame_from(d, V(0.3, 0.1, 1))
        for e in range(4):                                # stacked cubes, as salt will
            f = e / 4
            s = (0.19 if q == 0 else 0.13) * (1 - 0.18 * e)
            m.box(b + d * ln * (f + 0.12), (ln * 0.15, s, s), col if e % 3 else "liner", R=R @ rot(roll=0.4 * e + q), r=0.01)
    for q in range(10):
        a = g.random() * TAU
        s = g.uniform(0.04, 0.09)
        m.box((0.45 * math.cos(a), s * 0.7, 0.45 * math.sin(a)), (s, s, s), "salt", R=rot(yaw=g.random() * 3, roll=g.random()), r=0.005)
    return m


def saltheap(s=1.0):
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.72 * s, 0), 0.6 * s, "salt", r2=0.03, k=0.03)
    m.ellipsoid((0, 0.04, 0), (0.66 * s, 0.07, 0.66 * s), "salt", k=0.05)
    m.capsule(V(0.42, 0.1, 0.18) * s, V(0.2, 0.95, 0.4) * s, 0.02, None, "wood")
    m.box(V(0.45, 0.12, 0.16) * s, (0.05, 0.12, 0.09), "metal", R=rot(pitch=0.3), r=0.02)
    return m


def standmirror(broken=False):
    """Just a mirror, standing on the salt, a mile from any wall."""
    m = KModel()
    F = frame_from(DIAG, V(0, 1, 0))
    c = V(0, 1.0, 0)
    m.ellipsoid(c, (0.05, 0.82, 0.5), "gold", R=F)
    m.ellipsoid(c + DIAG * 0.03, (0.045, 0.73, 0.42), "cyan", R=F)
    m.capsule(c + DIAG * 0.075 + SIDE * -0.2 + V(0, 0.1, 0), c + DIAG * 0.07 + SIDE * 0.08 + V(0, 0.45, 0), 0.022, None, "salt")
    m.capsule(c + DIAG * 0.075 + SIDE * -0.18 + V(0, -0.08, 0), c + DIAG * 0.075 + SIDE * 0.2 + V(0, 0.38, 0), 0.014, None, "salt")
    for s in (-1, 1):
        m.capsule(c + SIDE * 0.5 * s, SIDE * 0.56 * s, 0.04, None, "wood")
        m.capsule(SIDE * 0.56 * s - DIAG * 0.28 + V(0, 0.03, 0), SIDE * 0.56 * s + DIAG * 0.28 + V(0, 0.03, 0), 0.04, None, "wood")
        m.sphere(c + SIDE * 0.53 * s, 0.065, "gold")
    m.sphere(c + V(0, 0.86, 0), 0.08, "gold")
    if broken:
        for a, l in ((0.3, 0.5), (1.4, 0.6), (2.6, 0.5), (3.9, 0.55), (5.2, 0.6)):
            p = c + DIAG * 0.08
            m.capsule(p, p + SIDE * l * 0.6 * math.cos(a) + V(0, l * math.sin(a), 0), 0.012, None, "dark")
    return m


def beached():
    """A rowing boat, on salt. There used to be a sea under it, and it is prepared to wait."""
    m = KModel()
    for q in range(13):
        t = -1 + 2 * q / 12
        w = 0.42 * math.sqrt(max(0.02, 1 - t * t * 0.92))
        for e in range(7):
            a = math.pi * (0.05 + 0.9 * e / 6)
            m.box((t * 1.15, 0.36 - 0.3 * math.sin(a) + 0.12 * t * t, w * math.cos(a)), (0.105, 0.035, 0.08), "wood" if e % 2 else "roof", R=rot(roll=math.pi / 2 - a), r=0.01)
    for x in (-0.5, 0.05, 0.55):
        m.box((x, 0.34, 0), (0.08, 0.025, 0.36), "wood", r=0.01)
    m.capsule((-0.3, 0.42, -0.3), (0.6, 0.5, 0.75), 0.025, None, "wall")
    m.box((0.72, 0.51, 0.86), (0.16, 0.015, 0.06), "wall", R=rot(yaw=-0.85), r=0.01)
    return m


def saltwindmill():
    m = KModel()
    for x in (-1, 1):
        for z in (-1, 1):
            m.capsule((0.42 * x, 0, 0.42 * z), (0.08 * x, 2.1, 0.08 * z), 0.035, None, "metal")
    for q in range(4):
        y = 0.4 + 0.42 * q
        w = 0.42 - 0.34 * y / 2.1
        for s in (-1, 1):
            m.capsule((-w, y, w * s), (w, y, w * s), 0.02, None, "metal")
            m.capsule((w * s, y, -w), (w * s, y, w), 0.02, None, "metal")
    h = V(0, 2.15, 0) + DIAG * 0.16
    for q, ca, sa in ringof(12):
        u, v = SIDE * ca + V(0, sa, 0), -SIDE * sa + V(0, ca, 0)
        B = np.stack([u, unit(v + DIAG * 0.5), unit(np.cross(u, unit(v + DIAG * 0.5)))], 1).astype(f32)
        m.box(h + u * 0.38, (0.2, 0.075, 0.014), "wall" if q % 3 else "roof2", R=B, r=0.0)
    m.torus(h, 0.56, 0.016, "metal", axis=DIAG)
    m.sphere(h + DIAG * 0.05, 0.075, "gold")
    m.capsule(h, h - DIAG * 0.65, 0.025, None, "metal")
    m.box(h - DIAG * 0.72, (0.16, 0.16, 0.015), "roof2", R=frame_from(DIAG, V(0, 1, 0)), r=0.0)
    return m


def tideclock():
    """A post with the height of the sea marked on it. The highest mark is over your head."""
    m = KModel()
    m.box((0, 1.0, 0), (0.09, 1.0, 0.09), "wall", r=0.01)
    for q in range(8):
        m.box(V(0.09, 0.25 + 0.23 * q, 0.09) * V(1, 1, 1), (0.03, 0.016, 0.03), "roof2" if q % 4 == 3 else "dark", r=0.0)
        m.box((0.1, 0.25 + 0.23 * q, 0), (0.01, 0.016, 0.09), "roof2" if q % 4 == 3 else "dark", r=0.0)
    m.torus((0, 1.75, 0), 0.17, 0.03, "sand")
    m.cyl((0, 2.0, 0), (0, 2.2, 0), 0.17, "roof", r2=0.02)
    for q, ca, sa in ringof(5):
        m.box((0.25 * ca, 0.05, 0.25 * sa), (0.09, 0.09, 0.09), "salt", R=rot(yaw=q, roll=0.5 * q), r=0.01)
    return m


# ---------------------------------------------------------------- the Inkwood
def inktree(seed=0, h=1.5, leaves="paper"):
    """Drawn, by a hand that had not quite decided on where the branches went."""
    m, g = KModel(), rng(seed)
    tips = []
    def grow(p, d, l, r, n):
        for q in range(3):
            d = unit(d + V(g.uniform(-0.25, 0.25), 0.08, g.uniform(-0.25, 0.25)))
            e = p + d * l / 3
            m.capsule(p, e, r, r * 0.86, "ink", k=0.012)
            p, r = e, r * 0.86
        if n == 0:
            tips.append((p, d))
            return
        for s in range(3 if n > 1 else 2):
            a = g.uniform(0, TAU)
            grow(p, unit(d + V(0.85 * math.cos(a), 0.2, 0.85 * math.sin(a))), l * 0.66, r * 0.72, n - 1)
    grow(V(0, 0, 0), V(0.05, 1, 0), h * 0.62, 0.13, 3)
    for q, ca, sa in ringof(6, 0.2):
        m.capsule((0, 0.08, 0), (0.42 * ca, 0.0, 0.42 * sa), 0.08, 0.012, "ink", k=0.03)
    if leaves:
        for p, d in tips:                                 # leaves are pages, dog-eared
            for q in range(3):
                e = unit(d + V(g.uniform(-0.8, 0.8), g.uniform(-0.5, 0.5), g.uniform(-0.8, 0.8)))
                R = frame_from(e, V(g.uniform(-0.6, 0.6), 1, g.uniform(-0.6, 0.6)))
                m.box(p + e * 0.13, (0.11, 0.009, 0.08), leaves if (q + int(p[1] * 10)) % 7 else "rose", R=R, r=0.0)
    return m


def pagestack(seed=0, n=16, s=0.55, lean=0.05):
    m, g = KModel(), rng(seed)
    x = z = 0.0
    for q in range(n):
        x, z = x + g.uniform(-lean, lean), z + g.uniform(-lean, lean)
        k = q % 5 == 4
        m.box((x, 0.055 + 0.105 * q, z), (s * g.uniform(0.86, 1.0), 0.046, s * 0.78), ("roof2", "roof", "cloth", "leaf2")[q // 5 % 4] if k else "paper", R=rot(yaw=g.uniform(-0.3, 0.3)), r=0.012)
        if not k:
            m.box((x, 0.055 + 0.105 * q, z), (s * 0.97, 0.008, s * 0.76), "wall", R=rot(yaw=g.uniform(-0.3, 0.3)), r=0.0)
    return m


def bigpencil(col="amber", lean=0.5):
    m = KModel()
    d = unit(V(0.35 * lean, 1, -0.5 * lean))
    R = frame_from(d, V(1, 0, 0.3))
    body = "roof2" if col == "rose" else "gold"
    for q, ca, sa in ringof(6):
        m.capsule(R @ V(0.0, 0.09 * ca, 0.09 * sa) - d * 0.1, R @ V(0, 0.09 * ca, 0.09 * sa) + d * 1.5, 0.06, None, body, k=0.008)
    m.cyl(d * 1.5, d * 1.82, 0.145, "wood", r2=0.045)
    m.cyl(d * 1.82, d * 1.95, 0.045, "ink", r2=0.006)
    m.ellipsoid((0, 0.0, 0), (0.42, 0.07, 0.36), "ink", k=0.03)
    return m


def inkwell():
    m = KModel()
    m.box((0, 0.24, 0), (0.34, 0.24, 0.34), "cyan", r=0.09)
    m.box((0, 0.2, 0), (0.345, 0.14, 0.345), "ink", r=0.08)
    m.cyl((0, 0.46, 0), (0, 0.64, 0), 0.17, "cyan")
    m.torus((0, 0.64, 0), 0.17, 0.035, "gold")
    m.ellipsoid((0, 0.64, 0), (0.15, 0.03, 0.15), "ink")
    p, d = V(0.02, 0.6, 0), unit(V(-0.35, 1, 0.45))
    m.capsule(p, p + d * 1.15, 0.022, 0.014, "wall")
    R = frame_from(d, V(1, 0.2, 0.6))
    for q in range(9):
        w = 0.17 * math.sin(0.5 + q * 0.29)
        for s in (-1, 1):
            m.ellipsoid(p + d * (0.45 + 0.085 * q) + R @ V(0.02, 0, w * 0.55 * s), (0.1, 0.014, w * 0.6), "salt" if q % 4 else "violet", R=R @ rot(yaw=0.4 * s))
    return m


def openbook(col="roof2"):
    """A book lying open. It is the size of a dining table, and it is a dining table."""
    m = KModel()
    F = np.stack([DIAG, V(0, 1, 0), np.cross(DIAG, V(0, 1, 0))], 1).astype(f32)
    m.box((0, 0.05, 0), (0.55, 0.04, 0.95), col, R=F, r=0.02)
    for s in (-1, 1):
        for q in range(6):
            t = (q + 0.5) / 6
            m.box(SIDE * s * t * 0.86 + V(0, 0.1 + 0.12 * math.sin(t * math.pi * 0.9), 0), (0.49, 0.035, 0.085), "paper", R=F @ rot(roll=-0.3 * s * math.cos(t * math.pi * 0.9)), r=0.005)
        for q in range(6):
            m.box(SIDE * s * 0.45 + DIAG * (-0.36 + 0.13 * q) + V(0, 0.258, 0), (0.018, 0.006, 0.28 - 0.1 * (q == 5)), "ink", R=F, r=0.0)
    m.box(DIAG * 0.52 + SIDE * 0.06 + V(0, 0.12, 0), (0.18, 0.012, 0.035), "rose", R=F, r=0.0)
    return m


def crumple(seed=0, s=0.42):
    m, g = KModel(), rng(seed)
    for q in range(16):
        d = unit(V(*g.normal(size=3)))
        R = frame_from(d, unit(V(*g.normal(size=3)) + V(0.01, 0.02, 0.03)))
        m.box(V(0, s * 0.85, 0) + d * s * 0.55, (s * 0.4, s * 0.42, s * 0.42), "paper", R=R, r=0.0)
    for q in range(3):
        m.capsule((s * 0.62, s * (0.7 + 0.2 * q), s * 0.2), (s * 0.2, s * (0.75 + 0.2 * q), s * 0.72), 0.014, None, "ink")
    return m


def gallowsletters(i=0):
    """Type, cast in lead, as big as a door: they have fallen where they fell."""
    m = KModel()
    F = frame_from(DIAG, V(0, 1, 0)) @ rot(pitch=(0.0, 0.16, -0.1)[i])
    c = V(0, 0.62, 0)
    def bar(y0, z0, y1, z1, r=0.09):
        m.capsule(c + F @ V(0.02, y0, z0), c + F @ V(0.02, y1, z1), r, None, "slate")
        m.capsule(c + F @ V(0.09, y0, z0), c + F @ V(0.09, y1, z1), r * 0.72, None, "metal")
    m.box(c + F @ V(-0.12, 0, 0), (0.1, 0.62, 0.5), "slate", R=F, r=0.02)
    if i == 0:
        bar(0.42, 0, -0.42, -0.3), bar(0.42, 0, -0.42, 0.3), bar(-0.12, -0.18, -0.12, 0.18)
    elif i == 1:
        bar(0.42, -0.26, 0.42, 0.26), bar(0.42, -0.26, -0.42, 0.26), bar(-0.42, -0.26, -0.42, 0.26)
    else:
        bar(0.42, 0.2, -0.42, 0.2), bar(0.42, 0.2, 0.34, -0.2), bar(0.34, -0.2, 0.06, -0.2), bar(0.06, -0.2, 0.0, 0.2), bar(0.0, 0.2, -0.42, -0.26)
    return m


def f_blot(seed=0):
    m, g = KModel(), rng(seed)
    m.ellipsoid((0, 0.008, 0), (0.3, 0.016, 0.27), "ink", k=0.04)
    for q in range(9):
        a, r = g.random() * TAU, g.uniform(0.25, 0.46)
        s = g.uniform(0.03, 0.09)
        m.ellipsoid((r * math.cos(a), 0.008, r * math.sin(a)), (s, 0.012, s), "ink", k=0.05)
    return m


# ---------------------------------------------------------------- Verdigris
def ruined(P_, m, seed, n=16, mat="vine"):
    g = rng(seed)
    for q in range(n):
        p = P_(g)
        for e in range(5):
            o = p + V(g.uniform(-0.05, 0.05), -0.11, g.uniform(-0.05, 0.05))
            m.capsule(p, o, 0.026, 0.02, mat)
            if e % 2 == 0:
                m.ellipsoid(o, (0.06, 0.02, 0.045), "leaf", R=frame_from(unit(V(g.uniform(-1, 1), 0.3, g.uniform(-1, 1))), V(0, 1, 0)))
            p = o


def stela(seed=0):
    """A king, in copper, holding something nobody can identify. Green with age."""
    m = KModel()
    F = frame_from(DIAG, V(0, 1, 0))
    c = V(0, 0.95, 0)
    m.box((0, 0.1, 0), (0.42, 0.1, 0.5), "stone", R=F @ rot(pitch=0), r=0.03)
    m.box(c, (0.16, 0.85, 0.4), "copper", R=F, r=0.04)
    m.box(c + F @ V(0.13, 0.45, 0), (0.09, 0.2, 0.2), "copper_l", R=F, r=0.05)
    for z in (-1, 1):
        m.box(c + F @ V(0.22, 0.49, 0.09 * z), (0.03, 0.03, 0.045), "amber", R=F, r=0.01)
        m.box(c + F @ V(0.13, 0.76, 0.16 * z), (0.06, 0.14, 0.07), "gold", R=F @ rot(roll=-0.3 * z), r=0.02)
        m.box(c + F @ V(0.12, 0.0, 0.3 * z), (0.06, 0.24, 0.05), "copper_l", R=F, r=0.02)
        m.torus(c + F @ V(0.14, 0.36, 0.25 * z), 0.06, 0.025, "gold", axis=DIAG)
    m.box(c + F @ V(0.23, 0.38, 0), (0.02, 0.025, 0.09), "dark", R=F, r=0.0)
    m.box(c + F @ V(0.12, 0.76, 0), (0.07, 0.2, 0.1), "gold", R=F, r=0.02)
    for q in range(3):
        m.box(c + F @ V(0.16, 0.05 - 0.2 * q, 0), (0.03, 0.06, 0.19), "gold" if q % 2 == 0 else "copper_l", R=F, r=0.02)
    ruined(lambda g: c + F @ V(0.17, 0.75, g.uniform(-0.4, 0.4)), m, seed + 1, 6)
    return m


def stepped():
    """The top of a pyramid. The rest is underneath you."""
    m, g = KModel(), rng(9)
    for q in range(4):
        w = 1.55 - 0.32 * q
        m.box((0, 0.2 + 0.4 * q, 0), (w, 0.2, w), "copper", r=0.03)
        m.box((0, 0.39 + 0.4 * q, 0), (w + 0.03, 0.03, w + 0.03), "gold" if q == 3 else "copper_l", r=0.01)
        for s in range(3):
            for e in range(2):
                m.box((w * 0.98 + 0.12 - 0.11 * e, 0.07 + 0.4 * q + 0.2 * e, 0), (0.12, 0.07, 0.36), "stone", r=0.01)
    m.box((0, 2.0, 0), (0.42, 0.42, 0.42), "stone", r=0.02)
    m.box((0.36, 1.9, 0), (0.1, 0.3, 0.17), "dark", r=0.02)
    m.box((0, 2.45, 0), (0.52, 0.07, 0.52), "gold", r=0.02)
    m.sphere((0, 2.66, 0), 0.17, "cyan")
    m.torus((0, 2.66, 0), 0.25, 0.03, "gold", axis=DIAG)
    ruined(lambda g_: (lambda k, s: V(1.58 - 0.32 * k, 0.4 + 0.4 * k, s) if g_.random() < 0.5 else V(s, 0.4 + 0.4 * k, 1.58 - 0.32 * k))(g_.integers(0, 3), g_.uniform(-0.9, 0.9)), m, 4, 22)
    return ruled(m, masonry({"copper", "stone"}, 0.4, 0.2))


def geararch():
    m = KModel()
    for s in (-1, 1):
        m.box(SIDE * 1.0 * s + V(0, 0.8, 0), (0.24, 0.8, 0.24), "copper", R=frame_from(DIAG, V(0, 1, 0)), r=0.03)
        m.box(SIDE * 1.0 * s + V(0, 1.62, 0), (0.3, 0.06, 0.3), "gold", R=frame_from(DIAG, V(0, 1, 0)), r=0.02)
    c = V(0, 1.75, 0)
    for q in range(11):                                   # half a cog the size of a house
        a = math.pi * q / 10
        p = c + SIDE * math.cos(a) * 1.0 + V(0, math.sin(a) * 1.0, 0)
        m.sphere(p, 0.19, "brass", k=0.05)
        d = SIDE * math.cos(a) + V(0, math.sin(a), 0)
        m.box(p + d * 0.24, (0.11, 0.12, 0.11), "brass", R=frame_from(d, DIAG), r=0.02)
    ruined(lambda g: (lambda a: c + SIDE * math.cos(a) * 1.0 + V(0, math.sin(a) - 0.15, 0) + DIAG * 0.1)(g.uniform(0.2, 2.9)), m, 6, 14)
    return ruled(m, masonry({"copper"}, 0.3, 0.2))


def canopytree(seed=0, h=2.2):
    m, g = KModel(), rng(seed)
    m.capsule((0, 0, 0), (0.05, h, 0), 0.2, 0.13, "bark", k=0.05)
    for q, ca, sa in ringof(6, seed):                     # buttress roots
        for e in range(4):
            m.capsule((0.1 * ca, 0.7 - 0.16 * e, 0.1 * sa), ((0.2 + 0.13 * e) * ca, 0.0, (0.2 + 0.13 * e) * sa), 0.05, 0.04, "bark", k=0.04)
    for q, ca, sa in ringof(5, seed * 2.0):
        e = V(0.75 * ca, h + 0.18 + 0.12 * (q % 2), 0.75 * sa)
        m.capsule((0.05, h - 0.2, 0), e, 0.07, 0.03, "bark", k=0.03)
        for w in range(26):
            a, u = w * 2.4, math.sqrt((w + 0.5) / 26)
            p = e + V(0.42 * u * math.cos(a), 0.2 * (1 - u * u) + g.uniform(-0.03, 0.03), 0.42 * u * math.sin(a))
            m.ellipsoid(p, (0.13, 0.035, 0.085), "lfj" if w % 6 else "lf", R=rot(yaw=a, pitch=g.uniform(-0.4, 0.2)))
    for q in range(5):
        a = q * 1.25 + seed
        p = V(0.6 * math.cos(a), h + 0.1, 0.6 * math.sin(a))
        rope(m, p, p + V(0.05, -g.uniform(0.7, 1.4), 0.05), 0.0, 0.02, "vine", 5)
    for q in range(3):
        m.sphere((0.24 * math.cos(q * 2 + 0.5), h * 0.6 + 0.2 * q, 0.24 * math.sin(q * 2 + 0.5)), 0.07, "rose")
    return m


def fallenbell():
    m = KModel()
    F = rot(pitch=1.15, yaw=-0.7)
    c = V(-0.1, 0.42, 0)
    p = c + F @ V(0, 0.55, 0)
    for y0, r0, y1, r1 in ((0.5, 0.16, 0.3, 0.34), (0.3, 0.34, -0.15, 0.4), (-0.15, 0.4, -0.5, 0.58)):
        m.cyl(c + F @ V(0, y0, 0), c + F @ V(0, y1, 0), r0, "copper", r2=r1)
    m.torus(c + F @ V(0, -0.5, 0), 0.56, 0.05, "gold", axis=F @ V(0, 1, 0))
    m.torus(c + F @ V(0, 0.1, 0), 0.37, 0.03, "gold", axis=F @ V(0, 1, 0))
    m.cyl(c + F @ V(0, -0.49, 0), c + F @ V(0, -0.52, 0), 0.5, "dark")
    m.torus(p, 0.1, 0.035, "gold", axis=F @ V(1, 0, 0))
    ruined(lambda g: c + V(g.uniform(-0.4, 0.3), 0.42, g.uniform(-0.3, 0.4)), m, 3, 7)
    return m


def wireheap():
    m, g = KModel(), rng(7)
    for q in range(11):
        c = V(g.uniform(-0.22, 0.22), 0.1 + 0.05 * q * 0.7, g.uniform(-0.22, 0.22))
        m.torus(c, g.uniform(0.2, 0.36), 0.04, "rust" if q % 3 else "copper", axis=unit(V(g.uniform(-0.5, 0.5), 1, g.uniform(-0.5, 0.5))))
    m.sphere((0.1, 0.55, 0.12), 0.07, "cyan")
    return m


# ---------------------------------------------------------------- the Morrow
def podrow(state=0):
    """A sleeper in a bed. State 0: lit; 1: open and empty; 2: dark."""
    m = KModel()
    up = unit(V(0, 1, 0) - DIAG * 0.38)
    n = unit(np.cross(up, SIDE))
    n = n if n @ DIAG > 0 else -n
    F = np.stack([n, up, SIDE], 1).astype(f32)
    c = V(0, 0.86, 0)
    P_ = lambda x, y, z: c + F @ V(x, y, z)
    m.box((0, 0.13, 0), (0.4, 0.13, 0.4), "liner", R=rot(yaw=-0.785), r=0.05)
    m.capsule(P_(-0.06, -0.42, 0), P_(-0.06, 0.42, 0), 0.36, None, "liner")
    m.capsule(P_(0.07, -0.38, 0), P_(0.07, 0.4, 0), 0.27, None, "navy")
    m.ellipsoid(P_(0.24, 0.42, 0), (0.07, 0.12, 0.2), "salt", R=F)
    if state != 1:
        m.sphere(P_(0.34, 0.4, 0), 0.12, "sand")
        m.ellipsoid(P_(0.31, 0.47, 0), (0.11, 0.11, 0.14), "leaf2", R=F)
        for z in (-1, 1):
            m.capsule(P_(0.45, 0.39, 0.03 * z), P_(0.45, 0.39, 0.07 * z), 0.012, None, "dark")
        m.ellipsoid(P_(0.24, -0.05, 0), (0.15, 0.36, 0.19), "salt", R=F)
        m.box(P_(0.36, 0.2, 0), (0.03, 0.05, 0.17), "cyan", R=F, r=0.02)
    else:
        m.ellipsoid(P_(0.27, -0.2, 0.06), (0.1, 0.14, 0.2), "salt", R=F)
    g = ("cyan", "liner", "slate")[state]
    H = F if state != 1 else F @ rot(yaw=1.15)
    o = P_(0.16, 0, 0) if state != 1 else P_(0.1, 0, 0.34)
    w = 0 if state != 1 else 0.3
    for y in (-0.34, 0.0, 0.62):                          # the lid is three ribs and a rim: you can see who is in
        for q in range(8):
            a0, a1 = math.pi * q / 8, math.pi * (q + 1) / 8
            m.capsule(o + H @ V(0.33 * math.sin(a0), y, w + 0.29 * math.cos(a0)), o + H @ V(0.33 * math.sin(a1), y, w + 0.29 * math.cos(a1)), 0.02, None, g)
    for z in (-1, 1):
        m.capsule(o + H @ V(0, -0.4, w + 0.3 * z), o + H @ V(0, 0.62, w + 0.3 * z), 0.032, None, "metal")
        m.sphere(P_(0.3, -0.62, 0.16 * z), 0.05, ("cyan", "amber", "dark")[state])
    m.box(P_(0.25, -0.62, 0), (0.05, 0.07, 0.24), "metal", R=F, r=0.02)
    return m


def shipcolumn():
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.16, 0), 0.34, "navy")
    m.cyl((0, 0.16, 0), (0, 1.95, 0), 0.2, "liner", r2=0.17)
    for q, ca, sa in ringof(8):
        m.capsule((0.205 * ca, 0.2, 0.205 * sa), (0.178 * ca, 1.9, 0.178 * sa), 0.022, None, "gold" if q % 2 else "liner")
    m.cyl((0, 1.95, 0), (0, 2.2, 0), 0.17, "liner", r2=0.42)
    m.torus((0, 2.2, 0), 0.41, 0.035, "gold")
    m.torus((0, 1.93, 0), 0.19, 0.03, "cyan")
    return m


def reception():
    m = KModel()
    for q in range(9):
        a = -1.1 + 2.2 * q / 8
        d = DIAG * math.cos(a) + SIDE * math.sin(a)
        F = np.stack([d, V(0, 1, 0), np.cross(d, V(0, 1, 0))], 1).astype(f32)
        m.box(d * 0.85 - DIAG * 0.35 + V(0, 0.4, 0), (0.07, 0.4, 0.16), "navy" if q % 2 else "liner", R=F, r=0.02)
        m.box(d * 0.85 - DIAG * 0.35 + V(0, 0.83, 0), (0.17, 0.035, 0.17), "marble", R=F, r=0.015)
        m.box(d * 0.93 - DIAG * 0.35 + V(0, 0.1, 0), (0.02, 0.03, 0.16), "cyan", R=F, r=0.0)
    b = DIAG * 0.5 + SIDE * 0.3 + V(0, 0.88, 0)
    m.ellipsoid(b, (0.085, 0.07, 0.085), "gold")
    m.sphere(b + V(0, 0.09, 0), 0.02, "metal")
    e = DIAG * 0.42 - SIDE * 0.32 + V(0, 0.9, 0)
    m.box(e, (0.12, 0.02, 0.17), "paper", R=rot(yaw=-0.7), r=0.0)
    return m


def buffet():
    """Breakfast, laid out for eight in the morning. It is always nearly eight in the morning."""
    m = KModel()
    m.box((0, 0.4, 0), (0.42, 0.03, 0.95), "salt", r=0.01)
    m.box((0, 0.2, 0), (0.4, 0.2, 0.93), "salt", r=0.02)
    for q in range(7):
        m.box((0.405, 0.33, -0.8 + 0.27 * q), (0.015, 0.06, 0.1), "navy", R=rot(roll=0.785), r=0.0)
    m.ellipsoid((0.05, 0.46, -0.6), (0.2, 0.17, 0.2), "metal")
    m.sphere((0.05, 0.65, -0.6), 0.03, "gold")
    for q in range(3):
        m.cyl((0.05, 0.44 + 0.13 * q, 0.05), (0.05, 0.46 + 0.13 * q, 0.05), 0.24 - 0.06 * q, "gold")
        for w, ca, sa in ringof(6 - q):
            m.sphere((0.05 + (0.17 - 0.05 * q) * ca, 0.5 + 0.13 * q, 0.05 + (0.17 - 0.05 * q) * sa), 0.05, ("rose", "amber", "leaf2")[(w + q) % 3])
    m.cyl((0.0, 0.43, 0.62), (0.0, 0.72, 0.62), 0.09, "metal", r2=0.05)
    m.capsule((0.05, 0.6, 0.66), (0.17, 0.7, 0.75), 0.022, None, "metal")
    for z in (0.42, 0.82):
        m.cyl((0.22, 0.43, z), (0.22, 0.5, z), 0.05, "salt")
    return m


def grandclock():
    """The ship's clock. It has said 07:59 for four hundred years."""
    m = KModel()
    F = np.stack([DIAG, V(0, 1, 0), np.cross(DIAG, V(0, 1, 0))], 1).astype(f32)
    m.box((0, 0.2, 0), (0.34, 0.2, 0.55), "marble", R=F, r=0.03)
    m.box((0, 1.0, 0), (0.17, 0.65, 0.24), "navy", R=F, r=0.03)
    m.box(DIAG * 0.17 + V(0, 0.95, 0), (0.02, 0.45, 0.13), "dark", R=F, r=0.02)
    m.capsule(DIAG * 0.2 + V(0, 1.3, 0), DIAG * 0.2 + V(0, 0.75, 0) + SIDE * 0.05, 0.016, None, "gold")
    m.sphere(DIAG * 0.21 + V(0, 0.72, 0) + SIDE * 0.05, 0.075, "gold")
    c = V(0, 2.1, 0)
    m.cyl(c - DIAG * 0.12, c + DIAG * 0.14, 0.56, "gold")
    m.cyl(c + DIAG * 0.12, c + DIAG * 0.165, 0.48, "salt")
    for q, ca, sa in ringof(12):
        m.sphere(c + DIAG * 0.17 + SIDE * 0.4 * ca + V(0, 0.4 * sa, 0), 0.034 if q % 3 == 0 else 0.02, "navy")
    m.capsule(c + DIAG * 0.19, c + DIAG * 0.19 + V(0, 0.37, 0) + SIDE * 0.04, 0.02, None, "navy")
    m.capsule(c + DIAG * 0.19, c + DIAG * 0.19 + V(0, -0.13, 0) + SIDE * 0.22, 0.028, None, "navy")
    m.sphere(c + DIAG * 0.2, 0.045, "rose")
    for s in (-1, 1):
        m.capsule(c + SIDE * 0.52 * s + V(0, 0.2, 0), c + SIDE * 0.85 * s + V(0, 0.42, 0), 0.07, 0.01, "gold")
    m.sphere(c + V(0, 0.64, 0), 0.09, "cyan")
    return m


def window():
    """Stars, going past, rather more slowly than they used to."""
    m, g = KModel(), rng(12)
    F = np.stack([DIAG, V(0, 1, 0), np.cross(DIAG, V(0, 1, 0))], 1).astype(f32)
    c = V(0, 1.0, 0)
    m.box(c, (0.08, 0.95, 1.05), "liner", R=F, r=0.12)
    m.box(c + DIAG * 0.05, (0.05, 0.8, 0.9), "navy", R=F, r=0.1)
    for q in range(34):
        m.sphere(c + DIAG * 0.1 + SIDE * g.uniform(-0.8, 0.8) + V(0, g.uniform(-0.68, 0.7), 0), g.choice([0.012, 0.018, 0.028]), ("salt", "cyan", "amber")[q % 5 % 3])
    m.ellipsoid(c + DIAG * 0.08 + SIDE * 0.35 + V(0, -0.45, 0), (0.03, 0.3, 0.42), "cyan", R=F)
    m.capsule(c + DIAG * 0.11 + V(0, -0.8, 0), c + DIAG * 0.11 + V(0, 0.8, 0), 0.025, None, "gold")
    m.box((0, 0.06, 0), (0.16, 0.06, 1.05), "liner", R=F, r=0.02)
    return m


def helm():
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.12, 0), 0.5, "navy")
    m.capsule((0, 0.1, 0), (0, 0.85, 0), 0.12, 0.09, "liner")
    c = V(0, 1.05, 0) + DIAG * 0.12
    m.torus(c, 0.42, 0.045, "wood", axis=DIAG)
    for q, ca, sa in ringof(8, 0.2):
        d = SIDE * ca + V(0, sa, 0)
        m.capsule(c, c + d * 0.6, 0.026, 0.034, "gold")
    m.sphere(c, 0.1, "gold")
    m.sphere(c + DIAG * 0.08, 0.05, "cyan")
    return m


def tulip():
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.34, 0), 0.2, "liner", r2=0.28)
    m.torus((0, 0.34, 0), 0.27, 0.03, "gold")
    m.ellipsoid((0, 0.34, 0), (0.25, 0.05, 0.25), "soil")
    for q, ca, sa in ringof(9):
        p = V(0.05 * ca, 0.35, 0.05 * sa)
        for e in range(5):
            n = p + V(0.075 * ca, 0.17 - 0.045 * e, 0.075 * sa)
            m.ellipsoid((p + n) / 2, (0.11, 0.02, 0.05 - 0.006 * e), "lfj", R=frame_from(unit(n - p), V(0, 1, 0)))
            p = n
    return m


# ---------------------------------------------------------------- the two new guild halls
def target(kind=0):
    m = KModel()
    m.capsule((0, 0, 0), (0, 0.75, 0), 0.04, None, "wood")
    m.capsule(SIDE * -0.24, SIDE * 0.24, 0.035, None, "wood")
    c = V(0, 1.1, 0)
    if kind == 0:
        for r, k, o in ((0.4, "wall", 0), (0.3, "roof2", 0.025), (0.2, "wall", 0.05), (0.1, "roof2", 0.075)):
            m.cyl(c - DIAG * 0.03 + DIAG * o, c + DIAG * (0.03 + o), r, k)
        for y, z in ((0.05, 0.02), (0.2, -0.14), (-0.15, 0.2)):
            m.sphere(c + DIAG * 0.1 + V(0, y, 0) + SIDE * z, 0.024, "dark")
    else:                                                 # a bandit, in outline, with a bad moustache
        F = frame_from(DIAG, V(0, 1, 0))
        m.box(c - V(0, 0.18, 0), (0.03, 0.34, 0.26), "plank", R=F, r=0.02)
        m.cyl(c - DIAG * 0.03 + V(0, 0.32, 0), c + DIAG * 0.03 + V(0, 0.32, 0), 0.2, "sand")
        m.box(c + V(0, 0.47, 0), (0.035, 0.03, 0.32), "dark", R=F, r=0.01)
        m.box(c + V(0, 0.57, 0), (0.035, 0.09, 0.17), "dark", R=F, r=0.02)
        for s in (-1, 1):
            m.sphere(c + DIAG * 0.05 + V(0, 0.36, 0) + SIDE * 0.07 * s, 0.024, "dark")
            m.capsule(c + DIAG * 0.05 + V(0, 0.27, 0), c + DIAG * 0.05 + V(0, 0.24, 0) + SIDE * 0.12 * s, 0.022, 0.008, "dark")
        m.sphere(c + DIAG * 0.05 - V(0, 0.15, 0), 0.05, "rose")
    return m


def gunrack():
    m = KModel()
    F = np.stack([DIAG, V(0, 1, 0), np.cross(DIAG, V(0, 1, 0))], 1).astype(f32)
    m.box((0, 0.08, 0), (0.2, 0.08, 0.7), "wood", R=F, r=0.02)
    m.box(V(0, 0.95, 0) - DIAG * 0.08, (0.05, 0.05, 0.7), "wood", R=F, r=0.02)
    for s in (-1, 1):
        m.capsule(SIDE * 0.66 * s - DIAG * 0.08, SIDE * 0.66 * s + V(0, 1.25, 0) - DIAG * 0.08, 0.05, None, "wood")
    for q in range(5):
        p = SIDE * (-0.48 + 0.24 * q) + DIAG * 0.06
        m.capsule(p + V(0, 0.16, 0), p + V(0, 0.5, 0) - DIAG * 0.05, 0.06, 0.035, ("wood", "roof2", "wood", "slate", "bark")[q])
        m.capsule(p + V(0, 0.5, 0) - DIAG * 0.05, p + V(0, 1.35 - 0.1 * (q % 2), 0) - DIAG * 0.14, 0.024, None, "metal")
        m.sphere(p + V(0, 0.52, 0), 0.035, "gold")
    return m


def sandbags():
    m, g = KModel(), rng(3)
    for r_ in range(3):
        for q in range(4 - r_):
            m.ellipsoid(SIDE * (-0.54 + 0.36 * q + 0.18 * r_) + V(0, 0.1 + 0.17 * r_, 0), (0.17, 0.105, 0.21), "sand", R=rot(yaw=-0.785 + g.uniform(-0.1, 0.1)))
    return m


def contract():
    """A page on a stand, and a seal the size of a plate. There is a dotted line."""
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.1, 0), 0.34, "marble")
    m.capsule((0, 0.1, 0), (0, 0.8, 0), 0.05, None, "gold")
    n = unit(DIAG * 0.8 + V(0, 0.62, 0))
    F = np.stack([n, unit(np.cross(SIDE, n)), SIDE], 1).astype(f32)
    c = V(0, 1.1, 0)
    m.box(c, (0.025, 0.48, 0.34), "paper", R=F, r=0.01)
    for s in (-1, 1):
        m.capsule(c + F @ V(0, 0.48 * s, -0.36), c + F @ V(0, 0.48 * s, 0.36), 0.05, None, "gold")
    for q in range(7):
        m.box(c + F @ V(0.03, 0.34 * (1 if F[1, 1] > 0 else -1) * (1 - q / 4.2), 0), (0.008, 0.012, 0.26 - 0.07 * (q % 3 == 2)), "ink", R=F, r=0.0)
    m.cyl(c + F @ V(0.02, -0.3 * (1 if F[1, 1] > 0 else -1), 0.12), c + F @ V(0.06, -0.3 * (1 if F[1, 1] > 0 else -1), 0.12), 0.1, "roof2")
    return m


def summonring():
    m = KModel()
    m.torus((0, 0.03, 0), 0.92, 0.05, "gold")
    m.torus((0, 0.03, 0), 0.62, 0.028, "violet")
    R5 = ringof(5, -0.3)
    for i, (_, ca, sa) in enumerate(R5):
        b = R5[(i + 2) % 5]
        m.capsule((0.9 * ca, 0.03, 0.9 * sa), (0.9 * b[1], 0.03, 0.9 * b[2]), 0.024, None, "violet")
        m.cyl((1.0 * ca, 0, 1.0 * sa), (1.0 * ca, 0.3, 1.0 * sa), 0.07, "salt")
        m.capsule((1.0 * ca, 0.34, 1.0 * sa), (1.0 * ca, 0.46, 1.0 * sa), 0.04, 0.005, "amber")
    return m


def namecards():
    """Drawers. Every one of them has somebody in it."""
    m = KModel()
    m.box((0, 0.95, 0), (0.3, 0.95, 0.85), "wood", r=0.03)
    m.box((0, 1.95, 0), (0.36, 0.06, 0.92), "gold", r=0.02)
    for r_ in range(6):
        for q in range(5):
            o = 0.12 if (r_, q) in ((2, 3), (4, 1)) else 0
            c = V(0.31 + o, 0.2 + 0.29 * r_, -0.66 + 0.33 * q)
            m.box(c, (0.03, 0.125, 0.145), "roof2" if (r_ + q) % 4 == 0 else "plank", r=0.01)
            m.box(c + V(0.03, 0.03, 0), (0.01, 0.035, 0.07), "paper", r=0.0)
            m.sphere(c + V(0.04, -0.05, 0), 0.024, "gold")
            if o:
                m.box(c + V(-0.05, 0.14, 0), (0.05, 0.06, 0.11), "paper", r=0.0)
    m.ellipsoid((0, 2.1, 0.4), (0.13, 0.12, 0.13), "violet")
    return m


def waxwall(kind=0):
    """One tile of the Comb, with the tenants in."""
    m, g = KModel(), rng(20 + kind)
    m.box((0, 0.6, 0), (0.5, 0.62 + 0.06 * kind, 0.5), "wax", r=0.06)
    s = 0.165
    for side in (0, 1):
        for i in range(4):
            for j in range(4):
                u, y = -0.4 + 0.265 * i, 0.16 + 0.3 * j + 0.15 * (i % 2)
                if y > 1.12:
                    continue
                n = V(1, 0, 0) if side == 0 else V(0, 0, 1)
                c = V(0.5, y, u) if side == 0 else V(u, y, 0.5)
                k = g.random()
                m.cyl(c - n * 0.05, c + n * (0.045 if k > 0.6 else 0.012), s * 0.82, ("wax", "honey", "wax")[kind] if k > 0.6 else ("honey" if kind == 1 or k < 0.3 else "dark"))
                for q in range(6):
                    a0, a1 = q * TAU / 6, (q + 1) * TAU / 6
                    e = lambda a: c + n * 0.02 + (V(0, math.sin(a), math.cos(a)) if side == 0 else V(math.cos(a), math.sin(a), 0)) * s * 0.96
                    m.capsule(e(a0), e(a1), 0.028, None, "wax")
    for q in range(5):
        m.ellipsoid((g.uniform(-0.35, 0.35), 1.24 + 0.06 * kind, g.uniform(-0.35, 0.35)), (0.2, 0.07, 0.2), "honey" if q == 1 else "wax", k=0.04)
    return m


def linerwall(kind=0):
    """The Morrow's best corridor: white panel, blue below, a gold rail for steadying oneself."""
    m = KModel()
    m.box((0, 0.66, 0), (0.5, 0.66, 0.5), "liner", r=0.02)
    m.box((0, 0.2, 0), (0.515, 0.2, 0.515), "navy", r=0.01)
    m.box((0, 0.42, 0), (0.525, 0.025, 0.525), "gold", r=0.01)
    m.box((0, 1.31, 0), (0.525, 0.04, 0.525), "liner", r=0.02)
    for u in (-0.46, 0.46):
        m.box((0.505, 0.85, u), (0.012, 0.38, 0.018), "gold" if kind == 2 else "metal", r=0.0)
        m.box((u, 0.85, 0.505), (0.018, 0.38, 0.012), "gold" if kind == 2 else "metal", r=0.0)
    if kind == 1:                                         # portholes
        for n, c in ((V(1, 0, 0), V(0.5, 0.86, 0)), (V(0, 0, 1), V(0, 0.86, 0.5))):
            m.cyl(c - n * 0.05, c + n * 0.015, 0.24, "navy")
            m.torus(c + n * 0.015, 0.25, 0.035, "gold", axis=n)
            for q in range(5):
                a = q * 2.4
                m.sphere(c + n * 0.02 + np.cross(n, V(0, 1, 0)) * 0.15 * math.cos(a) * (q / 5 + 0.2) + V(0, 0.15 * math.sin(a) * (q / 5 + 0.3), 0), 0.02, "cyan" if q % 2 else "salt")
    elif kind == 2:                                       # lamps
        for n, c in ((V(1, 0, 0), V(0.5, 0.92, 0)), (V(0, 0, 1), V(0, 0.92, 0.5))):
            m.capsule(c, c + n * 0.09, 0.03, None, "gold")
            m.ellipsoid(c + n * 0.1 + V(0, 0.1, 0), (0.075, 0.13, 0.075), "amber")
    return m


L = lambda f, *a: (lambda: f(*a))
LANDS = {
    **{f"wall_x{i or ''}": (L(waxwall, i), 80, 100, 24) for i in range(3)}, **{f"wall_l{i or ''}": (L(linerwall, i), 74, 96, 22) for i in range(3)},
    "cp_cactus": (saguaro, 110, 150, 26), "cp_cactus2": (L(saguaro, 3, 0.7), 100, 120, 26), "cp_mesa": (mesa, 170, 180, 50), "cp_mesa2": (L(mesa, 4, 0.55, 2.0, 0.55), 140, 190, 42), "cp_mesa3": (L(mesa, 7, 0.95, 0.8, 0.85), 200, 150, 60), "cp_arch": (rockarch, 260, 210, 60),
    "cp_tower": (watertower, 140, 220, 44), "cp_saloon": (saloon, 230, 240, 70), "cp_store": (L(saloon, "cyan", "copper"), 230, 240, 70), "cp_signal": (signal, 90, 150, 20), "cp_car": (boxcar, 190, 170, 56), "cp_car2": (L(boxcar, "roof"), 190, 170, 56), "cp_skull": (skull, 80, 60, 26), "cp_ore": (oreheap, 80, 70, 26), "cp_tnt": (tnt, 50, 60, 18), "cp_mine": (headframe, 170, 190, 60),
    "cb_wall": (hexwall, 190, 180, 40), "cb_wall2": (L(hexwall, 5, 2.2, 2), 160, 220, 40), "cb_pillar": (waxpillar, 90, 150, 28), "cb_pillar2": (L(waxpillar, 4, 1.1), 90, 120, 28), "cb_pot": (honeypot, 70, 80, 24), "cb_pot2": (L(honeypot, 1.7), 100, 120, 32), "cb_bloom": (giantbloom, 110, 140, 26), "cb_bloom2": (L(giantbloom, "cyan", 1.0, 2), 110, 120, 26), "cb_bloom3": (L(giantbloom, "violet", 1.7, 5), 110, 160, 26), "cb_throne": (throne, 170, 180, 50),
    "sl_spire": (saltspire, 100, 130, 30), "sl_spire2": (L(saltspire, 5, 0.9), 100, 100, 30), "sl_heap": (saltheap, 100, 90, 32), "sl_mirror": (standmirror, 100, 140, 26), "sl_mirror2": (L(standmirror, True), 100, 140, 26), "sl_boat": (beached, 150, 110, 46), "sl_mill": (saltwindmill, 110, 190, 32), "sl_tide": (tideclock, 60, 130, 20),
    "ik_tree": (inktree, 150, 170, 30), "ik_tree2": (L(inktree, 5, 1.9), 170, 200, 30), "ik_tree3": (L(inktree, 9, 1.4, None), 150, 160, 30), "ik_stack": (pagestack, 110, 140, 34), "ik_stack2": (L(pagestack, 4, 8, 0.7), 120, 110, 38), "ik_pencil": (bigpencil, 110, 150, 28), "ik_pencil2": (L(bigpencil, "rose", -0.6), 110, 150, 28), "ik_well": (inkwell, 110, 140, 30), "ik_book": (openbook, 160, 100, 46), "ik_ball": (crumple, 80, 80, 26), **{f"ik_type{i}": (L(gallowsletters, i), 100, 110, 28) for i in range(3)},
    "vd_stela": (stela, 100, 150, 30), "vd_step": (stepped, 270, 260, 84), "vd_arch": (geararch, 230, 230, 50), "vd_tree": (canopytree, 190, 200, 40), "vd_tree2": (L(canopytree, 3, 1.7), 190, 180, 40), "vd_bell": (fallenbell, 130, 100, 40), "vd_wire": (wireheap, 90, 80, 28),
    **{f"mo_pod{i}": (L(podrow, i), 120, 120, 34) for i in range(3)}, "mo_col": (shipcolumn, 70, 140, 22), "mo_desk": (reception, 150, 110, 44), "mo_buffet": (buffet, 130, 110, 44), "mo_clock": (grandclock, 140, 190, 34), "mo_window": (window, 160, 150, 40), "mo_helm": (helm, 100, 120, 28), "mo_palm": (tulip, 90, 90, 24),
    "gg_target": (target, 70, 110, 22), "gg_bandit": (L(target, 1), 70, 120, 22), "gg_rack": (gunrack, 120, 120, 36), "gg_bags": (sandbags, 120, 70, 34), "sg_deed": (contract, 80, 120, 24), "sg_cards": (namecards, 130, 170, 40),
}
FLAT7 = {"f_track": (f_track, 74, 46, 22), "f_track2": (L(f_track, 1), 74, 46, 22), "f_drip": (f_drip, 90, 52, 26), "f_blot": (f_blot, 90, 52, 26), "f_blot2": (L(f_blot, 4), 90, 52, 26), "f_summon": (summonring, 160, 100, 48)}
base.P.update(LANDS)
base.P.update(FLAT7)
base.FLATS.update(FLAT7)

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main(a[1:] or [*LANDS, *FLAT7] if a[:1] == ["sheet"] else a)
