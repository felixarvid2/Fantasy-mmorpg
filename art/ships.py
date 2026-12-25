"""Everything that sails on the Open Sky, in sixteen headings: three ships of one's own, and what one meets out there.
The sails use a ramp that nothing else uses, so that the client can dye them. `python ships.py` renders, `python ships.py sheet [names]` shows a few."""
import sys

import kit
from headgear import MATS as HM, RAMP
from kit import *

Q = dict(gold=5, wood=5, dark=4, steel=5, white=4, violet=4, moss=4, lime=4)     # one cannot have more than 94 colours at a time
R16 = {**{k: (RAMP[k][0], q, *RAMP[k][2:]) for k, q in Q.items()}, **dict(sail=(330, 6, (0.3, 0.97), 0.05), hull=(48, 6, (0.2, 0.66), 0.075), plank=(70, 5, (0.36, 0.84), 0.075), glow=(200, 4, (0.66, 0.97), 0.13), lamp=(85, 4, (0.7, 0.99), 0.13),
       hide=(248, 5, (0.28, 0.76), 0.095), belly=(230, 4, (0.55, 0.96), 0.03), deep=(290, 5, (0.12, 0.5), 0.07), slate=(250, 4, (0.24, 0.66), 0.02), brass=(75, 5, (0.32, 0.92), 0.11), blood=(22, 4, (0.26, 0.66), 0.17))}
MATS = {k: Material(k, gain=0.9, bias=0.09, spec=0.15, shine=9) for k in R16}
MATS.update({k: HM[k] for k in ("steel", "gold", "cyan") if k in HM})
MATS.update(glow=Material("glow", gain=0.4, bias=0.6, spec=0.4), lamp=Material("lamp", gain=0.35, bias=0.66), sail=Material("sail", gain=0.74, bias=0.3), brass=Material("brass", gain=0.92, bias=0.05, spec=1.0, shine=16), hide=Material("hide", gain=0.9, bias=0.09, spec=0.4, shine=12))
TAU, PX = math.tau, kit.PPU


def hull(m, L, W, H, a="hull", b="plank", n=15, bow=0.55, stern=0.34, y=0.5):
    """A round-bellied wooden hull from overlapping slices. Returns the height of the rail at t (-1 stern, 1 bow)."""
    rail = lambda t: y + (bow * max(t, 0) ** 2.2 + stern * max(-t, 0) ** 2.4) * H
    w = lambda t: W * max(0.06, (1 - max(t, 0) ** 2.6) ** 0.8 * (1 - 0.32 * max(-t, 0) ** 3))
    for k in range(n):
        t = k / (n - 1) * 2 - 1
        m.ellipsoid((t * L, rail(t) - H * 0.52, 0), (L * 2.1 / n, H * (0.62 - 0.12 * t * t), w(t)), a, k=0.05)
    for s in (-1, 1):
        for q, (dy, mat, r) in enumerate(((0.0, b, 0.045), (-0.2 * H, "gold" if L > 1.1 else b, 0.022), (-0.38 * H, b, 0.025))):
            p = [((k / 12 * 2 - 1) * L, rail(k / 12 * 2 - 1) + dy, s * w(k / 12 * 2 - 1) * (1.0 if q == 0 else 1.015)) for k in range(13)]
            for u, v in zip(p, p[1:]):
                m.capsule(u, v, r, r, mat, k=0.01)
    for k in range(9):                                                    # the deck
        t = (k / 8 * 2 - 1) * 0.9
        m.box((t * L, rail(t) - 0.075, 0), (L * 0.12, 0.03, w(t) * 0.93), b if k % 2 else "wood", r=0.01)
    m.capsule((-L * 0.86, y - H * 0.98, 0), (L * 0.72, y - H * 0.98, 0), 0.05, 0.03, "brass")
    m.capsule((L * 0.72, y - H * 0.98, 0), (L * 1.06, rail(1.0) + 0.05, 0), 0.045, 0.04, "brass", k=0.03)
    return rail, w


