"""The cousins move out: monsters that used to be another monster in a new coat get bodies of their own.
`python kin.py [names]` renders, `python kin.py preview out.png sp:vulkar:idle:0:1 ...` shows a few frames."""
import sys

import bestiary as B
import depths  # noqa: F401
import frontier  # noqa: F401
import gloam  # noqa: F401
import monsters as M
from bestiary import *

sp, X = M.sp, V(1, 0, 0)


def legs4(m, s, x, P, R, pts, l1, l2, r, mats, spread=0.02, lift=0.12, stride=0.17):
    """Four walking legs: pts is [(forward, height of the hip, sideways, phase)], mats is thigh, shin, paw."""
    for fx, hy, hz, ph in pts:
        z = 1 if hz > 0 else -1
        u = TAU * (s.t + ph)
        st, lf = (stride * math.sin(u), lift * max(0, math.cos(u))) if s.walk else (0, 0)
        hip = P(fx, hy, hz)
        foot = V(x + fx + st + 0.12 * max(s.atk, 0) * (fx > 0), 0.045 + lf, hz + spread * z) if not s.dead else P(fx + 0.05, hy - (l1 + l2) * 0.9, hz + spread * z)
        kn, ft = ik(hip, foot, l1, l2, pole=(-1 if fx < 0 else 0.6, 0.2, 0))
        m.capsule(hip, kn, r * 1.45, r * 0.95, mats[0], k=0.03)
        m.capsule(kn, ft, r * 0.9, r * 0.7, mats[1])
        m.ellipsoid(ft + V(0.03, -0.01, 0), (r * 1.4, r * 0.75, r), mats[2])


def flame(m, p, h, lean, s, ph=0.0, r=0.07, mat="glow", tip="gold"):
    """A tongue of fire that never stands still."""
    w = 0.06 * math.sin(TAU * (s.t + ph))
    q = p + V(lean[0] * h * 0.5 + w, h * 0.55, lean[1] * h * 0.5)
    m.capsule(p, q, r, r * 0.72, tip, k=0.03)
    m.capsule(q, p + V(lean[0] * h - w, h * (1 + 0.12 * math.sin(TAU * (s.t * 2 + ph))), lean[1] * h), r * 0.7, 0.006, mat, k=0.03)


def coalhound(s):
    """A mastiff of cracked charcoal with the fire still in it."""
    m = KModel()
    x = lunge(s, 0.22)
    c = V(x, 0.46 + (0.035 * s.c if s.walk else 0.01 * s.s) - 0.05 * max(-s.atk, 0) - 0.22 * s.dead, 0)
    R = rot(pitch=(0.07 * s.s if s.walk else 0) + 0.12 * s.atk, roll=1.45 * s.dead)
    P = frame(c, R)
    m.ellipsoid(P(0.0, 0.0, 0), (0.33, 0.13, 0.135), "glow", R=R)              # the embers inside
    for fx, r in ((0.25, 0.215), (0.06, 0.2), (-0.11, 0.17), (-0.27, 0.165)):   # charred slabs around them
        m.box(P(fx, 0.045 * (fx > 0.1), 0), (0.066, r, r * 0.86), "a", R=R @ rot(roll=0.12 * fx * 9), r=0.05)
    legs4(m, s, x, P, R, [(0.24, -0.08, 0.14, 0.5), (0.24, -0.08, -0.14, 0.0), (-0.28, -0.06, 0.12, 0.05), (-0.28, -0.06, -0.12, 0.55)], 0.21, 0.21, 0.062, ("a", "a", "glow"))
    H = P(0.47, 0.17 + 0.05 * s.atk, 0)
    m.capsule(P(0.28, 0.08, 0), H, 0.12, 0.1, "glow")
    jaw = 0.06 + 0.12 * max(s.atk, 0)
    m.box(H + R @ V(0.03, 0.045, 0), (0.15, 0.085, 0.135), "a", R=R, r=0.05)
    m.box(H + R @ V(0.19, 0.0, 0), (0.09, 0.055, 0.09), "a", R=R, r=0.035, k=0.02)
    m.ellipsoid(H + R @ V(0.1, -0.05 - jaw * 0.4, 0), (0.13, 0.03 + jaw * 0.4, 0.085), "glow", R=R)
    m.box(H + R @ V(0.12, -0.085 - jaw, 0), (0.14, 0.035, 0.095), "a", R=R @ rot(pitch=-0.2), r=0.03)
    for z in (-1, 1):
        for q in range(3):
            m.capsule(H + R @ V(0.12 + 0.055 * q, -0.07 - jaw, 0.075 * z), H + R @ V(0.125 + 0.055 * q, -0.0 - jaw, 0.08 * z), 0.017, 0.003, "white")
        m.ellipsoid(H + R @ V(0.155, 0.075, 0.09 * z), (0.03, 0.022, 0.035), "gold", R=R)
        m.capsule(H + R @ V(-0.03, 0.1, 0.1 * z), H + R @ V(-0.13, 0.27, 0.15 * z), 0.055, 0.012, "a")
    for q, (fx, h) in enumerate(((0.3, 0.3), (0.17, 0.36), (0.02, 0.29), (-0.14, 0.22))):
        flame(m, P(fx, 0.17, 0), h, (-0.55, 0.12 * (-1) ** q), s, q * 0.27, 0.07 - 0.008 * q)
    w = 0.1 * s.s
    m.capsule(P(-0.36, 0.05, 0), P(-0.52, 0.14, w), 0.05, 0.04, "a", k=0.02)
    for q in (-1, 0, 1):
        flame(m, P(-0.52, 0.13, w), 0.28 - 0.04 * abs(q), (-0.8, 0.7 * q), s, 0.3 * q, 0.055)
    m.hd, m.bk = (H, R, 0.13), (P(-0.02, 0.06, 0), R, 0.19)
    return m


def bonehound(s):
    """What is left of a good dog, and the lantern it was told to look after."""
    m = KModel()
    x = lunge(s, 0.2)
    c = V(x, 0.46 + (0.04 * s.c if s.walk else 0.01 * s.s) - 0.05 * max(-s.atk, 0) - 0.3 * s.dead, 0)
    R = rot(pitch=(0.08 * s.s if s.walk else 0) + 0.12 * s.atk, roll=1.45 * s.dead)
    P = frame(c, R)
    for q in range(8):                                   # spine
        fx = 0.27 - 0.085 * q
        m.ellipsoid(P(fx, 0.1 + 0.02 * math.sin(q * 0.8), 0), (0.034, 0.045, 0.034), "b", R=R)
        m.capsule(P(fx, 0.12, 0), P(fx - 0.03, 0.2 - 0.008 * q, 0), 0.02, 0.006, "b")
    for q in range(5):                                   # ribs
        fx, r = 0.25 - 0.075 * q, 0.135 - 0.012 * abs(q - 1)
        m.torus(P(fx, -0.03, 0), r, 0.019, "b", axis=R @ V(1, 0.22, 0))
    m.sphere(P(0.12, -0.03, 0), 0.075, "glow")
    m.box(P(-0.3, 0.06, 0), (0.07, 0.06, 0.1), "b", R=R, r=0.04)
    legs4(m, s, x, P, R, [(0.24, 0.04, 0.12, 0.5), (0.24, 0.04, -0.12, 0.0), (-0.3, 0.04, 0.1, 0.05), (-0.3, 0.04, -0.1, 0.55)], 0.24, 0.24, 0.03, ("b", "b", "b"), spread=0.0)
    H = P(0.46, 0.26 + 0.04 * s.atk, 0)
    m.capsule(P(0.28, 0.1, 0), H, 0.045, 0.04, "b")
    jaw = 0.02 + 0.13 * max(s.atk, 0)
    m.ellipsoid(H, (0.13, 0.105, 0.11), "b", R=R)
    m.box(H + R @ V(0.15, -0.02, 0), (0.1, 0.045, 0.055), "b", R=R, r=0.03, k=0.03)
    m.box(H + R @ V(0.12, -0.095 - jaw, 0), (0.12, 0.02, 0.05), "b", R=R @ rot(pitch=-jaw * 1.6), r=0.015)
    m.ellipsoid(H + R @ V(0.24, 0.005, 0), (0.025, 0.02, 0.025), "eye")
    for z in (-1, 1):
        m.sphere(H + R @ V(0.07, 0.025, 0.08 * z), 0.045, "eye")
        m.sphere(H + R @ V(0.1, 0.027, 0.09 * z), 0.024, "glow")
        m.capsule(H + R @ V(-0.05, 0.07, 0.07 * z), H + R @ V(-0.12, 0.22, 0.09 * z), 0.045, 0.01, "a")
        for q in range(4):
            m.capsule(H + R @ V(0.1 + 0.04 * q, -0.055, 0.045 * z), H + R @ V(0.1 + 0.04 * q, -0.09, 0.045 * z), 0.011, 0.003, "white")
    m.torus(P(0.36, 0.17, 0), 0.075, 0.024, "a", axis=R @ V(0.8, 0.6, 0))       # collar, and what hangs from it
    L = P(0.4, -0.06, 0) + V(0.02 * s.s, 0, 0.03 * s.c)
    m.capsule(P(0.4, 0.09, 0), L + V(0, 0.07, 0), 0.01, 0.01, "metal")
    m.cyl(L + V(0, 0.05, 0), L + V(0, 0.08, 0), 0.055, "metal", r2=0.02)
    m.cyl(L + V(0, -0.045, 0), L + V(0, 0.05, 0), 0.042, "glow")
    m.cyl(L + V(0, -0.065, 0), L + V(0, -0.045, 0), 0.055, "metal")
    m.ellipsoid(P(-0.02, 0.14, 0), (0.15, 0.05, 0.15), "a", R=R)                 # the last of its blanket
    for q, z in enumerate((-0.15, -0.13, 0.13, 0.15)):
        fx = 0.07 - 0.17 * (q % 2)
        m.capsule(P(fx, 0.12, z * 0.9), P(fx - 0.02, -0.04 - 0.04 * (q % 3), z * 1.12), 0.045, 0.015, "a", k=0.02)
    w = 0.14 * s.s
    pr = P(-0.36, 0.09, 0)
    for q in range(6):
        nx = P(-0.42 - 0.055 * q, 0.13 + 0.05 * q, w * (q + 1) / 5)
        m.capsule(pr, nx, 0.024 - 0.002 * q, 0.02 - 0.002 * q, "b")
        pr = nx
    m.hd, m.bk = (H, R, 0.13), (P(-0.02, 0.06, 0), R, 0.19)
    return m


def mirejaw(s):
    """Lies in the mire with the water lilies on, and waits."""
    m = KModel()
    x = lunge(s, 0.26)
    c = V(x, 0.24 + (0.02 * abs(s.s) if s.walk else 0.01 * s.s) + 0.03 * s.atk, 0)
    R = rot(yaw=0.1 * s.s if s.walk else 0, pitch=0.06 * s.atk, roll=3.0 * s.dead)
    P = frame(c, R)
    m.ellipsoid(P(0.05, 0.02, 0), (0.33, 0.15, 0.22), "a", R=R)
    m.ellipsoid(P(-0.2, 0.0, 0), (0.24, 0.12, 0.17), "a", k=0.06, R=R)
    m.ellipsoid(P(0.02, -0.06, 0), (0.33, 0.1, 0.19), "b", k=0.02, R=R)
    pr, w = P(-0.32, 0.02, 0), 0.13 * s.s
    for q in range(5):
        nx = P(-0.43 - 0.12 * q, 0.02 + 0.015 * q * q * 0.5, w * math.sin((q + 1) * 0.8) * 1.4)
        m.capsule(pr, nx, 0.115 - 0.02 * q, 0.095 - 0.02 * q, "a", k=0.03)
        m.capsule(nx + V(0, 0.05, 0), nx + V(-0.04, 0.17 - 0.012 * q, 0), 0.04, 0.006, "c", k=0.01)
        pr = nx
    for q in range(4):
        for z in (-1, 1):
            m.capsule(P(0.24 - 0.14 * q, 0.12, 0.08 * z), P(0.2 - 0.14 * q, 0.235, 0.11 * z), 0.05, 0.008, "c", k=0.015)
    for fx, z, ph in ((0.24, 1, 0.5), (0.24, -1, 0.0), (-0.22, 1, 0.0), (-0.22, -1, 0.5)):
        u = TAU * (s.t + ph)
        st, lf = (0.12 * math.sin(u), 0.08 * max(0, math.cos(u))) if s.walk else (0, 0)
        hip = P(fx, -0.02, 0.17 * z)
        ft = V(x + fx + 0.06 + st, 0.045 + lf, 0.33 * z) if not s.dead else P(fx, -0.12, 0.33 * z)
        kn = (hip + ft) / 2 + R @ V(-0.02, 0.07, 0.05 * z)
        m.capsule(hip, kn, 0.08, 0.06, "a", k=0.03)
        m.capsule(kn, ft, 0.055, 0.045, "a", k=0.02)
        for q in (-1, 0, 1):
            m.capsule(ft, ft + V(0.085, -0.02, 0.05 * q), 0.028, 0.008, "b")
    H = P(0.38, 0.07, 0)
    up, lo = 0.08 + 0.42 * max(s.atk, 0), 0.1 * max(s.atk, 0)
    U, D = R @ rot(pitch=up), R @ rot(pitch=-lo)
    m.ellipsoid(H, (0.15, 0.12, 0.17), "a", k=0.05, R=R)
    m.box(H + U @ V(0.23, 0.02, 0), (0.22, 0.05, 0.11), "a", R=U, r=0.045, k=0.03)
    m.ellipsoid(H + U @ V(0.42, 0.055, 0), (0.05, 0.04, 0.09), "a", R=U, k=0.02)
    m.box(H + D @ V(0.21, -0.075, 0), (0.22, 0.03, 0.1), "b", R=D, r=0.028)
    if s.atk > 0:
        m.box(H + D @ V(0.17, -0.035, 0), (0.17, 0.02, 0.07), "gold", R=D, r=0.02)
    for z in (-1, 1):
        for q in range(5):
            f = 0.12 + 0.075 * q
            m.capsule(H + U @ V(f, -0.02, 0.1 * z), H + U @ V(f, -0.085, 0.105 * z), 0.02, 0.003, "white")
            if q < 4:
                m.capsule(H + D @ V(f + 0.035, -0.055, 0.092 * z), H + D @ V(f + 0.035, 0.0, 0.095 * z), 0.017, 0.003, "white")
        m.sphere(H + U @ V(0.03, 0.13, 0.095 * z), 0.066, "a", k=0.02)
        m.ellipsoid(H + U @ V(0.065, 0.14, 0.115 * z), (0.04, 0.045, 0.042), "glow", R=U)
        m.ellipsoid(H + U @ V(0.098, 0.14, 0.125 * z), (0.014, 0.036, 0.012), "eye", R=U)
        m.capsule(H + U @ V(0.44, 0.08, 0.045 * z), H + U @ V(0.45, 0.1, 0.045 * z), 0.018, 0.012, "eye")
    L = P(-0.08, 0.17, 0)                                 # a lily that has not noticed
    m.cyl(L, L + R @ V(0, 0.022, 0), 0.15, "c")
    for a in range(6):
        t = a * TAU / 6 + 0.3
        m.ellipsoid(L + R @ V(0.055 * math.cos(t), 0.06, 0.055 * math.sin(t)), (0.06, 0.025, 0.032), "white", R=basis(R @ V(math.cos(t), 1.1, math.sin(t))))
    m.sphere(L + R @ V(0, 0.075, 0), 0.035, "gold")
    for q, (dx, dz) in enumerate(((-0.24, 0.1), (-0.27, 0.04))):
        a = P(dx, 0.08, dz)
        b = a + R @ V(-0.05, 0.34 - 0.07 * q, 0.02 * s.s)
        m.capsule(a, b, 0.014, 0.01, "c")
        m.capsule(b - R @ V(0, 0.08, 0), b, 0.034, 0.03, "b")
    m.hd, m.bk = (H, R, 0.13), (P(-0.02, 0.06, 0), R, 0.19)
    return m


def eclipse(s):
    """A thin black jackal that carries the eclipse on its shoulders."""
    m = KModel()
    x = lunge(s, 0.22)
    c = V(x, 0.6 + (0.04 * s.c if s.walk else 0.012 * s.s) - 0.07 * max(-s.atk, 0) - 0.4 * s.dead, 0)
    R = rot(pitch=(0.08 * s.s if s.walk else 0) + 0.12 * s.atk, roll=1.45 * s.dead)
    P = frame(c, R)
    m.ellipsoid(P(0.16, 0.02, 0), (0.17, 0.17, 0.125), "a", R=R)
    m.capsule(P(0.1, 0.03, 0), P(-0.26, 0.06, 0), 0.115, 0.085, "a", k=0.06)
    m.ellipsoid(P(-0.27, 0.04, 0), (0.12, 0.12, 0.1), "a", k=0.04, R=R)
    legs4(m, s, x, P, R, [(0.2, -0.05, 0.09, 0.5), (0.2, -0.05, -0.09, 0.0), (-0.29, 0.0, 0.08, 0.05), (-0.29, 0.0, -0.08, 0.55)], 0.29, 0.29, 0.042, ("a", "a", "gold"), spread=0.0, stride=0.2)
    for z in (-1, 1):
        for fx in (0.2, -0.29):
            m.torus(P(fx, -0.26, 0.09 * z) if s.dead else V(x + fx, 0.17, 0.09 * z), 0.045, 0.014, "gold")
    H = P(0.38, 0.33 + 0.04 * s.atk, 0)
    m.capsule(P(0.22, 0.1, 0), H, 0.095, 0.075, "a", k=0.05)
    for q in range(3):
        a = P(0.25 + 0.045 * q, 0.14 + 0.07 * q, 0)
        m.torus(a, 0.105 - 0.008 * q, 0.017, "gold", axis=R @ V(0.5, 1, 0))
    jaw = 0.1 * max(s.atk, 0)
    m.ellipsoid(H + R @ V(0.02, 0.02, 0), (0.11, 0.09, 0.085), "a", k=0.02, R=R)
    m.capsule(H + R @ V(0.07, 0.0, 0), H + R @ V(0.27, -0.045, 0), 0.055, 0.026, "a", k=0.03)
    m.capsule(H + R @ V(0.07, -0.045, 0), H + R @ V(0.22, -0.085 - jaw, 0), 0.03, 0.017, "a")
    m.sphere(H + R @ V(0.29, -0.04, 0), 0.024, "eye")
    for z in (-1, 1):
        m.capsule(H + R @ V(-0.03, 0.07, 0.055 * z), H + R @ V(-0.07, 0.36, 0.1 * z), 0.058, 0.008, "a", k=0.01)
        m.capsule(H + R @ V(0.005, 0.09, 0.062 * z), H + R @ V(-0.045, 0.29, 0.096 * z), 0.03, 0.005, "glow")
        m.ellipsoid(H + R @ V(0.085, 0.035, 0.066 * z), (0.034, 0.017, 0.022), "glow", R=R)
        m.capsule(H + R @ V(0.06, 0.02, 0.078 * z), H + R @ V(-0.05, 0.0, 0.085 * z), 0.012, 0.005, "gold")
    E = P(-0.08, 0.5 + 0.02 * s.c, 0)                     # the eclipse itself
    ax = R @ V(1, 0, 0.0)
    m.ellipsoid(E, (0.03, 0.17, 0.17), "eye", R=R)
    m.torus(E, 0.185, 0.03, "glow", axis=ax)
    m.torus(E, 0.225, 0.014, "gold", axis=ax)
    for q in range(10):
        t = q * TAU / 10 + 0.3 * s.t
        r = 0.36 if q % 2 else 0.31
        m.capsule(E + R @ V(0, 0.235 * math.sin(t), 0.235 * math.cos(t)), E + R @ V(0, r * math.sin(t), r * math.cos(t)), 0.024, 0.004, "glow" if q % 2 else "gold")
    w = 0.12 * s.s
    a, b, d = P(-0.36, 0.08, 0), P(-0.55, -0.03, w), P(-0.72, 0.12, w * 1.7)
    m.capsule(a, b, 0.05, 0.05, "a", k=0.03)
    m.capsule(b, d, 0.055, 0.012, "b", k=0.03)
    m.hd, m.bk = (H, R, 0.11), (P(-0.02, 0.06, 0), R, 0.17)
    return m


