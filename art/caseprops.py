"""What is in the notebook of Inspector Moth: a licked jar, a plug on a chain, half a clapper, and a shelf full of lights that belong to other people.
Registers into props.P after smallprops.py. `python caseprops.py sheet [names]` writes a contact sheet."""
import sys

from smallprops import *
from smallprops import base, L, KModel, rot, V, math

base.RAMP.update(paper2=(85, 5, (0.55, 0.99), 0.03), jam=(330, 6, (0.24, 0.72), 0.19), ice2=(215, 7, (0.5, 0.99), 0.06), dust2=(260, 5, (0.6, 1.0), 0.03))
base.MATS.update(paper2=base.Material("paper2", gain=0.75, bias=0.28), jam=base.Material("jam", gain=0.9, bias=0.1, spec=0.7, shine=14), ice2=base.Material("ice2", gain=0.6, bias=0.32, spec=0.8, shine=16), dust2=base.Material("dust2", gain=0.6, bias=0.4, spec=0.9, shine=10))
F = rot(yaw=-math.pi / 4)                      # everything here looks at the reader
Q = lambda x, y, z=0.0: F @ V(z, y, x)         # x to the right, y up, z towards the reader


def bx(m, x, y, z, w, h, d, mat, roll=0.0, r=0.01):
    m.box(Q(x, y, z), (d, h, w), mat, R=F @ rot(pitch=0) @ rot(roll=0) if not roll else F @ np.array([[1, 0, 0], [0, math.cos(roll), math.sin(roll)], [0, -math.sin(roll), math.cos(roll)]], dtype=np.float32), r=r)


def jamjar():
    m = KModel()
    m.cyl(Q(0, 0.05), Q(0, 0.42), 0.24, "ice2", r2=0.24)
    m.cyl(Q(0, 0.42), Q(0, 0.5), 0.23, "ice2", r2=0.17)
    m.cyl(Q(0, 0.03), Q(0, 0.09), 0.245, "jam")
    for x, y, s in ((-0.1, 0.2, 0.05), (0.07, 0.15, 0.06), (0.02, 0.3, 0.03), (0.14, 0.27, 0.035)):
        m.sphere(Q(x, y, 0.21), s, "jam")
    m.cyl(Q(0, 0.5), Q(0, 0.59), 0.2, "gold")
    bx(m, 0, 0.26, 0.24, 0.1, 0.06, 0.012, "paper2")
    m.sphere(Q(0, 0.26, 0.255), 0.03, "jam")
    return m


def spoon():
    m = KModel()
    m.ellipsoid(Q(-0.2, 0.3), (0.05, 0.17, 0.13), "metal", R=F @ rot(pitch=0))
    m.ellipsoid(Q(-0.2, 0.31, 0.03), (0.04, 0.12, 0.09), "jam", R=F)
    m.capsule(Q(-0.12, 0.22), Q(0.32, 0.08), 0.034, 0.04, "metal")
    m.sphere(Q(-0.3, 0.05, 0.1), 0.045, "jam")
    return m


def button():
    m = KModel()
    m.cyl(Q(0, 0.26, -0.03), Q(0, 0.26, 0.05), 0.24, "lf")
    m.torus(Q(0, 0.26, 0.06), 0.2, 0.034, "lf", axis=Q(0, 0, 1))
    for x, y in ((-0.06, 0.2), (0.06, 0.2), (-0.06, 0.32), (0.06, 0.32)):
        m.sphere(Q(x, y, 0.06), 0.032, "dark")
    m.capsule(Q(0.06, 0.2, 0.08), Q(0.3, 0.04, 0.12), 0.013, 0.01, "amber")
    return m


def lantern(lit=False):
    m = KModel()
    m.cyl(Q(0, 0.03), Q(0, 0.1), 0.2, "metal")
    m.cyl(Q(0, 0.1), Q(0, 0.4), 0.14, "amber" if lit else "ice2")
    for q in range(4):
        t = q * math.tau / 4 + 0.4
        m.capsule(Q(0.17 * math.cos(t), 0.1, 0.17 * math.sin(t)), Q(0.17 * math.cos(t), 0.42, 0.17 * math.sin(t)), 0.018, None, "metal")
    m.cyl(Q(0, 0.42), Q(0, 0.53), 0.2, "metal", r2=0.07)
    m.torus(Q(0, 0.6), 0.07, 0.016, "metal", axis=Q(0, 0, 1))
    if not lit:
        m.capsule(Q(0, 0.12, 0.1), Q(0.015, 0.22, 0.1), 0.014, 0.008, "dark")
        m.sphere(Q(0.02, 0.25, 0.1), 0.02, "dust2")
    return m