def sail(m, x, y0, y1, w, belly=0.2, mat="sail", bars=3):
    """A square sail with the wind in it, on two yards."""
    n = 5
    for i in range(n):
        f = (i + 0.5) / n
        yy, b = y0 + (y1 - y0) * f, belly * math.sin(math.pi * f) ** 0.8
        ww = w * (1.0 - 0.22 * f)
        for z in np.linspace(-1, 1, 7):
            m.ellipsoid((x + b * (1 - 0.75 * z * z) + 0.03, yy, z * ww * 0.86), (0.04, (y1 - y0) / n * 0.95, ww * 0.27), mat, k=0.03)
    m.capsule((x, y1 + 0.02, -w * 0.86), (x, y1 + 0.02, w * 0.86), 0.028, 0.028, "wood")
    m.capsule((x, y0 - 0.03, -w * 1.06), (x, y0 - 0.03, w * 1.06), 0.03, 0.03, "wood")


def mast(m, x, y0, y1, flag=True, r=0.045):
    m.capsule((x, y0, 0), (x, y1, 0), r, r * 0.6, "wood")
    m.sphere((x, y1 + 0.02, 0), 0.045, "gold")
    if flag:
        for q in range(4):
            m.ellipsoid((x - 0.09 - q * 0.09, y1 - 0.05 + 0.025 * math.sin(q * 1.7), 0.02 * math.cos(q * 1.4)), (0.06, 0.055 - q * 0.009, 0.014), "sail", k=0.02)


def keel(m, L, y, n):
    """What keeps it up: a row of sky crystals, humming."""
    for i in range(n):
        x = (i / max(1, n - 1) - 0.5) * L * 1.15
        s = 1.0 - 0.3 * abs(i / max(1, n - 1) - 0.5) * 2
        m.cyl((x, y + 0.05, 0), (x, y - 0.34 * s, 0), 0.13 * s, "glow", r2=0.012)
        m.torus((x, y + 0.05, 0), 0.085 * s, 0.022, "brass")


def fin(m, x, y, z, s, k=1.0):
    """A canvas wing on brass ribs, one on each side."""
    A = V(x, y, z * s)
    for q in range(4):
        a = 0.35 + q * 0.42
        B = A + V(-0.62 * math.sin(a) * k, 0.12 * k, 0.66 * math.cos(a) * s * k)
        m.capsule(A, B, 0.02, 0.012, "brass")
        if q < 3:
            a2 = a + 0.21
            C = A + V(-0.3 * math.sin(a2) * k, 0.055 * k, 0.33 * math.cos(a2) * s * k)
            D = A + V(-0.5 * math.sin(a2) * k, 0.09 * k, 0.52 * math.cos(a2) * s * k)
            for c, e in ((C, 0.13), (D, 0.13)):
                m.ellipsoid(c, (e * k, 0.014, e * k), "sail", k=0.04)


def guns(m, rail, w, L, H, n):
    for i in range(n):
        t = (i - (n - 1) / 2) * (0.34 if n > 2 else 0.44)
        for s in (-1, 1):
            y = rail(t) - 0.17 * H - 0.05
            m.box((t * L, y, s * w(t) * 0.97), (0.075, 0.07, 0.03), "blood", r=0.01)
            m.cyl((t * L, y, s * w(t) * 0.85), (t * L, y, s * (w(t) + 0.15)), 0.045, "dark", r2=0.052)


def lantern(m, x, y, z=0.0):
    m.capsule((x, y, z), (x, y + 0.16, z), 0.018, None, "brass")
    m.sphere((x, y + 0.23, z), 0.075, "lamp")
    m.cyl((x, y + 0.29, z), (x, y + 0.35, z), 0.06, "brass", r2=0.01)


def ship1():
    """A skiff. It leaks, but it leaks air."""
    m = KModel()
    rail, w = hull(m, 0.92, 0.36, 0.44, y=0.46, bow=0.5, stern=0.2)
    keel(m, 0.92, 0.06, 2)
    mast(m, 0.1, 0.4, 1.62)
    sail(m, 0.14, 0.72, 1.42, 0.52, 0.2)
    for s in (-1, 1):
        fin(m, -0.42, 0.42, 0.3, s, 0.72)
    guns(m, rail, w, 0.92, 0.44, 1)
    m.box((-0.62, 0.52, 0), (0.12, 0.09, 0.17), "wood", r=0.02)           # the captain's crate
    lantern(m, -0.86, 0.54)
    m.sphere((0.98, 0.76, 0), 0.075, "gold")
    m.capsule((0.1, 1.55, 0), (0.95, 0.74, 0), 0.01, 0.01, "plank")
    m.capsule((0.1, 1.55, 0), (-0.86, 0.6, 0), 0.01, 0.01, "plank")
    return m


