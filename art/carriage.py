"""Props for the Nine Forty, the night train. Registers into props.P after derby.py. `python carriage.py sheet [names]` writes a contact sheet.
A carriage runs along x. Far walls stand behind the floor (towards -z), near ones are cut low, so that one can see in."""
import sys

import derby
from village import *

base = derby.base
base.RAMP["plush"] = (15, 7, (0.2, 0.66), 0.15)
base.RAMP["livery"] = (165, 7, (0.18, 0.6), 0.085)
base.MATS["plush"] = Material("plush", gain=0.95, bias=0.04, bump=0.3, bump_freq=18)
base.MATS["livery"] = Material("livery", gain=0.9, bias=0.04, spec=0.5, shine=16)
base.MATS["livery_l"] = Material("livery", gain=0.95, bias=0.16)
G = "gold"


def wall(kind="window"):
    """One tile of the far side: panelling below, and either a window that is really open to the night, or a lamp."""
    m = KModel()
    z = 0.38
    m.box((0, 0.36, z), (0.5, 0.36, 0.05), "wood", r=0.01)
    for x in (-0.25, 0.25):
        m.box((x, 0.36, z + 0.05), (0.19, 0.25, 0.012), "wood_d", r=0.01)
        m.box((x, 0.36, z + 0.056), (0.15, 0.21, 0.012), "wood", r=0.01)
    m.box((0, 0.74, z + 0.02), (0.5, 0.03, 0.08), "wood_l", r=0.01)
    m.box((0, 0.04, z + 0.05), (0.5, 0.04, 0.02), "dark")
    m.box((0, 1.78, z), (0.5, 0.14, 0.05), "livery", r=0.01)
    m.box((0, 1.66, z + 0.03), (0.5, 0.02, 0.04), G, r=0.005)
    m.box((0, 1.93, z), (0.5, 0.025, 0.1), G, r=0.01)
    if kind == "panel":
        m.box((0, 1.2, z), (0.5, 0.45, 0.045), "wall", r=0.01)
        m.box((0, 1.2, z + 0.045), (0.36, 0.34, 0.01), "wood", r=0.01)
        m.box((0, 1.2, z + 0.052), (0.31, 0.29, 0.01), "wall", r=0.01)
        m.capsule((0, 1.12, z + 0.05), (0, 1.16, z + 0.2), 0.022, None, G)
        m.cyl((0, 1.2, z + 0.2), (0, 1.36, z + 0.2), 0.07, "amber", r2=0.1)
        m.sphere((0, 1.14, z + 0.2), 0.045, G)
    else:
        for x in (-0.45, 0.45):
            m.box((x, 1.2, z), (0.05, 0.47, 0.05), "wood", r=0.01)
        m.box((0, 1.38, z), (0.42, 0.014, 0.02), G)
        for s in (-1, 1):                                               # curtains, tied back
            for q in range(4):
                u = q / 3
                m.capsule((s * (0.43 - 0.05 * q), 1.62, z + 0.05), (s * (0.44 - 0.012 * q), 1.1, z + 0.06), 0.034, 0.024, "plush", k=0.01)
                m.capsule((s * (0.44 - 0.012 * q), 1.1, z + 0.06), (s * (0.42 - 0.035 * q), 0.8, z + 0.05), 0.024, 0.034, "plush", k=0.01)
            m.sphere((s * 0.42, 1.1, z + 0.08), 0.035, G)
        if kind == "rack":
            m.capsule((-0.5, 1.6, z + 0.34), (0.5, 1.6, z + 0.34), 0.018, None, G)
            for x in (-0.42, 0, 0.42):
                m.capsule((x, 1.56, z), (x, 1.6, z + 0.34), 0.014, None, G)
            m.box((-0.18, 1.72, z + 0.18), (0.24, 0.1, 0.13), "bark", r=0.03)
            for x in (-0.3, -0.06):
                m.box((x, 1.72, z + 0.18), (0.02, 0.106, 0.136), "dark")
            m.cyl((0.26, 1.63, z + 0.18), (0.26, 1.8, z + 0.18), 0.15, "cloth")
            m.torus((0.26, 1.66, z + 0.18), 0.15, 0.018, G)
    return m