def wiredog(s):
    """Fence wire, telephone cord and one battery, holding itself together out of spite."""
    m = KModel()
    x = lunge(s, 0.2)
    c = V(x, 0.5 + (0.04 * s.c if s.walk else 0.012 * s.s) - 0.05 * max(-s.atk, 0) - 0.32 * s.dead, 0)
    R = rot(pitch=(0.08 * s.s if s.walk else 0) + 0.12 * s.atk, roll=1.45 * s.dead)
    P = frame(c, R)
    n = 11
    for q in range(n):                                   # a coiled spring for a body
        f = q / (n - 1)
        fx = 0.28 - 0.56 * f
        r = 0.105 + 0.06 * math.sin((1 - f) * 2.4 + 0.3)
        m.torus(P(fx, 0.02 + 0.03 * math.sin(f * 3), 0), r, 0.021, "a" if q % 3 else "b", axis=R @ V(1, 0.3, 0.1))
    m.capsule(P(-0.16, 0.0, 0), P(0.13, 0.0, 0), 0.07, 0.07, "metal")             # the battery
    m.cyl(P(0.13, 0.0, 0), P(0.19, 0.0, 0), 0.035, "gold")
    m.torus(P(0.08, 0.0, 0), 0.073, 0.014, "glow", axis=R @ X)
    legs4(m, s, x, P, R, [(0.25, -0.04, 0.12, 0.5), (0.25, -0.04, -0.12, 0.0), (-0.27, -0.02, 0.1, 0.05), (-0.27, -0.02, -0.1, 0.55)], 0.25, 0.25, 0.023, ("a", "a", "gold"), spread=0.01, stride=0.19)
    for z in (-1, 1):
        for fx in (0.25, -0.27):
            for q in range(3):
                m.torus(P(fx, -0.05 - 0.04 * q, 0.12 * z), 0.045 - 0.006 * q, 0.013, "b")
    H = P(0.46, 0.25 + 0.04 * s.atk, 0)
    m.capsule(P(0.27, 0.07, 0), H, 0.034, 0.03, "b")
    m.capsule(P(0.27, 0.0, 0.03), H + R @ V(0, -0.05, 0.02), 0.018, 0.018, "glow")
    jaw = 0.03 + 0.12 * max(s.atk, 0)
    m.ellipsoid(H, (0.105, 0.085, 0.09), "metal", R=R)
    for q in range(4):
        m.torus(H + R @ V(-0.05 + 0.06 * q, 0.01, 0), 0.098 - 0.012 * q, 0.017, "a", axis=R @ V(1, 0.1, 0))
    for z in (-1, 1):                                    # long-nosed pliers for a snout
        pass
    m.capsule(H + R @ V(0.1, 0.0, 0), H + R @ V(0.31, -0.02, 0), 0.042, 0.02, "metal")
    m.capsule(H + R @ V(0.08, -0.05, 0), H + R @ V(0.27, -0.07 - jaw, 0), 0.034, 0.018, "metal")
    m.sphere(H + R @ V(0.32, -0.01, 0), 0.026, "eye")
    for z in (-1, 1):
        m.sphere(H + R @ V(0.075, 0.05, 0.07 * z), 0.037, "glow")
        m.capsule(H + R @ V(-0.03, 0.06, 0.06 * z), H + R @ V(-0.09, 0.29, 0.1 * z), 0.034, 0.012, "a")
        m.sphere(H + R @ V(-0.09, 0.3, 0.1 * z), 0.03, "gold")
    for q, (fx, h) in enumerate(((0.2, 0.16), (0.05, 0.2), (-0.1, 0.17), (-0.23, 0.13))):   # loose ends
        a = P(fx, 0.16, 0)
        b = a + R @ V(-0.05, h, 0.05 * (-1) ** q)
        m.capsule(a, b, 0.017, 0.013, "b" if q % 2 else "a")
        m.sphere(b, 0.024, "glow")
    w, pr = 0.16 * s.s, P(-0.28, 0.05, 0)
    for q in range(7):                                   # and a telephone cord for a tail
        f = (q + 1) / 7
        nx = P(-0.28 - 0.34 * f, 0.05 + 0.3 * f * f, w * f)
        m.torus(nx, 0.05 - 0.003 * q, 0.018, "a" if q % 2 else "b", axis=nx - pr)
        pr = nx
    m.sphere(P(-0.67, 0.4, w * 1.1), 0.045, "glow")
    m.hd, m.bk = (H, R, 0.12), (P(-0.02, 0.06, 0), R, 0.19)
    return m


# ---------------------------------------------------------------- stone, slag, glass and pillows
def furnaceking(s):
    """Vulkar: a small volcano that learned to work a forge. His hands float; he never saw the need for arms."""
    m = KModel()
    x = lunge(s, 0.14)
    sq = 0.02 * s.s - 0.3 * s.dead
    R = rot(yaw=0.1 * s.s if s.walk else 0, pitch=0.1 * s.atk - 0.25 * s.dead, roll=0.05 * s.c if s.walk else 0)
    c = V(x, 0.36 + sq, 0)
    P = frame(c, R)
    m.cyl(P(0, -0.3, 0), P(0, 0.34, 0), 0.43, "a", r2=0.2)                       # the mountain
    for q in range(9):
        t = q * TAU / 9 + 0.2
        r = 0.36 + 0.05 * (q % 3)
        m.ellipsoid(P(r * math.cos(t), -0.26 + 0.04 * (q % 2), r * math.sin(t)), (0.13, 0.13, 0.13), "a", k=0.05, R=R)
        m.capsule(P(0.33 * math.cos(t), -0.1, 0.33 * math.sin(t)), P(0.22 * math.cos(t), 0.3, 0.22 * math.sin(t)), 0.07, 0.05, "a", k=0.04)
    m.torus(P(0, 0.35, 0), 0.185, 0.065, "a", k=0.03, axis=R @ Y)
    m.cyl(P(0, 0.3, 0), P(0, 0.36, 0), 0.16, "glow")
    for t, d, w in ((0.75, 0.52, 0.034), (-0.95, 0.44, 0.03), (2.3, 0.4, 0.03), (3.7, 0.5, 0.034), (0.0, 0.1, 0.026)):   # lava finding its way down
        pr = P(0.19 * math.cos(t), 0.39, 0.19 * math.sin(t))
        n = 5
        for q in range(1, n + 1):
            f = q / n
            r = 0.2 + 0.24 * f * d / 0.52
            tt = t + 0.12 * math.sin(q * 2.1 + t)
            nx = P(r * math.cos(tt), 0.37 - d * f, r * math.sin(tt))
            m.capsule(pr, nx, w, w, "glow" if q > 1 else "gold")
            pr = nx
        m.ellipsoid(pr, (w * 1.9, w * 1.6, w * 1.9), "glow")
    for q in range(4):                                   # what comes out at the top
        u = (s.t + q / 4) % 1
        t = q * 2.2
        m.sphere(P(0.14 * u * math.cos(t), 0.4 + 0.42 * u - 0.1 * u * u, 0.14 * u * math.sin(t)), 0.055 * (1 - 0.6 * u), "gold" if q % 2 else "glow")
    m.sphere(P(-0.05, 0.6 + 0.04 * s.s, 0.03), 0.1, "c")
    m.sphere(P(-0.13, 0.74 + 0.05 * s.c, -0.03), 0.125, "c", k=0.03)
    m.sphere(P(-0.02, 0.82 + 0.05 * s.c, 0.06), 0.09, "c", k=0.03)
    jaw = 0.035 + 0.075 * max(s.atk, 0)                  # the furnace door he uses for a mouth
    m.box(P(0.325, -0.06, 0), (0.05, 0.075 + jaw, 0.17), "b", R=R @ rot(pitch=0.3), r=0.03)
    m.box(P(0.375, -0.06, 0), (0.035, 0.05 + jaw, 0.14), "glow", R=R @ rot(pitch=0.3), r=0.02)
    for q in range(5):
        z = -0.1 + 0.05 * q
        m.capsule(P(0.385, 0.02 + jaw * 0.7, z), P(0.42, -0.14 - jaw * 0.7, z), 0.014, None, "b")
    for z in (-1, 1):
        m.ellipsoid(P(0.27, 0.125, 0.1 * z), (0.045, 0.036, 0.055), "gold", R=R)
        m.capsule(P(0.29, 0.21, 0.17 * z), P(0.33, 0.145, 0.035 * z), 0.035, 0.03, "a")
        m.capsule(P(-0.02, 0.38, 0.17 * z), P(-0.05, 0.62, 0.3 * z), 0.06, 0.008, "b")
    m.torus(P(0, -0.21, 0), 0.41, 0.03, "b", axis=R @ Y)
    lift, hit = max(-s.atk, 0), max(s.atk, 0)
    for z in (-1, 1):                                    # two enormous hands
        b = 0.04 * math.sin(TAU * s.t + z)
        h = P(0.2 + 0.32 * hit - 0.08 * lift, 0.0 + b + 0.62 * lift - 0.2 * hit, (0.62 - 0.14 * hit) * z) if not s.dead else V(0.25, 0.12, 0.62 * z)
        m.ellipsoid(h, (0.15, 0.13, 0.13), "a")
        for q in range(3):
            m.box(h + R @ V(0.1, -0.035, -0.075 + 0.075 * q), (0.055, 0.06, 0.032), "a", R=R, r=0.025)
            m.box(h + R @ V(0.075, 0.075, -0.075 + 0.075 * q), (0.035, 0.025, 0.02), "glow", R=R, r=0.01)
        m.torus(h - R @ V(0.12, 0, 0), 0.1, 0.034, "b", axis=R @ X)
        m.sphere(h - R @ V(0.15, 0, 0), 0.07, "glow")
        if z > 0:                                        # and the hammer that made the Foundry
            a, e = h + V(0, -0.14, 0), h + V(0.02, 0.36, 0)
            if s.atk > 0.9:
                a, e = h + V(-0.12, 0.05, 0), h + V(0.34, -0.04, 0)
            m.capsule(a, e, 0.027, 0.027, "metal")
            d = unit(e - a)
            side = V(0, 0, 1) if s.atk > 0.9 else V(1, 0, 0)
            Q = basis(side, d)
            m.box(e, (0.17, 0.09, 0.1), "metal", R=Q, r=0.02)
            m.box(e + side * 0.15, (0.035, 0.105, 0.115), "gold", R=Q, r=0.015)
            m.box(e - side * 0.15, (0.035, 0.105, 0.115), "gold", R=Q, r=0.015)
    m.hd, m.bk = (P(0.1, 0.3, 0), R, 0.2), (P(0, 0, 0), R, 0.3)
    return m


def ladle(s):
    """A casting ladle that walked off with the pour still in it."""
    m = KModel()
    x = lunge(s, 0.16)
    tip = 0.42 * max(s.atk, 0) - 0.16 * max(-s.atk, 0) + 0.9 * s.dead
    y = 0.58 + (0.03 * abs(s.s) if s.walk else 0.012 * s.s) - 0.24 * s.dead
    R = rot(pitch=-tip, roll=0.06 * s.s if s.walk else 0)
    c = V(x, y, 0)
    P = frame(c, R)
    m.cyl(P(0, -0.24, 0), P(0, 0.2, 0), 0.2, "a", r2=0.29)
    m.sphere(P(0, -0.22, 0), 0.2, "a", k=0.03)
    m.torus(P(0, 0.2, 0), 0.28, 0.045, "metal", axis=R @ Y)
    m.torus(P(0, -0.05, 0), 0.245, 0.028, "metal", axis=R @ Y)
    m.cyl(P(0, 0.17, 0), P(0, 0.215, 0), 0.25, "glow")
    m.box(P(0.31, 0.2, 0), (0.08, 0.035, 0.07), "a", R=R, r=0.025, k=0.02)        # the lip, and what runs over it
    m.capsule(P(0.24, 0.225, 0), P(0.38, 0.215, 0), 0.05, 0.045, "glow")
    dn = P(0.39, 0.2, 0)
    m.capsule(dn, V(dn[0] + 0.02 + 0.12 * max(s.atk, 0), max(0.05, dn[1] - 0.2 - 0.5 * max(s.atk, 0) - 0.03 * s.s), 0), 0.045, 0.026, "glow")
    for q in range(3):
        u = (s.t + q / 3) % 1
        m.sphere(P(-0.1 + 0.1 * q, 0.23 + 0.05 * math.sin(u * 3.14), 0.1 * (-1) ** q), 0.05 * math.sin(u * 3.14) + 0.01, "gold")
    for a, b in (((0.2, 0.09, 0.1), (0.17, -0.12, 0.13)), ((0.17, -0.12, 0.13), (0.15, -0.2, 0.02)), ((-0.1, 0.1, 0.23), (-0.05, -0.15, 0.2)), ((-0.12, 0.08, -0.22), (0.0, -0.17, -0.2))):
        m.capsule(P(*a), P(*b), 0.017, 0.012, "glow")
    for z in (-1, 1):
        m.box(P(0.235, 0.06, 0.09 * z), (0.03, 0.036, 0.048), "eye", R=R, r=0.02)
        m.ellipsoid(P(0.262, 0.056, 0.09 * z), (0.017, 0.022, 0.03), "glow", R=R)
        m.capsule(P(0.255, 0.135, 0.15 * z), P(0.27, 0.105, 0.04 * z), 0.02, 0.018, "metal")
        for q in range(2):
            m.sphere(P(0.232 - 0.1 * q, -0.05, 0.1 * z + 0.09 * q * z), 0.022, "gold")
    m.box(P(0.225, -0.11, 0), (0.02, 0.014, 0.07), "eye", R=R, r=0.01)
    ha, hb = P(0, 0.2, 0.3), P(0, 0.2, -0.3)             # the hanger, with its hook
    top = P(-0.06, 0.62, 0)
    for h in (ha, hb):
        m.sphere(h, 0.055, "metal")
        m.capsule(h, top + (h - top) * 0.32 + V(0, 0.05, 0), 0.03, 0.03, "metal", k=0.02)
        m.capsule(top + (h - top) * 0.32 + V(0, 0.05, 0), top, 0.03, 0.03, "metal", k=0.02)
    m.torus(top + R @ V(0, 0.08, 0), 0.06, 0.022, "gold", axis=R @ X)
    for z in (-1, 1):
        u = TAU * (s.t + (0.5 if z > 0 else 0))
        st, lf = (0.14 * math.sin(u), 0.1 * max(0, math.cos(u))) if s.walk else (0, 0)
        ft = V(x + st, 0.075 + lf, 0.17 * z)
        m.capsule(P(-0.02, -0.28, 0.12 * z), ft + V(0, 0.08, 0), 0.07, 0.06, "b")
        m.box(ft + V(0.04, 0, 0), (0.13, 0.07, 0.09), "a", r=0.035)
        m.box(ft + V(0.15, -0.01, 0), (0.035, 0.05, 0.085), "metal", r=0.02)
        sw = 0.12 * s.s * z if s.walk else 0
        el = P(0.08 + sw * 0.5, -0.08 + 0.2 * max(-s.atk, 0), 0.42 * z)
        hn = P(0.2 + sw + 0.14 * max(s.atk, 0), -0.18 + 0.4 * max(-s.atk, 0), 0.4 * z)
        m.capsule(P(-0.02, 0.05, 0.27 * z), el, 0.055, 0.05, "b")
        m.capsule(el, hn, 0.05, 0.07, "a")
        m.sphere(hn, 0.09, "a", k=0.02)
        m.ellipsoid(hn + R @ V(0.05, 0, 0), (0.05, 0.055, 0.055), "glow")
    m.hd, m.bk = (P(0, 0.3, 0), R, 0.2), (P(0, 0, 0), R, 0.25)
    return m


def shards(s):
    """A prism that came apart politely, and keeps its pieces close."""
    m = KModel()
    x = lunge(s, 0.22)
    c = V(x, 0.62 + 0.045 * s.s - 0.34 * s.dead, 0)
    R = rot(yaw=0.12 * s.s, pitch=0.1 * s.atk, roll=0.9 * s.dead)
    P = frame(c, R)

    def gem(p, d, h, r, mat, cap=None):
        d = unit(d)
        m.cyl(p, p + d * h, r, mat, r2=0.006)
        m.cyl(p, p - d * h * 0.55, r, cap or mat, r2=0.006)
    up = R @ Y
    gem(P(0, 0.05, 0), up, 0.42, 0.21, "a", "b")
    m.torus(P(0, 0.05, 0), 0.205, 0.022, "gold", axis=up)
    m.sphere(P(0.05, 0.1, 0), 0.12, "glow")
    for z in (-1, 1):
        m.ellipsoid(P(0.17, 0.12, 0.075 * z), (0.03, 0.06, 0.036), "eye", R=R)
        m.sphere(P(0.195, 0.145, 0.065 * z), 0.017, "white")
    m.capsule(P(0.19, 0.0, -0.03), P(0.19, 0.0, 0.03), 0.013, None, "eye")
    spread = 1 + 0.5 * max(-s.atk, 0) - 0.12 * max(s.atk, 0) + 0.4 * s.dead
    for q in range(6):                                   # six smaller ones in orbit
        t = q * TAU / 6 + TAU * s.t / 6
        r = 0.42 * spread
        y = 0.1 * math.sin(t * 2 + TAU * s.t) if not s.dead else -0.2
        p = P(r * math.cos(t), y, r * math.sin(t))
        if s.atk > 0.9 and math.cos(t) > 0:
            gem(p + V(0.12, 0, 0), V(1, -0.1, 0.4 * math.sin(t)), 0.24, 0.06, "glow", "a")
        else:
            gem(p, up + 0.3 * R @ V(math.cos(t), 0, math.sin(t)), 0.17 + 0.05 * (q % 2), 0.066, ("glow", "c", "a")[q % 3], "b")
    m.torus(P(0, 0, 0), 0.42 * spread, 0.01, "glow", axis=R @ V(0.1, 1, 0.12))
    for q, (dx, dy, dz) in enumerate(((0.1, -0.4, 0.05), (-0.08, -0.46, -0.06), (0.0, -0.53, 0.02))):
        gem(P(dx, dy + 0.02 * s.c * (-1) ** q, dz), up, 0.07, 0.04 - 0.006 * q, "glow")
    m.hd, m.bk = (P(0, 0.35, 0), R, 0.16), (P(0, 0.05, 0), R, 0.22)
    return m