def ship2():
    """A sloop. Somebody has painted it twice."""
    m = KModel()
    rail, w = hull(m, 1.26, 0.46, 0.56, y=0.6, bow=0.55, stern=0.4)
    keel(m, 1.26, 0.08, 3)
    m.box((-0.86, rail(-0.7) + 0.1, 0), (0.28, 0.17, 0.3), "wood", r=0.03)
    m.box((-0.86, rail(-0.7) + 0.29, 0), (0.33, 0.035, 0.35), "sail", r=0.02)
    for z in (-0.13, 0.13):
        m.box((-1.15, rail(-0.7) + 0.12, z), (0.02, 0.07, 0.06), "lamp", r=0.01)
    for s in (-1, 1):
        m.box((-0.86, rail(-0.7) + 0.12, s * 0.3), (0.1, 0.06, 0.015), "lamp", r=0.01)
        fin(m, -0.35, 0.5, 0.42, s, 0.95)
    mast(m, 0.1, 0.5, 2.2)
    sail(m, 0.15, 0.94, 1.66, 0.72, 0.25)
    sail(m, 0.14, 1.72, 2.04, 0.46, 0.13)
    for q in range(6):                                                    # the jib
        f = q / 5
        m.ellipsoid((0.4 + 0.72 * f, 1.62 - 0.66 * f - 0.14 * (1 - f), 0.0), (0.1, 0.03 + 0.3 * (1 - f) * 0.8, 0.02), "sail", k=0.05)
    m.capsule((1.2, rail(1) - 0.02, 0), (1.62, rail(1) + 0.2, 0), 0.04, 0.02, "wood")
    m.capsule((0.12, 2.1, 0), (1.6, rail(1) + 0.2, 0), 0.01, 0.01, "plank")
    m.capsule((0.12, 2.1, 0), (-1.2, rail(-1) + 0.2, 0), 0.01, 0.01, "plank")
    guns(m, rail, w, 1.26, 0.56, 2)
    lantern(m, -1.24, rail(-1) + 0.02)
    m.ellipsoid((1.28, rail(1) - 0.12, 0), (0.12, 0.08, 0.07), "gold")
    return m


def ship3():
    """A brig. It has got a dining room."""
    m = KModel()
    rail, w = hull(m, 1.62, 0.56, 0.7, y=0.74, bow=0.55, stern=0.55, n=19)
    keel(m, 1.62, 0.08, 5)
    y = rail(-0.75)
    m.box((-1.18, y + 0.12, 0), (0.36, 0.22, 0.38), "wood", r=0.03)
    m.box((-1.18, y + 0.37, 0), (0.42, 0.04, 0.44), "sail", r=0.02)
    m.box((-1.3, y + 0.52, 0), (0.2, 0.13, 0.22), "wood", r=0.02)
    m.box((-1.3, y + 0.67, 0), (0.25, 0.03, 0.27), "sail", r=0.02)
    for z in (-0.2, 0, 0.2):
        m.box((-1.55, y + 0.14, z), (0.02, 0.09, 0.07), "lamp", r=0.01)
    for s in (-1, 1):
        for x in (-1.32, -1.06):
            m.box((x, y + 0.14, s * 0.38), (0.08, 0.07, 0.015), "lamp", r=0.01)
        m.capsule((-1.5, y + 0.36, s * 0.4), (-0.8, y + 0.36, s * 0.4), 0.02, None, "gold")
        fin(m, -0.5, 0.56, 0.5, s, 1.12)
        fin(m, 0.42, 0.5, 0.48, s, 0.72)
    for x, h, ww in ((0.52, 2.5, 0.78), (-0.36, 2.72, 0.86)):
        mast(m, x, 0.6, h, x < 0)
        sail(m, x + 0.05, 1.06, 1.74, ww, 0.26)
        sail(m, x + 0.04, 1.8, h - 0.3, ww * 0.72, 0.16)
    for q in range(6):
        f = q / 5
        m.ellipsoid((0.86 + 0.78 * f, 1.82 - 0.76 * f - 0.12 * (1 - f), 0.0), (0.11, 0.03 + 0.27 * (1 - f), 0.02), "sail", k=0.05)
    m.capsule((1.52, rail(1) - 0.02, 0), (2.02, rail(1) + 0.24, 0), 0.045, 0.02, "wood")
    m.capsule((0.54, 2.4, 0), (2.0, rail(1) + 0.24, 0), 0.01, 0.01, "plank")
    m.capsule((-0.34, 2.62, 0), (0.54, 2.4, 0), 0.01, 0.01, "plank")
    m.capsule((-0.34, 2.62, 0), (-1.5, rail(-1) + 0.5, 0), 0.01, 0.01, "plank")
    guns(m, rail, w, 1.62, 0.7, 4)
    for z in (-0.2, 0.2):
        lantern(m, -1.58, y + 0.36, z)
    m.ellipsoid((1.66, rail(1) - 0.16, 0), (0.16, 0.1, 0.09), "gold")
    m.sphere((1.8, rail(1) - 0.06, 0), 0.07, "gold")
    return m


