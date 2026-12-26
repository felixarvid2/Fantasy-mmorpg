"""Item and skill icons (40x40), sculpted with the same pipeline. z = right, y = up, x = towards the viewer."""
import json
import sys
from pathlib import Path

import kit
import headgear
import instruments
import mounts
from kit import *
from webp import twin

kit.PITCH = 14.0
SIZE, S = 40, 18.0
kit.PPU = S
RAMP = dict(
    straw=(90, 6, (0.45, 0.93), 0.1), navy=(262, 6, (0.18, 0.55), 0.09), moss=(130, 6, (0.25, 0.68), 0.1), pink=(355, 5, (0.55, 0.92), 0.12),
    steel=(250, 7, (0.25, 0.97), 0.02), dark=(270, 5, (0.14, 0.42), 0.03), gold=(82, 6, (0.4, 0.95), 0.13), wood=(55, 6, (0.26, 0.7), 0.08), white=(250, 6, (0.5, 0.99), 0.015),
    rose=(12, 6, (0.32, 0.85), 0.19), amber=(65, 6, (0.4, 0.93), 0.15), lime=(140, 6, (0.36, 0.92), 0.17), cyan=(215, 6, (0.38, 0.94), 0.13), violet=(305, 6, (0.34, 0.88), 0.18),
    fire=(42, 6, (0.45, 0.94), 0.18), skin=(60, 5, (0.45, 0.88), 0.07))
MATS = {k: Material(k, gain=0.95, bias=0.06, spec=0.4, shine=14) for k in RAMP}
MATS.update({k: Material(k, gain=0.7, bias=0.28, spec=0.7, shine=14) for k in ("cyan", "violet", "lime", "amber", "rose", "fire")})
MATS.update(steel=Material("steel", gain=0.92, bias=0.04, spec=1.0, shine=18), gold=Material("gold", gain=0.92, bias=0.06, spec=1.0, shine=18), dark=Material("dark", gain=0.9, bias=0.1, spec=0.3))
TIER = [("steel", "wood"), ("steel", "lime"), ("steel", "cyan"), ("dark", "violet"), ("gold", "fire"), ("white", "rose"), ("gold", "cyan"), ("violet", "white")]


def roll(a):
    """Rotation in the picture plane, counter-clockwise."""
    c, s = math.cos(a), math.sin(a)
    return np.array([[1, 0, 0], [0, c, s], [0, -s, c]], f32)


def P(r, a, x=0.0):
    return (x, r * math.sin(a), r * math.cos(a))


def blade(m, a0, a1, w, mat, tip=True, edge=None):
    """Flat blade from point a0 to a1 (y, z pairs)."""
    a, b = np.array(a0, float), np.array(a1, float)
    d = b - a
    L = np.linalg.norm(d)
    ang = math.atan2(d[0], d[1])
    c = (a + b) / 2
    m.box((0, c[0], c[1]), (0.05, w, L / 2), mat, R=roll(ang), r=0.03)
    if tip:
        m.cyl((0, b[0], b[1]), (0, b[0] + d[0] / L * w * 2, b[1] + d[1] / L * w * 2), w * 0.95, mat, r2=0.01)
    if edge:
        m.box((0.05, c[0], c[1]), (0.03, w * 0.28, L / 2 * 0.9), edge, R=roll(ang), r=0.02)


def g_sword(m, a="steel", b="gold"):
    blade(m, (-0.35, -0.35), (0.6, 0.6), 0.15, a, edge=None if b == "wood" else b)
    m.capsule((0.05, -0.1, -0.6), (0.05, -0.6, -0.1), 0.09, None, "gold")
    m.capsule((0, -0.4, -0.4), (0, -0.78, -0.78), 0.075, None, "wood")
    m.sphere((0, -0.82, -0.82), 0.12, "gold")


def g_dagger(m, a="steel", b="gold"):
    for s in (1, -1):
        blade(m, (-0.2, -0.2 * s), (0.5, 0.5 * s), 0.13, a, edge=None if b == "wood" else b)
        m.capsule((0.08 * s, -0.08, -0.38 * s), (0.08 * s, -0.38, -0.08 * s), 0.07, None, "gold")
        m.capsule((0.05 * s, -0.25, -0.25 * s), (0.05 * s, -0.7, -0.7 * s), 0.08, None, "wood")


def g_staff(m, a="steel", b="cyan"):
    m.capsule((0, -0.9, -0.75), (0, 0.4, 0.35), 0.075, None, "wood" if a == "steel" else a)
    m.torus((0, 0.52, 0.45), 0.3, 0.06, a, axis=(1, 0, 0))
    m.sphere((0.05, 0.52, 0.45), 0.2, "cyan" if b == "wood" else b)


def g_mace(m, a="steel", b="amber"):
    m.capsule((0, -0.9, -0.7), (0, 0.35, 0.25), 0.075, None, "gold" if a != "gold" else "white")
    m.torus((0, 0.55, 0.42), 0.32, 0.07, "gold", axis=(1, 0, 0))
    m.box((0.04, 0.55, 0.42), (0.05, 0.22, 0.06), "amber" if b == "wood" else b)
    m.box((0.04, 0.55, 0.42), (0.05, 0.06, 0.22), "amber" if b == "wood" else b)


def g_hammer(m, a="steel", b="wood"):
    m.capsule((0, -0.85, -0.7), (0, 0.4, 0.3), 0.09, None, "wood")
    m.box((0, 0.42, 0.32), (0.26, 0.24, 0.5), a, R=roll(-0.85), r=0.06)
    if b != "wood":
        m.box((0.24, 0.42, 0.32), (0.04, 0.1, 0.4), b, R=roll(-0.85), r=0.03)


def g_lute(m, a="steel", b="wood"):
    c = np.array([0.02, -0.38, -0.34])
    m.ellipsoid(c, (0.24, 0.56, 0.44), "wood" if a in ("steel", "wood") else a, R=roll(-0.72))
    m.cyl((0.22, -0.3, -0.26), (0.3, -0.3, -0.26), 0.16, "dark")
    m.capsule((0.12, 0.0, 0.02), (0.12, 0.66, 0.6), 0.075, None, "gold" if a in ("steel", "wood") else "white")
    m.box((0.12, 0.76, 0.69), (0.08, 0.19, 0.12), a if a != "wood" else "gold", R=roll(-0.72), r=0.03)
    for o in (-0.055, 0.055):
        m.capsule((0.33, -0.55 - o, -0.52 + o), (0.22, 0.62 - o, 0.56 + o), 0.016, None, "white")
    m.sphere((0.3, -0.56, -0.54), 0.1, "amber" if b == "wood" else b)


def g_bell(m, a="steel", b="amber"):
    b = "lime" if b == "wood" else b
    a = "gold" if a in ("steel", "wood") else a
    m.torus((0, 0.74, 0), 0.15, 0.05, "wood", axis=(1, 0, 0))
    m.sphere((0, 0.42, 0), 0.3, a)
    m.cyl((0, 0.42, 0), (0, -0.42, 0), 0.3, a, r2=0.6, k=0.06)
    m.torus((0, -0.42, 0), 0.6, 0.09, a)
    m.torus((0, 0.02, 0), 0.46, 0.05, "white" if a == "gold" else "gold")
    m.sphere((0.06, -0.62, 0), 0.19, b)


def note(m, c="amber", at=(0.1, 0, 0), k=1.0, two=False):
    x, y, z = at
    for o in ((-0.42, 0.42) if two else (0,)):
        m.ellipsoid((x, y - 0.5 * k, z + (o - 0.1) * k), (0.12, 0.2 * k, 0.27 * k), c, R=roll(-0.4))
        m.capsule((x, y - 0.45 * k, z + (o + 0.12) * k), (x, y + 0.55 * k, z + (o + 0.12) * k), 0.06 * k, None, c)
    if two:
        m.capsule((x, y + 0.55 * k, z - 0.3 * k), (x, y + 0.62 * k, z + 0.54 * k), 0.11 * k, None, c)
    else:
        m.capsule((x, y + 0.55 * k, z + 0.12 * k), (x, y + 0.2 * k, z + 0.5 * k), 0.1 * k, 0.05 * k, c)


def waves(m, c="rose", at=(0, -0.2, -0.5), n=3):
    for i in range(n):
        r = 0.4 + i * 0.32
        p = None
        for t in np.linspace(-0.25, 1.35, 9):
            q = (at[0], at[1] + r * math.sin(t), at[2] + r * math.cos(t))
            if p is not None:
                m.capsule(p, q, 0.075, None, c if i % 2 == 0 else "white")
            p = q


