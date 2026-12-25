"""Furniture and interior walls for player cabins. Every piece faces +x; the client mirrors it for the other wall.

python3 furniture.py sheet NAME...   writes art/preview.png with only these pieces"""
import sys

import scenery2 as s2
from scenery2 import *


def legs(m, hx, hz, h, mat="wood_d", r=0.035):
    for x in (-hx, hx):
        for z in (-hz, hz):
            m.capsule((x, r, z), (x, h, z), r, None, mat)


def fu_bed():
    m = KModel()
    m.box((-0.02, 0.15, 0), (0.42, 0.09, 0.84), "wood", r=0.03)
    m.box((-0.02, 0.27, 0), (0.39, 0.08, 0.8), "paper", r=0.05)
    m.box((0.0, 0.31, 0.2), (0.42, 0.075, 0.6), "roof", r=0.06)
    m.box((0.0, 0.335, -0.33), (0.425, 0.07, 0.09), "snow", r=0.05)
    for q in range(4):
        m.sphere((0.43, 0.3, -0.05 + 0.23 * q), 0.03, "gold")
    m.ellipsoid((-0.02, 0.41, -0.62), (0.27, 0.09, 0.15), "snow")
    m.box((-0.02, 0.42, -0.87), (0.45, 0.36, 0.045), "wood", r=0.03)
    m.box((-0.02, 0.24, 0.87), (0.45, 0.2, 0.045), "wood", r=0.03)
    m.capsule((-0.47, 0.8, -0.87), (0.43, 0.8, -0.87), 0.05, None, "gold")
    m.sphere((-0.02, 0.5, -0.81), 0.07, "cyan")
    return m


def fu_sofa(c="cloth"):
    m = KModel()
    m.box((0.0, 0.2, 0), (0.36, 0.12, 0.78), c, r=0.07)
    m.box((-0.29, 0.46, 0), (0.11, 0.3, 0.78), c, r=0.09)
    for z in (-0.8, 0.8):
        m.box((0.02, 0.33, z), (0.36, 0.2, 0.09), c, r=0.08)
    for z in (-0.35, 0.35):
        m.box((0.07, 0.36, z), (0.28, 0.07, 0.33), c, r=0.06)
    m.box((-0.08, 0.52, -0.5), (0.06, 0.16, 0.16), "amber", R=rot(pitch=0.3), r=0.06)
    m.box((-0.08, 0.52, 0.52), (0.06, 0.16, 0.16), "cyan", R=rot(pitch=0.3), r=0.06)
    legs(m, 0.3, 0.74, 0.1, "gold", 0.03)
    return m


def fu_chair(c="roof2"):
    m = KModel()
    m.box((0.02, 0.22, 0), (0.29, 0.1, 0.3), c, r=0.08)
    m.box((-0.24, 0.46, 0), (0.09, 0.3, 0.3), c, r=0.09)
    for z in (-0.29, 0.29):
        m.box((0.03, 0.34, z), (0.26, 0.05, 0.055), "wood", r=0.04)
        m.capsule((0.24, 0.05, z), (0.24, 0.32, z), 0.035, None, "wood")
    legs(m, 0.22, 0.22, 0.12)
    m.box((0.03, 0.34, 0), (0.22, 0.05, 0.21), c, r=0.05)
    return m


def fu_easel():
    """A broad easel. The client puts a postcard of the owner's on the pale board."""
    m = KModel()
    m.box((0, 1.0, 0), (0.05, 0.56, 0.93), "wood_d", r=0.03)
    m.box((0.055, 1.0, 0), (0.02, 0.48, 0.85), "gold", r=0.01)
    m.box((0.075, 1.0, 0), (0.014, 0.44, 0.81), "paper", r=0.004)
    for z in (-0.62, 0.62):
        m.capsule((0.1, 0.03, z * 1.12), (-0.02, 1.62, z), 0.04, None, "wood")
        m.capsule((-0.4, 0.03, z), (-0.05, 1.3, z), 0.035, None, "wood_d")
    m.box((0.08, 0.42, 0), (0.09, 0.03, 0.9), "wood", r=0.02)
    m.sphere((0, 1.62, 0), 0.07, "gold")
    m.capsule((0, 1.55, -0.3), (0, 1.55, 0.3), 0.03, None, "gold")
    return m