def dust():
    m = KModel()
    bx(m, 0, 0.2, 0, 0.3, 0.19, 0.02, "paper2")
    m.capsule(Q(-0.28, 0.37, 0.03), Q(0, 0.2, 0.04), 0.012, None, "marble")
    m.capsule(Q(0.28, 0.37, 0.03), Q(0, 0.2, 0.04), 0.012, None, "marble")
    g = np.random.default_rng(4)
    for _ in range(16):
        x, y = g.uniform(-0.3, 0.34), g.uniform(0.02, 0.12)
        m.sphere(Q(x, y, g.uniform(0.08, 0.26)), g.uniform(0.018, 0.045), "dust2" if g.random() < 0.7 else "violet")
    return m


def sheet(kind="map"):
    """Paper, with something on it that somebody would rather not have written."""
    m = KModel()
    bx(m, 0, 0.3, 0, 0.32, 0.27, 0.014, "paper2", roll=0.08)
    ln = lambda pts, mat, r=0.016: [m.capsule(Q(*pts[i], 0.026), Q(*pts[i + 1], 0.026), r, None, mat) for i in range(len(pts) - 1)]
    if kind == "map":
        ln([(-0.26, 0.12), (-0.08, 0.24), (0.06, 0.36), (0.26, 0.5)], "rose", 0.02)
        for x, y in ((-0.17, 0.42), (-0.06, 0.47), (0.17, 0.2), (0.08, 0.15), (-0.22, 0.32)):
            m.sphere(Q(x, y, 0.02), 0.042, "lf")
        m.torus(Q(0.02, 0.32, 0.03), 0.07, 0.014, "dark", axis=Q(0, 0, 1))
    elif kind in ("policy", "slip", "form"):
        for i in range(4 if kind != "form" else 5):
            ln([(-0.22, 0.48 - 0.075 * i), (0.2 - 0.09 * (i % 2), 0.48 - 0.075 * i)], "dark", 0.011)
        if kind == "policy":
            m.sphere(Q(0.18, 0.13, 0.03), 0.075, "jam")
        elif kind == "form":
            ln([(-0.2, 0.12), (0.2, 0.2)], "rose", 0.022)
            ln([(-0.2, 0.2), (0.2, 0.12)], "rose", 0.022)
        else:
            m.torus(Q(0.14, 0.18, 0.03), 0.085, 0.018, "rose", axis=Q(0, 0, 1))
            ln([(0.07, 0.24), (0.21, 0.12)], "rose", 0.018)
    elif kind == "moon":
        for i in range(12):
            x, y = -0.21 + 0.14 * (i % 4), 0.46 - 0.13 * (i // 4)
            m.sphere(Q(x, y, 0.02), 0.045, "dark" if i in (5, 6) else "marble")
        m.torus(Q(-0.07, 0.33, 0.03), 0.065, 0.014, "rose", axis=Q(0, 0, 1))
    return m


def barrow():
    m = KModel()
    m.torus(Q(-0.52, 0.2), 0.17, 0.04, "dark", axis=Q(0, 0, 1))
    m.sphere(Q(-0.52, 0.2), 0.05, "metal")
    for z in (-0.17, 0.17):
        m.capsule(Q(-0.52, 0.2, z * 0.4), Q(0.72, 0.44, z), 0.028, None, "wood")
        m.capsule(Q(0.24, 0.36, z), Q(0.28, 0.02, z), 0.026, None, "wood")
    m.ellipsoid(Q(0.0, 0.46), (0.28, 0.16, 0.42), "rust", R=F)
    m.ellipsoid(Q(0.0, 0.56), (0.24, 0.1, 0.36), "bark", R=F)
    for x in (-0.2, 0.02, 0.22):
        m.capsule(Q(x, 0.6), Q(x + 0.06, 0.72, 0.08), 0.02, 0.008, "wood")
    return m


def gloves():
    m = KModel()
    for s, x in ((1, -0.14), (-1, 0.16)):
        m.box(Q(x, 0.2, 0.04 * s), (0.035, 0.12, 0.09), "leaf2", R=F, r=0.03)
        for q in range(4):
            m.capsule(Q(x - 0.075 + 0.05 * q, 0.3, 0.04 * s), Q(x - 0.085 + 0.056 * q, 0.42 - 0.03 * (q in (0, 3)), 0.04 * s), 0.026, 0.022, "leaf2")
        m.capsule(Q(x + 0.08 * s, 0.2, 0.04 * s), Q(x + 0.16 * s, 0.28, 0.05 * s), 0.028, 0.022, "leaf2")
        m.cyl(Q(x, 0.04, 0.04 * s), Q(x, 0.1, 0.04 * s), 0.1, "gold")
        m.sphere(Q(x + 0.02, 0.22, 0.04 * s + 0.045), 0.03, "bark")
    return m


def plug():
    m = KModel()
    m.cyl(Q(-0.14, 0.04), Q(-0.14, 0.2), 0.15, "dark", r2=0.21)
    m.torus(Q(-0.14, 0.23), 0.05, 0.016, "metal", axis=Q(1, 0, 0))
    p = Q(-0.14, 0.28)
    for i in range(11):
        t = i / 10
        e = Q(-0.1 + 0.46 * t, 0.3 + 0.14 * math.sin(t * 3.4), 0.05 * math.sin(i * 1.7))
        m.sphere(e, 0.03, "metal" if i % 2 else "gold")
        m.capsule(p, e, 0.011, None, "metal")
        p = e
    return m


def plank():
    m = KModel()
    for q, (x, y) in enumerate(((-0.02, 0.1), (0.0, 0.29), (0.02, 0.48))):
        for s in (-1, 1):
            bx(m, x + 0.29 * s, y, 0, 0.17, 0.085, 0.03, "wood" if q % 2 else "plank_l")
        for s in (-1, 1):
            m.capsule(Q(x + 0.12 * s, y, 0.02), Q(x + 0.05 * s, y + 0.02, 0.24), 0.045, 0.008, "plank_l")
            m.capsule(Q(x + 0.14 * s, y + 0.05, 0.02), Q(x + 0.09 * s, y + 0.07, 0.18), 0.03, 0.006, "wood")
        m.sphere(Q(x + 0.4, y, 0.03), 0.018, "metal")
        m.sphere(Q(x - 0.4, y, 0.03), 0.018, "metal")
    return m


def brooch():
    m = KModel()
    m.torus(Q(0, 0.28, 0.02), 0.15, 0.036, "gold", axis=Q(0, 0, 1))
    m.cyl(Q(0, 0.28, -0.03), Q(0, 0.28, 0.0), 0.15, "dark")
    for q in range(8):
        t = q * math.tau / 8 + 0.2
        m.sphere(Q(0.21 * math.cos(t), 0.28 + 0.21 * math.sin(t), 0.02), 0.036, "gold" if q % 2 else "cyan")
    m.capsule(Q(-0.3, 0.07, 0.02), Q(0.28, 0.02, 0.08), 0.014, 0.006, "metal")
    return m


def shell():
    m = KModel()
    for s, x in ((-1, -0.17), (1, 0.16)):
        m.ellipsoid(Q(x, 0.13, 0.03 * s), (0.15, 0.13, 0.15), "marble", R=F)
        m.ellipsoid(Q(x, 0.2, 0.05), (0.12, 0.1, 0.12), "violet", R=F)
        for q in range(5):
            m.capsule(Q(x - 0.11 + 0.055 * q, 0.18, 0.1), Q(x - 0.11 + 0.055 * q, 0.27 + 0.04 * (q % 2), 0.1), 0.03, 0.005, "marble")
    return m


def tin():
    m = KModel()
    m.cyl(Q(0, 0.03), Q(0, 0.46), 0.19, "metal")
    m.cyl(Q(0, 0.09), Q(0, 0.4), 0.198, "rose")
    m.cyl(Q(0, 0.18), Q(0, 0.32), 0.203, "paper2")
    for x in (-0.07, 0.05):
        m.ellipsoid(Q(x, 0.26, 0.2), (0.02, 0.03, 0.045), "jam", R=F)
        m.capsule(Q(x, 0.24, 0.205), Q(x, 0.2, 0.205), 0.016, None, "marble")
    m.ellipsoid(Q(-0.12, 0.56, -0.08), (0.03, 0.15, 0.17), "metal", R=F @ rot(roll=0.4))
    return m


def snuffer():
    m = KModel()
    m.cyl(Q(-0.26, 0.1), Q(-0.26, 0.32), 0.12, "gold", r2=0.03)
    m.capsule(Q(-0.26, 0.3), Q(0.3, 0.36), 0.022, None, "gold")
    m.torus(Q(0.36, 0.37), 0.06, 0.018, "gold", axis=Q(0, 0, 1))
    m.cyl(Q(0.12, 0.02), Q(0.12, 0.2), 0.05, "marble")
    m.capsule(Q(0.12, 0.2), Q(0.13, 0.25), 0.01, None, "dark")
    return m


def sandwich():
    m = KModel()
    m.box(Q(0, 0.08), (0.2, 0.05, 0.27), "straw", R=F, r=0.04)
    m.box(Q(0, 0.14), (0.21, 0.02, 0.28), "lf", R=F, r=0.02)
    m.box(Q(0, 0.18), (0.19, 0.02, 0.26), "rose", R=F, r=0.02)
    m.box(Q(0, 0.25), (0.2, 0.055, 0.27), "straw", R=F, r=0.05)
    for x, y in ((0.2, 0.28), (0.25, 0.2), (0.17, 0.16)):
        m.sphere(Q(x, y, 0.19), 0.09, "paper2")
    return m


def plaster():
    m = KModel()
    m.cyl(Q(0, 0.03), Q(0, 0.36), 0.19, "wood", r2=0.24)
    m.torus(Q(0, 0.12), 0.21, 0.016, "metal", axis=V(0, 1, 0))
    m.ellipsoid(Q(0, 0.36), (0.22, 0.07, 0.22), "marble")
    m.capsule(Q(0.08, 0.36), Q(0.26, 0.68), 0.024, None, "wood")
    m.ellipsoid(Q(0.06, 0.4), (0.06, 0.05, 0.08), "marble")
    for x, z in ((-0.26, 0.1), (0.2, 0.22), (-0.1, 0.28)):
        m.ellipsoid(Q(x, 0.02, z), (0.06, 0.02, 0.07), "marble")
    return m


def iceblock(full=True):
    m = KModel()
    if full:
        m.box(Q(0, 0.82), (0.36, 0.8, 0.5), "ice2", R=F, r=0.09)
        bx(m, 0, 0.62, 0.37, 0.18, 0.36, 0.02, "roof", r=0.05)                  # a gentleman, seen through a great deal of winter
        for s in (-1, 1):
            m.capsule(Q(0.2 * s, 0.86, 0.37), Q(0.24 * s, 0.5, 0.375), 0.05, 0.04, "roof")
        m.ellipsoid(Q(0, 1.14, 0.35), (0.04, 0.16, 0.15), "ice2", R=F)
        m.ellipsoid(Q(0, 1.12, 0.365), (0.03, 0.13, 0.12), "slate_l", R=F)
        m.ellipsoid(Q(0, 1.0, 0.375), (0.03, 0.09, 0.1), "snow", R=F)
        m.ellipsoid(Q(0, 1.25, 0.37), (0.03, 0.07, 0.13), "snow", R=F)
        for s in (-1, 1):
            m.capsule(Q(0.03 * s, 1.13, 0.395), Q(0.085 * s, 1.13, 0.395), 0.01, None, "dark")
        for a, b in (((-0.42, 1.4), (-0.2, 1.52)), ((0.3, 0.2), (0.44, 0.4)), ((-0.44, 0.3), (-0.3, 0.16)), ((0.36, 1.3), (0.44, 1.45))):
            m.capsule(Q(*a, 0.365), Q(*b, 0.365), 0.016, 0.006, "marble")
    else:
        g = np.random.default_rng(8)
        for i in range(9):
            t = i * math.tau / 9
            m.box(Q(0.42 * math.cos(t), 0.13, 0.32 * math.sin(t)), (0.1 + 0.05 * g.random(), 0.1 + 0.18 * g.random(), 0.12), "ice2", R=rot(yaw=t * 2.3, roll=0.4 * g.random()), r=0.02)
        m.ellipsoid(Q(0, 0.02), (0.34, 0.02, 0.4), "ice2")
    return m


def ropecoil():
    m = KModel()
    for i in range(4):
        m.torus(Q(0, 0.05 + 0.062 * i), 0.23 - 0.012 * (i % 2), 0.036, "straw", axis=V(0.03 * (i % 2), 1, 0))
    m.capsule(Q(0.2, 0.27, 0.08), Q(0.36, 0.42, 0.12), 0.034, 0.034, "straw")
    m.torus(Q(0.38, 0.46, 0.12), 0.05, 0.03, "straw", axis=Q(0, 0, 1))
    return m


def ring_():
    m = KModel()
    m.torus(Q(0, 0.2), 0.16, 0.034, "gold", axis=Q(0.2, 0.1, 1))
    m.sphere(Q(0, 0.4), 0.075, "cyan")
    for q in range(4):
        t = q * math.tau / 4 + 0.7
        m.capsule(Q(0.05 * math.cos(t), 0.34, 0.05 * math.sin(t)), Q(0.07 * math.cos(t), 0.42, 0.07 * math.sin(t)), 0.012, None, "gold")
    return m


def diary():
    m = KModel()
    m.box(Q(0, 0.24), (0.06, 0.25, 0.2), "roof", R=F, r=0.02)
    m.box(Q(0.02, 0.24), (0.045, 0.23, 0.195), "paper2", R=F, r=0.01)
    bx(m, 0, 0.24, 0.065, 0.2, 0.25, 0.008, "roof")
    for y in (0.08, 0.4):
        bx(m, 0, y, 0.075, 0.2, 0.014, 0.006, "gold")
    m.sphere(Q(0, 0.26, 0.08), 0.05, "gold")
    m.capsule(Q(0.12, 0.02, 0.05), Q(0.17, -0.0, 0.14), 0.018, 0.02, "rose")
    return m


def clapper(half=0):
    m = KModel()
    if half in (0, 1):
        m.torus(Q(-0.06, 0.66), 0.07, 0.026, "brass", axis=Q(0, 0, 1))
        m.capsule(Q(-0.06, 0.58), Q(-0.02, 0.34 if half else 0.2), 0.045, 0.05, "brass")
    if half in (0, 2):
        if half:
            m.capsule(Q(0.0, 0.42), Q(0, 0.2), 0.05, 0.06, "brass")
        m.sphere(Q(0, 0.17), 0.16, "brass")
        m.sphere(Q(0, 0.02), 0.05, "gold")
    return m


def mould(own=0):
    m = KModel()
    m.cyl(Q(0, 0.02), Q(0, 0.3), 0.38, "brick", r2=0.3)
    m.cyl(Q(0, 0.3), Q(0, 0.5), 0.3, "brick", r2=0.18)
    m.torus(Q(0, 0.06), 0.385, 0.03, "metal", axis=V(0, 1, 0))
    m.sphere(Q(0, 0.54), 0.08, "brick")
    c = "amber" if own == 0 else "cyan"
    m.torus(Q(0, 0.24, 0.33), 0.08, 0.02, c, axis=Q(0, 0.2, 1))
    m.capsule(Q(0, 0.17, 0.35), Q(0, 0.31, 0.32), 0.018, None, c)
    return m


def crackbell():
    m = KModel()
    for x in (-0.86, 0.86):
        m.capsule(Q(x, 0), Q(x * 0.9, 1.9), 0.09, 0.08, "wood")
        m.capsule(Q(x, 0.02, -0.3), Q(x * 0.95, 0.9), 0.06, 0.05, "wood")
    m.capsule(Q(-0.95, 1.9), Q(0.95, 1.9), 0.1, None, "wood")
    m.cyl(Q(0, 1.72), Q(0, 1.86), 0.08, "metal")
    m.cyl(Q(0, 0.52), Q(0, 0.7), 0.64, "brass", r2=0.54)
    m.cyl(Q(0, 0.7), Q(0, 1.3), 0.54, "brass", r2=0.4)
    m.ellipsoid(Q(0, 1.3), (0.4, 0.42, 0.4), "brass")
    m.torus(Q(0, 0.54), 0.63, 0.05, "gold", axis=V(0, 1, 0))
    m.torus(Q(0, 1.28), 0.41, 0.024, "gold", axis=V(0, 1, 0))
    p = [(0.14, 0.5), (0.2, 0.68), (0.1, 0.84), (0.17, 1.0), (0.1, 1.14)]
    for a, b in zip(p, p[1:]):
        rr = lambda y: 0.63 - (y - 0.5) * 0.3
        m.capsule(Q(a[0], a[1], rr(a[1])), Q(b[0], b[1], rr(b[1])), 0.026, 0.02, "dark")
    return m


def star(real=True):
    m = KModel()
    mat = "amber" if real else "metal"
    c = 0.46
    for q in range(5):
        t = q * math.tau / 5 + math.pi / 2
        m.capsule(Q(0, c), Q(0.36 * math.cos(t), c + 0.36 * math.sin(t)), 0.15, 0.02, mat, k=0.04)
    m.sphere(Q(0, c), 0.17, mat, k=0.05)
    if not real:
        m.sphere(Q(0, c, 0.13), 0.09, "amber")
        m.capsule(Q(0, c + 0.34), Q(0.1, c + 0.62), 0.012, None, "dark")
        m.torus(Q(0.12, c + 0.66), 0.045, 0.014, "metal", axis=Q(0, 0, 1))
    else:
        for x, y in ((-0.4, 0.2), (0.42, 0.7), (0.38, 0.16)):
            m.sphere(Q(x, y), 0.026, "marble")
    return m


def hook():
    m = KModel()
    m.cyl(Q(0, 0), Q(0, 0.05), 0.24, "metal")
    m.capsule(Q(0, 0.05), Q(0, 1.1), 0.045, 0.035, "metal")
    m.capsule(Q(0, 1.1), Q(0.24, 1.26), 0.035, 0.03, "metal")
    m.capsule(Q(0.24, 1.26), Q(0.36, 1.1), 0.03, 0.026, "metal")
    m.capsule(Q(0.36, 1.1), Q(0.28, 1.0), 0.024, 0.016, "gold")
    bx(m, 0, 0.62, 0.06, 0.17, 0.1, 0.012, "paper2")
    for i in range(2):
        m.capsule(Q(-0.12, 0.65 - 0.06 * i, 0.08), Q(0.12, 0.65 - 0.06 * i, 0.08), 0.01, None, "dark")
    return m


def cap():
    m = KModel()
    m.ellipsoid(Q(0, 0.18), (0.24, 0.2, 0.27), "straw")
    for x in (-1, 1):
        m.ellipsoid(Q(0.27 * x, 0.1), (0.17, 0.022, 0.13), "straw", R=F)
    m.torus(Q(0, 0.12), 0.25, 0.018, "bark", axis=V(0, 1, 0))
    for z in (-1, 1):
        m.ellipsoid(Q(0, 0.27, 0.15 * z), (0.05, 0.09, 0.11), "straw", R=F)
        m.sphere(Q(0.08 * z, 0.36, 0.05), 0.026, "dark")
    m.sphere(Q(0, 0.4), 0.04, "bark")
    return m


def glass():
    m = KModel()
    m.torus(Q(-0.08, 0.42), 0.2, 0.034, "gold", axis=Q(0, 0, 1))
    m.cyl(Q(-0.08, 0.42, -0.012), Q(-0.08, 0.42, 0.012), 0.19, "ice2")
    m.capsule(Q(0.08, 0.26), Q(0.3, 0.06), 0.036, 0.044, "wood")
    m.capsule(Q(-0.18, 0.46, 0.03), Q(-0.1, 0.54, 0.03), 0.016, None, "marble")
    return m


def lightjar(c="amber"):
    m = KModel()
    m.cyl(Q(0, 0.03), Q(0, 0.36), 0.17, "ice2")
    m.sphere(Q(0, 0.2, 0.09), 0.12, c)
    m.sphere(Q(0, 0.2, 0.15), 0.06, "marble")
    m.cyl(Q(0, 0.36), Q(0, 0.42), 0.14, "ice2", r2=0.12)
    m.cyl(Q(0, 0.42), Q(0, 0.49), 0.15, "wood")
    m.capsule(Q(0.1, 0.42, 0.1), Q(0.18, 0.26, 0.14), 0.01, None, "straw")
    bx(m, 0.2, 0.22, 0.15, 0.06, 0.04, 0.008, "paper2")
    return m


def shelf(full=True):
    m = KModel()
    for x in (-0.86, 0.86):
        bx(m, x, 0.85, 0, 0.05, 0.85, 0.18, "wood")
    bx(m, 0, 0.85, -0.17, 0.86, 0.85, 0.02, "plank")
    g = np.random.default_rng(5)
    for j, y in enumerate((0.06, 0.62, 1.16, 1.68)):
        bx(m, 0, y, 0, 0.9, 0.035, 0.2, "wood")
        if j == 3:
            continue
        for i in range(5):
            x = -0.62 + 0.31 * i
            m.cyl(Q(x, y + 0.05), Q(x, y + 0.29), 0.1, "ice2")
            if full:
                m.sphere(Q(x, y + 0.17, 0.07), 0.078, ("amber", "cyan", "rose", "lime", "violet", "amber")[int(g.integers(6))])
            m.cyl(Q(x, y + 0.29), Q(x, y + 0.34), 0.085, "bark")
    return m


def desk():
    m = KModel()
    bx(m, 0, 0.6, 0, 0.78, 0.045, 0.36, "wood")
    for x in (-0.54, 0.54):
        bx(m, x, 0.29, 0, 0.2, 0.28, 0.3, "plank")
        for y in (0.16, 0.38):
            bx(m, x, y, 0.31, 0.15, 0.08, 0.012, "wood")
            m.sphere(Q(x, y, 0.34), 0.026, "gold")
    m.cyl(Q(-0.52, 0.64), Q(-0.52, 0.68), 0.12, "brass")
    m.capsule(Q(-0.52, 0.68), Q(-0.52, 0.98), 0.02, None, "brass")
    m.ellipsoid(Q(-0.46, 1.02, 0.02), (0.13, 0.08, 0.2), "lf", R=F)
    m.ellipsoid(Q(-0.46, 0.965, 0.03), (0.1, 0.03, 0.16), "amber", R=F)
    for i, (x, r_) in enumerate(((0.1, 0.1), (0.16, -0.2), (0.12, 0.3))):
        m.box(Q(x, 0.66 + 0.02 * i, 0.05), (0.15, 0.01, 0.2), "paper2", R=F @ rot(yaw=r_))
    m.box(Q(0.52, 0.71), (0.16, 0.05, 0.13), "roof2", R=F, r=0.02)
    m.box(Q(0.53, 0.79), (0.14, 0.035, 0.12), "roof", R=F @ rot(yaw=0.3), r=0.02)
    m.cyl(Q(0.3, 0.65, 0.18), Q(0.3, 0.78, 0.18), 0.06, "marble")
    return m


def sun():
    """The biggest lamp that there is. It does not mean any harm. That does not help."""
    m = KModel()
    m.cyl(Q(0, 0), Q(0, 0.2), 0.75, "slate", r2=0.6)
    m.cyl(Q(0, 0.2), Q(0, 0.4), 0.45, "slate", r2=0.3)
    m.sphere(Q(0, 1.4), 0.92, "amber")
    for q in range(4):
        t = q * math.tau / 4 + 0.78
        a, b, c = Q(0.4 * math.cos(t), 0.3, 0.4 * math.sin(t)), Q(1.12 * math.cos(t), 1.3, 1.12 * math.sin(t)), Q(0.3 * math.cos(t), 2.5, 0.3 * math.sin(t))
        m.capsule(a, b, 0.07, 0.06, "metal")
        m.capsule(b, c, 0.06, 0.05, "metal")
    m.torus(Q(0, 1.4), 1.08, 0.045, "metal", axis=V(0, 1, 0))
    m.sphere(Q(0, 2.56), 0.13, "gold")
    return m


def goat():
    """There has been one all along."""
    m = KModel()
    m.ellipsoid(Q(0.05, 0.52), (0.19, 0.21, 0.34), "snow", R=F)
    for x, z in ((-0.16, 0.1), (-0.16, -0.1), (0.24, 0.1), (0.24, -0.1)):
        m.capsule(Q(x, 0.42, z), Q(x, 0.05, z), 0.055, 0.04, "snow")
        m.sphere(Q(x, 0.03, z), 0.05, "dark")
    m.capsule(Q(-0.2, 0.6), Q(-0.36, 0.84), 0.12, 0.1, "snow", k=0.04)
    m.ellipsoid(Q(-0.45, 0.88, 0.02), (0.1, 0.1, 0.17), "snow", R=F, k=0.03)
    m.sphere(Q(-0.6, 0.84, 0.02), 0.055, "cloth")
    m.capsule(Q(-0.5, 0.8, 0.02), Q(-0.48, 0.62, 0.03), 0.05, 0.012, "snow")
    for z in (-0.06, 0.07):
        m.capsule(Q(-0.36, 0.96, z), Q(-0.28, 1.12, z * 1.6), 0.036, 0.026, "straw")
        m.capsule(Q(-0.28, 1.12, z * 1.6), Q(-0.14, 1.14, z * 2), 0.026, 0.008, "straw")
        m.ellipsoid(Q(-0.34, 0.92, z * 2.4), (0.05, 0.02, 0.08), "snow", R=F)
    m.sphere(Q(-0.49, 0.92, 0.12), 0.026, "dark")
    m.capsule(Q(0.38, 0.62), Q(0.46, 0.76), 0.05, 0.02, "snow")
    m.capsule(Q(-0.66, 0.8, 0.06), Q(-0.72, 0.74, 0.1), 0.02, 0.012, "lf")
    return m


CASE = {
    "ca_goat": (goat, 80, 90, 26),
    "ca_jar": (jamjar, 60, 64, 22), "ca_spoon": (spoon, 60, 52, 20), "ca_button": (button, 54, 52, 18), "ca_lamp0": (lantern, 54, 66, 18), "ca_lamp1": (L(lantern, True), 54, 66, 18), "ca_dust": (dust, 64, 56, 22),
    "ca_map": (L(sheet, "map"), 64, 62, 20), "ca_policy": (L(sheet, "policy"), 64, 62, 20), "ca_slip": (L(sheet, "slip"), 64, 62, 20), "ca_form": (L(sheet, "form"), 64, 62, 20), "ca_moons": (L(sheet, "moon"), 64, 62, 20),
    "ca_barrow": (barrow, 110, 84, 34), "ca_gloves": (gloves, 60, 56, 20), "ca_plug": (plug, 64, 56, 22), "ca_plank": (plank, 76, 66, 24), "ca_brooch": (brooch, 54, 54, 18), "ca_shell": (shell, 60, 50, 20), "ca_tin": (tin, 54, 66, 18),
    "ca_snuff": (snuffer, 66, 50, 22), "ca_sandwich": (sandwich, 60, 50, 20), "ca_plaster": (plaster, 60, 70, 22), "ca_ice": (iceblock, 90, 130, 32), "ca_ice0": (L(iceblock, False), 90, 60, 32), "ca_rope": (ropecoil, 60, 54, 20), "ca_ring": (ring_, 50, 54, 16), "ca_diary": (diary, 54, 60, 18),
    "ca_clap": (clapper, 50, 70, 16), "ca_clap1": (L(clapper, 1), 50, 70, 14), "ca_clap2": (L(clapper, 2), 50, 56, 16), "ca_mould1": (mould, 76, 66, 28), "ca_mould2": (L(mould, 1), 76, 66, 28), "ca_bell": (crackbell, 140, 150, 40),
    "ca_star": (star, 70, 76, 22), "ca_star0": (L(star, False), 70, 90, 22), "ca_hook": (hook, 56, 100, 20), "ca_hat": (cap, 64, 56, 22), "ca_glass": (glass, 60, 60, 20), "ca_light1": (lightjar, 50, 60, 18), "ca_light2": (L(lightjar, "cyan"), 50, 60, 18), "ca_light3": (L(lightjar, "rose"), 50, 60, 18),
    "ca_shelf": (shelf, 130, 140, 38), "ca_shelf0": (L(shelf, False), 130, 140, 38), "ca_desk": (desk, 120, 100, 40), "ca_sun": (sun, 170, 200, 56),
}
base.P.update(CASE)

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main(a[1:] or [*CASE] if a[:1] == ["sheet"] else a)