def paw(m, c="cyan", at=(0, 0, 0), k=1.0):
    x, y, z = at
    m.ellipsoid((x, y - 0.25 * k, z), (0.2, 0.34 * k, 0.42 * k), c)
    for o, h in ((-0.56, 0.12), (-0.21, 0.42), (0.21, 0.42), (0.56, 0.12)):
        m.ellipsoid((x, y + h * k, z + o * k), (0.17, 0.2 * k, 0.15 * k), c)


def beast(m, c="cyan", ears="up", eyes="amber"):
    m.ellipsoid((0, 0.02, 0), (0.5, 0.52, 0.6), c)
    m.ellipsoid((0.45, -0.25, 0), (0.36, 0.25, 0.28), "white")
    m.sphere((0.8, -0.16, 0), 0.1, "dark")
    for z in (-1, 1):
        if ears == "up":
            m.cyl((0, 0.32, 0.36 * z), (0, 0.95, 0.52 * z), 0.24, c, r2=0.02, k=0.04)
        else:
            m.sphere((0, 0.46, 0.46 * z), 0.22, c)
        m.sphere((0.46, 0.1, 0.24 * z), 0.09, eyes)


def g_bow(m, a="wood", b="steel", arrow=True):
    pts = [P(0.95, t, 0) for t in np.linspace(-0.62, 2.2, 9)]
    pts = [(p[0], p[1] - 0.15, p[2] - 0.2) for p in pts]
    for i in range(8):
        m.capsule(pts[i], pts[i + 1], 0.075 + 0.03 * (1 - abs(i - 3.5) / 3.5), None, a if a != "steel" else "wood", k=0.02)
    m.capsule(pts[0], pts[-1], 0.025, None, "white")
    if b != "wood":
        m.sphere(pts[4], 0.15, b)
    if arrow:
        g_arrow(m, -0.75, 0.62, "steel" if b == "wood" else b)


def g_arrow(m, s=-0.8, e=0.7, head="steel", off=0.0, ang=None, x=0.05):
    R = np.array([[math.cos(ang or 0.785), -math.sin(ang or 0.785)], [math.sin(ang or 0.785), math.cos(ang or 0.785)]])
    q = lambda u, v: (x, *(R @ np.array([u, v]))[::-1])
    m.capsule(q(s, off), q(e, off), 0.045, None, "wood")
    m.cyl(q(e - 0.1, off), q(e + 0.25, off), 0.15, head, r2=0.01)
    for d in (0.1, -0.1):
        m.capsule(q(s, off), q(s + 0.02, off + d * 1.6), 0.05, None, head)
        m.capsule(q(s + 0.15, off), q(s + 0.12, off + d * 1.6), 0.05, None, head)


def g_shield(m, a="steel", b="cyan"):
    m.ellipsoid((0, 0.18, 0), (0.18, 0.62, 0.66), a)
    m.cyl((0, 0.1, 0), (0, -0.85, 0), 0.56, a, r2=0.05, k=0.12)
    m.box((0.28, 0.12, 0), (0.3, 0.5, 0.06), "gold" if b == "wood" else b)
    m.box((0.28, 0.22, 0), (0.3, 0.06, 0.42), "gold" if b == "wood" else b)


def g_plate(m, a="steel", b="cyan"):
    m.ellipsoid((0, 0.12, 0), (0.35, 0.58, 0.5), a)
    m.ellipsoid((0, -0.45, 0), (0.3, 0.35, 0.42), a, k=0.1)
    for s in (1, -1):
        m.sphere((0, 0.45, 0.58 * s), 0.27, a)
        m.torus((0, 0.45, 0.58 * s), 0.25, 0.05, "gold", axis=(0.4, 0.3, s))
    m.sphere((0.33, 0.12, 0), 0.15, "gold" if b == "wood" else b)
    m.torus((0, 0.62, 0), 0.24, 0.07, "gold")


def g_leather(m, a="steel", b="wood"):
    m.ellipsoid((0, 0.05, 0), (0.3, 0.68, 0.46), "wood", k=0.05)
    for s in (1, -1):
        m.capsule((0, 0.45, 0.42 * s), (0, -0.1, 0.72 * s), 0.17, 0.14, "wood", k=0.05)
        m.capsule((0.26, 0.5, 0.18 * s), (0.28, -0.55, 0.12 * s), 0.07, None, a)
    m.torus((0, -0.3, 0), 0.42, 0.07, "gold" if b == "wood" else b)


def g_robe(m, a="steel", b="violet"):
    b = "violet" if b == "wood" else b
    m.cyl((0, 0.55, 0), (0, -0.85, 0), 0.28, b, r2=0.6)
    for s in (1, -1):
        m.cyl((0, 0.42, 0.25 * s), (0.05, -0.2, 0.72 * s), 0.17, b, r2=0.24)
    m.box((0.42, -0.2, 0), (0.12, 0.7, 0.07), "gold")
    m.torus((0, 0.58, 0), 0.24, 0.09, "white")


def g_helm(m, a="steel", b="cyan"):
    m.torus((0, -0.1, 0), 0.6, 0.12, a)
    for t in (0, 0.6, -0.6):
        m.cyl((0.6 * math.cos(t), 0, 0.6 * math.sin(t)), (0.66 * math.cos(t), 0.55 - abs(t) * 0.3, 0.66 * math.sin(t)), 0.14, a, r2=0.03)
    m.sphere((0.72, 0.0, 0), 0.15, "rose" if b == "wood" else b)


def g_boots(m, a="steel", b="wood"):
    for s, x in ((-1, 0.0), (1, 0.25)):
        z = 0.33 * s - 0.1
        m.capsule((x, 0.5, z), (x, -0.4, z), 0.2, 0.17, "wood", k=0.04)
        m.capsule((x, -0.5, z), (x + 0.1, -0.52, z + 0.38), 0.18, 0.15, a, k=0.06)
        m.torus((x, 0.5, z), 0.2, 0.07, "gold" if b == "wood" else b)


def g_cloak(m, a="steel", b="rose"):
    b = "rose" if b == "wood" else b
    m.cyl((0, 0.55, 0), (0, -0.8, 0), 0.3, b, r2=0.68)
    m.torus((0, 0.58, 0), 0.3, 0.12, "white")
    m.sphere((0.36, 0.5, 0), 0.13, "gold")


def g_book(m, a="steel", b="cyan"):
    R = roll(0.2) @ rot(yaw=0.35)
    m.box((0, 0, 0), (0.16, 0.7, 0.52), "violet" if a in ("steel", "white") else a, R=R, r=0.05)
    m.box((0.02, -0.03, 0.05), (0.12, 0.66, 0.5), "white", R=R)
    m.sphere((0.2, 0.05, 0), 0.2, "gold")
    m.sphere((0.3, 0.05, 0), 0.14, "cyan" if b == "wood" else b)


def g_bracer(m, a="steel", b="cyan"):
    m.cyl((0, -0.6, -0.3), (0, 0.55, 0.25), 0.36, a, r2=0.5)
    for f in (0.1, 0.9):
        m.torus((0, -0.6 + 1.15 * f, -0.3 + 0.55 * f), 0.36 + 0.13 * f, 0.07, "gold", axis=(0, 1.15, 0.55))
    m.box((0.42, 0, 0), (0.08, 0.28, 0.12), "gold" if b == "wood" else b, R=roll(-0.45))


def g_gear(m, a="steel", b="amber", r=0.55):
    m.torus((0, 0, 0), r, 0.17, a, axis=(1, 0, 0))
    for i in range(8):
        t = i * math.pi / 4
        m.box(P(r + 0.2, t), (0.14, 0.12, 0.14), a, R=roll(t), r=0.03)
    m.sphere((0.05, 0, 0), 0.3, "amber" if b == "wood" else b)


def g_ring(m, a="steel", b="cyan"):
    m.torus((0, -0.2, 0), 0.5, 0.12, "gold" if a != "gold" else "white", axis=(1, 0.3, 0))
    m.sphere((0.05, 0.42, 0), 0.25, b)
    m.torus((0.05, 0.32, 0), 0.2, 0.06, "gold")


# ---- consumables and materials
def g_potion(m, c):
    m.sphere((0, -0.28, 0), 0.56, c)
    m.cyl((0, 0.1, 0), (0, 0.62, 0), 0.2, c, k=0.12)
    m.torus((0, 0.55, 0), 0.2, 0.07, "steel")
    m.cyl((0, 0.58, 0), (0, 0.85, 0), 0.16, "wood")