def fu_table():
    m = KModel()
    m.cyl((0, 0.4, 0), (0, 0.46, 0), 0.43, "wood")
    m.torus((0, 0.43, 0), 0.43, 0.025, "wood_d")
    m.cyl((0, 0.03, 0), (0, 0.42, 0), 0.07, "wood_d")
    m.cyl((0, 0.0, 0), (0, 0.05, 0), 0.24, "wood_d", r2=0.12)
    m.cyl((0, 0.46, 0), (0, 0.47, 0), 0.24, "paper")
    m.cyl((0.0, 0.47, 0.0), (0.0, 0.57, 0.0), 0.075, "cyan", r2=0.05)
    for x, z in ((0.05, 0.03), (-0.05, 0.02), (0.0, -0.06)):
        m.sphere((x, 0.66 + x, z), 0.055, "rose" if x > 0 else "amber")
        m.capsule((0, 0.55, 0), (x, 0.63 + x, z), 0.012, None, "vine")
    m.cyl((0.27, 0.47, -0.16), (0.27, 0.54, -0.16), 0.045, "snow")
    m.cyl((0.12, 0.47, 0.3), (0.12, 0.54, 0.3), 0.045, "snow")
    return m


def fu_books():
    m = KModel()
    m.box((-0.2, 0.68, 0), (0.22, 0.68, 0.46), "wood_d", r=0.02)
    for z in (-0.46, 0.46):
        m.box((-0.18, 0.7, z), (0.26, 0.7, 0.035), "wood", r=0.015)
    rg = np.random.default_rng(4)
    for s in range(4):
        y = 0.06 + 0.34 * s
        m.box((-0.17, y, 0), (0.25, 0.028, 0.46), "wood", r=0.01)
        z = -0.4
        while z < 0.38:
            w, h = 0.03 + 0.02 * rg.random(), 0.2 + 0.08 * rg.random()
            if s == 2 and -0.1 < z < 0.12:
                z += 0.24
                continue
            m.box((0.0, y + 0.03 + h / 2, z + w / 2), (0.06, h / 2, w / 2 - 0.003), ("roof", "roof2", "vine", "gold", "cloth", "paper", "copper")[rg.integers(7)], r=0.006)
            z += w + 0.004
    m.box((-0.17, 1.4, 0), (0.28, 0.04, 0.52), "wood", r=0.015)
    m.sphere((0.0, 0.86, 0.02), 0.09, "cyan")
    m.sphere((-0.1, 1.55, 0.24), 0.12, "leaf")
    m.cyl((-0.1, 1.43, 0.24), (-0.1, 1.5, 0.24), 0.08, "brick", r2=0.1)
    return m


def fu_lamp():
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.05, 0), 0.19, "gold", r2=0.15)
    m.capsule((0, 0.05, 0), (0, 1.05, 0), 0.025, None, "gold")
    m.cyl((0, 1.0, 0), (0, 1.34, 0), 0.25, "amber", r2=0.14)
    m.torus((0, 1.0, 0), 0.25, 0.018, "gold")
    m.torus((0, 1.34, 0), 0.14, 0.015, "gold")
    m.capsule((0.12, 0.98, 0.08), (0.12, 0.82, 0.08), 0.01, None, "gold")
    m.sphere((0.12, 0.8, 0.08), 0.025, "rose")
    return m


def fu_lava():
    m = KModel()
    m.box((0, 0.16, 0), (0.24, 0.16, 0.24), "wood", r=0.03)
    m.box((0, 0.34, 0), (0.28, 0.025, 0.28), "wood_d", r=0.01)
    m.cyl((0, 0.36, 0), (0, 0.46, 0), 0.12, "metal", r2=0.08)
    m.cyl((0, 0.46, 0), (0, 0.86, 0), 0.115, "violet", r2=0.07)
    for y, r in ((0.55, 0.075), (0.68, 0.06), (0.78, 0.045)):
        m.sphere((0.055, y, 0.04), r, "rose")
    m.cyl((0, 0.86, 0), (0, 0.95, 0), 0.07, "metal", r2=0.03)
    return m