def sill(wheel=False):
    """One tile of the near side: a rail to lean on, and the outside of the train below it."""
    m = KModel()
    z = -0.4
    m.box((0, 0.12, z), (0.5, 0.12, 0.05), "wood", r=0.01)
    m.box((0, 0.26, z), (0.5, 0.025, 0.08), G, r=0.01)
    m.box((0, -0.36, z + 0.07), (0.5, 0.34, 0.05), "livery", r=0.01)
    m.box((0, -0.12, z + 0.12), (0.5, 0.016, 0.02), G)
    m.box((0, -0.55, z + 0.12), (0.5, 0.016, 0.02), G)
    m.box((0, -0.34, z + 0.12), (0.33, 0.13, 0.012), "livery_l", r=0.01)
    for x in (-0.42, 0.42):
        m.sphere((x, -0.34, z + 0.13), 0.025, G)
    m.box((0, -0.74, z + 0.02), (0.5, 0.05, 0.1), "dark", r=0.01)
    if wheel:
        for x in (-0.24, 0.24):
            m.torus((x, -0.86, z + 0.12), 0.17, 0.036, "metal", axis=(0, 0, 1))
            for q in range(3):
                a = q * math.pi / 3 + 0.3
                d = V(math.cos(a), math.sin(a), 0) * 0.16
                m.capsule(V(x, -0.86, z + 0.12) - d, V(x, -0.86, z + 0.12) + d, 0.02, None, "rust")
            m.sphere((x, -0.86, z + 0.15), 0.05, G)
        m.capsule((-0.24, -0.86, z + 0.17), (0.24, -0.86, z + 0.17), 0.024, None, "metal")
    return m


def end(kind="panel", near=False):
    """The ends, one tile of them at a time. Far ends stand up, near ends are cut down."""
    m = KModel()
    x = 0.38 if not near else -0.4
    if near:
        if kind == "panel":
            m.box((x, 0.12, 0), (0.05, 0.12, 0.5), "wood", r=0.01)
            m.box((x, 0.26, 0), (0.08, 0.025, 0.5), G, r=0.01)
        m.box((x + 0.07, -0.36, 0), (0.05, 0.34, 0.5), "livery", r=0.01)
        m.box((x + 0.12, -0.12, 0), (0.02, 0.016, 0.5), G)
        m.box((x + 0.12, -0.55, 0), (0.02, 0.016, 0.5), G)
        m.box((x + 0.02, -0.74, 0), (0.1, 0.05, 0.5), "dark", r=0.01)
        return m
    m.box((x, 1.78, 0), (0.05, 0.14, 0.5), "livery", r=0.01)
    m.box((x + 0.03, 1.66, 0), (0.04, 0.02, 0.5), G, r=0.005)
    m.box((x, 1.93, 0), (0.1, 0.025, 0.5), G, r=0.01)
    if kind == "panel":
        m.box((x, 0.36, 0), (0.05, 0.36, 0.5), "wood", r=0.01)
        m.box((x + 0.055, 0.36, 0), (0.012, 0.23, 0.38), "wood_d", r=0.01)
        m.box((x + 0.02, 0.74, 0), (0.08, 0.03, 0.5), "wood_l", r=0.01)
        m.box((x, 1.2, 0), (0.045, 0.45, 0.5), "wall", r=0.01)
        m.box((x + 0.05, 1.2, 0), (0.012, 0.3, 0.32), "plush", r=0.02)
        m.box((x + 0.06, 1.2, 0), (0.012, 0.24, 0.26), "wall", r=0.02)
    else:                                                              # a door with a round window
        for z in (-0.46, 0.46):
            m.box((x, 0.83, z), (0.07, 0.83, 0.05), "wood", r=0.01)
        m.box((x - 0.02, 0.8, 0), (0.03, 0.8, 0.42), "livery", r=0.01)
        m.box((x + 0.02, 0.42, 0), (0.012, 0.28, 0.28), "livery_l", r=0.02)
        m.torus((x + 0.02, 1.18, 0), 0.2, 0.034, G, axis=(1, 0, 0))
        m.cyl((x, 1.18, 0), (x + 0.02, 1.18, 0), 0.19, "cyan")
        m.sphere((x + 0.05, 0.78, 0.3), 0.045, G)
    return m