def g_cell(m, c):
    m.cyl((0, -0.65, 0), (0, 0.6, 0), 0.38, c)
    for y in (-0.72, 0.62):
        m.cyl((0, y - 0.08, 0), (0, y + 0.1, 0), 0.44, "steel")
    m.cyl((0, 0.7, 0), (0, 0.9, 0), 0.17, "gold")
    m.box((0.4, 0, 0), (0.05, 0.5, 0.08), "steel")


def g_chip(m, c):
    m.box((0, 0, 0), (0.12, 0.55, 0.55), "dark", r=0.05)
    m.box((0.14, 0, 0), (0.05, 0.28, 0.28), c, r=0.04)
    for i in (-0.33, 0, 0.33):
        for s in (1, -1):
            m.box((0, i, 0.68 * s), (0.04, 0.07, 0.16), "gold")
            m.box((0, 0.68 * s, i), (0.04, 0.16, 0.07), "gold")


def g_ration(m, c):
    m.box((0, -0.1, 0), (0.3, 0.42, 0.68), c, r=0.12)
    m.box((0.02, -0.1, 0), (0.31, 0.44, 0.14), "white", r=0.1)
    m.box((0, 0.4, 0), (0.12, 0.12, 0.6), "steel", r=0.04)
    star(m, 0.24, "gold", (0.34, -0.08, 0))


def star(m, r, mat, c=(0, 0, 0), n=5, inner=0.05, x=0.0):
    for i in range(n):
        t = math.pi / 2 + i * 2 * math.pi / n
        m.cyl(np.add(c, P(0, 0)), np.add(c, P(r, t, x)), r * 0.42, mat, r2=0.02, k=inner)


def g_orb(m, c):
    m.sphere((0, 0, 0), 0.6, c)
    m.sphere((0.3, 0.12, 0.1), 0.3, "white" if c != "violet" else "rose")
    for t in (0.4, 2.2, 3.9):
        m.sphere(P(0.68, t), 0.16, c, k=0.1)


def g_hide(m, c):
    m.ellipsoid((0, 0, 0), (0.12, 0.6, 0.5), "wood")
    for y, z in ((0.55, 0.55), (0.55, -0.55), (-0.6, 0.55), (-0.6, -0.55), (-0.85, 0)):
        m.capsule((0, 0, 0), (0, y, z), 0.2, 0.12, "wood", k=0.12)
    m.ellipsoid((0.1, 0, 0), (0.1, 0.35, 0.25), c)


def g_scrap(m, c):
    m.box((0, 0, 0), (0.1, 0.5, 0.62), "steel", R=roll(0.3), r=0.05)
    m.box((0.12, 0.1, 0.05), (0.05, 0.12, 0.45), "rose", R=roll(0.3))
    for y, z in ((0.42, 0.28), (-0.2, 0.6), (0.2, -0.6), (-0.42, -0.28)):
        m.sphere((0.12, y, z), 0.09, "gold")


def g_leaf(m, c):
    m.ellipsoid((0, 0.1, 0.05), (0.12, 0.3, 0.7), c, R=roll(0.8))
    m.capsule((0.1, -0.75, -0.6), (0.12, 0.5, 0.5), 0.05, None, "wood")
    m.ellipsoid((0, -0.35, 0.2), (0.1, 0.16, 0.36), c, R=roll(0.1))


def g_dust(m, c):
    g = np.random.default_rng(3)
    for i in range(13):
        y = g.uniform(-0.75, 0.75)
        m.sphere((g.uniform(-0.2, 0.2), y, g.uniform(-0.6, 0.6)), g.uniform(0.07, 0.2), c if i % 3 else "white")


def g_rock(m, c):
    for y, z, r in ((-0.25, 0.2, 0.5), (0.1, -0.25, 0.5), (0.35, 0.2, 0.36)):
        m.box((0, y, z), (r * 0.7, r * 0.75, r * 0.75), "dark", R=roll(y + z * 3) @ rot(yaw=y * 2), r=0.1, k=0.05)
    for y, z in ((0.1, 0), (-0.3, 0.35), (0.3, -0.35)):
        m.sphere((0.36, y, z), 0.14, c)


def g_badge(m, c):
    m.cyl((-0.05, -0.1, 0), (0.1, -0.1, 0), 0.5, "gold" if c == "amber" else "steel")
    star(m, 0.4, c, (0.16, -0.1, 0))
    m.box((-0.05, 0.6, 0), (0.05, 0.3, 0.2), "rose")


def g_scale(m, c):
    for y, z in ((0.35, 0), (0, -0.33), (0, 0.33), (-0.38, 0)):
        m.ellipsoid((0.1 - y * 0.3, y, z), (0.12, 0.42, 0.34), c)


def cheese(m, c):
    n = 14
    for i in range(n):                                                    # a wedge, lying on its side
        t = i / (n - 1)
        m.box((0, -0.45 + 0.52 * (1 - t), 0.66 - 1.3 * t), (0.34 * (1 - 0.35 * t), 0.52 * (1 - t) + 0.05, 0.06), "straw", r=0.02)
        m.box((0, -0.5 + 1.04 * (1 - t) + 0.08, 0.66 - 1.3 * t), (0.36 * (1 - 0.35 * t), 0.06, 0.07), "amber", r=0.02)
    m.box((0, 0.05, 0.74), (0.36, 0.58, 0.07), "amber", r=0.03)
    for y, z, r in ((0.12, 0.38, 0.15), (-0.3, 0.12, 0.11), (-0.22, 0.52, 0.09), (0.02, 0.02, 0.07), (-0.36, -0.22, 0.07)):
        m.cyl((0.2, y, z), (0.37 * (1 - 0.18 * (0.66 - z)), y, z), r, "wood")


def g_ingot(m, c):
    for y, z, s in ((-0.35, -0.35, 1), (-0.35, 0.38, 1), (0.15, 0.02, 1)):
        m.box((0, y, z), (0.55, 0.2, 0.32), "gold" if c == "amber" else "steel", R=rot(yaw=0.5), r=0.06)
    m.sphere((0.4, 0.5, 0.3), 0.09, "white")


def g_chart(m, c):
    """A torn map, rolled at both ends, with a cross on it."""
    m.box((0, 0, 0), (0.05, 0.56, 0.72), "cream" if "cream" in MATS else "white", r=0.03)
    for y in (-0.6, 0.6):
        m.capsule((0.03, y, -0.76), (0.03, y, 0.76), 0.13, None, "wood")
    for q in (-1, 1):
        m.capsule((0.09, 0.16 * q + 0.06, 0.38), (0.09, -0.16 * q + 0.06, 0.08), 0.055, None, "rose")
    for i in range(4):
        m.sphere((0.08, -0.3 + 0.11 * i, -0.5 + 0.13 * i), 0.045, "dark")


def g_shard(m, c, n=3):
    for y, z, h, t in ((0.05, 0, 0.8, 0.12), (-0.25, 0.42, 0.45, -0.45), (-0.25, -0.42, 0.45, 0.55))[:n]:
        d = np.array(P(h, math.pi / 2 + t))
        o = np.array((0, y, z))
        m.cyl(o - d * 0.6, o + d * 0.4, 0.2, c)
        m.cyl(o + d * 0.4, o + d * 0.95, 0.2, c, r2=0.01)
        m.cyl(o - d * 0.6, o - d * 0.95, 0.2, c, r2=0.01)


def g_card(m, c):
    R = roll(-0.18)
    f = "gold" if c == "boss" else "steel"
    m.box((0, 0, 0), (0.06, 0.8, 0.58), f, R=R, r=0.05)
    m.box((0.06, 0, 0), (0.03, 0.68, 0.46), "violet" if c == "boss" else "cyan", R=R)
    if c == "boss":
        skull(m, 0.3, x=0.12)
    else:
        m.ellipsoid((0.12, -0.05, 0), (0.1, 0.26, 0.32), "white")
        for s in (1, -1):
            m.sphere((0.24, 0.0, 0.11 * s), 0.055, "dark")


def skull(m, r, x=0.0, y=0.05, mat="white"):
    m.sphere((x, y + r * 0.2, 0), r, mat)
    m.box((x + r * 0.2, y - r * 0.75, 0), (r * 0.5, r * 0.35, r * 0.5), mat, r=0.05)
    for s in (1, -1):
        m.sphere((x + r * 0.8, y + r * 0.1, r * 0.42 * s), r * 0.3, "dark")