def fu_plant(big=True):
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.3, 0), 0.17, "brick", r2=0.24)
    m.torus((0, 0.3, 0), 0.24, 0.03, "brick_l")
    m.cyl((0, 0.27, 0), (0, 0.3, 0), 0.21, "bark")
    rg = np.random.default_rng(2)
    n = 11 if big else 8
    for i in range(n):
        a, e = i * 2.4, 0.4 + 0.55 * (i / n)
        p = V(0, 0.3, 0)
        for q in range(1, 6):
            t = q / 5
            r = (0.5 if big else 0.34) * t * (1.15 - e * 0.7)
            w = V(math.cos(a) * r, 0.3 + (1.0 if big else 0.5) * e * math.sin(min(1.9, t * 2.0)) * (0.8 + 0.2 * rg.random()), math.sin(a) * r)
            m.capsule(p, w, 0.05 * (1.2 - t) + 0.012, 0.05 * (1.0 - t) + 0.012, "leaf" if i % 3 else "vine", k=0.01)
            p = w
        if not big and i % 2:
            m.sphere(p, 0.07, "rose" if i % 4 == 1 else "violet")
    return m


def fu_tank2():
    """The long one, for what you have caught yourself: nothing in it but water, weed and a very small castle."""
    m = KModel()
    m.box((0, 0.17, 0), (0.33, 0.17, 1.3), "wood", r=0.03)
    for z in (-0.98, -0.33, 0.33, 0.98):
        m.box((0.33, 0.17, z), (0.015, 0.12, 0.27), "wood_d", r=0.01)
        m.sphere((0.36, 0.17, z), 0.03, "gold")
    m.box((0, 0.82, 0), (0.3, 0.46, 1.27), "cyan", r=0.02)
    m.box((0.02, 0.4, 0), (0.3, 0.06, 1.27), "sand", r=0.02)
    m.box((0, 1.31, 0), (0.33, 0.05, 1.31), "gold", r=0.02)
    m.box((0, 1.39, 0), (0.12, 0.04, 0.9), "metal", r=0.02)
    for z in (-1.27, 1.27):
        m.box((0.3, 0.82, z), (0.03, 0.46, 0.035), "gold", r=0.01)
    for i, (z, h) in enumerate(((-1.1, 0.5), (-1.0, 0.32), (-0.9, 0.42), (0.5, 0.26), (0.98, 0.6), (1.08, 0.4), (1.16, 0.3))):
        m.capsule((0.31, 0.42, z), (0.32, 0.44 + h * 0.6, z + 0.05), 0.03, 0.024, "vine")
        m.capsule((0.32, 0.44 + h * 0.6, z + 0.05), (0.31, 0.44 + h, z), 0.024, 0.01, "vine", k=0.01)
    for z, h in ((0.02, 0.2), (0.2, 0.3), (0.11, 0.14)):
        m.cyl((0.27, 0.42, z), (0.27, 0.44 + h, z), 0.05, "stone")
        m.cyl((0.27, 0.44 + h, z), (0.27, 0.52 + h, z), 0.065, "rose", r2=0.005)
    m.sphere((0.28, 0.45, -0.5), 0.07, "stone")
    m.sphere((0.28, 0.44, -0.62), 0.045, "stone")
    return m