def seat():
    """A pair of plush seats, facing down the train."""
    m = KModel()
    m.box((0, 0.2, 0), (0.28, 0.06, 0.44), "wood", r=0.02)
    m.box((0.02, 0.33, 0), (0.28, 0.1, 0.43), "plush", r=0.05)
    m.box((-0.27, 0.66, 0), (0.08, 0.4, 0.43), "plush", R=rot(pitch=-0.1), r=0.06)
    m.box((-0.31, 1.05, 0), (0.05, 0.05, 0.45), G, r=0.02)
    for z in (-0.22, 0.22):
        m.ellipsoid((-0.2, 0.92, z), (0.05, 0.1, 0.15), "wall")
        for y in (0.5, 0.68):
            m.sphere((-0.175, y, z), 0.025, G)
    for z in (-0.46, 0.46):
        m.box((0.0, 0.5, z), (0.24, 0.035, 0.035), "wood", r=0.02)
        for x in (-0.22, 0.22):
            m.box((x, 0.24, z), (0.03, 0.24, 0.03), G, r=0.01)
    return m


def table(k=0):
    """A table for two, with a lamp that has never been knocked over."""
    m = KModel()
    m.capsule((0, 0, 0), (0, 0.55, 0), 0.06, None, "metal")
    m.cyl((0, 0, 0), (0, 0.05, 0), 0.2, G, r2=0.1)
    m.box((0, 0.6, 0), (0.36, 0.03, 0.36), "wood", r=0.03)
    m.box((0, 0.635, 0), (0.38, 0.012, 0.38), "marble", r=0.03)
    for a in range(4):
        d = V(math.cos(a * math.pi / 2), 0, math.sin(a * math.pi / 2))
        m.box(d * 0.375 + V(0, 0.53, 0), (0.01 + 0.36 * abs(d[2]), 0.12, 0.01 + 0.36 * abs(d[0])), "marble", r=0.008)
    m.cyl((0, 0.65, -0.08), (0, 0.68, -0.08), 0.07, G)
    m.capsule((0, 0.68, -0.08), (0, 0.86, -0.08), 0.02, None, G)
    m.cyl((0, 0.84, -0.08), (0, 1.02, -0.08), 0.15, "rose", r2=0.07)
    m.sphere((0, 0.85, -0.08), 0.05, "amber")
    for s in (-1, 1):
        m.cyl((0.2 * s, 0.65, 0.12), (0.2 * s, 0.665, 0.12), 0.11, "wall")
        if k == 0:
            m.sphere((0.2 * s, 0.7, 0.12), 0.06, "leaf2" if s > 0 else "amber")
        m.cyl((0.2 * s, 0.65, -0.14), (0.2 * s, 0.78, -0.14), 0.02, "cyan", r2=0.045)
    return m