def g_herb(m, c):
    for i, (a, L) in enumerate(((1.57, 0.8), (1.05, 0.65), (2.1, 0.65))):
        e = np.array(P(L, a)) + np.array((0.05 * i, -0.45, 0))
        m.capsule((0, -0.85, 0), e, 0.05, None, "moss")
        for q in range(5):
            m.sphere(e + np.array(P(0.17, q * 1.2566)), 0.13, c)
        m.sphere(e + np.array((0.12, 0, 0)), 0.09, "white")
    for s in (1, -1):
        m.ellipsoid((0.05, -0.55, 0.3 * s), (0.08, 0.14, 0.34), "moss", R=roll(0.5 * s))


def fish(m, c):
    b = "cyan" if c == "white" else c
    m.ellipsoid((0, 0.05, 0.1), (0.24, 0.36, 0.62), b, R=roll(0.35))
    m.ellipsoid((0.07, -0.06, 0.14), (0.22, 0.24, 0.52), "white", R=roll(0.35))
    for s in (1, -1):
        m.capsule((0, -0.17, -0.45), (0, -0.25 + 0.34 * s, -0.86), 0.12, 0.05, b, k=0.06)
    m.capsule((0, 0.35, 0.05), (0, 0.6, -0.2), 0.1, 0.04, b, k=0.08)
    m.sphere((0.22, 0.24, 0.42), 0.1, "white")
    m.sphere((0.3, 0.24, 0.43), 0.055, "dark")


def dish(m, c):
    m.ellipsoid((0, -0.3, 0), (0.75, 0.42, 0.78), "white")
    m.torus((0, -0.12, 0), 0.72, 0.09, "steel")
    m.ellipsoid((0, -0.1, 0), (0.66, 0.24, 0.66), c)
    for y, z, q in ((0.12, -0.25, "amber"), (0.16, 0.2, "white"), (0.1, 0.0, "lime")):
        m.sphere((0.2, y, z), 0.15, q)
    for z in (-0.25, 0.2):
        crescent(m, "white", 0.2, 0.2, 2.8, 0.05, (-0.2, 0.55, z))


def egg(m, el):
    c, d = dict(neutral=("white", "wood"), fire=("fire", "amber"), frost=("cyan", "white"), volt=("amber", "dark"), terra=("moss", "lime"), light=("white", "gold"), void=("violet", "rose"), toxic=("lime", "violet")).get(el, ("white", "cyan"))
    m.ellipsoid((0, -0.15, 0), (0.56, 0.6, 0.56), c)
    m.ellipsoid((0, 0.1, 0), (0.44, 0.7, 0.44), c, k=0.1)
    for y, z in ((0.35, 0.12), (-0.05, -0.3), (-0.3, 0.25), (0.1, 0.36), (-0.55, -0.1), (0.62, -0.1)):
        r = 0.5 if y < 0.2 else 0.36
        m.sphere((math.sqrt(max(0.02, r * r - z * z)), y, z), 0.13, d)


def cog(m, c):
    g_gear(m, "gold", "cyan", 0.42)


def silk(m, c):
    m.cyl((0, -0.45, -0.1), (0, 0.45, -0.1), 0.42, c)
    for y in (-0.52, 0.52):
        m.cyl((0, y - 0.07, -0.1), (0, y + 0.07, -0.1), 0.52, "wood")
    for i in range(4):
        m.torus((0, -0.3 + 0.2 * i, -0.1), 0.42, 0.045, "white")
    crescent(m, "white", 0.4, -1.4, 0.8, 0.09, (0.2, -0.35, 0.45))


def plank(m, c):
    """Three boards that the sea has been careful with."""
    for k, (y, r) in enumerate(((-0.42, 0.10), (0.0, -0.12), (0.4, 0.08))):
        m.box((0.06 * k, y, 0), (0.1, 0.17, 0.86 - 0.08 * k), c, r=0.05)
        for z in (-0.62, 0.6):
            m.sphere((0.12 + 0.06 * k, y, z + r), 0.05, "steel")
    m.torus((0.02, 0, 0.1), 0.56, 0.05, "white", axis=(0, 0, 1))


# ---- skill-only glyphs
def g_bolt(m, c, s=1.0, dz=0.0):
    for a, b in (((0.85, 0.2), (0.02, -0.28)), ((0.02, -0.28), (0.1, 0.28)), ((0.1, 0.28), (-0.85, -0.2))):
        m.capsule((0, a[0] * s, a[1] * s + dz), (0, b[0] * s, b[1] * s + dz), 0.13 * s, 0.1 * s, c)


def g_flame(m, c="fire", s=1.0, y=0.0):
    m.sphere((0, -0.3 * s + y, 0), 0.5 * s, c)
    m.cyl((0, -0.1 * s + y, 0), (0, 0.85 * s + y, 0.12 * s), 0.42 * s, c, r2=0.02, k=0.1)
    m.cyl((0, -0.1 * s + y, -0.25 * s), (0, 0.45 * s + y, -0.45 * s), 0.25 * s, c, r2=0.02, k=0.1)
    m.sphere((0.3 * s, -0.35 * s + y, 0), 0.32 * s, "amber")
    m.sphere((0.5 * s, -0.42 * s + y, 0), 0.18 * s, "white")


def g_ice(m):
    g_shard(m, "cyan")


def crescent(m, c, r=0.62, a0=-0.7, a1=2.3, w=0.17, cen=(0, 0, 0)):
    q = np.linspace(a0, a1, 12)
    for i in range(11):
        f = math.sin((i + 0.5) / 11 * math.pi)
        m.capsule(np.add(cen, P(r, q[i])), np.add(cen, P(r, q[i + 1])), w * f + 0.02, None, c, k=0.02)


def wing(m, s, c="white", y=0.0):
    for i, (t, L) in enumerate(((1.15, 0.95), (0.75, 0.9), (0.35, 0.75), (-0.05, 0.55))):
        m.capsule((0.05 * i, -0.3 + y, 0.1 * s), (0.05 * i, -0.3 + L * math.sin(t) + y, (0.1 + L * math.cos(t)) * s), 0.13, 0.07, c)


def turret(m, c="cyan", big=False):
    m.cyl((0, -0.8, 0), (0, -0.5, 0), 0.5, "dark", r2=0.35)
    m.sphere((0, -0.2, -0.1), 0.42, "steel")
    for dy in ((0.12, -0.12) if big else (0,)):
        m.cyl((0.1, -0.05 + dy * 1.4, 0), (0.1, 0.3 + dy * 1.4, 0.75), 0.15 if big else 0.13, "steel")
        m.sphere((0.1, 0.32 + dy * 1.4, 0.78), 0.13, c)
    m.sphere((0.38, -0.15, -0.15), 0.15, c)


def gear2(m):
    g_gear(m, "steel", "amber", 0.5)


def heart(m, c="rose", s=1.0):
    for q in (1, -1):
        m.sphere((0, 0.2 * s, 0.27 * q * s), 0.36 * s, c)
        m.capsule((0, 0.1 * s, 0.33 * q * s), (0, -0.6 * s, 0), 0.26 * s, 0.05, c, k=0.05)


def plus(m, c="lime", s=1.0, x=0.0):
    m.box((x, 0, 0), (0.16, 0.7 * s, 0.24 * s), c, r=0.08)
    m.box((x, 0, 0), (0.16, 0.24 * s, 0.7 * s), c, r=0.08)


def eye(m, c="amber"):
    m.ellipsoid((0, 0, 0), (0.25, 0.42, 0.78), "white")
    m.sphere((0.18, 0, 0), 0.32, c)
    m.sphere((0.42, 0, 0), 0.14, "dark")


def halo(m, y=0.0, r=0.55, c="amber"):
    m.torus((0, y, 0), r, 0.09, c, axis=(0.35, 1, 0))


def beam(m, c="amber", w=0.3):
    m.cyl((0, -0.7, 0), (0, 0.9, 0), w, c, r2=w * 0.7)
    m.cyl((0.1, -0.7, 0), (0.1, 0.9, 0), w * 0.5, "white", r2=w * 0.3)
    m.torus((0, -0.7, 0), 0.62, 0.09, c)


def clock(m, c="cyan"):
    m.torus((0, 0, 0), 0.66, 0.1, "gold", axis=(1, 0, 0))
    m.cyl((-0.1, 0, 0), (0.0, 0, 0), 0.6, c)
    m.capsule((0.1, 0, 0), (0.1, 0.45, 0), 0.06, None, "dark")
    m.capsule((0.1, 0, 0), (0.1, 0.12, 0.35), 0.06, None, "dark")