def fu_tank():
    m = KModel()
    m.box((0, 0.2, 0), (0.27, 0.2, 0.68), "wood", r=0.03)
    for z in (-0.33, 0.33):
        m.box((0.27, 0.2, z), (0.015, 0.14, 0.27), "wood_d", r=0.01)
        m.sphere((0.3, 0.2, z), 0.03, "gold")
    m.box((0, 0.68, 0), (0.24, 0.27, 0.65), "cyan", r=0.02)
    m.box((0.02, 0.45, 0), (0.24, 0.05, 0.65), "sand", r=0.02)
    m.box((0, 0.98, 0), (0.27, 0.05, 0.69), "metal", r=0.02)
    for z, h in ((-0.45, 0.3), (-0.37, 0.2), (0.4, 0.34), (0.48, 0.22)):
        m.capsule((0.25, 0.48, z), (0.26, 0.5 + h, z + 0.03), 0.026, 0.012, "vine")
    for z, y, c, s in ((-0.12, 0.74, "amber", 1), (0.16, 0.62, "rose", -1), (0.02, 0.86, "violet", 1)):
        m.ellipsoid((0.26, y, z), (0.03, 0.055, 0.085), c)
        m.capsule((0.26, y, z - 0.07 * s), (0.26, y + 0.04, z - 0.14 * s), 0.03, 0.02, c)
    m.sphere((0.24, 0.52, 0.18), 0.075, "stone")
    return m


def fu_fire():
    m = KModel()
    m.box((-0.12, 0.42, 0), (0.33, 0.42, 0.48), "brick", r=0.02)
    m.box((-0.06, 0.05, 0), (0.44, 0.05, 0.5), "stone", r=0.02)
    m.box((0.2, 0.34, 0), (0.03, 0.24, 0.27), "dark", r=0.02)
    m.cyl((0.2, 0.52, 0), (0.24, 0.52, 0), 0.26, "dark")
    m.box((-0.08, 0.88, 0), (0.42, 0.05, 0.55), "wood", r=0.02)
    m.box((-0.2, 1.3, 0), (0.2, 0.42, 0.28), "brick", r=0.02)
    for z in (-0.12, 0.1):
        m.capsule((0.26, 0.14, z - 0.12), (0.28, 0.16, z + 0.12), 0.05, None, "bark")
    for z, h, c in ((0, 0.34, "amber"), (-0.11, 0.22, "rose"), (0.12, 0.24, "amber"), (0.02, 0.18, "gold")):
        m.capsule((0.28, 0.2, z), (0.27, 0.2 + h, z + 0.02), 0.075, 0.012, c, k=0.02)
    for z in (-0.36, 0.36):
        m.cyl((0.0, 0.93, z), (0.0, 1.06, z), 0.035, "snow")
        m.sphere((0.0, 1.1, z), 0.03, "amber")
    return ruled(m, masonry({"brick"}, 0.24, 0.13))


def fu_juke():
    m = KModel()
    m.box((-0.06, 0.45, 0), (0.24, 0.45, 0.34), "wood", r=0.04)
    m.cyl((-0.3, 0.9, 0), (0.18, 0.9, 0), 0.34, "wood")
    for r, c in ((0.31, "amber"), (0.23, "rose"), (0.15, "cyan")):
        m.torus((0.19, 0.9, 0), r, 0.032, c, axis=(1, 0, 0))
    for z in (-0.31, 0.31):
        m.capsule((0.19, 0.1, z), (0.19, 0.9, z), 0.035, None, "amber" if z < 0 else "rose")
    m.box((0.19, 0.42, 0), (0.02, 0.24, 0.2), "dark", r=0.02)
    for q in range(5):
        m.capsule((0.215, 0.22 + 0.09 * q, -0.17), (0.215, 0.22 + 0.09 * q, 0.17), 0.014, None, "gold")
    m.sphere((0.21, 0.9, 0), 0.075, "snow")
    m.box((-0.06, 0.04, 0), (0.28, 0.04, 0.38), "metal", r=0.02)
    return m