def barge():
    """The Revenue. It is not fast, because it does not have to be."""
    m = KModel()
    m.box((0, 0.42, 0), (1.05, 0.2, 0.46), "slate", r=0.06)
    m.box((0, 0.64, 0), (1.1, 0.04, 0.5), "steel", r=0.02)
    for x in (-0.8, -0.27, 0.27, 0.8):
        for s in (-1, 1):
            m.box((x, 0.42, s * 0.46), (0.05, 0.2, 0.03), "steel", r=0.01)
    keel(m, 1.0, 0.16, 4)
    m.box((-0.52, 0.88, 0), (0.32, 0.22, 0.32), "slate", r=0.03)          # the office
    m.box((-0.52, 1.12, 0), (0.38, 0.03, 0.38), "blood", r=0.02)
    for s in (-1, 1):
        m.box((-0.52, 0.9, s * 0.32), (0.18, 0.08, 0.02), "lamp", r=0.01)
        m.capsule((0.72, 0.66, s * 0.4), (0.5, 1.62, s * 0.26), 0.02, None, "dark")
        m.capsule((-0.85, 0.66, s * 0.4), (-0.6, 1.62, s * 0.26), 0.02, None, "dark")
    m.cyl((0.46, 0.66, 0), (0.62, 1.0, 0), 0.17, "dark", r2=0.21)         # and what it stamps with
    m.torus((0.62, 1.0, 0), 0.19, 0.035, "brass", axis=(0.42, 0.9, 0))
    m.ellipsoid((0, 1.98, 0), (1.22, 0.46, 0.5), "sail")
    for x in (-0.62, 0, 0.62):
        m.torus((x, 1.98, 0), 0.5 if x == 0 else 0.435, 0.028, "dark", axis=(1, 0, 0))
    m.box((-1.12, 2.1, 0), (0.22, 0.34, 0.03), "blood", r=0.02)
    m.box((-1.12, 2.0, 0), (0.22, 0.03, 0.36), "blood", r=0.02)
    for s in (-1, 1):
        m.box((0.1, 1.98, s * 0.49), (0.2, 0.2, 0.03), "blood", r=0.04)
        m.box((0.1, 1.98, s * 0.515), (0.13, 0.03, 0.02), "white", r=0.01)
    return m


def wasp(f=0):
    """Clockwork, and in a hurry."""
    m = KModel()
    for i, (x, r) in enumerate(((-0.52, 0.09), (-0.4, 0.15), (-0.25, 0.19), (-0.08, 0.17))):
        m.ellipsoid((x, 0.62 - 0.05 * (3 - i), 0), (0.1, r, r), "brass" if i % 2 else "dark", k=0.02)
    m.cyl((-0.58, 0.46, 0), (-0.86, 0.36, 0), 0.05, "steel", r2=0.005)
    m.ellipsoid((0.17, 0.68, 0), (0.19, 0.18, 0.18), "brass")
    m.sphere((0.42, 0.68, 0), 0.15, "dark")
    for s in (-1, 1):
        m.sphere((0.49, 0.72, 0.09 * s), 0.072, "blood")
        m.capsule((0.5, 0.8, 0.05 * s), (0.7, 0.96, 0.14 * s), 0.016, None, "steel")
        for q in range(3):
            m.capsule((0.24 - q * 0.12, 0.55, 0.1 * s), (0.28 - q * 0.17, 0.32, 0.28 * s), 0.02, 0.012, "steel")
        up = 0.32 if f == 0 else -0.06
        m.ellipsoid((0.06, 0.86 + up * 0.6, 0.4 * s), (0.15, 0.02, 0.36), "belly", R=rot(roll=-s * (0.5 if f == 0 else -0.12)))
        m.ellipsoid((-0.12, 0.84 + up * 0.5, 0.32 * s), (0.11, 0.018, 0.26), "belly", R=rot(roll=-s * (0.4 if f == 0 else -0.08)))
    m.torus((-0.06, 0.92, 0), 0.08, 0.025, "gold", axis=(0, 0, 1))         # the key in its back
    return m