def hood(m, c="dark", glow="rose"):
    m.sphere((0, 0.12, 0), 0.62, c)
    m.cyl((0, 0.0, 0), (0, -0.85, 0), 0.5, c, r2=0.8, k=0.1)
    m.ellipsoid((0.42, 0.05, 0), (0.3, 0.42, 0.36), "dark")
    for s in (1, -1):
        m.sphere((0.72, 0.1, 0.16 * s), 0.1, glow)


def target(m, c="rose"):
    for r in (0.68, 0.32):
        m.torus((0, 0, 0), r, 0.08, c, axis=(1, 0, 0))
    for t in range(4):
        m.capsule(P(0.55, t * math.pi / 2), P(0.95, t * math.pi / 2), 0.07, None, c)
    m.sphere((0.05, 0, 0), 0.13, "white")


def hole(m):
    m.torus((0, 0, 0), 0.62, 0.13, "violet", axis=(0.6, 1, 0.2))
    m.torus((0, 0, 0), 0.82, 0.06, "rose", axis=(0.6, 1, 0.2))
    m.sphere((0, 0, 0), 0.42, "dark")


def hand(m, c="violet"):
    m.sphere((0, -0.3, 0), 0.36, c)
    for i, t in enumerate((2.35, 1.85, 1.45, 1.05, 0.45)):
        L = 0.95 if 0 < i < 4 else 0.75
        m.capsule((0, -0.25, 0), P(L, t), 0.13, 0.08, c, k=0.03)


def bomb(m):
    m.sphere((0, -0.15, 0), 0.58, "dark")
    m.cyl((0, 0.3, 0.2), (0, 0.55, 0.3), 0.18, "steel")
    m.capsule((0, 0.55, 0.3), (0, 0.8, 0.5), 0.05, None, "wood")
    m.sphere((0, 0.82, 0.55), 0.17, "fire")
    m.box((0.5, -0.15, 0), (0.1, 0.12, 0.3), "amber", r=0.03)


def magnet(m):
    crescent(m, "rose", 0.5, math.pi - 0.05, 2 * math.pi + 0.05, 0.22)
    for s in (1, -1):
        m.capsule((0, 0, 0.5 * s), (0, 0.4, 0.5 * s), 0.2, None, "rose")
        m.capsule((0, 0.5, 0.5 * s), (0, 0.62, 0.5 * s), 0.2, None, "white")
    g_bolt(m, "amber", 0.5)


def wrench(m):
    m.capsule((0, -0.7, -0.6), (0, 0.3, 0.3), 0.14, None, "steel")
    crescent(m, "steel", 0.3, -0.5, 3.7 - 1.6 + 1.6, 0.2, (0, 0.5, 0.45))


def quake(m):
    for i, (z, h) in enumerate(((-0.6, 0.5), (-0.2, 1.0), (0.25, 1.35), (0.65, 0.7))):
        m.cyl((0, -0.8, z), (0.0, -0.8 + h, z * 1.15), 0.26, "wood", r2=0.02)
    m.ellipsoid((0, -0.8, 0), (0.4, 0.14, 0.9), "wood")
    m.sphere((0.2, 0.7, -0.4), 0.13, "wood")


def arrows_up(m, c):
    for i, z in enumerate((-0.45, 0.45, 0)):
        y = 0.25 if i == 2 else -0.1
        m.cyl((0.1 * i, y - 0.5, z), (0.1 * i, y + 0.1, z), 0.13, c)
        m.cyl((0.1 * i, y + 0.05, z), (0.1 * i, y + 0.55, z), 0.3, c, r2=0.01)


def meteor(m):
    m.sphere((0, -0.35, -0.35), 0.42, "wood")
    m.sphere((0.3, -0.3, -0.25), 0.16, "fire")
    for a, r in ((0.0, 0.36), (0.35, 0.22), (-0.35, 0.22)):
        m.cyl((-0.1, -0.2, -0.2), (-0.1, 0.85 * math.sin(0.785 + a), 0.85 * math.cos(0.785 + a)), r, "fire", r2=0.02)


def ghosts(m, c="cyan"):
    for i, z in enumerate((-0.45, 0, 0.45)):
        mat = (c, c, "white")[i]
        m.capsule((0.15 * i, 0.25, z), (0.15 * i, -0.65, z - 0.12), 0.2, 0.12, mat)
        m.sphere((0.15 * i, 0.5, z), 0.2, mat)


def drop(m, c="lime", s=1.0, o=(0, 0, 0)):
    m.sphere(np.add(o, (0, -0.2 * s, 0)), 0.45 * s, c)
    m.cyl(np.add(o, (0, -0.05 * s, 0)), np.add(o, (0, 0.75 * s, 0)), 0.4 * s, c, r2=0.02, k=0.05)


def scythe(m):
    m.capsule((0, -0.9, -0.5), (0, 0.65, 0.35), 0.07, None, "dark")
    crescent(m, "rose", 0.75, 1.0, 2.9, 0.17, (0, 0.0, 0.4))


def fist(m, c="steel"):
    m.box((0, 0.05, 0), (0.4, 0.4, 0.48), c, r=0.14)
    for i in range(4):
        m.capsule((0.38, 0.28, -0.36 + 0.24 * i), (0.42, -0.05, -0.36 + 0.24 * i), 0.13, None, c)
    m.cyl((0, -0.35, 0), (0, -0.85, 0), 0.32, "gold")


def exo(m):
    g_plate(m, "steel", "fire")
    for s in (1, -1):
        m.capsule((0.1, 0.3, 0.72 * s), (0.2, -0.6, 0.78 * s), 0.13, 0.17, "gold")


def reactor(m, c="fire"):
    m.cyl((0, -0.75, 0), (0, 0.75, 0), 0.4, c)
    for y in (-0.72, -0.25, 0.25, 0.72):
        m.torus((0, y, 0), 0.42, 0.11, "steel")
    m.sphere((0.4, 0, 0), 0.16, "white")


def multi(*fs):
    def f(m):
        for g in fs:
            g(m)
    return f