def fu_arcade():
    m = KModel()
    m.box((-0.05, 0.36, 0), (0.28, 0.36, 0.3), "roof", r=0.02)
    m.box((-0.14, 0.98, 0), (0.19, 0.3, 0.3), "roof", r=0.02)
    m.box((0.06, 1.33, 0), (0.18, 0.1, 0.31), "rose", r=0.02)
    m.box((0.08, 1.0, 0), (0.02, 0.21, 0.24), "dark", R=rot(pitch=0.15), r=0.02)
    m.box((0.1, 1.0, 0), (0.015, 0.18, 0.21), "cyan", R=rot(pitch=0.15), r=0.02)
    for y, z in ((1.08, -0.1), (1.08, 0.0), (1.08, 0.1), (0.98, -0.05), (0.98, 0.05)):
        m.box((0.115, y, z), (0.012, 0.022, 0.026), "violet", r=0.004)
    m.box((0.115, 0.87, 0.02), (0.012, 0.018, 0.04), "amber", r=0.004)
    m.box((0.17, 0.74, 0), (0.17, 0.045, 0.3), "metal", R=rot(pitch=-0.2), r=0.02)
    m.capsule((0.2, 0.78, -0.13), (0.2, 0.88, -0.13), 0.014, None, "dark")
    m.sphere((0.2, 0.9, -0.13), 0.036, "rose")
    for z, c in ((0.05, "amber"), (0.14, "lime"), (0.22, "cyan")):
        m.sphere((0.22, 0.79, z), 0.028, c)
    for q in range(3):
        m.box((0.235, 0.22 + 0.16 * q, 0), (0.012, 0.03, 0.27), ("rose", "amber", "cyan")[q], r=0.004)
    return m


def fu_scope():
    m = KModel()
    for a in range(3):
        t = a * TAU / 3 + 0.5
        m.capsule((0, 0.72, 0), (0.32 * math.cos(t), 0.0, 0.32 * math.sin(t)), 0.028, 0.022, "wood")
    m.sphere((0, 0.74, 0), 0.07, "gold")
    d = unit(V(0.75, 0.75, -0.25))
    c = V(0, 0.86, 0)
    m.cyl(c - d * 0.38, c + d * 0.12, 0.065, "brass", r2=0.08)
    m.cyl(c + d * 0.1, c + d * 0.6, 0.1, "roof", r2=0.115)
    m.torus(c + d * 0.6, 0.115, 0.022, "gold", axis=d)
    m.cyl(c + d * 0.59, c + d * 0.61, 0.1, "cyan")
    m.torus(c + d * 0.1, 0.09, 0.02, "gold", axis=d)
    m.cyl(c - d * 0.48, c - d * 0.38, 0.045, "dark")
    return m


def fu_synth():
    m = KModel()
    m.box((-0.04, 0.5, 0), (0.24, 0.08, 0.7), "dark", r=0.03)
    m.box((-0.17, 0.72, 0), (0.09, 0.18, 0.7), "wood", r=0.03)
    m.box((0.07, 0.59, 0), (0.12, 0.02, 0.62), "snow", r=0.004)
    for q in range(14):
        if q % 7 not in (2, 6):
            m.box((0.02, 0.62, -0.54 + 0.083 * q), (0.07, 0.018, 0.02), "dark", r=0.004)
    for q in range(6):
        m.sphere((-0.075, 0.75, -0.5 + 0.12 * q), 0.026, ("rose", "amber", "lime", "cyan", "violet", "rose")[q])
    m.box((-0.075, 0.76, 0.38), (0.012, 0.09, 0.2), "cyan", r=0.01)
    for z in (-0.6, 0.6):
        m.capsule((0.12, 0.03, z), (-0.16, 0.45, z), 0.03, None, "metal")
        m.capsule((-0.2, 0.03, z), (0.08, 0.45, z), 0.03, None, "metal")
    m.box((-0.14, 0.96, -0.12), (0.02, 0.09, 0.14), "paper", R=rot(pitch=0.25), r=0.004)
    return m


def fu_orrery():
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.08, 0), 0.28, "wood", r2=0.24)
    m.capsule((0, 0.08, 0), (0, 0.72, 0), 0.04, None, "brass")
    c = V(0, 0.95, 0)
    m.sphere(c, 0.13, "amber")
    for r, ax, k, rr, t in ((0.26, (0.2, 1, 0.1), "cyan", 0.05, 0.6), (0.38, (-0.25, 1, 0.2), "rose", 0.065, 2.7), (0.5, (0.1, 1, -0.3), "violet", 0.08, 5.0)):
        m.torus(c, r, 0.012, "gold", axis=ax)
        a = unit(V(*ax))
        u = unit(np.cross(a, V(0, 0, 1)))
        m.sphere(c + u * r * math.cos(t) + np.cross(a, u) * r * math.sin(t), rr, k)
    return m