def pillowfort(s):
    """All the bedding in the Hollow Dream, standing up."""
    m = KModel()
    x = lunge(s, 0.14)
    bob = 0.03 * abs(s.s) if s.walk else 0.014 * s.s
    lean = 0.08 * s.s if s.walk else 0.02 * s.s
    R = rot(pitch=0.12 * s.atk, roll=lean)
    dn = s.dead

    def pillow(p, half, mat, Q, piping="gold"):
        hx, hy, hz = half
        m.box(p, (hx, hy * 0.7, hz), mat, R=Q, r=hy * 0.66, k=0.02)
        m.ellipsoid(p, (hx * 0.9, hy * 1.25, hz * 0.9), mat, R=Q, k=0.05)
        for a in (-1, 1):
            for b in (-1, 1):
                m.capsule(p + Q @ V(a * hx * 0.8, 0, b * hz * 0.85), p + Q @ V(a * hx * 1.12, 0, b * hz * 1.1), 0.045, 0.018, piping, k=0.01)
    rows = ((0.17, 0.32, 0.115, 0.37, "a", 0.1), (0.38, 0.29, 0.11, 0.33, "c", -0.35), (0.585, 0.26, 0.105, 0.29, "b", 0.3))
    top = None
    for q, (y, hx, hy, hz, mat, yaw) in enumerate(rows):
        wob = 0.03 * math.sin(TAU * s.t + q * 1.3)
        p = V(x * (0.4 + 0.3 * q), y * (1 - 0.45 * dn) + bob * (q + 1) * 0.6, wob) + V(0.2 * q * dn, 0, 0.14 * q * dn)
        pillow(p, (hx, hy, hz), mat, R @ rot(yaw=yaw), "gold" if q != 1 else "white")
        top = p
    H = top + R @ V(0.02, 0.215 - 0.06 * dn, 0)           # the bolster on top does the thinking
    Q = R @ rot(roll=0.06 * s.c)
    m.capsule(H + Q @ V(0, 0, -0.2), H + Q @ V(0, 0, 0.2), 0.135, 0.135, "white", k=0.02)
    for z in (-1, 1):
        m.torus(H + Q @ V(0, 0, 0.21 * z), 0.12, 0.026, "a", axis=Q @ V(0, 0, 1))
        m.sphere(H + Q @ V(0, 0, 0.345 * z), 0.055, "gold")
        if s.dead or s.hurt:
            m.capsule(H + Q @ V(0.12, 0.05, 0.05 * z), H + Q @ V(0.125, 0.0, 0.11 * z), 0.014, None, "eye")
        else:
            for u in range(4):                           # closed eyes with lashes; it is asleep, all of it
                a = -0.9 + 0.6 * u
                m.capsule(H + Q @ V(0.128, 0.015 - 0.03 * math.cos(a), (0.085 + 0.035 * math.sin(a)) * z), H + Q @ V(0.128, 0.015 - 0.03 * math.cos(a + 0.6), (0.085 + 0.035 * math.sin(a + 0.6)) * z), 0.013, None, "eye")
        m.ellipsoid(H + Q @ V(0.12, -0.04, 0.14 * z), (0.02, 0.02, 0.03), "glow")
    op = 0.02 + 0.05 * max(s.atk, 0)
    m.ellipsoid(H + Q @ V(0.128, -0.05, 0), (0.02, op, op * 0.9), "eye")
    m.cyl(H + Q @ V(-0.04, 0.1, 0.06), H + Q @ V(-0.1, 0.28, 0.1), 0.13, "b", r2=0.05)     # nightcap
    m.capsule(H + Q @ V(-0.1, 0.28, 0.1), H + Q @ V(-0.16, 0.24, 0.27 + 0.03 * s.s), 0.055, 0.02, "b", k=0.02)
    m.torus(H + Q @ V(-0.03, 0.1, 0.05), 0.12, 0.032, "white", axis=Q @ V(-0.3, 1, 0.2))
    m.sphere(H + Q @ V(-0.17, 0.21, 0.29 + 0.03 * s.s), 0.052, "glow")
    lift, hit = max(-s.atk, 0), max(s.atk, 0)
    for z in (-1, 1):                                    # rolled quilts for arms, a cushion in each hand
        sh = (top + V(-0.02, 0.0, 0.3 * z))
        sw = 0.12 * s.s * z if s.walk else 0
        hn = sh + R @ V(0.2 + sw + 0.24 * hit - 0.1 * lift, -0.2 + 0.62 * lift + 0.1 * hit - 0.2 * dn, (0.17 - 0.08 * hit) * z)
        el = (sh + hn) / 2 + V(-0.02, -0.02, 0.07 * z)
        m.capsule(sh, el, 0.075, 0.07, "c", k=0.02)
        m.capsule(el, hn, 0.07, 0.075, "c", k=0.02)
        for u in (0.3, 0.7):
            m.torus(sh + (el - sh) * u, 0.075, 0.016, "gold", axis=el - sh)
        pillow(hn + V(0.05, 0, 0), (0.13, 0.075, 0.12), "a", R @ rot(pitch=0.9 * lift - 0.6 * hit, yaw=0.4 * z), "gold")
    if s.atk > 0.9:
        for q in range(7):                               # feathers
            t = q * 0.9
            m.ellipsoid(V(x + 0.62 + 0.1 * math.sin(t * 3), 0.4 + 0.09 * q, 0.34 * math.sin(t * 2)), (0.05, 0.012, 0.02), "white", R=rot(yaw=t * 2, pitch=t))
    m.hd, m.bk = (H, R, 0.16), (top, R, 0.26)
    return m


# ---------------------------------------------------------------- on the wing
def iciclebat(s):
    """A bat whose wings are rows of icicles. You hear it before you see it: it tinkles."""
    m = KModel()
    c = V(lunge(s, 0.22), 0.74 + 0.05 * s.s - 0.55 * s.dead, 0)
    R = rot(pitch=-0.12 - 0.35 * max(s.atk, 0), roll=0.9 * s.dead)
    P = frame(c, R)
    m.ellipsoid(P(-0.02, -0.02, 0), (0.15, 0.17, 0.15), "b", R=R)
    m.sphere(P(0.07, 0.13, 0), 0.15, "b", k=0.05)
    for a in range(8):                                   # a ruff of snow
        t = a * TAU / 8
        m.sphere(P(0.03, 0.02 + 0.02 * math.sin(t), 0) + R @ V(0.13 * math.cos(t), 0, 0.13 * math.sin(t)), 0.055, "white", k=0.02)
    m.ellipsoid(P(0.2, 0.09, 0), (0.05, 0.036, 0.05), "a", R=R)
    m.sphere(P(0.245, 0.1, 0), 0.02, "eye")
    fl = [0.7, 0.05, -0.55, 0.05, 0.6, 0.0][s.i % 6] if s.walk or s.anim == "attack" else 0.5 * s.c
    if s.dead:
        fl = -0.7
    for z in (-1, 1):
        m.ellipsoid(P(0.17, 0.17, 0.066 * z), (0.034, 0.044, 0.036), "eye", R=R)
        m.sphere(P(0.198, 0.185, 0.06 * z), 0.016, "white")
        m.cyl(P(0.04, 0.23, 0.08 * z), P(-0.02, 0.48, 0.15 * z), 0.06, "a", r2=0.004)
        m.cyl(P(0.055, 0.24, 0.085 * z), P(0.0, 0.4, 0.135 * z), 0.03, "glow", r2=0.004)
        m.capsule(P(0.2, 0.06, 0.025 * z), P(0.21, -0.02, 0.025 * z), 0.014, 0.003, "white")
        sh, el = P(-0.02, 0.06, 0.12 * z), P(0.05, 0.2 + 0.16 * fl, 0.42 * z)
        tip = P(-0.02, 0.16 + 0.5 * fl, 0.84 * z)
        m.capsule(sh, el, 0.034, 0.028, "b")
        m.capsule(el, tip, 0.028, 0.01, "b")
        for q in range(9):                               # the icicles
            f = q / 8
            a = sh + (el - sh) * f * 2 if f < 0.5 else el + (tip - el) * (f * 2 - 1)
            ln = 0.24 + 0.2 * math.sin(f * 2.9 + 0.3) + 0.04 * (q % 2)
            b = a + R @ V(-0.35 * ln, -1.05 * ln + 0.1 * fl * f, 0.22 * ln * z * f)
            m.cyl(a, b, 0.056, ("a", "c", "glow")[q % 3], r2=0.004)
        m.cyl(tip, tip + R @ V(0.03, 0.12, 0.08 * z), 0.03, "glow", r2=0.004)
        m.capsule(P(-0.03, -0.17, 0.06 * z), P(-0.05, -0.27, 0.07 * z), 0.02, 0.008, "b")
    m.cyl(P(-0.14, -0.06, 0), P(-0.36, -0.2, 0), 0.05, "a", r2=0.004)
    m.hd, m.bk = (P(0.07, 0.15, 0), R, 0.15), (P(-0.1, 0.0, 0), R, 0.15)
    return m


def constellation(s):
    """Somebody drew lines between seven stars and called it a bird, and it took that seriously."""
    m = KModel()
    c = V(lunge(s, 0.24), 0.78 + 0.05 * s.s - 0.58 * s.dead, 0)
    R = rot(pitch=-0.05 - 0.3 * max(s.atk, 0), roll=0.9 * s.dead, yaw=0.08 * s.s)
    P = frame(c, R)
    fl = [0.7, 0.05, -0.55, 0.05, 0.6, 0.0][s.i % 6] if s.walk or s.anim == "attack" else 0.5 * s.c
    if s.dead:
        fl = -0.6

    def star(p, r, mat="gold", spokes=4):
        m.sphere(p, r * 0.62, "white" if mat == "gold" else mat)
        for q in range(spokes):
            t = q * TAU / spokes + TAU / 4
            m.capsule(p, p + R @ V(0.2 * math.cos(t), math.sin(t), math.cos(t)) * r * 1.9, r * 0.42, 0.004, mat)
    m.ellipsoid(P(0, 0, 0), (0.2, 0.11, 0.115), "a", R=R)                        # a night-blue swift
    m.sphere(P(0.2, 0.07, 0), 0.115, "a", k=0.05)
    m.cyl(P(0.29, 0.06, 0), P(0.41, 0.03, 0), 0.036, "gold", r2=0.004)
    m.ellipsoid(P(0.07, -0.045, 0), (0.17, 0.08, 0.09), "b", k=0.02, R=R)
    for z in (-1, 1):
        m.ellipsoid(P(0.27, 0.105, 0.07 * z), (0.028, 0.034, 0.024), "glow", R=R)
        sh, el, tip = P(0.05, 0.05, 0.1 * z), P(0.1, 0.13 + 0.18 * fl, 0.42 * z), P(-0.12, 0.13 + 0.52 * fl, 0.86 * z)
        for q in range(4):                               # long swept feathers
            f = q / 3
            a = sh + (el - sh) * (0.35 + 0.65 * f)
            b = a + (tip - el) * (0.45 + 0.55 * f) + R @ V(-0.27 * (1 - f), -0.02, 0)
            d = b - a
            m.ellipsoid((a + b) / 2, (np.linalg.norm(d) * 0.56, 0.016, 0.075), "c" if q % 2 else "a", R=basis(d, R @ Y))
        m.ellipsoid((sh + el) / 2 - R @ V(0.06, 0, 0), (np.linalg.norm(el - sh) * 0.6, 0.02, 0.12), "a", R=basis(el - sh, R @ Y))
        for a, b in ((sh, el), (el, tip)):               # the drawn lines
            m.capsule(a + V(0, 0.035, 0), b + V(0, 0.035, 0), 0.012, None, "white")
        star(el + V(0, 0.045, 0), 0.06)
        star(tip + V(0, 0.02, 0), 0.075)
        ft = P(-0.52, 0.02 + 0.06 * s.c, 0.2 * z)
        m.capsule(P(-0.17, 0, 0.03 * z), ft, 0.055, 0.014, "a", k=0.02)
        m.capsule(P(-0.17, 0.05, 0.02 * z), ft + V(0, 0.02, 0), 0.01, None, "white")
        star(ft, 0.055)
    star(P(0.03, 0.12, 0), 0.05)
    star(P(0.17, 0.27, 0), 0.05, "glow")
    m.capsule(P(0.19, 0.17, 0), P(0.17, 0.26, 0), 0.012, None, "white")
    m.hd, m.bk = (P(0.2, 0.1, 0), R, 0.115), (P(-0.05, 0.0, 0), R, 0.14)
    return m


def blossombird(s):
    """A hummingbird that never came out of the flower, but wears it."""
    m = KModel()
    c = V(lunge(s, 0.24), 0.72 + 0.045 * s.s - 0.5 * s.dead, 0)
    R = rot(pitch=0.34 - 0.55 * max(s.atk, 0), roll=1.1 * s.dead)
    P = frame(c, R)
    m.ellipsoid(P(0.0, 0.0, 0), (0.2, 0.125, 0.12), "a", R=R)
    m.ellipsoid(P(0.05, -0.05, 0), (0.15, 0.085, 0.095), "b", k=0.02, R=R)
    H = c + V(0.21, 0.17 - 0.06 * max(s.atk, 0) - 0.05 * s.dead, 0)
    m.capsule(P(0.13, 0.06, 0), H, 0.085, 0.08, "a", k=0.04)
    m.sphere(H, 0.115, "a", k=0.02)
    for q in range(8):                                   # petals round the neck
        t = q * TAU / 8
        d = unit(R @ V(0.35, 0, 0) + V(0, math.cos(t), math.sin(t)))
        m.ellipsoid(P(0.14, 0.08, 0) + d * 0.12, (0.095, 0.02, 0.06), "c" if q % 2 else "glow", R=basis(d, X))
    m.capsule(H + V(0.09, 0.0, 0), H + V(0.38, -0.06 + 0.03 * s.atk, 0), 0.022, 0.008, "gold")
    fl = [0.8, -0.5, 0.8, -0.5, 0.8, -0.5][s.i % 6] if not s.idle else [0.7, -0.35, 0.55, -0.5][s.i % 4]
    if s.dead:
        fl = -0.6
    for z in (-1, 1):
        m.sphere(H + V(0.06, 0.035, 0.075 * z), 0.034, "eye")
        m.sphere(H + V(0.08, 0.05, 0.083 * z), 0.013, "white")
        rt = P(0.03, 0.09, 0.09 * z)
        for q in range(4):                               # each wing is four petals
            a = -0.62 + 0.42 * q
            d = unit(V(math.sin(a), 0.55 * fl + 0.14 * q * 0.5, 0.95 * z))
            ln = 0.27 - 0.03 * abs(q - 1.5)
            m.ellipsoid(rt + d * ln, (ln, 0.016, 0.095), ("c", "glow", "c", "a")[q], R=basis(d, V(0, 1, 0)))
        m.capsule(P(-0.02, -0.1, 0.045 * z), P(-0.05, -0.18, 0.05 * z), 0.014, 0.008, "gold")
    for q in (-1, 0, 1):                                 # leaves for a tail
        d = unit(R @ V(-1, 0.1 + 0.05 * s.s, 0.42 * q))
        m.ellipsoid(P(-0.17, 0.0, 0) + d * 0.15, (0.17, 0.016, 0.055), "metal", R=basis(d, V(0, 1, 0)))
    for q in range(3):
        m.capsule(H + V(-0.03, 0.09, 0), H + V(-0.05 - 0.05 * q, 0.22 - 0.03 * q, 0.05 * (q - 1)), 0.018, 0.008, "metal")
        m.sphere(H + V(-0.05 - 0.05 * q, 0.23 - 0.03 * q, 0.05 * (q - 1)), 0.024, "gold")
    m.hd, m.bk = (H, R, 0.115), (P(-0.05, 0.05, 0), R, 0.12)
    return m


# ---------------------------------------------------------------- the rest of the family
def sandcastle(s):
    """The Sandcastle Titan: four towers, a gate that bites, and a paper flag."""
    m = KModel()
    x = lunge(s, 0.14)
    bob = 0.03 * abs(s.s) if s.walk else 0.01 * s.s
    R = rot(yaw=0.12 * s.s if s.walk else 0, pitch=0.12 * s.atk, roll=0.05 * s.c if s.walk else 0)
    dn = s.dead
    c = V(x, 0.4 + bob - 0.2 * dn, 0)
    P = frame(c, R)

    def tower(p, r, h, up=R @ Y, cone=True, flag=False):
        m.cyl(p, p + up * h, r * 1.08, "a", r2=r * 0.92)
        t = p + up * h
        m.cyl(t, t + up * 0.05, r * 1.2, "a")
        for q in range(6):
            a = q * TAU / 6
            m.box(t + up * 0.075 + R @ V(math.cos(a), 0, math.sin(a)) * r * 0.98, (r * 0.24, 0.04, r * 0.24), "a", R=R @ rot(yaw=-a), r=0.01)
        if cone:
            m.cyl(t + up * 0.06, t + up * (0.1 + r * 1.9), r * 0.86, "c", r2=0.008)
        if flag:
            e = t + up * (0.28 + r * 1.9)
            m.capsule(t + up * 0.1, e, 0.012, 0.012, "gold")
            m.ellipsoid(e + R @ V(-0.075, -0.035, 0.02 * s.s), (0.085, 0.045, 0.012), "glow", R=R)
    m.box(P(0, 0.0, 0), (0.25, 0.2, 0.3), "a", R=R, r=0.06)
    for q in range(5):                                   # crenellations over the gate
        m.box(P(0.21, 0.235, -0.24 + 0.12 * q), (0.05, 0.045, 0.035), "a", R=R, r=0.012)
        m.box(P(-0.21, 0.235, -0.24 + 0.12 * q), (0.05, 0.045, 0.035), "a", R=R, r=0.012)
    for z in (-1, 1):
        tower(P(0.18, -0.06, 0.3 * z), 0.095, 0.4 - 0.16 * dn)
        tower(P(-0.18, -0.06, 0.28 * z), 0.09, 0.52 - 0.22 * dn)
        m.box(P(0.255, 0.115, 0.115 * z), (0.02, 0.05, 0.032), "eye", R=R, r=0.018)
        m.ellipsoid(P(0.272, 0.115 - 0.015 * s.hurt, 0.115 * z), (0.012, 0.022, 0.02), "glow", R=R)
    tower(P(-0.03, 0.15, 0), 0.13, 0.32 - 0.16 * dn, flag=True)
    gap = 0.07 + 0.05 * max(s.atk, 0)                    # the gate
    m.box(P(0.245, -0.06, 0), (0.03, gap, 0.1), "eye", R=R, r=0.02)
    m.ellipsoid(P(0.245, -0.06 + gap, 0), (0.03, 0.06, 0.1), "eye", R=R)
    for q in range(4):
        m.capsule(P(0.275, 0.03, -0.066 + 0.044 * q), P(0.275, -0.045 - 0.02 * max(-s.atk, 0), -0.066 + 0.044 * q), 0.012, 0.004, "gold")
    for q, (a, b, d) in enumerate(((0.27, -0.13, 0.2), (0.27, 0.0, -0.22), (0.05, -0.1, 0.31), (0.05, -0.1, -0.31))):   # shells pressed in
        m.ellipsoid(P(a, b, d), (0.03, 0.036, 0.036), "b" if q % 2 else "white", R=R)
    lift, hit = max(-s.atk, 0), max(s.atk, 0)
    for z in (-1, 1):
        u = TAU * (s.t + (0.5 if z > 0 else 0))
        st, lf = (0.12 * math.sin(u), 0.09 * max(0, math.cos(u))) if s.walk else (0, 0)
        ft = V(x + st, 0.1 + lf, 0.19 * z)
        m.cyl(ft + V(0, -0.1, 0), ft + V(0, 0.14, 0), 0.15, "a", r2=0.12)          # feet turned out of a bucket
        for q in range(4):
            a = q * TAU / 4 + 0.7
            m.box(ft + V(0.12 * math.cos(a), 0.15, 0.12 * math.sin(a)), (0.03, 0.03, 0.03), "a", r=0.008)
        sh = P(0.0, 0.08, 0.37 * z)
        sw = 0.12 * s.s * z if s.walk else 0
        hn = P(0.17 + sw + 0.24 * hit - 0.08 * lift, -0.16 + 0.68 * lift + 0.08 * hit, (0.5 - 0.14 * hit) * z)
        for q in range(4):                               # arms: sand that agreed to hold on
            f = (q + 0.5) / 4
            m.sphere(sh + (hn - sh) * f + V(0, -0.03 * math.sin(f * 3.1), 0.03 * z), 0.075 + 0.012 * q, "a", k=0.03)
        if z > 0:
            m.cyl(hn + R @ V(0.02, -0.1, 0), hn + R @ V(0.02, 0.1, 0), 0.105, "b", r2=0.14)   # a bucket for a fist
            m.torus(hn + R @ V(0.02, 0.1, 0), 0.14, 0.018, "white", axis=R @ Y)
        else:
            m.sphere(hn, 0.115, "a", k=0.02)
            d = unit(V(0.5 + 0.7 * hit, 0.9 - 0.9 * hit, 0))
            m.capsule(hn - d * 0.1, hn + d * 0.2, 0.024, 0.024, "gold")          # and a spade
            m.ellipsoid(hn + d * 0.32, (0.13, 0.03, 0.085), "b", R=basis(d, V(-d[1], d[0], 0.01)))
    m.hd, m.bk = (P(0, 0.3, 0), R, 0.18), (P(-0.05, 0, 0), R, 0.28)
    return m