def ray(f=0):
    m = KModel()
    m.ellipsoid((0.05, 0.6, 0), (0.62, 0.14, 0.34), "hide", k=0.04)
    m.ellipsoid((0.08, 0.54, 0), (0.54, 0.11, 0.3), "belly", k=0.02)
    up = (0.16, -0.12)[f]
    for s in (-1, 1):
        for a in range(5):
            x = 0.32 - a * 0.17
            m.capsule((x, 0.6, 0.2 * s), (x - 0.2 - 0.05 * a, 0.62 + up * 0.5, 0.62 * s), 0.09, 0.055, "hide", k=0.09)
            m.capsule((x - 0.2 - 0.05 * a, 0.62 + up * 0.5, 0.62 * s), (x * 0.6 - 0.28, 0.62 + up, 1.02 * s), 0.055, 0.02, "hide", k=0.08)
        m.capsule((0.56, 0.58, 0.14 * s), (0.82, 0.54, 0.17 * s), 0.05, 0.025, "hide", k=0.04)
        m.sphere((0.5, 0.69, 0.2 * s), 0.045, "lamp")
        for q in range(4):
            m.sphere((0.2 - q * 0.15, 0.725 - 0.01 * q, (0.14 + 0.03 * q) * s), 0.036, "glow")
    m.capsule((-0.5, 0.6, 0), (-1.42, 0.68, 0), 0.06, 0.012, "hide", k=0.05)
    m.sphere((-1.42, 0.68, 0), 0.045, "glow")
    return m


def eelhead(f=0):
    m = KModel()
    j = 0.2 * f
    m.ellipsoid((0.0, 0.62, 0), (0.42, 0.24, 0.24), "deep", k=0.05)
    m.capsule((0.12, 0.66 + j * 0.5, 0), (0.66, 0.68 + j, 0), 0.19, 0.09, "deep", k=0.07)
    m.capsule((0.1, 0.48, 0), (0.58, 0.44 - j * 0.6, 0), 0.13, 0.07, "deep", k=0.05)
    for s in (-1, 1):
        m.sphere((0.34, 0.8 + j * 0.7, 0.13 * s), 0.06, "lamp")
        for q in range(3):
            m.cyl((0.4 + q * 0.09, 0.6 + j * 0.9, 0.09 * s), (0.41 + q * 0.09, 0.5 + j * 0.8, 0.085 * s), 0.024, "white", r2=0.004)
        for q in range(3):
            m.capsule((-0.12 - q * 0.05, 0.62 + 0.1 * (q - 1), 0.2 * s), (-0.44, 0.66 + 0.26 * (q - 1), 0.44 * s), 0.035, 0.012, "violet", k=0.03)
    m.capsule((-0.3, 0.84, 0), (0.12, 0.9, 0), 0.04, 0.03, "glow", k=0.05)
    return m


def eelbody(f=0):
    m = KModel()
    r = 0.22 - 0.06 * f
    m.ellipsoid((0, 0.6, 0), (0.33, r, r), "deep")
    m.ellipsoid((0, 0.56, 0), (0.27, r * 0.9, r * 0.82), "violet")
    m.ellipsoid((0, 0.6 + r, 0), (0.2, 0.1, 0.02), "glow", k=0.03)
    for s in (-1, 1):
        m.sphere((0, 0.62, r * 0.98 * s), 0.045, "glow")
    if f == 2:
        m.capsule((-0.1, 0.6, 0), (-0.62, 0.64, 0), 0.09, 0.02, "deep", k=0.05)
        m.ellipsoid((-0.62, 0.64, 0), (0.18, 0.2, 0.02), "glow")
    return m