def fu_chest():
    m = KModel()
    m.box((0, 0.17, 0), (0.24, 0.17, 0.37), "wood", r=0.02)
    m.cyl((0, 0.34, -0.37), (0, 0.34, 0.37), 0.235, "wood")
    for z in (-0.27, 0.27):
        m.box((0, 0.18, z), (0.25, 0.18, 0.035), "gold", r=0.01)
        m.torus((0, 0.34, z), 0.232, 0.026, "gold", axis=(0, 0, 1))
    m.box((0.245, 0.34, 0), (0.025, 0.07, 0.06), "gold", r=0.015)
    m.sphere((0.27, 0.33, 0), 0.026, "cyan")
    return m


def fu_kitchen():
    m = KModel()
    m.box((-0.04, 0.34, 0), (0.28, 0.34, 0.76), "paper", r=0.02)
    m.box((-0.02, 0.71, 0), (0.32, 0.035, 0.8), "wood", r=0.015)
    for z in (-0.5, 0.0):
        m.box((0.245, 0.36, z), (0.014, 0.24, 0.2), "wall_d", r=0.01)
        m.capsule((0.27, 0.48, z + 0.13), (0.27, 0.56, z + 0.13), 0.015, None, "gold")
    m.box((0.245, 0.33, 0.5), (0.016, 0.19, 0.19), "dark", r=0.02)
    m.box((0.262, 0.31, 0.5), (0.01, 0.1, 0.13), "amber", r=0.01)
    for x in (-0.13, 0.13):
        m.cyl((x, 0.745, 0.5), (x, 0.76, 0.5), 0.1, "dark")
    m.cyl((0.0, 0.76, 0.47), (0.0, 0.93, 0.47), 0.13, "roof2", r2=0.15)
    m.cyl((0.0, 0.93, 0.47), (0.0, 0.96, 0.47), 0.155, "metal", r2=0.05)
    m.box((0.02, 0.76, -0.08), (0.14, 0.015, 0.17), "wood_l", r=0.01)
    m.sphere((0.05, 0.81, -0.14), 0.05, "rose")
    m.sphere((-0.02, 0.81, -0.02), 0.05, "lime")
    for z, c in ((-0.5, "cyan"), (-0.28, "amber"), (0.05, "rose"), (0.3, "lime")):
        m.cyl((-0.06, 0.74, z * 0.5 - 0.42), (-0.06, 0.88, z * 0.5 - 0.42), 0.04, c)
    return m


def fu_dummy():
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.07, 0), 0.26, "wood", r2=0.22)
    m.capsule((0, 0.07, 0), (0, 0.5, 0), 0.045, None, "wood_d")
    m.ellipsoid((0, 0.68, 0), (0.19, 0.27, 0.22), "sand")
    m.sphere((0, 1.05, 0), 0.16, "sand")
    m.capsule((0, 0.8, -0.44), (0, 0.8, 0.44), 0.05, None, "wood")
    for r, c in ((0.15, "roof2"), (0.1, "snow"), (0.05, "roof2")):
        m.cyl((0.17, 0.7, 0), (0.19 + 0.01 * (0.15 - r) * 10, 0.7, 0), r, c)
    for z in (-0.06, 0.06):
        m.sphere((0.145, 1.08, z), 0.024, "dark")
    m.torus((0, 0.9, 0), 0.1, 0.028, "roof2")
    return m


def fu_plinth():
    m = KModel()
    m.box((0, 0.05, 0), (0.36, 0.05, 0.36), "marble", r=0.02)
    m.box((0, 0.2, 0), (0.29, 0.12, 0.29), "marble", r=0.02)
    m.box((0, 0.34, 0), (0.34, 0.035, 0.34), "marble", r=0.015)
    m.box((0.295, 0.2, 0), (0.01, 0.05, 0.16), "gold", r=0.008)
    m.box((0, 0.2, 0.295), (0.16, 0.05, 0.01), "gold", r=0.008)
    return m