def doomspider(s):
    """Four legs, one gun, no conversation."""
    m = KModel()
    x = lunge(s, 0.1, 0.08)
    rec = 0.1 * max(s.atk, 0)
    y = 0.6 + (0.025 * abs(s.s) if s.walk else 0.012 * s.s) - 0.32 * s.dead - 0.06 * max(-s.atk, 0)
    R = rot(pitch=-0.06 * s.atk, roll=0.03 * s.s if s.walk else 0.12 * s.dead)
    c = V(x, y, 0)
    P = frame(c, R)
    m.box(P(0, 0, 0), (0.26, 0.09, 0.22), "a", R=R, r=0.05)
    m.box(P(0.05, -0.09, 0), (0.2, 0.06, 0.16), "b", R=R, r=0.04)
    m.ellipsoid(P(0, 0.12, 0), (0.24, 0.14, 0.2), "a", R=R, k=0.02)
    m.torus(P(0, 0.07, 0), 0.215, 0.022, "gold", axis=R @ Y)
    for fx, z, ph in ((0.2, 1, 0.5), (0.2, -1, 0.0), (-0.2, 1, 0.0), (-0.2, -1, 0.5)):
        u = TAU * (s.t + ph)
        st, lf = (0.12 * math.sin(u), 0.12 * max(0, math.cos(u))) if s.walk else (0, 0)
        hip = P(fx, -0.02, 0.19 * z)
        ft = V(x + fx * 2.1 + st + 0.1 * s.dead * np.sign(fx), 0.05 + lf, 0.5 * z)
        kn = (hip + ft) / 2 + V(0.08 * np.sign(fx), 0.33 - 0.12 * s.dead, 0.1 * z)
        m.sphere(hip, 0.085, "metal")
        m.capsule(hip, kn, 0.055, 0.05, "b")
        m.box((hip + kn) / 2 + V(0, 0.035, 0), (np.linalg.norm(kn - hip) * 0.36, 0.045, 0.06), "a", R=basis(kn - hip), r=0.02)
        m.sphere(kn, 0.065, "metal")
        m.capsule(kn, ft + V(0, 0.05, 0), 0.06, 0.028, "a")
        m.cyl(ft + V(0, 0.04, 0), ft + V(0, -0.045, 0), 0.045, "metal", r2=0.012)
        m.capsule(kn + (ft - kn) * 0.25, kn + (ft - kn) * 0.6, 0.066, 0.05, "glow" if s.atk < 0 else "b")
    G = P(-0.02 - rec, 0.27, 0)                           # the gun, longer than the rest of it
    Q = R @ rot(pitch=-0.05 - 0.12 * max(-s.atk, 0))
    m.cyl(G + Q @ V(-0.24, 0, 0), G + Q @ V(0.16, 0.0, 0), 0.115, "metal")
    m.torus(G + Q @ V(-0.02, 0, 0), 0.12, 0.024, "gold", axis=Q @ X)
    m.cyl(G + Q @ V(0.14, 0, 0), G + Q @ V(0.52, 0.0, 0), 0.066, "a")
    for f in (0.24, 0.34, 0.44):
        m.torus(G + Q @ V(f, 0, 0), 0.075, 0.018, "glow", axis=Q @ X)
    m.cyl(G + Q @ V(0.5, 0, 0), G + Q @ V(0.62, 0.0, 0), 0.09, "metal")
    m.cyl(G + Q @ V(0.6, 0, 0), G + Q @ V(0.63, 0.0, 0), 0.062, "glow")
    if s.atk > 0.9:
        m.sphere(G + Q @ V(0.75, 0, 0), 0.13, "glow")
        for q in range(6):
            t = q * TAU / 6
            m.capsule(G + Q @ V(0.75, 0, 0), G + Q @ V(0.93, 0.2 * math.sin(t), 0.2 * math.cos(t)), 0.05, 0.004, "white")
    m.cyl(G + Q @ V(-0.26, 0, 0), G + Q @ V(-0.24, 0, 0), 0.09, "glow")
    for z in (-1, 1):                                    # three red eyes under the barrel
        m.sphere(P(0.235, 0.13, 0.085 * z), 0.036, "glow")
        m.capsule(P(-0.16, 0.17, 0.13 * z), P(-0.24, 0.48 + 0.01 * s.s, 0.17 * z), 0.016, 0.01, "metal")
        m.sphere(P(-0.24, 0.49, 0.17 * z), 0.028, "glow")
        m.box(P(-0.2, 0.06, 0.17 * z), (0.09, 0.07, 0.06), "b", R=R, r=0.03)
    m.sphere(P(0.26, 0.09, 0), 0.05, "glow")
    m.hd, m.bk = (P(0.1, 0.2, 0), R, 0.16), (P(0, 0.05, 0), R, 0.24)
    return m


def riotwalker(s):
    """Shield first, siren second, questions not at all."""
    m = KModel()
    x = lunge(s, 0.16)
    y = 0.62 + (0.03 * abs(s.s) if s.walk else 0.012 * s.s) - 0.36 * s.dead
    R = rot(pitch=0.1 * s.atk, roll=0.05 * s.s if s.walk else 1.0 * s.dead)
    c = V(x, y, 0)
    P = frame(c, R)
    for z in (-1, 1):                                    # short, wide legs in boots
        u = TAU * (s.t + (0.5 if z > 0 else 0))
        st, lf = (0.15 * math.sin(u), 0.11 * max(0, math.cos(u))) if s.walk else (0, 0)
        ft = V(x + st, 0.07 + lf, 0.16 * z) if not s.dead else P(0.02, -0.5, 0.16 * z)
        kn = (P(0, -0.12, 0.13 * z) + ft) / 2 + V(0.05, 0.02, 0)
        m.capsule(P(0, -0.12, 0.13 * z), kn, 0.075, 0.065, "b")
        m.capsule(kn, ft + V(0, 0.05, 0), 0.075, 0.08, "a")
        m.box(kn + V(0.05, 0, 0), (0.035, 0.06, 0.06), "metal", r=0.02)
        m.box(ft + V(0.035, 0, 0), (0.13, 0.07, 0.09), "b", r=0.03)
    m.box(P(0, 0.1, 0), (0.17, 0.23, 0.24), "a", R=R, r=0.07)
    m.box(P(0.13, 0.16, 0), (0.06, 0.12, 0.19), "metal", R=R, r=0.04, k=0.01)
    for q in range(3):                                   # hazard stripes
        m.box(P(0.185, 0.035, -0.12 + 0.12 * q), (0.015, 0.03, 0.03), "gold", R=R @ rot(roll=0.0, pitch=0), r=0.01)
    m.box(P(0, -0.13, 0), (0.15, 0.05, 0.2), "b", R=R, r=0.03)
    H = P(0.03, 0.42, 0)                                  # head: one visor and a siren
    m.box(H, (0.13, 0.095, 0.135), "a", R=R, r=0.045)
    m.box(H + R @ V(0.095, 0.0, 0), (0.05, 0.042, 0.115), "eye", R=R, r=0.025)
    e = 0.07 * math.sin(TAU * s.t)
    m.ellipsoid(H + R @ V(0.14, 0.0, e), (0.02, 0.028, 0.045), "glow", R=R)
    m.box(H + R @ V(-0.01, 0.11, 0), (0.055, 0.02, 0.12), "b", R=R, r=0.01)
    on = (s.i % 2) if not s.dead else 2
    m.ellipsoid(H + R @ V(-0.01, 0.15, 0.065), (0.05, 0.055, 0.05), "glow" if on == 0 else "c", R=R)
    m.ellipsoid(H + R @ V(-0.01, 0.15, -0.065), (0.05, 0.055, 0.05), "glow" if on == 1 else "c", R=R)
    m.capsule(P(-0.15, 0.3, 0.15), P(-0.2, 0.72, 0.17), 0.012, 0.008, "metal")
    m.sphere(P(-0.2, 0.73, 0.17), 0.024, "gold")
    for z in (-1, 1):
        m.sphere(P(-0.02, 0.26, 0.28 * z), 0.105, "metal")
    lift, hit = max(-s.atk, 0), max(s.atk, 0)
    sw = 0.1 * s.s if s.walk else 0
    el = P(0.12 + 0.05 * hit, 0.12, -0.38)                # shield arm
    sh = P(0.33 + 0.12 * hit - 0.08 * lift, 0.06 + 0.02 * s.c, -0.17 - 0.06 * lift)
    m.capsule(P(-0.02, 0.26, -0.28), el, 0.06, 0.055, "b")
    m.capsule(el, sh, 0.055, 0.05, "a")
    Q = R @ rot(yaw=0.22, pitch=0.08)
    m.box(sh + Q @ V(0.04, 0.0, 0), (0.025, 0.36, 0.22), "metal", R=Q, r=0.03)
    m.box(sh + Q @ V(0.055, 0.17, 0), (0.02, 0.09, 0.15), "glow", R=Q, r=0.02)
    m.box(sh + Q @ V(0.06, -0.06, 0), (0.02, 0.035, 0.2), "gold", R=Q, r=0.01)
    m.box(sh + Q @ V(0.06, -0.2, 0), (0.02, 0.035, 0.2), "gold", R=Q, r=0.01)
    hn = P(0.16 + sw + 0.26 * hit - 0.12 * lift, 0.02 + 0.5 * lift + 0.06 * hit, 0.36 - 0.12 * hit)   # baton arm
    el = (P(-0.02, 0.26, 0.28) + hn) / 2 + R @ V(-0.03, -0.06, 0.06)
    m.capsule(P(-0.02, 0.26, 0.28), el, 0.06, 0.055, "b")
    m.capsule(el, hn, 0.055, 0.06, "a")
    m.sphere(hn, 0.075, "b")
    d = unit(R @ V(0.5 + 1.2 * hit - 0.8 * lift, 0.9 - 0.7 * hit, 0.1))
    m.capsule(hn - d * 0.08, hn + d * 0.4, 0.026, 0.032, "b")
    for f in (0.2, 0.29, 0.38):
        m.torus(hn + d * f, 0.036, 0.016, "glow", axis=d)
    m.hd, m.bk = (H, R, 0.14), (P(-0.05, 0.1, 0), R, 0.22)
    return m


def holosinger(s):
    """The song was recorded two hundred years ago. The projector still likes it."""
    m = KModel()
    x = lunge(s, 0.12)
    dn = s.dead
    fl = 0.03 * s.s
    B = V(x, 0.2 + fl * 0.5 - 0.1 * dn, 0)                # the projector, floating
    m.cyl(B + V(0, -0.05, 0), B + V(0, 0.03, 0), 0.17, "metal", r2=0.21)
    m.torus(B + V(0, 0.02, 0), 0.205, 0.024, "gold")
    m.cyl(B + V(0, 0.02, 0), B + V(0, 0.05, 0), 0.14, "glow")
    m.cyl(B + V(0, -0.1, 0), B + V(0, -0.05, 0), 0.07, "metal", r2=0.12)
    m.sphere(B + V(0, -0.11, 0), 0.05, "glow")
    for q in range(3):
        t = q * TAU / 3 + 0.5
        m.capsule(B + V(0.16 * math.cos(t), -0.02, 0.16 * math.sin(t)), B + V(0.27 * math.cos(t), -0.08, 0.27 * math.sin(t)), 0.03, 0.016, "metal")
    if dn > 0.7:                                          # switched off: only the speaker and a flicker remain
        m.capsule(B + V(0, 0.05, 0), B + V(0, 0.16, 0), 0.05, 0.01, "a")
        m.hd, m.bk = (B + V(0, 0.2, 0), np.eye(3), 0.1), (B, np.eye(3), 0.15)
        return m
    R = rot(yaw=0.16 * s.s, pitch=0.12 * s.atk + 0.1 * s.hurt)
    c = B + V(0.02, 0.38 + fl, 0)
    P = frame(c, R)
    pr = None
    for q in range(9):                                   # her tail winds down into the lens
        f = q / 8
        a = TAU * s.t + f * 4.2
        w = 0.1 * math.sin(f * 3.1)
        p = c + V(w * math.cos(a), -0.05 - 0.27 * f, w * math.sin(a))
        r = 0.095 * (1 - f) + 0.028
        if pr is not None:
            m.capsule(pr[0], p, pr[1], r, "b" if q % 2 else "a", k=0.02)
        pr = (p, r)
    m.ellipsoid(P(0, 0.06, 0), (0.085, 0.13, 0.1), "a", k=0.03, R=R)
    m.torus(P(0, -0.03, 0), 0.095, 0.02, "glow", axis=R @ Y)
    for z in (-1, 1):
        m.sphere(P(0.06, 0.1, 0.045 * z), 0.048, "b", k=0.015)
    H = P(0.02, 0.32, 0)
    m.capsule(P(0, 0.17, 0), H, 0.034, 0.034, "a")
    m.ellipsoid(H, (0.115, 0.12, 0.115), "a", R=R)
    m.ellipsoid(H + R @ V(-0.035, 0.035, 0), (0.125, 0.125, 0.135), "b", R=R)
    op = 0.012 + 0.04 * max(s.atk, 0) + 0.012 * abs(s.s)
    m.ellipsoid(H + R @ V(0.112, -0.045, 0), (0.014, op, 0.022), "eye", R=R)
    for z in (-1, 1):
        m.ellipsoid(H + R @ V(0.102, 0.012, 0.047 * z), (0.014, 0.03, 0.02), "eye", R=R)
        for q in range(4):                               # hair and fins that drift
            a = H + R @ V(-0.05, 0.05 - 0.03 * q, 0.1 * z)
            b = a + R @ V(-0.16, 0.02 - 0.11 * q + 0.03 * math.sin(TAU * s.t + q), (0.13 - 0.02 * q) * z)
            m.capsule(a, b, 0.05, 0.03, "b", k=0.02)
            m.capsule(b, b + R @ V(-0.1, -0.05 + 0.04 * math.sin(TAU * s.t + q + 1), 0.05 * z), 0.03, 0.006, "glow", k=0.02)
        m.capsule(H + R @ V(0.0, 0.1, 0.09 * z), H + R @ V(-0.05, 0.27, 0.17 * z), 0.04, 0.006, "glow")
        sh = P(0.0, 0.14, 0.09 * z)
        up = 0.5 + 0.5 * math.sin(TAU * s.t + (0 if z > 0 else 2)) + 0.7 * max(s.atk, 0)
        el = sh + R @ V(0.06, -0.03 + 0.05 * up, 0.13 * z)
        hn = el + R @ V(0.12, 0.03 + 0.12 * up, 0.05 * z)
        m.capsule(sh, el, 0.034, 0.028, "a")
        m.capsule(el, hn, 0.028, 0.03, "a")
        m.ellipsoid(el, (0.06, 0.014, 0.075), "c", R=R)
    for q in range(3 if s.atk > 0 else 2):               # what she sings
        u = (s.t + q / 3) % 1
        m.torus(H + R @ V(0.16 + 0.28 * u, -0.04, 0), 0.05 + 0.1 * u, 0.011, "gold" if q % 2 else "glow", axis=R @ X)
    m.torus(c + V(0, 0.02, 0), 0.3, 0.008, "glow", axis=V(0.15, 1, 0.1))
    m.hd, m.bk = (H, R, 0.12), (P(-0.02, 0.08, 0), R, 0.13)
    return m


def urn(s):
    """An urn with a lid that will not stay on, and a very long argument inside it."""
    m = KModel()
    x = lunge(s, 0.18)
    dn = s.dead
    U = V(x, 0.24 + 0.03 * s.s - 0.1 * dn, 0)
    R = rot(roll=0.1 * s.c + 1.3 * dn, pitch=0.16 * s.atk)
    P = frame(U, R)
    m.ellipsoid(P(0, 0.02, 0), (0.17, 0.16, 0.17), "b", R=R)
    m.cyl(P(0, 0.12, 0), P(0, 0.21, 0), 0.1, "b", r2=0.13)
    m.torus(P(0, 0.21, 0), 0.13, 0.026, "gold", axis=R @ Y)
    m.torus(P(0, 0.05, 0), 0.168, 0.018, "gold", axis=R @ Y)
    m.cyl(P(0, -0.2, 0), P(0, -0.12, 0), 0.12, "gold", r2=0.07)
    for z in (-1, 1):
        m.torus(P(0, 0.06, 0.18 * z), 0.06, 0.02, "gold", axis=R @ X)
        m.box(P(0.165, 0.0, 0.05 * z), (0.012, 0.03, 0.012), "glow", R=R @ rot(roll=0.5 * z), r=0.008)
    m.cyl(P(0, 0.2, 0), P(0, 0.222, 0), 0.105, "glow")
    c = P(0, 0.52 - 0.2 * dn, 0) + V(0.03 * s.s, 0, 0.03 * s.c)
    if dn < 0.7:
        prev = P(0, 0.2, 0)
        for q in range(7):                               # the plume
            f = (q + 1) / 7
            a = TAU * s.t + f * 5
            p = prev + (c - prev) * 0.55 + V(0.03 * math.cos(a), 0, 0.03 * math.sin(a))
            m.sphere(p, 0.07 + 0.1 * f, "a", k=0.05)
            if q % 2:
                m.sphere(p + V(0.1 * math.cos(a), -0.02, 0.1 * math.sin(a)), 0.045, "glow", k=0.01)
            prev = p
        Q = rot(pitch=0.16 * s.atk, yaw=0.12 * s.s)
        H = lambda *o: c + Q @ V(*o)  # noqa: E731
        m.ellipsoid(H(0, 0.1, 0), (0.18, 0.2, 0.2), "a", k=0.05, R=Q)
        for q in range(6):                               # the top of it is still smoking
            t = q * TAU / 6 + TAU * s.t / 6
            m.capsule(H(0.09 * math.cos(t), 0.22, 0.1 * math.sin(t)), H(0.13 * math.cos(t) - 0.08, 0.4 + 0.05 * math.sin(TAU * s.t + q * 2), 0.14 * math.sin(t)), 0.06, 0.01, "a", k=0.03)
        for z in (-1, 1):
            m.capsule(H(0.17, 0.17, 0.12 * z), H(0.185, 0.12, 0.045 * z), 0.03, 0.022, "glow")
            up = 0.35 * max(-s.atk, 0)
            sh = H(0.0, 0.08, 0.17 * z)
            el = H(0.12, 0.0 + up, 0.34 * z)
            hn = H(0.24 + 0.2 * max(s.atk, 0), 0.05 + up + 0.03 * s.s * z, 0.3 * z)
            m.capsule(sh, el, 0.08, 0.06, "a", k=0.04)
            m.capsule(el, hn, 0.06, 0.055, "a", k=0.03)
            for u in (-1, 0, 1):
                m.capsule(hn, hn + Q @ V(0.11, -0.03 + 0.03 * abs(u), 0.05 * u), 0.03, 0.006, "glow")
        jaw = 0.03 + 0.05 * max(s.atk, 0)
        m.ellipsoid(H(0.175, 0.02, 0), (0.03, jaw, 0.075), "glow", R=Q)
        L = H(-0.03, 0.42 + 0.03 * s.c, 0.02)             # the lid, worn as a hat
        m.cyl(L, L + V(0, 0.03, 0), 0.13, "gold")
        m.ellipsoid(L + V(0, 0.03, 0), (0.115, 0.07, 0.115), "b")
        m.sphere(L + V(0, 0.115, 0), 0.032, "gold")
        m.hd, m.bk = (H(0, 0.1, 0), Q, 0.18), (H(-0.05, 0, 0), Q, 0.18)
    else:
        for q in range(8):
            t = q * TAU / 8
            m.ellipsoid(V(x + 0.24 * math.cos(t), 0.03, 0.05 + 0.24 * math.sin(t)), (0.13, 0.045, 0.13), "a", k=0.03)
        m.cyl(V(x + 0.4, 0.02, 0.25), V(x + 0.4, 0.05, 0.25), 0.13, "gold")
        m.hd, m.bk = (U, R, 0.15), (U, R, 0.15)
    return m


NEBULA_ARMS = 3