def bunk():
    """Two beds, one ladder, and a curtain with somebody behind it."""
    m = KModel()
    for x in (-0.94, 0.94):
        for z in (-0.38, 0.38):
            m.box((x, 0.85, z), (0.05, 0.85, 0.05), "wood", r=0.015)
            m.sphere((x, 1.74, z), 0.06, G)
    for y in (0.34, 1.12):
        m.box((0, y, 0), (0.94, 0.05, 0.4), "wood", r=0.02)
        m.box((0, y + 0.1, 0), (0.9, 0.07, 0.36), "wall", r=0.04)
        m.box((0.18, y + 0.17, 0.03), (0.7, 0.06, 0.38), "plush" if y < 1 else "roof", r=0.05)
        m.box((-0.72, y + 0.2, 0), (0.17, 0.06, 0.25), "snow", r=0.05)
        m.box((0, y + 0.06, 0.41), (0.92, 0.05, 0.015), G, r=0.01)
    m.ellipsoid((0.15, 0.56, 0.0), (0.5, 0.12, 0.2), "plush", k=0.06)     # somebody
    m.sphere((-0.62, 0.62, 0.02), 0.13, "bark")
    for q in range(9):
        u = q / 8
        m.capsule((0.35 + 0.55 * u, 2.0 - 0.05 * (q % 2), 0.44), (0.4 + 0.5 * u, 1.18, 0.45), 0.045, None, "cloth" if q % 2 else "plush")
    m.capsule((-0.95, 2.02, 0.44), (0.95, 2.02, 0.44), 0.02, None, G)
    for x in (-0.5, -0.24):
        m.capsule((x, 0, 0.5), (x, 1.3, 0.46), 0.024, None, G)
    for y in (0.25, 0.5, 0.75, 1.0):
        m.capsule((-0.5, y, 0.49), (-0.24, y, 0.49), 0.02, None, G)
    return m


def case(k):
    """Suitcases. Ordinary ones. Probably."""
    m = KModel()
    if k == 2:                                                          # a hatbox
        m.cyl((0, 0, 0), (0, 0.32, 0), 0.26, "cloth")
        m.cyl((0, 0.32, 0), (0, 0.42, 0), 0.28, "wall")
        m.torus((0, 0.33, 0), 0.28, 0.018, G)
        m.torus((0, 0.46, 0), 0.08, 0.02, "plush", axis=(1, 0, 0.4))
        return m
    c = "bark" if k == 0 else "roof2"
    m.box((0, 0.28, 0), (0.19, 0.26, 0.38), c, R=rot(yaw=0.2 * (k * 2 - 1)), r=0.04)
    R = rot(yaw=0.2 * (k * 2 - 1))
    for z in (-0.2, 0.2):
        m.box(R @ V(0, 0.28, z), (0.2, 0.268, 0.028), "dark", R=R, r=0.01)
        m.box(R @ V(0.2, 0.4, z), (0.015, 0.045, 0.04), G, R=R)
    for a in (-1, 1):
        for b in (0, 1):
            m.sphere(R @ V(0.15 * a, 0.05 + 0.46 * b, 0.34), 0.05, G)
            m.sphere(R @ V(0.15 * a, 0.05 + 0.46 * b, -0.34), 0.05, G)
    m.torus(R @ V(0, 0.57, 0), 0.09, 0.024, "dark", axis=R @ V(1, 0, 0))
    m.ellipsoid(R @ V(0.195, 0.2, 0.05), (0.01, 0.07, 0.07), "amber", R=R)
    m.ellipsoid(R @ V(0.195, 0.3, -0.08), (0.01, 0.055, 0.075), "cyan", R=R)
    return m


def heap():
    """What eighty years of nobody coming back for it looks like."""
    m = KModel()
    for p, s, c, a in (((-0.5, 0.2, 0), (0.36, 0.2, 0.26), "bark", 0.1), ((0.38, 0.24, -0.04), (0.42, 0.24, 0.28), "slate", -0.08), ((-0.3, 0.56, 0), (0.3, 0.15, 0.22), "roof2", -0.16), ((0.42, 0.62, 0), (0.28, 0.14, 0.2), "wood", 0.2), ((0.02, 0.84, -0.02), (0.26, 0.12, 0.18), "cloth", 0.05)):
        R = rot(yaw=a)
        m.box(p, s, c, R=R, r=0.04)
        for q in (-0.55, 0.55):
            m.box(V(*p) + R @ V(s[0] * q, 0, 0), (0.03, s[1] + 0.008, s[2] + 0.008), "dark", R=R, r=0.01)
        m.sphere(V(*p) + R @ V(0, 0, s[2] + 0.01), 0.035, G)
    m.cyl((-0.62, 0.4, 0.0), (-0.62, 0.62, 0.0), 0.15, "rose")
    m.capsule((0.75, 0, 0.26), (0.62, 0.95, 0.1), 0.035, 0.05, "dark")      # an umbrella, sulking
    m.torus((0.61, 1.0, 0.09), 0.05, 0.018, "wood", axis=(0, 0.3, 1))
    return m