def fu_screen():
    m = KModel()
    m.box((-0.05, 0.16, 0), (0.24, 0.16, 0.62), "wood", r=0.03)
    m.box((-0.05, 0.345, 0), (0.27, 0.025, 0.66), "wood_d", r=0.01)
    m.box((-0.08, 0.74, 0), (0.04, 0.32, 0.56), "dark", r=0.03)
    m.box((-0.035, 0.74, 0), (0.015, 0.28, 0.52), "violet", r=0.02)
    for z, h, c in ((-0.36, 0.1, "cyan"), (-0.2, 0.2, "cyan"), (-0.04, 0.13, "cyan"), (0.12, 0.26, "rose"), (0.28, 0.17, "cyan")):
        m.box((-0.018, 0.52 + h / 2, z), (0.01, h / 2, 0.055), c, r=0.004)
    m.sphere((-0.018, 0.9, 0.34), 0.055, "amber")
    m.box((-0.08, 0.4, 0), (0.06, 0.05, 0.2), "metal", r=0.02)
    return m


def fu_rug(k=0):
    m = KModel()
    a, b, c = (("roof2", "gold", "paper"), ("roof", "cyan", "snow"), ("violet", "rose", "paper"))[k]
    m.cyl((0, 0.0, 0), (0, 0.012, 0), 1.3, a)
    for r, q in ((1.24, b), (0.86, c), (0.42, b)):
        m.torus((0, 0.014, 0), r, 0.035, q)
    for i in range(8):
        t = i * TAU / 8
        p, o = V(math.cos(t), 0, math.sin(t)), V(math.cos(t + 0.39), 0, math.sin(t + 0.39))
        m.capsule(p * 0.5 + V(0, 0.012, 0), p * 0.8 + V(0, 0.012, 0), 0.05, 0.012, c)
        m.sphere(o * 1.05 + V(0, 0.005, 0), 0.05, b)
    m.sphere((0, 0.0, 0), 0.16, c)
    return m


def cabinwall(kind=0, body="paper", trim="wood", glow="amber", h=1.75):
    """A papered panel wall. kind 1 has a porthole with stars, 2 a picture, 3 the way out."""
    m = KModel()
    m.box((0, h / 2, 0), (0.5, h / 2, 0.5), body, r=0.006)
    m.box((0, 0.3, 0), (0.515, 0.3, 0.515), trim, r=0.01)
    m.box((0, 0.62, 0), (0.54, 0.035, 0.54), trim + "_l" if trim in ("wood", "metal", "marble", "slate", "copper") else trim, r=0.01)
    m.box((0, 0.05, 0), (0.54, 0.05, 0.54), trim + "_d" if trim in ("wood", "metal", "marble", "slate", "copper") else trim, r=0.01)
    m.box((0, h, 0), (0.55, 0.05, 0.55), trim, r=0.015)
    for q in (-0.25, 0.25):
        m.box((0.517, 0.32, q), (0.01, 0.2, 0.17), trim + "_d" if trim in ("wood", "metal", "marble", "slate", "copper") else trim, r=0.01)
        m.box((q, 0.32, 0.517), (0.17, 0.2, 0.01), trim + "_d" if trim in ("wood", "metal", "marble", "slate", "copper") else trim, r=0.01)
    for ax in ("x", "z"):
        P = (lambda d, y, s: V(d, y, s)) if ax == "x" else (lambda d, y, s: V(s, y, d))
        n = (1, 0, 0) if ax == "x" else (0, 0, 1)
        if kind == 1:
            m.cyl(P(0.5, 1.15, 0), P(0.53, 1.15, 0), 0.29, "roof_d")
            m.torus(P(0.53, 1.15, 0), 0.29, 0.045, "gold", axis=n)
            for y, s, r, c in ((1.24, 0.1, 0.022, "snow"), (1.05, -0.12, 0.018, "snow"), (1.29, -0.09, 0.015, "cyan"), (1.0, 0.09, 0.014, "snow")):
                m.sphere(P(0.53, y, s), r, c)
            m.sphere(P(0.505, 1.13, -0.02), 0.085, "rose")
            m.torus(P(0.52, 1.13, -0.02), 0.13, 0.012, "amber", axis=(0.55, 1, 0.1) if ax == "x" else (0.1, 1, 0.55))
        elif kind == 2:
            m.box(P(0.52, 1.15, 0), P(0.02, 0.24, 0.3), "gold", r=0.015)
            m.box(P(0.535, 1.15, 0), P(0.012, 0.19, 0.25), "cyan", r=0.005)
            m.ellipsoid(P(0.54, 1.02, -0.05), P(0.015, 0.1, 0.18), "leaf")
            m.ellipsoid(P(0.54, 1.0, 0.13), P(0.017, 0.07, 0.13), "vine")
            m.sphere(P(0.54, 1.25, 0.12), 0.045, "amber")
        elif kind == 3:
            m.box(P(0.52, 0.62, 0), P(0.03, 0.62, 0.36), "metal", r=0.03)
            m.box(P(0.54, 0.6, 0), P(0.025, 0.56, 0.29), "roof", r=0.02)
            m.box(P(0.565, 0.6, 0), P(0.008, 0.54, 0.018), "dark", r=0.004)
            m.box(P(0.56, 0.86, 0), P(0.014, 0.08, 0.19), "cyan", r=0.02)
            m.box(P(0.55, 1.38, 0), P(0.02, 0.07, 0.2), "lime", r=0.02)
    return m