def whale(f=0):
    """Very old. It is on its way somewhere, and so was its mother."""
    m = KModel()
    pr = ((1.62, 0.32), (1.2, 0.58), (0.7, 0.74), (0.15, 0.8), (-0.42, 0.7), (-0.95, 0.5), (-1.4, 0.32), (-1.8, 0.19))
    for x, r in pr:
        m.ellipsoid((x, 1.0 + (0.1 if x < -1 else 0), 0), (0.6, r * 0.86, r), "hide", k=0.3)
    for x, r in pr[:5]:
        m.ellipsoid((x + 0.06, 0.8, 0), (0.55, r * 0.74, r * 0.86), "belly", k=0.2)
    for z in np.linspace(-0.42, 0.42, 5):
        m.capsule((1.5, 0.48 + abs(z) * 0.4, z * 0.6), (0.1, 0.13 + abs(z) * 0.32, z), 0.018, None, "slate")
    up = (0.2, -0.16)[f]
    for s in (-1, 1):
        m.sphere((1.12, 1.02, 0.575 * s), 0.055, "dark")
        m.sphere((1.14, 1.04, 0.61 * s), 0.022, "lamp")
        m.capsule((0.62, 0.72, 0.6 * s), (0.1, 0.62 + up, 1.42 * s), 0.17, 0.06, "hide", k=0.12)
        m.capsule((-1.8, 1.12, 0.05 * s), (-2.3, 1.2 + up * 0.8, 0.62 * s), 0.13, 0.04, "hide", k=0.1)
    for q, (x, z) in enumerate(((0.1, 0.22), (-0.2, -0.16), (0.38, -0.2), (-0.5, 0.1), (0.65, 0.12))):   # things have taken root
        y = 1.0 + (0.69 if abs(x) < 0.3 else 0.6)
        m.ellipsoid((x, y, z), (0.2, 0.05, 0.16), "moss", k=0.03)
        if q % 2 == 0:
            m.capsule((x, y, z), (x, y + 0.24, z), 0.025, None, "wood")
            m.sphere((x, y + 0.32, z), 0.13, "lime")
    m.box((-0.24, 1.75, -0.12), (0.11, 0.09, 0.1), "white", r=0.02)
    m.cyl((-0.24, 1.84, -0.12), (-0.24, 1.98, -0.12), 0.16, "blood", r2=0.01)
    return m


def angler(f=0):
    """What stands under the light."""
    m = KModel()
    j = (0.1, 0.62)[f]
    for x, r in ((0.55, 1.0), (0.0, 1.06), (-0.55, 0.92), (-1.05, 0.68), (-1.5, 0.42), (-1.85, 0.25)):
        m.ellipsoid((x, 1.05, 0), (0.72, r * 0.9, r), "deep", k=0.3)
    m.ellipsoid((0.95, 1.34 + j * 0.42, 0), (0.62, 0.44, 0.84), "deep", R=rot(pitch=0.22 * f), k=0.12)     # the upper jaw
    m.ellipsoid((0.98, 0.62 - j * 0.5, 0), (0.7, 0.32, 0.86), "deep", R=rot(pitch=-0.3 * f), k=0.1)       # and the other one
    if f:
        m.ellipsoid((0.86, 0.98, 0), (0.5, 0.42, 0.68), "blood")
        m.ellipsoid((1.0, 0.66, 0), (0.42, 0.1, 0.4), "blood")
    for q in range(11):
        a = (q / 10 - 0.5) * 2.5
        cx, cz = 0.86 + 0.68 * math.cos(a), 0.84 * math.sin(a)
        h = 0.3 if q % 2 else 0.2
        m.cyl((cx, 1.12 + j * 0.42, cz), (cx + 0.03, 1.12 + j * 0.42 - h, cz * 0.97), 0.055, "white", r2=0.006)
        m.cyl((cx + 0.04, 0.84 - j * 0.55, cz * 1.02), (cx + 0.06, 0.84 - j * 0.55 + h, cz), 0.055, "white", r2=0.006)
    for s in (-1, 1):
        m.sphere((0.98, 1.62 + j * 0.42, 0.5 * s), 0.19, "belly")
        m.sphere((1.08, 1.66 + j * 0.42, 0.55 * s), 0.1, "dark")
        for q in range(5):
            m.capsule((0.0 - q * 0.08, 0.95, 0.9 * s), (-0.5 - q * 0.06, 0.55 + q * 0.24, 1.42 * s), 0.07, 0.02, "violet", k=0.05)
        for q in range(5):
            m.sphere((0.3 - q * 0.42, 1.2 - 0.02 * q, (0.97 - 0.13 * q * (1 if q > 1 else 0.3)) * s), 0.05, "glow")
        m.capsule((-1.85, 1.05, 0.04 * s), (-2.45, 1.05 + 0.4 * s, 0), 0.13, 0.03, "violet", k=0.08)
    for q in range(6):
        m.capsule((0.1 - q * 0.26, 1.86 - q * 0.1, 0), (-0.12 - q * 0.28, 2.24 - q * 0.17, 0), 0.05, 0.012, "violet", k=0.05)
    m.capsule((0.72, 1.7, 0), (0.95, 2.6, 0), 0.07, 0.045, "deep", k=0.05)
    m.capsule((0.95, 2.6, 0), (1.62, 2.9, 0), 0.045, 0.03, "deep", k=0.04)
    m.sphere((1.72, 2.84, 0), 0.17, "lamp")
    return m