def shelf():
    """Pigeonholes. There is a pigeon in one of them."""
    m = KModel()
    g = rng(5)
    m.box((0, 0.85, -0.2), (0.96, 0.85, 0.04), "wood_d", r=0.01)
    for q in range(6):
        m.box((-0.96 + 0.384 * q, 0.85, 0), (0.025, 0.85, 0.2), "wood", r=0.01)
    for q in range(5):
        m.box((0, 0.03 + 0.41 * q, 0), (0.98, 0.025, 0.21), "wood_l", r=0.01)
    for i in range(5):
        for j in range(4):
            c = V(-0.77 + 0.384 * i, 0.06 + 0.41 * j, 0.02)
            if i == 3 and j == 2:
                m.ellipsoid(c + V(0, 0.12, 0.04), (0.08, 0.09, 0.13), "slate")
                m.sphere(c + V(0, 0.24, 0.12), 0.06, "slate_l")
                m.sphere(c + V(0.03, 0.25, 0.17), 0.016, "amber")
                continue
            for q in range(int(g.integers(1, 5))):
                m.box(c + V(g.uniform(-0.05, 0.05), 0.02 + 0.035 * q, 0.02), (0.11, 0.014, 0.12), ("paper", "wall", "rose", "paper")[q % 4], R=rot(yaw=g.uniform(-0.2, 0.2)))
    return m


def parcel(k):
    """Brown paper and string. The label says which hole it belongs in."""
    m = KModel()
    c = ("rose", "cyan", "lime")[k]
    m.box((0, 0.2, 0), (0.25, 0.2, 0.2), "sand", r=0.02)
    m.box((0, 0.2, 0), (0.258, 0.208, 0.025), c)
    m.box((0, 0.2, 0), (0.025, 0.208, 0.208), c)
    for s in (-1, 1):
        m.torus((0.05 * s, 0.44, 0.03 * s), 0.05, 0.018, c, axis=(0.3, 0.4, s))
    return m


def chute(k):
    """A brass mouth in the floor."""
    m = KModel()
    c = ("rose", "cyan", "lime")[k]
    m.cyl((0, 0, 0), (0, 0.42, 0), 0.24, "brass", r2=0.34)
    m.torus((0, 0.43, 0), 0.34, 0.045, c)
    m.cyl((0, 0.4, 0), (0, 0.44, 0), 0.3, "dark")
    for q in range(8):
        a = q * TAU / 8
        m.sphere((0.29 * math.cos(a), 0.22, 0.29 * math.sin(a)), 0.024, G)
    return m


def signal(on):
    """A lamp on a bracket. On this train, it is the law."""
    m = KModel()
    m.capsule((0, 0, 0), (0, 1.3, 0), 0.05, None, "dark")
    m.cyl((0, 0, 0), (0, 0.08, 0), 0.2, "metal")
    m.box((0, 1.6, 0), (0.09, 0.36, 0.2), "dark", r=0.05)
    m.box((-0.05, 1.6, 0), (0.02, 0.42, 0.26), "wall", r=0.05)
    for y, c, k in ((1.78, "rose", 0), (1.42, "lime", 1)):
        m.cyl((0.08, y, 0), (0.12, y, 0), 0.14, "metal")
        m.sphere((0.11, y, 0), 0.115, c if on == k else "dark")
        m.ellipsoid((0.16, y + 0.12, 0), (0.12, 0.02, 0.14), "dark")
    return m