SKILL = dict(
    bash=lambda m: (g_sword(m, "steel", "cyan"), star(m, 0.34, "amber", (0.15, 0.55, 0.55), 4)), guardmastery=lambda m: g_shield(m, "steel", "cyan"),
    provoke=lambda m: (m.cyl((0, -0.1, -0.5), (0, 0.15, 0.45), 0.16, "gold", r2=0.5), crescent(m, "rose", 0.75, -0.5, 1.0, 0.1), m.capsule((0, -0.1, -0.5), (0, -0.2, -0.85), 0.1, None, "wood")),
    sweep=lambda m: (crescent(m, "cyan", 0.72, -0.4, 2.8, 0.2), blade(m, (-0.7, -0.3), (0.2, 0.15), 0.1, "steel")), runeblade=lambda m: (g_sword(m, "gold", "amber"), crescent(m, "amber", 0.8, 0.2, 1.4, 0.07)),
    charge=lambda m: (g_boots(m, "steel", "cyan"), g_bolt(m, "amber", 0.8, 0.45)), ironwill=lambda m: g_plate(m, "steel", "amber"),
    spiral=lambda m: (crescent(m, "white", 0.75, 0, 2.2, 0.13), crescent(m, "cyan", 0.52, 2.1, 4.6, 0.13), crescent(m, "white", 0.3, 4.4, 6.8, 0.12), g_arrow(m, -0.2, 0.55)),
    aegis=lambda m: (m.torus((0, 0, 0), 0.85, 0.07, "cyan", axis=(1, 0, 0)), g_shield(m, "gold", "cyan")), starfall=lambda m: (star(m, 0.62, "amber", (0, -0.2, -0.15)), m.cyl((-0.1, 0, 0), (-0.1, 0.85, 0.75), 0.28, "white", r2=0.02)),
    reprisal=lambda m: (g_shield(m, "steel", "rose"), [m.cyl(P(0.6, t), P(1.0, t), 0.14, "steel", r2=0.01) for t in np.arange(8) * 0.785]), paragon=lambda m: (g_helm(m, "gold", "cyan"), wing(m, 1, "white", 0.1), wing(m, -1, "white", 0.1)),
    firebolt=lambda m: g_flame(m), frostlance=g_ice, focus=lambda m: (m.sphere((0, 0, 0), 0.34, "cyan"), m.torus((0, 0, 0), 0.72, 0.06, "violet", axis=(0.7, 1, 0.3)), m.torus((0, 0, 0), 0.72, 0.06, "violet", axis=(0.7, -1, 0.3))),
    fireball=lambda m: (m.sphere((0, 0, 0), 0.48, "fire"), [m.cyl(P(0.35, t), P(0.95, t), 0.17, "fire", r2=0.01, k=0.04) for t in np.arange(8) * 0.785], m.sphere((0.3, 0, 0), 0.32, "white")),
    thunder=lambda m: (g_bolt(m, "amber", 1.0), m.ellipsoid((-0.2, 0.65, 0), (0.25, 0.25, 0.75), "steel")), blink=lambda m: (g_shard(m, "violet", 1), m.torus((0, -0.7, 0), 0.6, 0.07, "cyan"), m.torus((0, 0.6, 0), 0.4, 0.05, "cyan")),
    voidrift=lambda m: (m.ellipsoid((0, 0, 0), (0.1, 0.95, 0.3), "violet", R=roll(0.3)), m.ellipsoid((0.1, 0, 0), (0.1, 0.75, 0.16), "dark", R=roll(0.3)), [m.sphere(P(0.7, t), 0.1, "rose") for t in (0.2, 3.3)]),
    amplify=lambda m: arrows_up(m, "violet"), blackhole=hole, meteor=meteor, timewarp=lambda m: clock(m, "violet"), eventhorizon=lambda m: (hole(m), arrows_up(m, "amber")),
    doubleshot=lambda m: (g_arrow(m, off=0.25), g_arrow(m, off=-0.25)), eagleeye=lambda m: eye(m, "lime"), arrowrain=lambda m: [g_arrow(m, -0.6 + abs(o) * 0.3, 0.55 - abs(o) * 0.3, "lime", o, -1.75) for o in (-0.5, 0, 0.5)],
    snare=lambda m: (m.torus((0, -0.35, 0), 0.72, 0.1, "steel"), [m.cyl((0.72 * math.cos(t), -0.35, 0.72 * math.sin(t)), (0.6 * math.cos(t), 0.1, 0.6 * math.sin(t)), 0.1, "steel", r2=0.01) for t in np.arange(8) * 0.785], g_bolt(m, "amber", 0.7)),
    railshot=lambda m: (g_arrow(m, -0.8, 0.65, "cyan"), m.capsule((0, -0.45, -0.75), (0, 0.4, 0.05), 0.06, None, "amber"), m.capsule((0, -0.75, -0.45), (0, 0.05, 0.4), 0.06, None, "amber")),
    windstep=lambda m: (g_boots(m, "steel", "lime"), wing(m, 1, "white", 0.4)), weakspot=lambda m: target(m, "rose"), backstep=lambda m: (g_boots(m, "steel", "lime"), crescent(m, "lime", 0.8, 0.6, 2.6, 0.12)),
    photonvolley=lambda m: [g_arrow(m, -0.75, 0.6, "amber", 0.0, 0.785 + a) for a in (-0.45, 0, 0.45)], orbital=lambda m: beam(m, "amber"), starsight=lambda m: (eye(m, "violet"), star(m, 0.26, "amber", (0.1, 0.65, 0.5), 4)),
    hunterspact=lambda m: (m.ellipsoid((0, -0.3, 0), (0.25, 0.36, 0.42), "lime"), [m.sphere((0, 0.25 + 0.2 * (abs(z) < 0.4), z), 0.18, "lime") for z in (-0.6, -0.22, 0.22, 0.6)]),
    doublestab=lambda m: g_dagger(m, "steel", "rose"), evasion=ghosts, venom=lambda m: (blade(m, (-0.4, -0.4), (0.55, 0.55), 0.14, "steel", edge="lime"), drop(m, "lime", 0.6, (0.2, -0.35, 0.45))), cloak=lambda m: hood(m, "violet"),
    phasestep=lambda m: (ghosts(m, "violet"), crescent(m, "rose", 0.8, -1.2, 0.6, 0.09)), bladedance=lambda m: [blade(m, P(0.2, t)[1:], P(0.65, t + 0.5)[1:], 0.12, "steel" if i % 2 else "white") for i, t in enumerate(np.arange(6) * 1.047)],
    bloodedge=lambda m: (blade(m, (-0.6, -0.6), (0.5, 0.5), 0.14, "steel", edge="rose"), drop(m, "rose", 0.7, (0.2, -0.25, 0.4))), shadowbind=hand,
    eclipse=lambda m: ([m.cyl(P(0.4, t), P(0.98, t), 0.16, "rose", r2=0.01) for t in np.arange(10) * 0.628], m.sphere((0.1, 0, 0), 0.55, "dark")), assassinate=scythe,
    deathmark=lambda m: skull(m, 0.6), umbral=lambda m: hood(m, "dark", "violet"),
    mend=plus, smite=lambda m: (g_mace(m, "gold", "amber"), star(m, 0.34, "white", (0.2, -0.45, 0.45), 4)), blessing=lambda m: (hand(m, "skin"), halo(m, 0.55, 0.5)), faith=lambda m: g_book(m, "white", "amber"),
    sanctuary=lambda m: (m.torus((0, -0.5, 0), 0.8, 0.09, "amber"), plus(m, "white", 0.8)), haste=lambda m: (clock(m, "lime"), wing(m, 1, "white", 0.3)), revive=lambda m: (heart(m, "rose"), g_bolt(m, "amber", 0.7)),
    purge=lambda m: (drop(m, "cyan", 0.9), star(m, 0.3, "white", (0.3, 0.45, 0.5), 4)), judgement=lambda m: (beam(m, "amber", 0.4), halo(m, 0.2, 0.7, "gold")), choir=lambda m: (halo(m, -0.45, 0.7), halo(m, 0.05, 0.55), halo(m, 0.5, 0.4)),
    wings=lambda m: (wing(m, 1), wing(m, -1)), ascension=lambda m: (wing(m, 1), wing(m, -1), halo(m, 0.65, 0.35), m.capsule((0.1, 0.25, 0), (0.1, -0.7, 0), 0.2, 0.08, "gold")),
    wallop=lambda m: (g_hammer(m), star(m, 0.4, "amber", (0.35, 0.5, 0.55), 6)), toughhide=lambda m: fist(m), bomb=bomb, turret=turret, overclock=lambda m: (gear2(m), g_bolt(m, "amber", 0.9)), magfield=magnet,
    plating=lambda m: [m.box((0.1 * i, 0.4 - 0.4 * i, -0.15 + 0.15 * i), (0.08, 0.3, 0.6), "steel", r=0.06) for i in range(3)] + [m.sphere((0.1 * i + 0.1, 0.4 - 0.4 * i, z - 0.15 + 0.15 * i), 0.08, "gold") for i in range(3) for z in (-0.4, 0.4)],
    repair=lambda m: (wrench(m), plus(m, "lime", 0.5, 0.4)), quake=quake, megaturret=lambda m: turret(m, "fire", True), exoframe=exo, reactor=reactor,
    # Minstrel
    chord=lambda m: (note(m, "rose", (0.1, 0, 0.3), 0.85), waves(m, "rose", (0, -0.55, -0.7), 2)), pitch=lambda m: (note(m, "amber", (0.1, -0.05, -0.05), 0.95), halo(m, 0.75, 0.4)),
    marchsong=lambda m: (g_boots(m, "steel", "rose"), note(m, "amber", (0.5, 0.35, -0.5), 0.55)), discord=lambda m: (note(m, "violet", (0.1, 0, 0), 0.9), g_bolt(m, "rose", 0.8)),
    battlehymn=lambda m: (blade(m, (-0.6, -0.6), (0.6, 0.6), 0.14, "steel", edge="amber"), note(m, "rose", (0.4, -0.2, 0.4), 0.7)), lullaby=lambda m: (crescent(m, "amber", 0.68, 1.0, 5.2, 0.2), note(m, "cyan", (0.3, 0.05, 0.35), 0.6)),
    refrain=lambda m: (heart(m, "rose"), note(m, "white", (0.6, 0.0, 0), 0.6)), resonance=lambda m: (waves(m, "rose", (0, -0.75, -0.75), 4),),
    crescendo=lambda m: [note(m, c, (0.1, -0.35 + 0.35 * i, -0.6 + 0.55 * i), 0.4 + 0.2 * i) for i, c in enumerate(("rose", "amber", "white"))], feedback=lambda m: (m.torus((0, 0, 0), 0.8, 0.09, "violet", axis=(1, 0, 0)), g_bolt(m, "amber", 0.95)),
    ovation=lambda m: (hand(m, "skin"), star(m, 0.3, "amber", (0.4, 0.55, 0.55), 5), star(m, 0.22, "rose", (0.4, 0.6, -0.55), 5)), starsong=lambda m: (note(m, "amber", (0.15, -0.05, 0), 0.85, True), star(m, 0.26, "white", (0.3, 0.7, -0.6), 4)),
    # Wildcaller
    spiritdart=lambda m: (m.sphere((0, 0.25, 0.25), 0.4, "lime"), m.cyl((0, 0.15, 0.15), (0, -0.8, -0.8), 0.36, "lime", r2=0.02, k=0.05), [m.sphere((0.36, 0.3, 0.25 + z), 0.08, "dark") for z in (-0.14, 0.14)]),
    kinship=lambda m: (heart(m, "rose"), paw(m, "white", (0.5, 0, 0), 0.55)), callwolf=lambda m: beast(m, "cyan"), callmoth=lambda m: ([m.ellipsoid((0, 0.22, 0.48 * z), (0.08, 0.42, 0.44), "lime", R=roll(0.5 * z)) for z in (-1, 1)], [m.ellipsoid((0, -0.4, 0.34 * z), (0.08, 0.32, 0.28), "white", R=roll(-0.4 * z)) for z in (-1, 1)], m.capsule((0.1, 0.4, 0), (0.1, -0.5, 0), 0.13, 0.07, "amber")),
    bramblegrip=lambda m: (hand(m, "wood"), [m.sphere(P(0.72, t), 0.12, "lime") for t in (0.4, 2.2, 3.6)]), packhowl=lambda m: (beast(m, "steel"), waves(m, "amber", (0.6, 0.1, 0.1), 2)),
    sporecloud=lambda m: ([m.sphere((0, y, z), r, "lime") for y, z, r in ((-0.1, -0.4, 0.38), (0.15, 0.1, 0.45), (-0.15, 0.5, 0.34))], [m.sphere((0.42, y, z), 0.1, "violet") for y, z in ((0.2, 0), (-0.15, -0.35), (-0.05, 0.5), (0.6, -0.55), (-0.65, 0.2))]),
    soulbond=lambda m: (m.torus((0, 0, -0.3), 0.46, 0.1, "lime", axis=(1, 0, 0)), m.torus((0.08, 0, 0.3), 0.46, 0.1, "cyan", axis=(1, 0, 0.25))), callbear=lambda m: beast(m, "violet", "round", "cyan"),
    wildhunt=lambda m: [paw(m, c, (0.05 * i, y, z), 0.5) for i, (c, y, z) in enumerate((("cyan", -0.5, -0.5), ("lime", 0.02, 0.05), ("white", 0.52, 0.52)))], communion=lambda m: (plus(m, "lime", 0.75), paw(m, "white", (0.4, 0, 0), 0.45)),
    astralform=lambda m: (m.ellipsoid((0, -0.25, 0), (0.3, 0.42, 0.36), "cyan"), star(m, 0.2, "amber", (0.35, -0.15, 0), 4), [(m.capsule((0, 0.1, 0.18 * z), (0, 0.55, 0.46 * z), 0.07, None, "gold"), m.capsule((0, 0.5, 0.43 * z), (0, 0.9, 0.34 * z), 0.06, 0.02, "gold"), m.capsule((0, 0.45, 0.42 * z), (0, 0.68, 0.76 * z), 0.06, 0.02, "gold")) for z in (-1, 1)]),
)
GEAR = dict(lute=g_lute, bell=g_bell, sword=g_sword, staff=g_staff, bow=g_bow, dagger=g_dagger, mace=g_mace, hammer=g_hammer, plate=g_plate, leather=g_leather, robe=g_robe, helm=g_helm, boots=g_boots, cloak=g_cloak, shield=g_shield, book=g_book, bracer=g_bracer, gear=g_gear, ring=g_ring)