one_ramp = Palette.generated({"sail": dict(hue=R16["sail"][0], n=R16["sail"][1], light=R16["sail"][2], chroma=R16["sail"][3], shift_dark=22)})
SAIL = [[int(v) for v in c[:3]] for c in one_ramp.colors[1:]]             # what the client looks for when it dyes them

KINDS = {  # name: (model, frames, size, foot)
    "s1": (lambda f: ship1(), 1, (116, 116), 24), "s2": (lambda f: ship2(), 1, (166, 156), 34), "s3": (lambda f: ship3(), 1, (208, 190), 42),
    "barge": (lambda f: barge(), 1, (142, 146), 30), "wasp": (wasp, 2, (84, 76), 20), "ray": (ray, 2, (132, 92), 34), "eel": (eelhead, 2, (120, 104), 30), "eelb": (eelbody, 3, (92, 86), 24),
    "whale": (whale, 2, (430, 320), 110), "angler": (angler, 2, (296, 266), 73),
}


def pal():
    return Palette.generated({k: dict(hue=h, n=q, light=l, chroma=c, shift_dark=22) for k, (h, q, l, c) in R16.items()})


def one(job):
    n, f, i = job
    fn, _, size, foot = KINDS[n]
    kit.PPU = PX * {"eel": 1.45, "eelb": 1.45, "whale": 1.9, "angler": 1.25}.get(n, 1)
    return f"{n}_{f}_{i}", sprite(fn(f), MATS, pal(), size, foot, yaw=45 + 22.5 * i, ss=3)


if __name__ == "__main__":
    a = sys.argv[1:]
    names = [n for n in (a[1:] or KINDS) if n in KINDS] if a and a[0] == "sheet" else list(KINDS)
    jobs = [(n, f, i) for n in names for f in range(KINDS[n][1]) for i in (range(0, 16, 3) if a else range(16))]
    fr = dict(parallel(one, jobs))
    P = pal()
    if a:
        W, H = max(KINDS[n][2][0] for n in names), max(KINDS[n][2][1] for n in names)
        rows = [(n, f) for n in names for f in range(KINDS[n][1])]
        im = Image.new("RGBA", (W * 6, H * len(rows)), (120, 160, 214, 255))
        for r, (n, f) in enumerate(rows):
            for c, i in enumerate(range(0, 16, 3)):
                p = to_rgba(fr[f"{n}_{f}_{i}"], P)
                im.alpha_composite(p, (c * W + (W - p.width) // 2, r * H + H - p.height))
        im.convert("RGB").save("preview.png")
    else:
        out = pack_atlas(fr, P, OUT / "world" / "ships.png", 0, 0, 2048)
        for k, v in out.items():                                          # every kind stands on its own foot
            n = k.split("_")[0]
            w, h = KINDS[n][2]
            v[4] -= w // 2
            v[5] -= h - KINDS[n][3]
        write_json(OUT / "world" / "ships.json", dict(frames=out, sail=SAIL))
        print("ships", len(fr))