def vent():
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.3, 0), 0.16, "metal")
    m.torus((0, 0.05, 0), 0.18, 0.03, "rust")
    m.cyl((0, 0.36, 0), (0, 0.42, 0), 0.28, "metal", r2=0.2)
    m.sphere((0, 0.42, 0), 0.17, "metal")
    m.sphere((0, 0.58, 0), 0.04, G)
    return m


def gantry():
    """What a low bridge looks like from the roof, for a moment. One tile of it."""
    m = KModel()
    m.box((0, 1.0, 0), (0.14, 0.2, 0.5), "rust", r=0.02)
    m.box((0.02, 1.0, 0), (0.15, 0.06, 0.5), "amber")
    for q in range(3):
        z = -0.34 + 0.34 * q
        m.box((0.13, 1.0, z), (0.02, 0.2, 0.06), "dark", R=rot(roll=0.5))
    m.box((0, 1.24, 0), (0.18, 0.03, 0.5), "metal", r=0.01)
    return m


def coal():
    m = KModel()
    g = rng(8)
    for q in range(46):
        a, u = q * 2.4, math.sqrt((q + 0.5) / 46)
        m.ellipsoid((0.62 * u * math.cos(a), 0.36 * (1 - u * u) + 0.05, 0.5 * u * math.sin(a)), (0.11, 0.09, 0.1), "dark" if q % 5 else "slate_d", R=rot(yaw=g.uniform(0, 3), roll=g.uniform(0, 3)))
    m.capsule((0.3, 0.3, 0.3), (0.62, 1.0, 0.36), 0.026, None, "wood")
    m.box((0.27, 0.24, 0.29), (0.12, 0.02, 0.1), "metal", R=rot(roll=0.9), r=0.02)
    return m


def sign():
    """HAVEN CROSS. Change here for everywhere else."""
    m = KModel()
    for z in (-0.72, 0.72):
        m.capsule((0, 0, z), (0, 1.55, z), 0.05, None, "livery")
        m.sphere((0, 1.62, z), 0.075, G)
    m.box((0, 1.2, 0), (0.04, 0.24, 0.82), "wall", r=0.03)
    m.box((0.02, 1.2, 0), (0.035, 0.09, 0.78), "roof", r=0.01)
    m.torus((0.03, 1.2, 0), 0.2, 0.045, "rose", axis=(1, 0, 0))
    for q in range(9):
        z = -0.62 + 0.155 * q
        if abs(z) > 0.23:
            m.box((0.056, 1.2, z), (0.01, 0.045, 0.032), "wall")
    return m


def clock():
    """The station clock. It says nine forty. It has always said nine forty."""
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.14, 0), 0.2, "livery", r2=0.12)
    m.capsule((0, 0.1, 0), (0, 1.62, 0), 0.055, None, "livery")
    for y in (0.4, 1.3):
        m.torus((0, y, 0), 0.07, 0.022, G)
    m.cyl((-0.12, 1.95, 0), (0.12, 1.95, 0), 0.33, G)
    m.cyl((0.1, 1.95, 0), (0.135, 1.95, 0), 0.28, "wall")
    for q in range(12):
        a = q * TAU / 12
        m.sphere((0.14, 1.95 + 0.23 * math.cos(a), 0.23 * math.sin(a)), 0.016, "dark")
    for a, r in ((-TAU * 80 / 360, 0.14), (-TAU * 120 / 360, 0.21)):
        m.capsule((0.15, 1.95, 0), (0.15, 1.95 + r * math.cos(a), r * math.sin(-a) * -1), 0.02, None, "dark")
    m.sphere((0, 2.34, 0), 0.06, G)
    return m