def galaxy(s):
    """A jelly with weather of its own: a small galaxy turns around the bell."""
    m = KModel()
    pulse = 0.5 + 0.5 * s.s
    c = V(lunge(s, 0.2), 0.86 + 0.06 * s.s - 0.5 * s.dead, 0)
    R = rot(roll=0.08 * s.c + 0.7 * s.dead, pitch=0.12 * s.atk)
    P = frame(c, R)
    r = 0.27 + 0.03 * pulse + 0.04 * max(s.atk, 0)
    m.ellipsoid(P(0, 0, 0), (r, 0.23 - 0.03 * pulse, r), "a", R=R)
    m.ellipsoid(P(0, 0.07, 0), (r * 0.72, 0.18, r * 0.72), "b", R=R, k=0.02)
    for q in range(10):                                  # frilled edge
        t = q * TAU / 10
        m.ellipsoid(P(r * 0.93 * math.cos(t), -0.09, r * 0.93 * math.sin(t)), (0.075, 0.05, 0.075), "c" if q % 2 else "a", k=0.03, R=R)
    for q, (a, h, z) in enumerate(((0.17, 0.12, 0.13), (0.06, 0.23, -0.1), (-0.13, 0.17, 0.12), (0.2, 0.06, -0.13), (-0.02, 0.21, 0.13), (-0.15, 0.14, -0.13))):
        m.sphere(P(a, h, z), 0.019 + 0.011 * ((q + s.i) % 3 == 0), "white")
    G = P(0, -0.08, 0)
    for arm in range(NEBULA_ARMS):                       # the galaxy
        for q in range(7):
            f = (q + 1) / 7
            t = arm * TAU / NEBULA_ARMS + f * 2.6 - TAU * s.t / NEBULA_ARMS
            rr = 0.3 + 0.3 * f
            m.sphere(G + R @ rot(roll=0.22) @ V(rr * math.cos(t), 0, rr * math.sin(t)), 0.062 - 0.045 * f, ("glow", "c", "white", "glow")[q % 4], k=0.012)
    for q in range(6):                                   # long ribbons
        t = q * TAU / 6 + 0.3
        pr = P(0.15 * math.cos(t), -0.1, 0.15 * math.sin(t))
        for u in range(5):
            f = (u + 1) / 5
            w = 0.05 * math.sin(TAU * s.t + u * 1.2 + q)
            nx = P((0.15 + 0.08 * f) * math.cos(t) + w, -0.1 - 0.46 * f, (0.15 + 0.08 * f) * math.sin(t) + w * 0.7)
            m.capsule(pr, nx, 0.028 - 0.018 * f + 0.004, 0.028 - 0.022 * f + 0.003, "b" if q % 2 else "a")
            pr = nx
    for z in (-1, 1):
        m.ellipsoid(P(r * 0.93, 0.0, 0.1 * z), (0.026, 0.05, 0.036), "eye", R=R)
        m.sphere(P(r * 0.93 + 0.024, 0.024, 0.09 * z), 0.015, "white")
    m.capsule(P(r * 0.98, -0.06, -0.025), P(r * 0.98, -0.06, 0.025), 0.011, None, "eye")
    m.sphere(P(-0.1 + 0.3 * math.cos(TAU * s.t), 0.27, 0.3 * math.sin(TAU * s.t)), 0.05, "gold")   # and one moon
    m.hd, m.bk = (P(0, 0.1, 0), R, 0.2), (P(-0.05, 0, 0), R, 0.24)
    return m


def stovedrake(s):
    """Round, wingless and warm: a drake that swallowed the stove."""
    m = KModel()
    x = lunge(s, 0.18)
    c = V(x, 0.42 + (0.03 * abs(s.s) if s.walk else 0.012 * s.s) - 0.14 * s.dead, 0)
    R = rot(pitch=0.42 - 0.3 * s.atk, roll=0.07 * s.s if s.walk else 1.2 * s.dead)
    P = frame(c, R)
    m.ellipsoid(P(0, 0, 0), (0.27, 0.25, 0.25), "a", R=R)
    m.ellipsoid(P(0.1, -0.06, 0), (0.2, 0.2, 0.19), "b", k=0.02, R=R)
    m.torus(P(0.25, -0.05, 0), 0.105, 0.028, "metal", axis=R @ V(1, -0.2, 0))        # the stove door
    m.ellipsoid(P(0.25, -0.05, 0), (0.035, 0.1, 0.1), "glow", R=R)
    for q in (-1, 0, 1):
        m.capsule(P(0.285, 0.035, 0.045 * q), P(0.285, -0.13, 0.045 * q), 0.012, None, "metal")
    H = c + V(0.27 + 0.12 * max(s.atk, 0), 0.4 - 0.08 * s.atk - 0.22 * s.dead, 0)
    m.capsule(P(0.08, 0.18, 0), H, 0.13, 0.11, "a", k=0.06)
    m.ellipsoid(H, (0.16, 0.13, 0.15), "a", k=0.03)
    jaw = 0.02 + 0.12 * max(s.atk, 0)
    m.ellipsoid(H + V(0.14, -0.005 + jaw * 0.3, 0), (0.12, 0.07, 0.11), "a", k=0.03)
    m.ellipsoid(H + V(0.12, -0.075 - jaw * 0.6, 0), (0.12, 0.04, 0.095), "b", k=0.01)
    if s.atk > 0:
        m.ellipsoid(H + V(0.17, -0.04 - jaw * 0.2, 0), (0.07, jaw * 0.5, 0.07), "glow")
    if s.atk > 0.9:
        for q in range(4):
            m.sphere(H + V(0.33 + 0.12 * q, -0.06 - 0.03 * q, 0.03 * (-1) ** q), 0.06 + 0.025 * q, "glow" if q % 2 else "gold", k=0.03)
    for z in (-1, 1):
        m.sphere(H + V(0.08, 0.07, 0.105 * z), 0.045, "white")
        m.sphere(H + V(0.107, 0.075, 0.115 * z), 0.026, "eye")
        m.capsule(H + V(0.03, 0.125, 0.1 * z), H + V(0.13, 0.115, 0.09 * z), 0.03, 0.02, "a")
        m.sphere(H + V(0.235, 0.035, 0.045 * z), 0.018, "eye")
        m.capsule(H + V(-0.06, 0.08, 0.1 * z), H + V(-0.2, 0.17, 0.15 * z), 0.05, 0.04, "gold")
        m.capsule(H + V(-0.2, 0.17, 0.15 * z), H + V(-0.19, 0.3, 0.13 * z), 0.04, 0.006, "gold")
        arm = P(0.16, 0.05, 0.2 * z)
        m.capsule(arm, arm + V(0.12, -0.04 + 0.16 * max(-s.atk, 0), 0.03 * z), 0.05, 0.036, "a", k=0.02)
        m.capsule(P(-0.1, 0.18, 0.12 * z), P(-0.24, 0.3 + 0.03 * s.c, 0.24 * z), 0.05, 0.01, "c", k=0.02)   # what became of the wings
        u = TAU * (s.t + (0.5 if z > 0 else 0))
        st, lf = (0.12 * math.sin(u), 0.09 * max(0, math.cos(u))) if s.walk else (0, 0)
        ft = V(x - 0.02 + st, 0.05 + lf, 0.17 * z) if not s.dead else P(-0.05, -0.33, 0.2 * z)
        m.capsule(P(-0.06, -0.1, 0.14 * z), ft + V(-0.02, 0.06, 0), 0.12, 0.075, "a", k=0.04)
        m.ellipsoid(ft + V(0.05, -0.01, 0), (0.12, 0.045, 0.075), "a", k=0.02)
        for q in (-1, 0, 1):
            m.capsule(ft + V(0.13, -0.02, 0.04 * q), ft + V(0.18, -0.03, 0.05 * q), 0.022, 0.006, "gold")
    m.cyl(P(-0.16, 0.16, 0), P(-0.16, 0.16, 0) + V(-0.05, 0.27, 0), 0.055, "metal")   # its chimney
    top = P(-0.16, 0.16, 0) + V(-0.05, 0.27, 0)
    m.torus(top, 0.06, 0.02, "metal")
    for q in range(3):
        u = (s.t + q / 3) % 1
        m.sphere(top + V(-0.12 * u, 0.05 + 0.24 * u, 0.03 * math.sin(u * 7)), 0.045 + 0.035 * u, "white" if q else "gold", k=0.01)
    p = P(-0.2, -0.08, 0)
    for q in range(5):
        n_ = p + V(-0.13, -0.05 + 0.055 * q, 0.06 * math.sin(TAU * s.t + q))
        m.capsule(p, n_, 0.12 - 0.02 * q, 0.1 - 0.02 * q, "a", k=0.03)
        m.capsule(n_ + V(0, 0.07 - 0.01 * q, 0), n_ + V(-0.04, 0.17 - 0.015 * q, 0), 0.035, 0.005, "c")
        p = n_
    m.cyl(p, p + V(-0.09, 0.1, 0), 0.05, "metal")          # it keeps its own poker
    m.capsule(p + V(-0.06, 0.07, 0), p + V(-0.2, 0.22, 0), 0.022, 0.016, "gold")
    m.capsule(p + V(-0.2, 0.22, 0), p + V(-0.13, 0.27, 0), 0.018, 0.006, "gold")
    m.hd, m.bk = (H, np.eye(3), 0.15), (P(-0.04, 0.06, 0), R, 0.24)
    return m


def deepdrake(s):
    """A drake from under the light: long, blind-looking, with a lamp of its own and fins for wings."""
    m = KModel()
    x = lunge(s, 0.22)
    c = V(x, 0.62 + 0.04 * s.s - 0.42 * s.dead, 0)
    R = rot(roll=0.06 * s.c + 1.0 * s.dead, pitch=0.08 * s.atk)
    P = frame(c, R)
    pts = []                                              # the whole animal is one long wave
    for q in range(15):
        f = q / 14
        w = 0.15 * f * math.sin(TAU * s.t - f * 6.0)
        y = 0.13 * math.sin(f * 4.4 + 0.5) - 0.17 * f
        pts.append((P(0.26 - 0.98 * f, y, w), 0.165 * (1 - f) ** 0.75 + 0.024))
    for q in range(14):
        (a, ra), (b, rb) = pts[q], pts[q + 1]
        m.capsule(a, b, ra, rb, "a", k=0.02)
        if q < 11:
            m.capsule(a - R @ V(0, ra * 0.35, 0), b - R @ V(0, rb * 0.35, 0), ra * 0.8, rb * 0.8, "b", k=0.01)
        if q % 2 == 0:
            m.capsule(a + R @ V(0, ra * 0.8, 0), a + R @ V(-0.08, ra + 0.13 * (1 - q / 18), 0), 0.035, 0.005, "c")
        for z in (-1, 1):
            if q % 2 == 1 and q < 12:
                m.sphere(a + R @ V(0, 0.01, ra * 0.95 * z), 0.024, "glow")
    te = pts[-1][0]
    for z in (-1, 0, 1):
        m.ellipsoid(te + R @ V(-0.1, 0.07 * (1 - abs(z)), 0.09 * z), (0.13, 0.014, 0.05), "c", R=basis(R @ V(-1, 0.5 * (1 - abs(z)), 0.85 * z)))
    H = P(0.38, 0.17 + 0.05 * s.atk, 0)
    jaw = 0.05 + 0.13 * max(s.atk, 0)
    m.ellipsoid(H, (0.17, 0.13, 0.15), "a", k=0.05, R=R)
    m.ellipsoid(H + R @ V(0.12, 0.02, 0), (0.13, 0.065, 0.11), "a", k=0.03, R=R)
    m.ellipsoid(H + R @ V(0.1, -0.05 - jaw * 0.4, 0), (0.12, 0.03 + jaw * 0.5, 0.09), "eye", R=R)
    m.ellipsoid(H + R @ V(0.12, -0.085 - jaw, 0), (0.17, 0.04, 0.115), "a", R=R @ rot(pitch=-0.15 - jaw), k=0.01)
    for z in (-1, 1):
        for q in range(4):                               # teeth too long for the mouth
            m.capsule(H + R @ V(0.08 + 0.05 * q, -0.08 - jaw, 0.085 * z), H + R @ V(0.095 + 0.05 * q, 0.05 - 0.02 * q, 0.1 * z), 0.017, 0.003, "white")
        m.sphere(H + R @ V(0.08, 0.075, 0.1 * z), 0.032, "glow")
        m.capsule(H + R @ V(-0.08, 0.06, 0.1 * z), H + R @ V(-0.28, 0.17, 0.2 * z), 0.045, 0.006, "gold")
        m.capsule(H + R @ V(-0.1, 0.0, 0.12 * z), H + R @ V(-0.26, 0.02, 0.25 * z), 0.04, 0.006, "gold")
        fl = 0.28 * math.sin(TAU * s.t) + 0.35 * max(-s.atk, 0)
        for k0, (q, ln) in enumerate(((3, 0.46), (7, 0.3))):    # two pairs of fins
            a = pts[q][0] + R @ V(0, 0.02, pts[q][1] * 0.8 * z)
            for u in range(4):
                b = a + R @ V(-0.1 - 0.12 * u, 0.1 * (1 - u * 0.4) + fl * ln * (1 if k0 == 0 else -1), (ln - 0.06 * u) * z)
                m.capsule(a, b, 0.024, 0.008, "a")
                m.ellipsoid((a + b) / 2, (np.linalg.norm(b - a) * 0.52, 0.012, 0.07), "c", R=basis(b - a, R @ Y))
    a, b = H + R @ V(0.0, 0.12, 0), H + R @ V(0.16, 0.36 + 0.02 * s.c, 0)
    e = H + R @ V(0.36, 0.26 + 0.03 * s.s, 0.03 * s.s)    # the lamp
    m.capsule(a, b, 0.028, 0.018, "a", k=0.02)
    m.capsule(b, e, 0.018, 0.012, "a")
    m.sphere(e, 0.07, "glow")
    m.sphere(e + R @ V(0.02, 0.02, 0), 0.036, "white", k=0.0)
    m.hd, m.bk = (H, R, 0.15), (P(-0.05, 0.1, 0), R, 0.17)
    return m