def v_lamp(m, c):  # a night-light in the shape of a snail
    m.ellipsoid((0, -0.5, 0.05), (0.2, 0.16, 0.75), "gold")
    m.capsule((0, -0.45, -0.6), (0, 0.05, -0.72), 0.14, 0.1, "gold")
    for z in (-0.12, 0.1):
        m.capsule((0.05, 0.1, -0.72), (0.05, 0.38, -0.72 + z), 0.035, None, "gold")
        m.sphere((0.05, 0.4, -0.72 + z), 0.07, "dark")
    m.sphere((0, 0.02, 0.15), 0.52, c)
    m.torus((0.36, 0.02, 0.15), 0.3, 0.05, "gold", axis=(1, 0, 0))
    m.torus((0.46, 0.02, 0.15), 0.12, 0.045, "gold", axis=(1, 0, 0))


def v_magnet(m, c):  # a child's glove, of red iron
    m.box((0, -0.62, 0), (0.24, 0.16, 0.4), "steel", r=0.06)
    m.ellipsoid((0, -0.12, 0), (0.26, 0.42, 0.44), c)
    for i, (z, l) in enumerate(((-0.33, 0.3), (-0.11, 0.42), (0.11, 0.42), (0.33, 0.3))):
        m.capsule((0, 0.15, z), (0, 0.3 + l * 0.9, z * 1.15), 0.115, None, c)
        m.sphere((0, 0.34 + l * 0.95, z * 1.17), 0.115, "steel")
    m.capsule((0, -0.2, 0.4), (0.02, 0.1, 0.74), 0.13, 0.12, c)
    g_bolt(m, "cyan", 0.42)


def v_mirror(m, c):
    m.capsule((0, -0.25, -0.25), (0, -0.85, -0.85), 0.1, 0.13, "gold")
    m.torus((0, 0.18, 0.18), 0.55, 0.1, "gold", axis=(1, 0, 0))
    m.ellipsoid((0, 0.18, 0.18), (0.06, 0.52, 0.52), c)
    m.box((0.07, 0.3, 0.1), (0.02, 0.05, 0.3), "white", R=roll(0.8), r=0.01)
    m.sphere((0, 0.72, 0.72), 0.1, "gold")


def v_watch(m, c):
    m.cyl((-0.08, -0.12, 0), (0.1, -0.12, 0), 0.68, "gold")
    m.cyl((0, -0.12, 0), (0.14, -0.12, 0), 0.54, c)
    for a in range(4):
        m.sphere((0.16, -0.12 + 0.42 * math.sin(a * 1.571), 0.42 * math.cos(a * 1.571)), 0.05, "dark")
    m.capsule((0.18, -0.12, 0), (0.18, -0.12, -0.32), 0.045, None, "dark")
    m.capsule((0.18, -0.12, 0), (0.18, 0.1, 0.1), 0.05, None, "rose")
    m.cyl((0, 0.56, 0), (0, 0.7, 0), 0.1, "gold")
    m.torus((0, 0.82, 0), 0.14, 0.045, "gold", axis=(1, 0, 0))


def v_key(m, c):  # small and plain, or big and with a face
    big = c == "gold"
    m.torus((0, 0.4, 0.4), 0.3, 0.11, "gold" if big else "steel", axis=(1, 0, 0))
    if big:
        m.cyl((-0.05, 0.4, 0.4), (0.06, 0.4, 0.4), 0.3, "gold")
        for z in (-0.1, 0.1):
            m.sphere((0.1, 0.46, 0.4 + z), 0.055, "dark")
        for t in (-2.4, -1.9, -1.57, -1.2, -0.7):
            m.sphere((0.1, 0.4 + 0.17 * math.sin(t), 0.4 + 0.17 * math.cos(t)), 0.035, "dark")
    k = "gold" if big else "steel"
    m.capsule((0, 0.18, 0.18), (0, -0.72, -0.72), 0.095, None, k)
    for t in (0.62, 0.36):
        m.capsule((0, -t, -t), (0, -t - 0.24, -t + 0.24), 0.085, None, k)
    if not big:
        m.torus((0.05, 0.18, 0.18), 0.12, 0.05, "rose", axis=(0, 1, 1))


def v_turn(m, c):  # a wind-up key, with a heart in the middle
    m.capsule((0, -0.75, 0), (0, 0.0, 0), 0.11, None, "gold")
    for z in (-1, 1):
        m.torus((0, 0.32, 0.4 * z), 0.32, 0.11, "gold", axis=(1, 0, 0))
    m.sphere((0.05, 0.12, 0), 0.24, c)
    for z in (-0.12, 0.12):
        m.sphere((0.12, 0.16, z), 0.15, c)
    m.cyl((0.12, 0.08, 0), (0.12, -0.14, 0), 0.17, c, r2=0.02)