L = lambda f, *a: (lambda: f(*a))
PIECES = {
    "fu_bed": (fu_bed, 124, 96, 40), "fu_sofa": (fu_sofa, 116, 92, 40), "fu_sofa2": (L(fu_sofa, "copper"), 116, 92, 40), "fu_chair": (fu_chair, 70, 72, 26), "fu_table": (fu_table, 74, 72, 26), "fu_books": (fu_books, 78, 104, 26), "fu_lamp": (fu_lamp, 50, 82, 18),
    "fu_lava": (fu_lava, 50, 64, 20), "fu_plant": (fu_plant, 76, 92, 24), "fu_plant2": (L(fu_plant, False), 64, 70, 22), "fu_tank2": (fu_tank2, 190, 170, 58), "fu_tank": (fu_tank, 100, 92, 34), "fu_fire": (fu_fire, 84, 116, 30), "fu_juke": (fu_juke, 66, 88, 24), "fu_arcade": (fu_arcade, 64, 98, 24),
    "fu_scope": (fu_scope, 76, 86, 24), "fu_easel": (fu_easel, 104, 124, 36), "fu_synth": (fu_synth, 104, 94, 34), "fu_orrery": (fu_orrery, 80, 90, 22), "fu_chest": (fu_chest, 66, 62, 26), "fu_kitchen": (fu_kitchen, 112, 100, 38), "fu_dummy": (fu_dummy, 66, 80, 22), "fu_plinth": (fu_plinth, 64, 54, 24), "fu_screen": (fu_screen, 96, 96, 34),
    **{f"wall_h{i}{v}": (L(cabinwall, i, *a), 84, 120, 26) for v, a in dict(a=("paper", "wood", "amber"), b=("marble", "roof", "cyan"), c=("slate", "metal", "cyan"), d=("dream", "violet", "rose")).items() for i in range(4)},
}
FLAT3 = {f"f_rug{'abc'[i]}": (L(fu_rug, i), 180, 100, 50) for i in range(3)}
s2.base.P.update(PIECES)
s2.base.P.update(FLAT3)
s2.base.FLATS.update(FLAT3)

if __name__ == "__main__":
    a = sys.argv[1:]
    s2.base.main(a[1:] or [*PIECES, *FLAT3] if a[:1] == ["sheet"] else a)