def aurora(s):
    """The Aurora Wyrm does not fly over the Reach. It is hung there, like washing, and lets go when it wants to."""
    m = KModel()
    x = lunge(s, 0.22)
    dn = s.dead
    c = V(x, 0.62 + 0.035 * s.s - 0.34 * dn, 0)
    R = rot(pitch=0.08 * s.atk, roll=0.5 * dn)
    P = frame(c, R)
    pts, n = [], 26
    for q in range(n):                                   # an S of a body, in three dimensions
        f = q / (n - 1)
        ph = TAU * s.t * 0.999
        px = 0.3 - 0.92 * f + 0.1 * math.sin(f * 9)
        py = (0.36 * math.cos(f * 6.6) * (1 - 0.3 * f) - 0.02 + 0.04 * math.sin(ph - f * 7)) * (1 - 0.7 * dn)
        pz = 0.3 * math.sin(f * 7.4 + 0.2) * (0.35 + f * 0.75) + 0.05 * math.sin(ph - f * 8)
        pts.append((P(px, py, pz), 0.125 * (1 - f) ** 0.6 + 0.02))
    for q in range(n - 1):
        (a, ra), (b, rb) = pts[q], pts[q + 1]
        d = unit(b - a)
        m.capsule(a, b, ra, rb, "a", k=0.015)
        side = unit(np.cross(d, Y) + 1e-4)
        up = unit(np.cross(side, d))
        m.capsule(a - up * ra * 0.45, b - up * rb * 0.45, ra * 0.72, rb * 0.72, "b", k=0.01)
        if q % 2 == 0:                                   # the aurora itself, a curtain along the spine
            h = (0.3 + 0.07 * math.sin(TAU * s.t + q)) * (1 - q / (n * 1.25)) * (1 - 0.6 * dn)
            top = a + up * (ra + h) + side * 0.05 * math.sin(TAU * s.t + q * 0.8)
            m.ellipsoid((a + up * ra * 0.7 + top) / 2, (h * 0.62, 0.02, 0.075), ("glow", "c", "gold")[(q // 2) % 3] if q % 6 else "c", R=basis(top - a, side))
    H = pts[0][0] + R @ V(0.2 + 0.08 * max(s.atk, 0), 0.02 - 0.06 * s.atk, -0.02)
    m.capsule(pts[0][0], H, 0.125, 0.115, "a", k=0.05)
    m.ellipsoid(H, (0.16, 0.12, 0.13), "a", k=0.03, R=R)
    jaw = 0.02 + 0.12 * max(s.atk, 0)
    m.box(H + R @ V(0.17, 0.0, 0), (0.13, 0.045, 0.075), "a", R=R, r=0.04, k=0.04)
    m.ellipsoid(H + R @ V(0.28, 0.025, 0), (0.045, 0.04, 0.07), "a", R=R, k=0.02)
    m.box(H + R @ V(0.14, -0.07 - jaw * 0.6, 0), (0.12, 0.022, 0.06), "b", R=R @ rot(pitch=-jaw * 2), r=0.02)
    if s.atk > 0.9:
        for q in range(5):
            m.sphere(H + R @ V(0.36 + 0.1 * q, -0.05 - 0.03 * q, 0.03 * (-1) ** q), 0.045 + 0.02 * q, ("glow", "c", "white")[q % 3], k=0.03)
    for z in (-1, 1):
        for q in range(3):
            m.capsule(H + R @ V(0.13 + 0.06 * q, -0.035, 0.06 * z), H + R @ V(0.135 + 0.06 * q, -0.085, 0.062 * z), 0.014, 0.003, "white")
        m.ellipsoid(H + R @ V(0.1, 0.055, 0.095 * z), (0.036, 0.026, 0.024), "glow", R=R)
        m.capsule(H + R @ V(0.03, 0.09, 0.1 * z), H + R @ V(0.15, 0.085, 0.08 * z), 0.026, 0.012, "b")
        a = H + R @ V(-0.04, 0.09, 0.06 * z)              # antlers of ice
        b = a + R @ V(-0.17, 0.2, 0.08 * z)
        e = b + R @ V(-0.05, 0.19, 0.02 * z)
        m.capsule(a, b, 0.032, 0.025, "gold")
        m.capsule(b, e, 0.025, 0.006, "gold")
        m.capsule(b, b + R @ V(0.09, 0.13, 0.05 * z), 0.02, 0.005, "gold")
        m.capsule((a + b) / 2, (a + b) / 2 + R @ V(0.07, 0.12, 0.06 * z), 0.02, 0.005, "gold")
        pr = H + R @ V(0.28, 0.0, 0.06 * z)               # whiskers
        for q in range(5):
            nx = pr + R @ V(-0.02 - 0.05 * q * 0.5, 0.05 - 0.05 * q + 0.03 * math.sin(TAU * s.t + q), 0.06 * z)
            m.capsule(pr, nx, 0.014, 0.01, "glow")
            pr = nx
        for q in range(4):                               # mane
            a = H + R @ V(-0.08 - 0.03 * q, 0.06 - 0.05 * q, 0.09 * z)
            m.capsule(a, a + R @ V(-0.2, 0.05 - 0.03 * q + 0.03 * math.sin(TAU * s.t + q), 0.12 * z), 0.05, 0.008, "c" if q % 2 else "white", k=0.02)
        for q in (5, 15):                                # four small feet it has no use for
            a = pts[q][0]
            h = a + R @ V(0.1, -0.17, 0.12 * z)
            m.capsule(a, h, 0.045, 0.03, "a", k=0.02)
            for u in (-1, 0, 1):
                m.capsule(h, h + R @ V(0.07, -0.03, 0.035 * u), 0.017, 0.005, "gold")
    te = pts[-1][0]
    for q in range(5):
        m.capsule(te, te + R @ V(-0.2 + 0.03 * abs(q - 2), 0.09 * (q - 2) + 0.03 * math.sin(TAU * s.t + q), 0.03 * (q - 2)), 0.04, 0.006, "c" if q % 2 else "glow", k=0.02)
    m.hd, m.bk = (H, R, 0.14), (pts[4][0], R, 0.14)
    return m


def riftworm(s):
    """Half of it is here. The other half has not arrived yet."""
    m = KModel()
    x = lunge(s, 0.24)
    dn = s.dead
    c = V(x, 0.08, 0)
    m.torus(V(x - 0.18, 0.04, 0), 0.23, 0.045, "glow")                            # the hole it comes out of
    m.cyl(V(x - 0.18, 0.0, 0), V(x - 0.18, 0.035, 0), 0.22, "eye")
    for q in range(8):
        t = q * TAU / 8 + TAU * s.t / 8
        m.capsule(V(x - 0.18 + 0.25 * math.cos(t), 0.04, 0.25 * math.sin(t)), V(x - 0.18 + 0.37 * math.cos(t + 0.35), 0.03, 0.37 * math.sin(t + 0.35)), 0.03, 0.005, "c")
    top = 0.62 + 0.04 * s.s - 0.42 * dn + 0.12 * max(-s.atk, 0) - 0.2 * max(s.atk, 0)
    seg = []
    for q in range(6):                                   # rings with nothing between them
        f = q / 5
        px = -0.18 + 0.42 * f * f + 0.12 * max(s.atk, 0) * f
        py = 0.04 + (top) * math.sin(f * 1.75) / math.sin(1.75) * (1.0 if f < 0.95 else 0.97)
        pz = 0.05 * math.sin(TAU * s.t + q) * f
        seg.append(c + V(px, py, pz))
    for q in range(5):
        d = unit(seg[min(q + 1, 5)] - seg[max(q - 1, 0)])
        r = 0.15 + 0.012 * q
        m.cyl(seg[q] - d * 0.045, seg[q] + d * 0.045, r, "a", r2=r * 0.93)
        m.torus(seg[q] + d * 0.05, r * 0.93, 0.024, "b" if q % 2 else "gold", axis=d)
        m.sphere(seg[q] + d * 0.1, r * 0.6, "glow")
        for u in range(5):
            t = u * TAU / 5 + q * 0.6
            sd = unit(np.cross(d, V(0, 0, 1)) + 1e-4)
            o = sd * math.cos(t) + V(0, 0, 1) * math.sin(t)
            m.capsule(seg[q] + o * r * 0.9, seg[q] + o * (r + 0.09) - d * 0.06, 0.03, 0.005, "c")
    d = unit(V(1, -0.18 - 0.2 * s.atk + 0.2 * max(-s.atk, 0), 0))
    H = seg[5]
    op = 0.02 + 0.09 * max(s.atk, 0) + 0.012 * s.c
    sd = unit(np.cross(d, V(0, 0, 1)))
    m.ellipsoid(H, (0.17, 0.19, 0.19), "a", R=basis(d, sd))
    m.ellipsoid(H + d * 0.11, (0.09, 0.125 + op * 0.5, 0.125 + op * 0.5), "eye", R=basis(d, sd))
    m.sphere(H + d * 0.13, 0.055, "glow")
    for q in range(5):                                   # a mouth in five parts
        t = q * TAU / 5 + TAU / 4
        o = sd * math.cos(t) + V(0, 0, 1) * math.sin(t)
        a = H + d * 0.08 + o * 0.145
        b = a + d * 0.19 + o * (op * 1.4 - 0.05)
        m.capsule(a, b, 0.07, 0.024, "a", k=0.02)
        m.capsule(b, b + d * 0.05 - o * 0.05, 0.02, 0.003, "white")
        m.capsule(a + d * 0.06 - o * 0.05, a + d * 0.09 - o * 0.1, 0.02, 0.003, "white")
        m.sphere(H - d * 0.03 + o * 0.185, 0.032, "glow")
    m.hd, m.bk = (H, basis(d, sd), 0.18), (seg[2], np.eye(3), 0.16)
    return m


def roachunit(s):
    """Unit nine of nine thousand. It has the number painted on, as if that helped."""
    m = KModel()
    x = lunge(s, 0.24)
    c = V(x, 0.2 + (0.015 * abs(s.s) if s.walk else 0.008 * s.s), 0)
    R = rot(yaw=0.08 * s.s if s.walk else 0, pitch=0.1 * s.atk + 0.04, roll=3.0 * s.dead)
    P = frame(c, R)
    m.ellipsoid(P(-0.06, 0, 0), (0.36, 0.1, 0.2), "b", R=R)
    op = 0.3 * max(s.atk, 0) + 0.05
    for z in (-1, 1):                                    # wing cases, a little open
        Q = R @ rot(yaw=-op * 0.5 * z, roll=-0.14 * z - op * 0.4 * z)
        m.ellipsoid(P(-0.1, 0.06 + 0.05 * op, 0.09 * z), (0.33, 0.075, 0.125), "a", R=Q)
        for q in range(3):
            m.box(P(-0.02 - 0.12 * q, 0.13 + 0.05 * op - 0.012 * q, 0.105 * z), (0.045, 0.012, 0.045), "metal", R=Q, r=0.01)
        m.sphere(P(-0.36, 0.05, 0.09 * z), 0.04, "glow")
    m.capsule(P(0.12, 0.125, 0), P(-0.38, 0.1, 0), 0.014, 0.01, "gold")
    m.ellipsoid(P(0.2, 0.05, 0), (0.14, 0.085, 0.18), "a", R=R)                   # neck shield with its number
    m.torus(P(0.215, 0.12, 0.022), 0.03, 0.01, "white", axis=R @ Y)
    m.capsule(P(0.185, 0.125, 0.022), P(0.17, 0.12, -0.03), 0.01, 0.01, "white")
    H = P(0.35, 0.0, 0)
    m.ellipsoid(H, (0.1, 0.075, 0.115), "metal", R=R)
    for z in (-1, 1):
        m.sphere(H + R @ V(0.045, 0.03, 0.08 * z), 0.04, "glow")
        m.capsule(H + R @ V(0.07, -0.04, 0.045 * z), H + R @ V(0.15, -0.07, 0.015 * z + 0.03 * z * op), 0.022, 0.008, "gold")
        pr = H + R @ V(0.06, 0.05, 0.04 * z)              # antennae longer than the rest
        for q in range(6):
            nx = pr + R @ V(0.075 - 0.028 * q, 0.075 - 0.012 * q + 0.02 * math.sin(TAU * s.t + q), 0.05 * z)
            m.capsule(pr, nx, 0.013, 0.011, "b")
            pr = nx
        m.sphere(pr, 0.022, "glow")
        for q in range(3):
            u = TAU * (s.t * 1 + (0.5 if (q + (z > 0)) % 2 else 0))
            st, lf = (0.09 * math.sin(u), 0.07 * max(0, math.cos(u))) if s.walk else (0, 0)
            fx = 0.2 - 0.17 * q
            hip = P(fx, -0.02, 0.15 * z)
            if s.dead:
                w = 0.06 * (1 - s.dead)
                kn, ft = P(fx, -0.17, 0.27 * z), P(fx + 0.04 + w, -0.27, 0.12 * z)
            else:
                ft = V(x + fx + (0.16 - 0.16 * q) + st, 0.03 + lf, 0.43 * z)
                kn = (hip + ft) / 2 + V(0, 0.13, 0.02 * z)
            m.capsule(hip, kn, 0.036, 0.028, "metal")
            m.capsule(kn, ft, 0.026, 0.012, "b")
    m.box(P(-0.16, 0.16 + 0.05 * op, 0), (0.05, 0.035, 0.05), "metal", R=R, r=0.015)
    m.sphere(P(-0.16, 0.21 + 0.05 * op, 0), 0.034, "glow")
    m.hd, m.bk = (H, R, 0.1), (P(-0.1, 0.05, 0), R, 0.2)
    return m


# ---------------------------------------------------------------- and the second cousins
def dunemaw(s):
    """Sandmaw. Three arches of it are above ground; nobody has counted the ones below."""
    m = KModel()
    dn, hit, lift = s.dead, max(s.atk, 0), max(-s.atk, 0)
    x = 0.12 * hit - 0.05 * s.hurt
    for cx, cz, r in ((-0.62, 0.16, 0.2), (-0.36, -0.12, 0.2), (0.0, 0.02, 0.27)):   # where it breaks the surface
        for q in range(7):
            t = q * TAU / 7 + cx * 5
            m.ellipsoid(V(cx + r * math.cos(t), 0.015, cz + r * math.sin(t)), (0.12, 0.05, 0.1), "c", k=0.04)
    pts = []
    for q in range(9):                                   # the tail arch
        f = q / 8
        pts.append((V(-0.78 + 0.46 * f, (0.05 + 0.24 * math.sin(math.pi * f)) * (1 - 0.4 * dn) - 0.06, 0.2 - 0.32 * f + 0.02 * math.sin(TAU * s.t + f * 5)), 0.075 + 0.045 * f))
    for q in range(8):
        (a, ra), (b, rb) = pts[q], pts[q + 1]
        m.capsule(a, b, ra, rb, "a" if q % 2 else "b", k=0.015)
        m.capsule(a + V(0, ra * 0.7, 0), a + V(-0.04, ra + 0.1, 0), 0.035, 0.005, "gold")
    top = 0.72 - 0.42 * dn + 0.1 * lift - 0.2 * hit + 0.025 * s.s
    seg = []
    for q in range(8):                                   # the neck, as thick as a doorway
        f = q / 7
        seg.append((V(x - 0.06 + 0.3 * f * f + 0.22 * hit * f, -0.05 + top * math.sin(f * 1.7), 0.03 * math.sin(TAU * s.t + f * 4) * f), 0.2 + 0.03 * math.sin(f * 3.1)))
    for q in range(7):
        (a, ra), (b, rb) = seg[q], seg[q + 1]
        d = unit(b - a)
        m.capsule(a, b, ra * 0.93, rb * 0.93, "b", k=0.01)
        m.torus((a + b) / 2, ra * 0.86, 0.062, "a", k=0.02, axis=d)
        back = unit(np.cross(V(0, 0, 1), d))
        m.capsule(a + back * ra * 0.9, a + back * (ra + 0.17) - d * 0.05, 0.055, 0.006, "gold")
        for z in (-1, 1):
            m.capsule(a + V(0, 0, z * ra * 0.9), a + V(0, 0, z * (ra + 0.1)) - d * 0.07, 0.04, 0.005, "gold")
    H = seg[-1][0]
    d = unit(V(1, -0.05 - 0.35 * hit + 0.5 * lift - 0.3 * dn, 0))
    F = frame_from(d)
    e = lambda t: F @ V(0, math.cos(t), math.sin(t))  # noqa: E731
    op = 0.35 + 0.65 * hit + 0.1 * s.s * (not dn)
    m.ellipsoid(H + d * 0.03, (0.2, 0.25, 0.25), "a", R=F, k=0.04)
    m.sphere(H + d * 0.05, 0.19, "eye")
    m.torus(H + d * 0.17, 0.2, 0.055, "a", k=0.02, axis=d)
    for ring, (rr, ln, n, dep) in enumerate(((0.18, 0.075, 8, 0.235),)):
        for q in range(n):
            t = q * TAU / n + ring * 0.4
            m.capsule(H + d * dep + e(t) * rr, H + d * (dep + 0.05) + e(t) * (rr - ln), 0.024, 0.003, "white")
    m.sphere(H + d * 0.19, 0.06, "glow")
    for q in range(4):                                   # four jaws, each with its own opinion
        t = q * TAU / 4 + TAU / 8
        a = H + d * 0.12 + e(t) * 0.22
        b = a + d * 0.2 + e(t) * (0.17 * op)
        g = b + d * 0.17 - e(t) * (0.2 - 0.12 * op)
        m.capsule(a, b, 0.09, 0.07, "a", k=0.03)
        m.capsule(b, g, 0.066, 0.012, "gold", k=0.01)
        m.sphere(a + e(t + 0.4) * 0.05 - d * 0.02, 0.036, "glow")
        m.sphere(a + e(t - 0.4) * 0.05 - d * 0.02, 0.03, "glow")
    if hit > 0.5:                                        # sand, everywhere
        for q in range(9):
            t = q * 0.698
            m.ellipsoid(V(x + 0.5 + 0.34 * math.cos(t), 0.06 + 0.08 * (q % 3), 0.34 * math.sin(t)), (0.075, 0.05, 0.06), "c", k=0.03)
    a = seg[3][0] + V(-0.16, 0.05, 0.14)                  # a road sign it once disagreed with
    m.capsule(a, a + V(-0.12, 0.26, 0.09), 0.014, 0.014, "metal")
    m.box(a + V(-0.12, 0.28, 0.09), (0.075, 0.05, 0.012), "white", R=rot(yaw=0.6, roll=0.3), r=0.01)
    m.hd, m.bk = (H, F, 0.2), (seg[3][0], np.eye(3), 0.18)
    return m


def broodtoad(s):
    """Mother Gulp, with the children along. They ride in the pools on her back and wave."""
    m = KModel()
    hop = abs(s.s) * 0.16 if s.walk else 0
    hit = max(s.atk, 0)
    R = rot(pitch=0.2 - 0.16 * s.atk - (0.16 * s.c if s.walk else 0), roll=0.35 * s.dead)
    c = V(0.16 * hit - 0.06 * s.hurt, 0.27 + hop - 0.07 * s.dead, 0)
    P = frame(c, R)
    b = 1 + 0.045 * s.s
    m.ellipsoid(P(-0.07, 0, 0), (0.36, 0.23 * b, 0.33 * b), "a", R=R)
    m.ellipsoid(P(0.12, -0.07, 0), (0.25, 0.17 * b, 0.28 * b), "b", k=0.03, R=R)
    m.ellipsoid(P(0.24, -0.06, 0), (0.13, (0.1 + 0.06 * max(-s.atk, 0)) * b, 0.2 * b), "b", k=0.05, R=R)   # the throat
    m.ellipsoid(P(0.2, 0.12, 0), (0.22, 0.09, 0.28), "a", k=0.04, R=R @ rot(pitch=0.4 * hit))
    m.ellipsoid(P(0.24, 0.03 - 0.06 * hit, 0), (0.18, 0.024 + 0.075 * hit, 0.245), "eye", R=R)
    m.ellipsoid(P(0.235, 0.055, 0), (0.19, 0.02, 0.25), "c", R=R)
    if hit > 0.6:
        m.capsule(P(0.25, 0.02, 0), P(0.6, 0.07, 0.03), 0.062, 0.045, "c")
        m.capsule(P(0.6, 0.07, 0.03), P(0.86, -0.02, 0), 0.045, 0.045, "c")
        m.sphere(P(0.88, -0.03, 0), 0.085, "c")
    for z in (-1, 1):
        m.sphere(P(0.17, 0.25, 0.17 * z), 0.105, "a", k=0.03)
        m.sphere(P(0.225, 0.265, 0.19 * z), 0.078, "glow")
        m.ellipsoid(P(0.29, 0.268, 0.21 * z), (0.022, 0.018, 0.044), "eye", R=R)
        m.ellipsoid(P(0.2, 0.325, 0.18 * z), (0.1, 0.03, 0.09), "a", R=R @ rot(pitch=-0.25, roll=0.2 * z))       # heavy lids
        m.capsule(P(-0.18, -0.03, 0.28 * z), P(-0.02 - hop, -0.19, 0.42 * z), 0.125, 0.065, "a", k=0.03)
        m.ellipsoid(P(0.05 - hop, -0.23, 0.42 * z), (0.15, 0.03, 0.09), "b", R=R)
        m.capsule(P(0.19, -0.07, 0.24 * z), P(0.29, -0.25, 0.3 * z), 0.065, 0.055, "a", k=0.02)
        for q in (-1, 0, 1):
            m.capsule(P(0.29, -0.25, 0.3 * z), P(0.38, -0.26, (0.3 + 0.055 * q) * z), 0.03, 0.022, "b")
            m.capsule(P(0.06 - hop, -0.23, 0.42 * z), P(0.21 - hop, -0.24, (0.42 + 0.075 * q) * z), 0.03, 0.022, "b")
        m.sphere(P(0.32, -0.02, 0.22 * z), 0.02, "gold")
    for q, (dx, dz, r) in enumerate(((-0.1, 0.0, 0.105), (-0.27, 0.13, 0.08), (-0.27, -0.14, 0.085), (-0.08, 0.21, 0.07), (-0.08, -0.215, 0.07))):
        h = 0.235 - 0.42 * dz * dz * 2.4 - 0.6 * max(0, -dx - 0.15)
        p, up = P(dx, h, dz), unit(R @ V(dx * 0.8, 1, dz * 1.5))
        m.torus(p, r, 0.028, "a", k=0.02, axis=up)
        m.cyl(p - up * 0.02, p + up * 0.008, r, "metal")
        jig = 0.03 * math.sin(TAU * s.t + q * 1.9) * (1 - s.dead)
        k = p + up * (0.035 + jig)                        # a child
        m.sphere(k, r * 0.62, "glow", k=0.0)
        fwd = unit(R @ V(1, 0, 0.3 * dz))
        sd = unit(np.cross(up, fwd))
        for z in (-1, 1):
            m.sphere(k + fwd * r * 0.42 + up * r * 0.34 + sd * z * r * 0.3, r * 0.17, "eye")
        m.capsule(k - fwd * r * 0.5, k - fwd * r * 1.05 + up * 0.03 + sd * 0.03 * math.sin(TAU * s.t * 2 + q), r * 0.22, 0.005, "glow")
    C = P(0.1, 0.345, 0)                                  # the crown is a water lily
    for q in range(8):
        t = q * TAU / 8
        o = R @ V(math.cos(t), 0, math.sin(t))
        m.ellipsoid(C + o * 0.055 + R @ V(0, 0.05, 0), (0.085, 0.02, 0.036), "white" if q % 2 else "c", R=basis(R @ V(math.cos(t), 1.3, math.sin(t)), o))
    m.sphere(C + R @ V(0, 0.055, 0), 0.042, "gold")
    m.hd, m.bk = (P(0.14, 0.16, 0), R, 0.22), (P(-0.14, 0.04, 0), R, 0.28)
    return m


def bloommantis(s):
    """All petals and patience."""
    m = KModel()
    lift, hit, dn = max(-s.atk, 0), max(s.atk, 0), s.dead
    x = lunge(s, 0.16)
    sway = 0.03 * s.s
    c = V(x, 0.42 + 0.012 * s.c - 0.26 * dn, sway * 0.5)
    P = frame(c, rot(roll=0.6 * dn, pitch=0.06 * s.atk))
    for q in range(4):                                   # the belly curls up behind like a bud
        a, b = q / 4, (q + 1) / 4
        f = lambda t: P(-0.06 - 0.3 * math.sin(t * 1.9), 0.02 + 0.32 * t * t, sway * t)  # noqa: E731
        m.capsule(f(a), f(b), 0.11 - 0.02 * q, 0.095 - 0.02 * q, "a" if q % 2 else "c", k=0.02)
    for q in range(5):                                   # sepals round the bud
        t = -0.9 + 0.45 * q
        d = unit(V(-0.75, 0.75, math.sin(t) * 1.2))
        m.ellipsoid(P(-0.16, 0.08, 0) + d * 0.2, (0.22, 0.02, 0.09), "c" if q % 2 else "a", R=basis(d, V(1, 0.6, 0)))
    T = P(0.1, 0.36, sway)
    m.capsule(P(-0.05, 0.03, 0), T, 0.075, 0.06, "a", k=0.03)
    H = T + V(0.05, 0.11 - 0.05 * dn, 0)
    m.ellipsoid(H, (0.08, 0.075, 0.115), "a", k=0.02)
    m.cyl(H + V(0.0, 0.05, 0), H + V(-0.02, 0.17, 0), 0.036, "c", r2=0.004)
    for z in (-1, 1):
        m.ellipsoid(H + V(0.035, 0.045, 0.1 * z), (0.045, 0.062, 0.04), "glow", R=rot(roll=-0.4 * z))
        m.sphere(H + V(0.07, 0.05, 0.115 * z), 0.018, "eye")
        m.capsule(H + V(0.05, 0.07, 0.03 * z), H + V(0.17, 0.24 + 0.02 * s.s, 0.11 * z), 0.011, 0.005, "b")
        sh = T + V(0.02, -0.03, 0.07 * z)                 # forelegs, folded as if it were praying for you
        el = T + V(0.18 + 0.12 * hit, -0.1 + 0.26 * lift, 0.16 * z)
        wr = T + V(0.24 + 0.24 * hit, 0.17 + 0.2 * lift - 0.18 * hit, (0.12 - 0.02 * hit) * z)
        tp = T + V(0.36 + 0.36 * hit, -0.04 + 0.4 * lift - 0.2 * hit, (0.1 - 0.05 * hit) * z)
        m.capsule(sh, el, 0.032, 0.03, "a")
        m.ellipsoid((el + wr) / 2, (np.linalg.norm(wr - el) * 0.62, 0.028, 0.075), "c", R=basis(wr - el, V(0.2, 0, z)))
        m.capsule(el, wr, 0.03, 0.026, "a")
        m.capsule(wr, tp, 0.034, 0.005, "b")
        for q in range(3):
            g = el + (wr - el) * (0.3 + 0.25 * q)
            m.capsule(g, g + V(0.05, -0.02, 0), 0.01, 0.002, "b")
        for q, fx in enumerate((0.02, -0.14)):            # each walking leg wears a petal
            u = TAU * (s.t + 0.5 * q + (0.5 if z > 0 else 0))
            st, lf = (0.09 * math.sin(u), 0.08 * max(0, math.cos(u))) if s.walk else (0, 0)
            hip = P(fx, -0.02, 0.06 * z)
            ft = V(x + fx + 0.16 * (1 - 2 * q) + st, 0.015 + lf, (0.36 + 0.06 * q) * z)
            kn = (hip + ft) / 2 + V(0.03 * (1 - 2 * q), 0.17, 0.04 * z)
            m.capsule(hip, kn, 0.024, 0.02, "a")
            d = kn - hip
            m.ellipsoid((hip + kn) / 2 + V(0, -0.03, 0), (np.linalg.norm(d) * 0.5, 0.085, 0.02), "c", R=basis(d, V(0, 1, 0)))
            m.capsule(kn, ft, 0.02, 0.006, "b")
    m.hd, m.bk = (H, np.eye(3), 0.11), (P(-0.2, 0.1, 0), np.eye(3), 0.13)
    return m


def moonmantis(s):
    """Two thin moons on long legs. It only ever cuts what the light has already touched."""
    m = KModel()
    lift, hit, dn = max(-s.atk, 0), max(s.atk, 0), s.dead
    x = lunge(s, 0.2)
    c = V(x, 0.56 + 0.014 * s.s - 0.38 * dn, 0)
    P = frame(c, rot(roll=0.5 * dn))

    def crescent(p, r, th, ax, a0, a1, mat, n=9):
        """A sickle moon in the plane across ax."""
        F = frame_from(ax)
        pr = None
        for q in range(n + 1):
            f = q / n
            t = a0 + (a1 - a0) * f
            pt = p + F @ V(0, math.sin(t), math.cos(t)) * r
            w = th * math.sin(math.pi * (0.04 + 0.92 * f)) + 0.003
            if pr is not None:
                m.capsule(pr[0], pt, pr[1], w, mat)
            pr = (pt, w)
    m.capsule(P(-0.02, 0, 0), P(-0.36, -0.1, 0), 0.075, 0.03, "a")
    for q in range(3):
        m.torus(P(-0.1 - 0.08 * q, -0.025 - 0.025 * q, 0), 0.07 - 0.012 * q, 0.014, "gold", axis=V(1, 0.3, 0))
    T = P(0.12, 0.34, 0)
    m.capsule(P(-0.02, 0.01, 0), T, 0.06, 0.05, "a", k=0.03)
    H = T + V(0.06, 0.1, 0)
    m.ellipsoid(H, (0.07, 0.065, 0.1), "a", k=0.02)
    crescent(P(-0.12, 0.42, 0), 0.31, 0.062, V(1, 0.12, 0), -0.62 * math.pi + math.pi * 1.5 - 1.75, -0.62 * math.pi + math.pi * 1.5 + 2.0, "glow", 14)   # the big moon behind it
    for q, (dy, dz) in enumerate(((0.42, 0.06), (0.6, -0.05), (0.3, -0.1))):
        m.sphere(P(-0.12, dy, dz), 0.016, "white")
    for z in (-1, 1):
        m.ellipsoid(H + V(0.03, 0.035, 0.085 * z), (0.045, 0.05, 0.04), "gold")
        m.sphere(H + V(0.06, 0.04, 0.095 * z), 0.017, "eye")
        m.capsule(H + V(0.02, 0.05, 0.03 * z), H + V(-0.02, 0.26, 0.13 * z), 0.012, 0.005, "b")
        m.sphere(H + V(-0.02, 0.27, 0.13 * z), 0.02, "glow")
        d = unit(V(-0.8, 0.12 + 0.1 * s.s, 0.5 * z))      # gauze wings, folded down
        m.ellipsoid(P(-0.03, 0.12, 0.05 * z) + d * 0.23, (0.25, 0.014, 0.085), "c", R=basis(d, V(0, 1, 0.3 * z)))
        sh = T + V(0.02, -0.02, 0.06 * z)
        el = T + V(0.17 + 0.08 * hit, -0.02 + 0.24 * lift, 0.2 * z)
        wr = T + V(0.24 + 0.24 * hit - 0.06 * lift, 0.12 + 0.34 * lift - 0.18 * hit, (0.22 - 0.1 * hit) * z)
        m.capsule(sh, el, 0.028, 0.024, "a")
        m.capsule(el, wr, 0.026, 0.024, "a")
        t0 = 0.3 + 1.0 * lift - 1.1 * hit                 # and a sickle in each hand
        crescent(wr + V(0.12 * math.cos(t0), 0.12 * math.sin(t0) - 0.05, 0), 0.17, 0.034, V(0.15 * z, 0, 1), t0 - 1.0 + 1.2, t0 + 2.9 - 0.2, "white", 9)
        m.sphere(wr, 0.032, "gold")
        for q, fx in enumerate((0.03, -0.12)):
            u = TAU * (s.t + 0.5 * q + (0.5 if z > 0 else 0))
            st, lf = (0.11 * math.sin(u), 0.1 * max(0, math.cos(u))) if s.walk else (0, 0)
            hip = P(fx, -0.01, 0.05 * z)
            ft = V(x + fx + 0.17 * (1 - 2 * q) + st, 0.01 + lf, (0.32 + 0.05 * q) * z)
            kn = (hip + ft) / 2 + V(0.05 * (1 - 2 * q), 0.27 - 0.1 * dn, 0.06 * z)
            m.capsule(hip, kn, 0.022, 0.018, "a")
            m.sphere(kn, 0.026, "gold")
            m.capsule(kn, ft, 0.018, 0.005, "b")
    m.hd, m.bk = (H, np.eye(3), 0.1), (P(-0.12, 0.1, 0), np.eye(3), 0.13)
    return m


def anvilwalker(s):
    """An anvil that would rather go to the work than wait for it. It brought the hammer."""
    m = KModel()
    lift, hit, dn = max(-s.atk, 0), max(s.atk, 0), s.dead
    x = lunge(s, 0.12)
    y = 0.46 + (0.03 * abs(s.s) if s.walk else 0.01 * s.s) - 0.26 * dn - 0.04 * hit
    R = rot(roll=0.05 * s.s if s.walk else 0.25 * dn, pitch=-0.08 * hit)
    P = frame(V(x, y, 0), R)
    for z in (-1, 1):                                    # two sturdy legs with springs in
        u = TAU * (s.t + (0.5 if z > 0 else 0))
        st, lf = (0.13 * math.sin(u), 0.1 * max(0, math.cos(u))) if s.walk else (0, 0)
        ft = V(x + st, 0.05 + lf, 0.17 * z)
        hp = P(0, -0.1, 0.13 * z)
        m.capsule(hp, ft, 0.03, 0.03, "metal")
        for q in range(4):
            f = (q + 0.5) / 4
            m.torus(hp + (ft - hp) * f, 0.055, 0.016, "gold", axis=ft - hp)
        m.box(ft + V(0.04, -0.01, 0), (0.12, 0.04, 0.075), "b", r=0.025)
        m.box(ft + V(0.13, -0.005, 0), (0.035, 0.035, 0.07), "metal", r=0.02)
    m.box(P(0, -0.1, 0), (0.17, 0.05, 0.2), "a", R=R, r=0.025)                    # foot, waist, face, horn
    m.box(P(0, 0.0, 0), (0.095, 0.09, 0.12), "a", R=R, r=0.03, k=0.05)
    m.box(P(-0.02, 0.14, 0), (0.2, 0.08, 0.17), "a", R=R, r=0.025, k=0.03)
    m.box(P(-0.02, 0.225, 0), (0.2, 0.014, 0.17), "metal", R=R, r=0.01)
    m.capsule(P(0.15, 0.145, 0), P(0.42, 0.185, 0), 0.085, 0.012, "a", k=0.03)
    m.box(P(-0.24, 0.17, 0), (0.06, 0.04, 0.12), "a", R=R, r=0.02)
    for z in (-1, 1):
        m.box(P(0.155, 0.16, 0.115 * z), (0.03, 0.032, 0.036), "eye", R=R, r=0.018)
        m.ellipsoid(P(0.186, 0.158, 0.115 * z), (0.012, 0.018, 0.022), "glow", R=R)
        m.capsule(P(0.18, 0.215, 0.16 * z), P(0.2, 0.19, 0.07 * z), 0.018, 0.015, "metal")
    I = P(-0.03, 0.262, 0.0)                              # something red hot, half finished
    m.box(I, (0.14, 0.022, 0.04), "glow", R=R @ rot(yaw=0.35), r=0.012)
    m.box(I + R @ V(0.02, 0.012, 0.0), (0.05, 0.02, 0.028), "gold", R=R @ rot(yaw=0.35), r=0.01)
    back = P(-0.24, 0.2, 0.0)                             # the trip hammer
    piv = P(-0.26, 0.42, 0)
    m.box((back + piv) / 2, (0.035, 0.15, 0.09), "b", R=R, r=0.015)
    m.sphere(piv, 0.055, "gold")
    beat = (0.55, 0.3, -0.02, 0.35)[s.i % 4] if s.idle else 0.45 + 0.1 * s.s if s.walk else 0.95 * lift - 0.62 * hit + 0.25 if not dn else -0.2
    d = R @ V(math.cos(beat), math.sin(beat), 0)
    n_ = R @ V(-math.sin(beat), math.cos(beat), 0)
    e = piv + d * (0.3 + 0.12 * hit)
    m.capsule(piv - d * 0.08, e, 0.03, 0.03, "b")
    m.box(e - n_ * 0.03, (0.07, 0.125, 0.09), "metal", R=basis(d, n_), r=0.02)
    m.box(e - n_ * 0.15, (0.08, 0.025, 0.1), "gold", R=basis(d, n_), r=0.012)
    if (s.idle and s.i == 2) or hit > 0.9:
        for q in range(7):
            t = q * TAU / 7
            m.capsule(I + V(0.12 * math.cos(t), 0.03, 0.12 * math.sin(t)), I + V(0.27 * math.cos(t), 0.12 + 0.04 * (q % 2), 0.27 * math.sin(t)), 0.014, 0.003, "gold" if q % 2 else "glow")
    for z in (-1, 1):                                    # short arms; one carries the tongs
        sh = P(-0.02, 0.1, 0.18 * z)
        hn = P(0.16 + 0.1 * hit + (0.05 * s.s * z if s.walk else 0), -0.02 + 0.04 * lift, 0.28 * z)
        m.capsule(sh, hn, 0.045, 0.04, "b")
        m.sphere(hn, 0.06, "a")
        if z > 0:
            for u in (-1, 1):
                m.capsule(hn, hn + R @ V(0.12, 0.05, 0.03 * u), 0.014, 0.012, "metal")
                m.capsule(hn + R @ V(0.12, 0.05, 0.03 * u), hn + R @ V(0.22, 0.07, 0.006 * u), 0.012, 0.01, "metal")
    m.hd, m.bk = (P(0, 0.25, 0), R, 0.16), (P(-0.1, 0.1, 0), R, 0.2)
    return m


def oasis(s):
    """The oasis everybody in the Dunes has seen. This is why nobody ever reached it."""
    m = KModel()
    dn = s.dead
    c = V(lunge(s, 0.2), 0.62 + 0.05 * s.s - 0.42 * dn, 0)
    R = rot(roll=0.07 * s.c + 0.5 * dn, pitch=0.14 * s.atk)
    P = frame(c, R)
    pul = 0.02 * s.s
    m.ellipsoid(P(0, 0.0, 0), (0.33 + pul, 0.13, 0.33 + pul), "a", R=R)
    for q in range(9):
        t = q * TAU / 9
        m.ellipsoid(P((0.29 + pul) * math.cos(t), -0.03, (0.29 + pul) * math.sin(t)), (0.085, 0.06, 0.085), "a", k=0.04, R=R)
    m.cyl(P(0.0, 0.11, 0.05), P(0.0, 0.135, 0.05), 0.17, "metal")                  # the water
    m.torus(P(0.0, 0.125, 0.05), 0.17, 0.028, "b", axis=R @ Y)
    m.ellipsoid(P(0.05, 0.137, 0.09), (0.05, 0.006, 0.03), "white", R=R)
    for k0, (dx, dz, h, ln) in enumerate(((-0.14, -0.12, 0.36, 0.12), (-0.02, -0.2, 0.24, -0.06))):   # two palms
        a = P(dx, 0.08, dz)
        pr = a
        for q in range(4):
            f = (q + 1) / 4
            nx = P(dx + ln * f * f, 0.08 + h * f, dz + 0.02 * s.s * f)
            m.capsule(pr, nx, 0.03 - 0.004 * q, 0.027 - 0.004 * q, "b")
            pr = nx
        for q in range(6):
            t = q * TAU / 6 + k0
            md = pr + R @ V(0.1 * math.cos(t), 0.045, 0.1 * math.sin(t))
            e = pr + R @ V(0.2 * math.cos(t), -0.02 + 0.02 * math.sin(TAU * s.t + q), 0.2 * math.sin(t))
            m.capsule(pr, md, 0.018, 0.034, "c")
            m.capsule(md, e, 0.034, 0.005, "c")
        m.sphere(pr + R @ V(0.03, -0.03, 0.02), 0.026, "gold")
        m.sphere(pr + R @ V(-0.02, -0.03, -0.03), 0.024, "gold")
    for z in (-1, 1):
        m.ellipsoid(P(0.315, 0.015, 0.09 * z), (0.026, 0.046, 0.034), "eye", R=R)
        m.sphere(P(0.34, 0.033, 0.083 * z), 0.014, "white")
    op = 0.012 + 0.03 * max(s.atk, 0)
    m.ellipsoid(P(0.335, -0.045, 0), (0.014, op, 0.028), "eye", R=R)
    for q in range(8):                                   # what hangs under a mirage
        t = q * TAU / 8 + 0.2
        pr = P(0.2 * math.cos(t), -0.07, 0.2 * math.sin(t))
        for u in range(4):
            f = (u + 1) / 4
            w = 0.045 * math.sin(TAU * s.t + u * 1.3 + q)
            nx = P(0.2 * math.cos(t) * (1 - 0.25 * f) + w, -0.07 - (0.3 + 0.1 * (q % 2)) * f, 0.2 * math.sin(t) * (1 - 0.25 * f) + w * 0.6)
            m.capsule(pr, nx, 0.034 * (1 - f) + 0.014, 0.034 * (0.8 - 0.75 * f) + 0.006, "glow" if q % 2 else "a")
            pr = nx
    m.hd, m.bk = (P(0, 0.1, 0), R, 0.2), (P(-0.05, 0, 0), R, 0.24)
    return m


def geodespider(s):
    """The Gemweaver wears a split stone and mends the split with thread."""
    m = KModel()
    x = lunge(s, 0.18)
    y = 0.33 + (0.02 * abs(s.s) if s.walk else 0.01 * s.s) - 0.2 * s.dead
    R = rot(roll=0.04 * s.s if s.walk else 2.6 * s.dead, pitch=0.12 * s.atk)
    P = frame(V(x, y, 0), R)
    G = P(-0.2, 0.09, 0)
    m.ellipsoid(G, (0.24, 0.21, 0.22), "b", R=R)                                    # the stone
    for q in range(7):
        t = q * 1.9
        m.ellipsoid(G + R @ V(0.17 * math.cos(t), 0.07 * math.sin(q * 2.0) - 0.04, 0.16 * math.sin(t)), (0.09, 0.08, 0.09), "b", k=0.03, R=R)
    m.ellipsoid(G + R @ V(-0.02, 0.105, 0), (0.17, 0.12, 0.135), "white", R=R)
    m.ellipsoid(G + R @ V(-0.02, 0.15, 0), (0.135, 0.095, 0.1), "eye", R=R)
    for q, (dx, dz, h, r) in enumerate(((0.0, 0.0, 0.27, 0.05), (0.08, 0.03, 0.19, 0.04), (-0.08, 0.04, 0.21, 0.042), (0.02, -0.07, 0.2, 0.04), (-0.07, -0.05, 0.17, 0.036), (0.05, 0.08, 0.15, 0.032), (-0.13, 0.0, 0.14, 0.034))):
        a = G + R @ V(dx - 0.02, 0.1, dz)
        m.cyl(a, a + R @ V(dx * 0.9, h, dz * 1.3), r, "glow" if q % 3 else "c", r2=r * 0.72)
        m.cyl(a + R @ V(dx * 0.9, h, dz * 1.3), a + R @ V(dx * 1.05, h + 0.055, dz * 1.5), r * 0.72, "glow" if q % 3 else "c", r2=0.004)
    m.sphere(P(0.06, 0.03, 0), 0.115, "a")
    H = P(0.19, 0.06, 0)
    m.ellipsoid(H, (0.1, 0.085, 0.105), "a", k=0.03, R=R)
    for z in (-1, 1):
        m.sphere(H + R @ V(0.075, 0.035, 0.04 * z), 0.032, "glow")
        m.sphere(H + R @ V(0.045, 0.06, 0.08 * z), 0.023, "glow")
        m.sphere(H + R @ V(0.085, -0.005, 0.07 * z), 0.017, "glow")
        m.capsule(H + R @ V(0.07, -0.05, 0.035 * z), H + R @ V(0.12, -0.12 - 0.02 * max(s.atk, 0), 0.03 * z), 0.024, 0.005, "white")
        for q in range(4):
            u = TAU * (s.t + (0.5 if (q + (z > 0)) % 2 else 0))
            st, lf = (0.08 * math.sin(u), 0.09 * max(0, math.cos(u))) if s.walk else (0, 0)
            fx = 0.13 - 0.06 * q
            hip = P(fx, 0.02, 0.08 * z)
            if s.dead:
                kn, ft = P(fx * 2.4, 0.12, 0.26 * z), P(fx * 1.8, 0.27, 0.12 * z)
            else:
                rs = 0.3 * max(s.atk, 0) if q == 0 else 0
                ft = V(x + 0.42 - 0.27 * q + st + 0.15 * rs, 0.01 + lf + rs, (0.36 + 0.07 * (1 < q + 1 < 4)) * z)
                kn = (hip + ft) / 2 + V(0, 0.25 - 0.3 * rs, 0.03 * z)
            m.capsule(hip, kn, 0.03, 0.026, "a")
            m.cyl(kn, ft, 0.034, "c", r2=0.004)            # the shins are crystal
            m.sphere(kn, 0.034, "metal")
    m.hd, m.bk = (H, R, 0.1), (G, R, 0.2)
    return m


def emptycloak(s):
    """A cloak, a crown, two gloves, and nobody. Especially nobody."""
    m = KModel()
    dn, hit, lift = s.dead, max(s.atk, 0), max(-s.atk, 0)
    c = V(lunge(s, 0.22), 0.62 + 0.04 * s.s - 0.4 * dn, 0)
    R = rot(yaw=0.08 * s.s, pitch=0.14 * s.atk + 0.05, roll=0.3 * dn)
    P = frame(c, R)
    n = 11
    for q in range(n):                                   # the cloak: open at the front
        t = 0.62 + (TAU - 1.24) * q / (n - 1)
        a = P(0.13 * math.cos(t), 0.2, 0.17 * math.sin(t))
        fl = 0.05 * math.sin(TAU * s.t + q * 1.4)
        b = P(0.23 * math.cos(t) - 0.05, -0.12, 0.26 * math.sin(t))
        e = P(0.27 * math.cos(t) - 0.15 + fl, (-0.42 - 0.1 * (q % 2)) * (1 - 0.6 * dn), 0.3 * math.sin(t) + fl)
        m.capsule(a, b, 0.062, 0.066, "a", k=0.03)
        m.capsule(b, e, 0.066, 0.012, "a", k=0.03)
        if q in (0, n - 1):
            m.capsule(a, b, 0.026, 0.026, "gold")
            m.capsule(b, e, 0.026, 0.01, "gold")
    for q in range(8):                                   # the lining: a hole with stars in
        t = q * TAU / 8 + TAU * s.t / 8
        f = (q % 3 + 1) / 3.6
        m.sphere(P(0.03 + 0.05 * (q % 2), 0.05 - 0.2 * (q / 8), 0) + R @ V(0, 0.08 * math.sin(t), 0.1 * math.cos(t)) * f, 0.013 + 0.006 * (q % 2), "glow" if q % 2 else "white")
    m.ellipsoid(P(-0.05, 0.02, 0), (0.09, 0.22, 0.15), "eye", R=R)
    m.torus(P(0.05, -0.02, 0), 0.085, 0.014, "glow", axis=R @ V(1, 0.1, 0.25 * s.s))
    h = P(0.0, 0.36, 0)                                   # the hood
    m.torus(h + R @ V(0.03, 0, 0), 0.125, 0.052, "a", k=0.03, axis=R @ V(1, 0.15, 0))
    m.ellipsoid(h + R @ V(-0.07, 0.01, 0), (0.12, 0.15, 0.15), "a", k=0.03, R=R)
    m.capsule(h + R @ V(-0.1, 0.1, 0), h + R @ V(-0.26, 0.06 + 0.03 * s.s, 0), 0.09, 0.015, "a", k=0.03)
    m.ellipsoid(h + R @ V(0.03, 0, 0), (0.05, 0.11, 0.11), "eye", R=R)
    for z in (-1, 1):
        m.ellipsoid(h + R @ V(0.085, 0.01, 0.047 * z), (0.012, 0.02 + 0.01 * hit, 0.024), "glow", R=R @ rot(roll=0.4 * z))
        m.sphere(P(0.02, 0.21, 0.19 * z), 0.075, "b", k=0.0)
        m.torus(P(0.02, 0.21, 0.19 * z), 0.075, 0.016, "gold", axis=R @ V(0, 1, 0.5 * z))
        g = P(0.24 + 0.26 * hit - 0.06 * lift, 0.02 + 0.36 * lift + 0.05 * hit + 0.025 * math.sin(TAU * s.t + z), (0.32 - 0.1 * hit) * z)
        m.ellipsoid(g, (0.055, 0.05, 0.05), "b", R=R)                               # gloves
        m.cyl(g - R @ V(0.09, 0, 0), g - R @ V(0.03, 0, 0), 0.068, "b", r2=0.04)
        m.torus(g - R @ V(0.09, 0, 0), 0.066, 0.014, "gold", axis=R @ X)
        for q in range(4):
            a = g + R @ V(0.03, 0.03 - 0.022 * q, 0)
            m.capsule(a, a + R @ V(0.09, 0.015 - 0.02 * q, -0.012 * z), 0.018, 0.006, "b")
    K = h + V(0.0, 0.24 + 0.02 * s.c - 0.08 * dn, 0)       # the crown stays where a head would want it
    m.torus(K, 0.1, 0.02, "gold", axis=R @ V(-0.12, 1, 0))
    for q in range(6):
        t = q * TAU / 6
        o = R @ V(math.cos(t), 0, math.sin(t))
        m.capsule(K + o * 0.1, K + o * 0.125 + R @ V(0, 0.105 if q % 2 else 0.075, 0), 0.022, 0.004, "gold")
        m.sphere(K + o * 0.115, 0.018, "glow")
    m.hd, m.bk = (h, R, 0.14), (P(-0.08, 0.1, 0), R, 0.18)
    return m


def poisonstack(s):
    """Three toadstools in one coat."""
    m = KModel()
    dn = s.dead
    x = lunge(s, 0.14)
    hop = 0.08 * abs(s.s) if s.walk else 0
    W = lambda q: 0.03 * math.sin(TAU * s.t - q * 1.1) * (q + 1) / 2 + 0.1 * s.atk * q * 0.6  # noqa: E731
    base = V(x, 0.02 + hop * 0.6, 0)
    ys, rs = (0.34, 0.65, 0.9), (0.25, 0.19, 0.135)
    squ = 1 - 0.45 * dn
    m.cyl(base, base + V(0, 0.3 * squ, 0), 0.165, "b", r2=0.12)
    for z in (-1, 1):
        u = TAU * (s.t + (0.5 if z > 0 else 0))
        st, lf = (0.09 * math.sin(u), 0.06 * max(0, math.cos(u))) if s.walk else (0, 0)
        m.ellipsoid(V(x + 0.05 + st, 0.035 + lf, 0.1 * z), (0.1, 0.045, 0.065), "b")
    for q in range(3):
        c = base + V(W(q) + 0.12 * q * dn, ys[q] * squ + hop * 0.35 * q, 0.02 * math.sin(TAU * s.t + q * 2) + 0.12 * q * dn)
        r = rs[q]
        R = rot(pitch=-0.12 * s.atk * q, roll=0.07 * math.sin(TAU * s.t + q) + 0.22 * q * dn)
        P = frame(c, R)
        if q < 2:
            m.cyl(P(0, 0.05, 0), P(0, 0.29, 0), r * 0.56, "b", r2=r * 0.44)
        m.ellipsoid(P(0, 0.03, 0), (r, r * 0.52, r), "a", R=R)                       # cap
        m.ellipsoid(P(0, -0.012, 0), (r * 0.88, r * 0.2, r * 0.88), "b", R=R)
        m.torus(P(0, 0.0, 0), r * 0.93, 0.03, "a", k=0.02, axis=R @ Y)
        for u in range(6 - q):
            t = u * TAU / (6 - q) + q
            m.ellipsoid(P(r * 0.66 * math.cos(t), 0.03 + r * 0.36, r * 0.66 * math.sin(t)), (r * 0.17, r * 0.09, r * 0.17), "glow", R=basis(R @ V(math.sin(t), 0, -math.cos(t)), R @ V(math.cos(t), 1.2, math.sin(t))))
        fy = (-0.16, -0.115, -0.095)[q]                 # a face under each hat, in three moods
        fr = (0.145, 0.125, 0.095)[q]
        for z in (-1, 1):
            m.ellipsoid(P(fr, fy + 0.012, fr * 0.36 * z), (0.016, 0.027 - 0.004 * q, 0.02), "eye", R=R)
            if q == 0:
                m.capsule(P(fr + 0.01, fy + 0.065, fr * 0.6 * z), P(fr + 0.02, fy + 0.045, fr * 0.16 * z), 0.013, None, "eye")
        if q == 1:
            m.ellipsoid(P(fr + 0.012, fy - 0.03, 0), (0.012, 0.012 + 0.016 * max(s.atk, 0), 0.016), "eye", R=R)
        else:
            m.capsule(P(fr + 0.01, fy - 0.034, -0.024), P(fr + 0.01, fy - 0.034, 0.024), 0.009, None, "eye")
    for q in range(5):                                   # spores
        u = (s.t + q / 5) % 1
        t = q * 2.4
        m.sphere(base + V((0.2 + 0.18 * u) * math.cos(t), 0.2 + 0.42 * u, (0.2 + 0.18 * u) * math.sin(t)), 0.022 * (1.1 - u), "glow")
    if s.atk > 0.9:
        for q in range(8):
            t = q * TAU / 8
            m.sphere(base + V(0.24 + 0.34 * math.cos(t) * 0.7, 0.26 + 0.05 * (q % 3), 0.36 * math.sin(t)), 0.065, "c", k=0.03)
    T = base + V(W(2), 0.92 * squ, 0)
    m.hd, m.bk = (T, np.eye(3), 0.12), (base + V(0, 0.3, 0), np.eye(3), 0.2)
    return m


def comet(s):
    """It was here last seventy-six years ago, and it has been running ever since."""
    m = KModel()
    hop = abs(s.s) * 0.15 if s.walk else 0.02 * s.s
    x = lunge(s, 0.26)
    R = rot(pitch=(-0.2 * s.s if s.walk else 0) - 0.16 * s.atk, roll=1.4 * s.dead)
    c = V(x, 0.34 + hop - 0.12 * s.dead, 0)
    P = frame(c, R)
    m.ellipsoid(P(-0.02, 0, 0), (0.24, 0.15, 0.14), "a", R=R)                    # built like a hare, not like a bun
    m.ellipsoid(P(-0.16, 0.0, 0), (0.13, 0.145, 0.13), "a", k=0.04, R=R)
    m.ellipsoid(P(0.06, -0.05, 0), (0.16, 0.1, 0.1), "white", k=0.02, R=R)
    H = P(0.27, 0.17, 0)
    m.capsule(P(0.15, 0.06, 0), H, 0.09, 0.09, "a", k=0.04)
    m.ellipsoid(H, (0.13, 0.105, 0.1), "a", k=0.03, R=R)
    m.ellipsoid(H + R @ V(0.085, -0.03, 0), (0.06, 0.05, 0.06), "white", k=0.02, R=R)
    m.sphere(H + R @ V(0.145, -0.01, 0), 0.02, "eye")
    m.sphere(H + R @ V(0.06, 0.1, 0), 0.034, "glow")
    for q in range(4):
        t = q * TAU / 4
        m.capsule(H + R @ V(0.06, 0.1, 0), H + R @ V(0.07, 0.1, 0) + R @ V(0.02, math.sin(t), math.cos(t)) * 0.085, 0.014, 0.003, "gold")
    pr = [P(-0.26, 0.05, 0.0)]                            # the tail of a comet, on the wrong animal
    for q in range(8):
        f = (q + 1) / 8
        nx = P(-0.26 - 0.66 * f, 0.05 + 0.26 * math.sin(f * 2.2), 0.09 * math.sin(TAU * s.t - f * 5) * f)
        m.capsule(pr[-1], nx, 0.105 * (1 - f) + 0.03, 0.105 * (0.88 - f * 0.88) + 0.016, ("glow", "c", "gold")[q % 3], k=0.02)
        pr.append(nx)
    for q in range(4):
        a = pr[1 + 2 * q if q < 3 else 7]
        m.capsule(a, a + R @ V(-0.17, 0.08 * (-1) ** q, 0.13 * (-1) ** (q // 2)), 0.03, 0.004, "c" if q % 2 else "glow")
        m.sphere(a + R @ V(-0.12, 0.13 * (-1) ** q, 0.11 * (-1) ** (q // 2)), 0.018, "white")
    for z in (-1, 1):
        m.ellipsoid(H + R @ V(0.05, 0.02, 0.085 * z), (0.03, 0.036, 0.02), "eye", R=R)
        m.sphere(H + R @ V(0.068, 0.035, 0.098 * z), 0.012, "white")
        a, b, e = H + R @ V(-0.03, 0.08, 0.05 * z), H + R @ V(-0.18, 0.27, 0.09 * z), H + R @ V(-0.42, 0.34 + 0.02 * s.s, 0.12 * z)   # ears laid back by the speed
        m.capsule(a, b, 0.04, 0.05, "a", k=0.02)
        m.capsule(b, e, 0.05, 0.008, "a", k=0.02)
        m.capsule((a + b) / 2 + R @ V(0.015, 0.02, 0.01 * z), b + (e - b) * 0.6 + R @ V(0.01, 0.025, 0), 0.02, 0.012, "glow")
        ru = TAU * s.t
        f1, f2 = (0.17 * math.sin(ru), 0.17 * math.sin(ru + 2.2)) if s.walk else (0.0, 0.0)
        hip, fo = P(-0.17, -0.05, 0.1 * z), P(0.14, -0.07, 0.07 * z)
        if s.dead:
            q1, q2 = P(-0.3, -0.25, 0.1 * z), P(0.24, -0.27, 0.07 * z)
        else:
            q1, q2 = V(x - 0.1 + f1, 0.035 + hop * 0.6, 0.12 * z), V(x + 0.18 + f2, 0.03 + hop * 0.6, 0.08 * z)
        kn = (hip + q1) / 2 + R @ V(0.1, 0.03, 0.02 * z)
        m.capsule(hip, kn, 0.085, 0.05, "a", k=0.03)
        m.capsule(kn, q1 + V(-0.08, 0.02, 0), 0.045, 0.03, "a")
        m.capsule(q1 + V(-0.08, 0.02, 0), q1 + V(0.07, 0, 0), 0.034, 0.03, "white")
        m.capsule(fo, q2, 0.042, 0.027, "a", k=0.02)
        m.ellipsoid(q2 + V(0.02, 0, 0), (0.045, 0.026, 0.03), "white")
    m.hd, m.bk = (H, R, 0.11), (P(-0.12, 0.05, 0), R, 0.15)
    return m


NEW = {
    "cinderhound": sp(coalhound, (20, (0.13, 0.42), 0.035), (35, (0.36, 0.78), 0.19), glow=48, k=1.1),
    "gravehound": sp(bonehound, (150, (0.24, 0.62), 0.06), (90, (0.46, 0.97), 0.035), glow=145, k=1.1, metal=95, mlight=(0.26, 0.8)),
    "mirestalker": sp(mirejaw, (165, (0.22, 0.6), 0.07), (110, (0.42, 0.84), 0.06), (135, (0.3, 0.72), 0.12), glow=85, k=1.2),
    "eclipsehound": sp(eclipse, (290, (0.12, 0.42), 0.06), (20, (0.3, 0.66), 0.18), glow=35, k=1.2),
    "wirecoyote": sp(wiredog, (50, (0.36, 0.86), 0.12), (30, (0.24, 0.6), 0.13), glow=195, k=1.1, metal=250, mlight=(0.3, 0.9)),
    "vulkar": sp(furnaceking, (20, (0.15, 0.46), 0.045), (45, (0.24, 0.6), 0.08), (280, (0.3, 0.68), 0.03), glow=50, k=1.75, metal=250, mlight=(0.24, 0.76)),
    "slaggolem": sp(ladle, (30, (0.2, 0.52), 0.05), (30, DK, 0.05), glow=52, k=1.1, metal=250, mlight=(0.24, 0.78)),
    "prismite": sp(shards, (320, (0.4, 0.94), 0.1), (290, (0.3, 0.72), 0.13), (230, (0.45, 0.93), 0.11), glow=170, k=1.3),
    "bedlam": sp(pillowfort, (320, (0.5, 0.94), 0.09), (290, (0.4, 0.8), 0.1), (220, (0.5, 0.92), 0.08), glow=20, k=1.12),
    "icebat": sp(iciclebat, (230, (0.44, 0.94), 0.09), (260, (0.3, 0.68), 0.07), (215, (0.5, 0.96), 0.07), glow=205, k=1.05),
    "starwing": sp(constellation, (275, (0.2, 0.54), 0.12), (190, (0.46, 0.86), 0.09), (300, (0.3, 0.7), 0.16), glow=200, k=1.15),
    "petalwing": sp(blossombird, (165, (0.38, 0.84), 0.12), (70, (0.55, 0.97), 0.06), (350, (0.52, 0.92), 0.14), glow=20, k=1.15, metal=140, mlight=(0.32, 0.8)),
    "dreamgolem": sp(sandcastle, (80, (0.46, 0.94), 0.075), (20, (0.42, 0.8), 0.15), (230, (0.42, 0.86), 0.11), glow=200, k=1.15),
    "doomwalker": sp(doomspider, (300, (0.2, 0.54), 0.09), (280, (0.14, 0.36), 0.05), glow=340, k=1.15, metal=300, mlight=(0.24, 0.72)),
    "riotunit": sp(riotwalker, (255, (0.26, 0.66), 0.09), (260, (0.14, 0.36), 0.04), (250, (0.24, 0.5), 0.13), glow=20, k=1.2, metal=250, mlight=(0.32, 0.9)),
    "holosiren": sp(holosinger, (195, (0.46, 0.96), 0.11), (330, (0.42, 0.88), 0.17), (215, (0.5, 0.92), 0.1), glow=175, k=1.2, metal=270, mlight=(0.26, 0.76)),
    "ashwraith": sp(urn, (290, (0.18, 0.52), 0.02), (25, (0.26, 0.62), 0.1), glow=48, k=1.1),
    "nebulajelly": sp(galaxy, (300, (0.3, 0.8), 0.16), (270, (0.24, 0.62), 0.14), (340, (0.44, 0.88), 0.16), glow=190, k=1.05),
    "emberdrake": sp(stovedrake, (265, (0.2, 0.56), 0.035), (30, (0.3, 0.68), 0.13), (22, (0.34, 0.74), 0.18), glow=50, k=1.1, metal=40, mlight=(0.3, 0.84)),
    "abyssdrake": sp(deepdrake, (275, (0.16, 0.5), 0.1), (320, (0.32, 0.72), 0.12), (300, (0.28, 0.68), 0.17), glow=180, k=1.45),
    "aurorawyrm": sp(aurora, (215, (0.4, 0.93), 0.09), (290, (0.5, 0.94), 0.07), (165, (0.46, 0.9), 0.16), glow=325, k=1.8),
    "voidworm": sp(riftworm, (285, (0.2, 0.56), 0.11), (320, (0.3, 0.68), 0.15), (340, (0.36, 0.76), 0.17), glow=185, k=1.15),
    "roachnine": sp(roachunit, (35, (0.22, 0.58), 0.1), (30, (0.14, 0.36), 0.04), glow=340, k=1.15, metal=60, mlight=(0.3, 0.84)),
    "sandmaw": sp(dunemaw, (45, (0.26, 0.7), 0.1), (28, (0.2, 0.5), 0.08), (75, (0.46, 0.92), 0.08), glow=75, k=1.95),
    "mothergulp": sp(broodtoad, (300, (0.22, 0.6), 0.12), (90, (0.42, 0.86), 0.08), (355, (0.42, 0.84), 0.14), glow=130, k=2.05, metal=215, mlight=(0.36, 0.86)),
    "orchidmantis": sp(bloommantis, (345, (0.56, 0.97), 0.055), (330, (0.3, 0.66), 0.15), (350, (0.52, 0.93), 0.13), glow=95, k=1.25),
    "lunarmantis": sp(moonmantis, (265, (0.28, 0.76), 0.08), (290, (0.3, 0.66), 0.1), (215, (0.5, 0.94), 0.07), glow=95, k=1.2),
    "forgewalker": sp(anvilwalker, (265, (0.2, 0.6), 0.03), (30, (0.24, 0.56), 0.1), glow=48, k=1.2, metal=250, mlight=(0.36, 0.94)),
    "miragejelly": sp(oasis, (75, (0.48, 0.94), 0.1), (40, (0.3, 0.68), 0.09), (145, (0.34, 0.76), 0.15), glow=20, k=1.3, metal=215, mlight=(0.42, 0.9)),
    "gemspider": sp(geodespider, (290, (0.24, 0.6), 0.09), (260, (0.24, 0.58), 0.025), (200, (0.44, 0.92), 0.13), glow=325, k=1.15, metal=80, mlight=(0.36, 0.88)),
    "voidwraith": sp(emptycloak, (300, (0.16, 0.5), 0.1), (330, (0.28, 0.62), 0.13), glow=335, k=1.2),
    "venomcap": sp(poisonstack, (140, (0.28, 0.72), 0.16), (95, (0.5, 0.94), 0.05), (310, (0.36, 0.72), 0.13), glow=320, k=1.0),
    "comethare": sp(comet, (262, (0.26, 0.7), 0.13), (290, (0.3, 0.7), 0.1), (195, (0.5, 0.94), 0.12), glow=205, k=1.2),
}
M.SPECIES.update(NEW)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*NEW])