STUFF = dict(vlamp=v_lamp, vmagnet=v_magnet, vmirror=v_mirror, vwatch=v_watch, vkey=v_key, vturn=v_turn, potion=g_potion, cell=g_cell, chip=g_chip, ration=g_ration, orb=g_orb, hide=g_hide, plate=g_scrap, leaf=g_leaf, dust=g_dust, rock=g_rock, badge=g_badge, scale=g_scale, ingot=g_ingot, shard=g_shard, chart=g_chart, card=g_card, herb=g_herb, fish=fish, dish=dish, egg=egg, cog=cog, silk=silk, plank=plank, cheese=cheese)
TINTS = "vlamp:amber vmagnet:rose vmirror:cyan vwatch:white vkey:white vkey:gold vturn:rose cheese:amber chart:amber plank:amber potion:fire potion:cyan potion:gold rock:amber rock:lime2 rock:cyan2 rock:violet herb:amber herb:cyan herb:violet fish:white fish:amber fish:cyan fish:violet orb:white cog:amber silk:violet badge:cyan badge:violet badge:rose shard:violet dish:amber dish:rose dish:lime dish:cyan dish:violet egg:neutral egg:fire egg:frost egg:volt egg:terra egg:light egg:void egg:toxic potion:rose potion:amber potion:white potion:lime potion:violet cell:cyan cell:violet cell:amber cell:lime chip:violet chip:cyan ration:amber orb:lime orb:violet hide:amber plate:white leaf:lime dust:violet rock:cyan rock:lime badge:amber badge:white scale:rose ingot:amber shard:cyan shard:amber card:mob card:boss".split()


RELIC = dict(sword=("gold", "white"), staff=("dark", "violet"), bow=("white", "amber"), dagger=("dark", "violet"), mace=("gold", "amber"), hammer=("gold", "lime"), lute=("violet", "amber"), bell=("white", "lime"), gun=("gold", "dark"), tome=("dark", "gold"), claw=("gold", "dark"))


if __name__ == "__main__":  # sigils draws with the glyphs above, so it can only come in once they exist
    import sigils
    SKILL.update({k: (lambda m, r=r: sigils.draw(m, r)) for k, r in sigils.NEW.items()})
    GEAR.update(gun=sigils.gun, tome=sigils.tome, claw=sigils.claw)  # the shop sells these as well


UNIQUE = json.loads((Path(__file__).parent / "uniques.json").read_text())  # written by tools/unique-art.js from shared/uniques.js


TALK = "vanguard arcanist strider shade acolyte tinker minstrel caller gunner summoner changer novice".split()  # the ones with a face (talkers.py)


def names():
    out = [f"s:{k}" for k in SKILL] + TINTS + [f"{g}:{t}" for g in GEAR for t in range(8)] + [f"relic:{g}" for g in RELIC] + [f"talk:{g}" for g in TALK]
    return list(dict.fromkeys(out + ["credits:gold"] + [f"hat:{n}" for n in headgear.NAMES if n not in ("jackx", "millb", "millc", "nestx", "treeb", "treec", "treed", "kettlex", "boox", "brolx")] + [f"mnt:{n}" for n in mounts.NAMES] + [f"ins:{n}" for n in instruments.NAMES] + [f"u:{n}" for n in UNIQUE]))


def build(name):
    m = KModel()
    a, b = name.split(":")
    if a == "hat":
        headgear.hat(m, b)
    elif a == "mnt":
        mounts.mount(m, b)
    elif a == "ins":
        instruments.make(m, b)
    elif a == "s":
        SKILL[b](m)
    elif a == "u":
        sigils.draw(m, UNIQUE[b])
    elif a == "credits":
        for y, z, x in ((-0.45, -0.3, 0), (-0.25, -0.3, 0), (-0.05, -0.3, 0), (-0.45, 0.4, 0.2), (-0.25, 0.4, 0.2)):
            m.cyl((x, y - 0.08, z), (x, y + 0.08, z), 0.42, "gold")
        m.cyl((0.3, 0.2, 0.15), (0.42, 0.2, 0.15), 0.4, "gold")
        m.sphere((0.42, 0.2, 0.15), 0.16, "cyan")
    elif a == "talk":
        import talkers
        skin, fc, k = talkers.WHO[b][0](m)
        for s in (1, -1):                                                    # no room for more of a face than this
            m.ellipsoid((fc[0] + 0.10, fc[1] - 0.05, fc[2] + 0.20 * s), (0.10, 0.17, 0.115), "white")
            m.ellipsoid((fc[0] + 0.19, fc[1] - 0.07, fc[2] + 0.19 * s), (0.06, 0.11, 0.07), "dark")
        for q in m.prims:
            q.mat = dict(bark="wood", leaf="lime", paper="white", ink="dark", brass="gold", blue="cyan").get(q.mat, q.mat)
    elif a == "relic":
        GEAR[b](m, *RELIC[b])
        g = RELIC[b][1] if RELIC[b][1] != "white" else "amber"
        m.torus((-0.55, 0, 0), 0.84, 0.05, g, axis=(1, 0, 0))
        for t in (0.6, 2.7, 4.8):
            star(m, 0.19, "white", tuple(P(0.84, t, -0.3)), 4)
    elif b.isdigit():
        GEAR[a](m, *TIER[int(b)])
    else:
        STUFF[a](m, b.rstrip("2"))
    return m


PAL = Palette.generated({k: dict(hue=h, n=n, light=l, chroma=c, shift_dark=25) for k, (h, n, l, c) in RAMP.items()})


def one(name):
    if name[:4] == "mnt:":
        kit.PPU, kit.PITCH = 25.0, 34.0
        try:
            return name, sprite(build(name), MATS, PAL, (SIZE, SIZE), 20, yaw=35.0, ss=4)
        finally:
            kit.PPU, kit.PITCH = S, 14.0
    if name[:4] == "hat:" and name[4:] in headgear.LIVE:  # these have colours of their own: the nearest that we have got
        kit.PPU = 36.0
        try:
            q = headgear.pal_for(name[4:])
            im = sprite(build(name), headgear.MATS, q, (SIZE, SIZE), 9 - 0.1 * 36 + (0 if name[4:] in ("camp", "orr", "mill", "tree", "nest", "jack", "ufo", "cloud", "volc") else 2), yaw=62.0, ss=4)
            mine, theirs = np.array([c[:3] for c in PAL.colors], float), np.array([c[:3] for c in q.colors], float)
            return name, np.array([0] + [1 + int(((mine[1:] - c) ** 2).sum(1).argmin()) for c in theirs[1:]], np.uint8)[im]
        finally:
            kit.PPU = S
    if name[:5] == "talk:":
        kit.PPU = 16.5
        try:
            return name, sprite(build(name), MATS, PAL, (SIZE, SIZE), SIZE / 2 - 2, yaw=72.0, ss=3)
        finally:
            kit.PPU = S
    if name[:4] == "hat:":
        kit.PPU = 44.0
        try:
            return name, sprite(build(name), MATS, PAL, (SIZE, SIZE), 13 - 0.1 * 44 + (4 if name[4:] in ("visor", "frog", "fin", "phones") else 0), yaw=62.0, ss=4)
        finally:
            kit.PPU = S
    return name, sprite(build(name), MATS, PAL, (SIZE, SIZE), SIZE / 2, yaw=72.0, ss=3)


if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[1] == "see":  # python3 icons.py see out.png name...
    got = dict(one(n) for n in names() if n.split(":")[0] in sys.argv[3:] or n in sys.argv[3:])
    im = Image.fromarray(np.concatenate([np.concatenate([v, np.zeros((SIZE, 2), np.uint8)], 1) for v in got.values()], 1), "P")
    im.putpalette(lut(PAL).tobytes())
    im.convert("RGB").resize((im.width * 3, im.height * 3), 0).save(sys.argv[2])
elif __name__ == "__main__":
    fr = dict(parallel(one, names()))
    keys, W = names(), 24
    canvas = np.zeros((SIZE * math.ceil(len(keys) / W), SIZE * W), np.uint8)
    idx = {}
    for i, k in enumerate(keys):
        x, y = i % W, i // W
        canvas[y * SIZE:(y + 1) * SIZE, x * SIZE:(x + 1) * SIZE] = fr[k]
        idx[k] = [x, y]
    im = Image.fromarray(canvas, "P")
    im.putpalette(lut(PAL).tobytes())
    im.save(OUT / "world" / "icons.png", transparency=0, optimize=True)
    write_json(OUT / "world" / "icons.json", {"size": SIZE, "w": W, "h": math.ceil(len(keys) / W), "i": idx})
    twin("icons")
    print("icons", len(keys), im.size)