def hole(n):
    """Where the window was. `n` boards are nailed over it."""
    m = KModel()
    z = -0.17
    m.box((0, 1.16, z - 0.03), (0.62, 0.46, 0.02), "roof_d", r=0.1)
    for q in range(7):                                                   # the night, going past
        m.capsule((-0.5 + 0.13 * q, 0.86 + 0.11 * (q * 3 % 6), z - 0.005), (-0.32 + 0.13 * q, 0.9 + 0.11 * (q * 3 % 6), z - 0.005), 0.014, None, "cyan" if q % 2 else "wall")
    for q in range(12):                                                  # teeth of glass
        a = q * TAU / 12
        d = V(math.cos(a) * 0.62, math.sin(a) * 0.46, 0)
        m.capsule(V(0, 1.16, z) + d, V(0, 1.16, z) + d * (0.62 if q % 2 else 0.76), 0.07, 0.008, "cyan")
    for q in range(n):
        y, a = (0.98, 1.34, 1.16)[q], (0.14, -0.1, 0.32)[q]
        R = rot(roll=a)
        m.box((0, y, z + 0.04 + 0.03 * q), (0.74, 0.085, 0.025), "wood", R=R, r=0.01)
        for x in (-0.6, 0.6):
            m.sphere(V(0, y, z + 0.07 + 0.03 * q) + R @ V(x, 0, 0), 0.028, "metal")
    return m


def buffer():
    """Two round springs and a red beam. It has been waiting for this."""
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.1, 0), 0.62, "dark")
    for a in (0.6, 2.2, 3.9, 5.5):
        m.capsule((0.45 * math.cos(a), 0, 0.45 * math.sin(a)), (0, 0.8, 0), 0.07, None, "metal")
    m.cyl((0, 0.46, 0), (0, 0.8, 0), 0.4, "roof2")
    m.torus((0, 0.63, 0), 0.4, 0.05, "wall")
    m.cyl((0, 0.8, 0), (0, 0.88, 0), 0.44, "metal")
    for q in range(6):
        a = q * TAU / 6
        d = V(math.cos(a), 0, math.sin(a))
        m.cyl(d * 0.38 + V(0, 0.63, 0), d * 0.56 + V(0, 0.63, 0), 0.06, "metal")
        m.sphere(d * 0.58 + V(0, 0.63, 0), 0.11, "dark")
    m.sphere((0, 1.02, 0), 0.15, "rose")
    m.torus((0, 0.91, 0), 0.15, 0.03, G)
    return m


TRAIN = {
    "ex_hole": (L(hole, 0), 130, 140, 50), **{f"ex_hole{i}": (L(hole, i), 130, 140, 50) for i in (1, 2, 3)}, "ex_buffer": (buffer, 90, 90, 34),
    "ex_wall": (wall, 90, 150, 30), "ex_wallp": (L(wall, "panel"), 90, 150, 30), "ex_wallr": (L(wall, "rack"), 100, 160, 30),
    "ex_sill": (sill, 90, 120, 74), "ex_sillw": (L(sill, True), 90, 130, 86),
    "ex_end": (end, 90, 150, 30), "ex_endd": (L(end, "door"), 90, 150, 30), "ex_endn": (L(end, "panel", True), 90, 120, 74), "ex_endo": (L(end, "open", True), 90, 120, 74),
    "ex_seat": (seat, 90, 110, 30), "ex_table": (table, 90, 110, 30), "ex_table2": (L(table, 1), 90, 110, 30), "ex_bunk": (bunk, 150, 170, 48),
    **{f"ex_case{i}": (L(case, i), 70, 70, 24) for i in range(3)}, "ex_heap": (heap, 130, 120, 44), "ex_shelf": (shelf, 140, 150, 46),
    **{f"ex_box{i}": (L(parcel, i), 60, 60, 22) for i in range(3)}, **{f"ex_chute{i}": (L(chute, i), 70, 60, 24) for i in range(3)},
    "ex_stop": (L(signal, 0), 70, 130, 24), "ex_go": (L(signal, 1), 70, 130, 24), "ex_vent": (vent, 60, 64, 22), "ex_bar": (gantry, 80, 100, 24), "ex_coal": (coal, 110, 90, 36),
    "ex_sign": (sign, 120, 130, 40), "ex_clock": (clock, 70, 150, 24),
}
base.P.update(TRAIN)

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main(a[1:] or [*TRAIN] if a[:1] == ["sheet"] else a)
