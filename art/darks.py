"""Tenth book of monsters: the ones that come up the street when it gets dark. They are not wicked. They have only never been anywhere with the light on.
`python darks.py [names]` renders, `python darks.py preview out.png sp:smudge:idle:0:2 ...` shows a few frames."""
import sys

import hotel  # noqa: F401  registers everything before it
import monsters as M
from bestiary import *
from folk import one, GREY, STRAW, RUST, INK
from hotel import feet, XA, ZA
from china import Y3


def lit(m, H, R, x, y, z, r=0.04, tall=1.3):
    """Two eyes, and they are the only light it has got."""
    for q in (-1, 1):
        m.ellipsoid(H + R @ V(x, y, z * q), (r * 0.7, r * tall, r), "glow")
        m.sphere(H + R @ V(x + r * 0.6, y - r * 0.2, z * q * 0.96), r * 0.4, "eye")


def wisps(m, P, s, n, rad, y, mat="a", r=0.06, ln=0.2):
    for q in range(n):
        t = TAU * q / n + 0.3
        u = 0.07 * math.sin(TAU * s.t + q * 2.1)
        m.capsule(P(rad * 0.8 * math.cos(t), y, rad * 0.8 * math.sin(t)), P(rad * math.cos(t) - 0.09, y - ln + u, rad * math.sin(t)), r, 0.012, mat, k=0.04)


def smudge(s):
    """Somebody rubbed out a corner of the evening, and this is what came off."""
    m = KModel()
    sq = 0.05 * s.s + 0.1 * max(-s.atk, 0)
    c = V(lunge(s, 0.3), 0.3 + 0.03 * s.s - 0.17 * s.dead, 0)
    R = rot(pitch=-0.25 * s.atk)
    P = frame(c, R)
    m.ellipsoid(P(0, 0, 0), (0.29 + sq, 0.27 - sq - 0.12 * s.dead, 0.29 + sq), "a", R=R)
    wisps(m, P, s, 7, 0.27, -0.08, "a", 0.07, 0.17)
    for q in range(3):
        m.capsule(P(-0.05, 0.2, 0.09 * (q - 1)), P(-0.16 - 0.03 * s.s, 0.42 + 0.04 * math.sin(TAU * s.t + q), 0.14 * (q - 1)), 0.055, 0.01, "a", k=0.05)
    lit(m, c, R, 0.24, 0.05, 0.1, 0.055, 1.5 if not s.dead else 0.3)
    m.capsule(P(0.27, -0.09, -0.05), P(0.27, -0.09, 0.05), 0.02 + 0.02 * max(s.atk, 0), None, "eye")
    m.hd, m.bk = (P(0, 0.12, 0), R, 0.2), (P(-0.14, 0.05, 0), R, 0.22)
    return m


def skitter(s):
    """It was under the bed. Now it is late for something."""
    m = KModel()
    c = V(lunge(s, 0.26), 0.2 + 0.02 * abs(s.s) - 0.08 * s.dead, 0)
    R = rot(pitch=0.12 * s.atk, roll=2.6 * s.dead * 0.4)
    P = frame(c, R)
    m.ellipsoid(P(-0.08, 0.02, 0), (0.24, 0.14, 0.17), "a", R=R)
    m.ellipsoid(P(0.16, 0.03, 0), (0.12, 0.11, 0.12), "b", R=R)
    for z in (-1, 1):
        for q in range(4):
            u = TAU * (s.t * 2 + q * 0.25 + (0.5 if z > 0 else 0))
            a = 0.12 - 0.1 * q
            k = P(a, 0.15 + 0.03 * math.sin(u), 0.27 * z)
            m.capsule(P(a, 0.02, 0.1 * z), k, 0.026, 0.02, "b")
            m.capsule(k, V(k[0] + (0.08 * math.cos(u) if s.walk else 0.02), 0.02 + (0.05 * max(0, math.sin(u)) if s.walk else 0), k[2] + 0.12 * z), 0.02, 0.008, "b")
        m.capsule(P(0.22, 0.1, 0.05 * z), P(0.42, 0.24 + 0.03 * s.s, 0.14 * z), 0.012, 0.006, "b")
    lit(m, P(0.16, 0.05, 0), R, 0.1, 0.02, 0.055, 0.036, 1.1)
    for q in range(3):
        m.ellipsoid(P(-0.02 - 0.09 * q, 0.14 - 0.01 * q, 0), (0.03, 0.03, 0.1 - 0.015 * q), "c", R=R)
    m.hd, m.bk = (P(0.16, 0.08, 0), R, 0.12), (P(-0.12, 0.12, 0), R, 0.18)
    return m


def hushling(s):
    """It goes Shh. It is not rude. It has a headache, and it is as old as the night."""
    m = KModel()
    y = 0.62 + 0.05 * s.s - 0.34 * s.dead
    c = V(lunge(s, 0.18), y, 0)
    R = rot(pitch=-0.12 * s.atk, roll=0.06 * s.s)
    P = frame(c, R)
    m.cyl(P(0, 0.12, 0), P(-0.04, -0.4, 0), 0.16, "a", r2=0.3, k=0.05)
    wisps(m, P, s, 8, 0.3, -0.32, "a", 0.075, 0.2)
    m.ellipsoid(P(0, 0.26, 0), (0.2, 0.22, 0.2), "a", R=R)
    m.ellipsoid(P(0.1, 0.24, 0), (0.13, 0.17, 0.14), "b", R=R)
    m.capsule(P(-0.08, 0.42, 0), P(-0.3, 0.5 + 0.05 * s.s, 0), 0.12, 0.02, "a", k=0.06)
    for q in (-1, 1):
        m.capsule(P(0.22, 0.29, 0.03 * q), P(0.21, 0.27, 0.1 * q), 0.016, None, "glow")
    m.capsule(P(0.02, 0.05, -0.17), P(0.24, 0.02, -0.12), 0.05, 0.036, "a")
    m.capsule(P(0.24, 0.02, -0.12), P(0.27, 0.12 + 0.02 * s.s, -0.01), 0.036, 0.026, "c")
    m.capsule(P(0.27, 0.12, -0.01), P(0.265, 0.24, 0), 0.02, 0.014, "c")
    m.capsule(P(0.02, 0.05, 0.17), P(0.14 + 0.2 * max(s.atk, 0), -0.12 + 0.3 * max(s.atk, 0), 0.24), 0.05, 0.034, "a")
    m.hd, m.bk = (P(0, 0.32, 0), R, 0.17), (P(-0.14, 0.0, 0), R, 0.24)
    return m


def brolly(s):
    """Rain or shine, and it has never seen shine. Whatever falls on it runs off."""
    m = KModel()
    c = V(lunge(s, 0.2), 0.46 + 0.025 * s.s - 0.2 * s.dead, 0)
    R = rot(roll=0.05 * s.s + 0.9 * s.dead, pitch=-0.16 * s.atk)
    P = frame(c, R)
    m.ellipsoid(P(0, -0.12, 0), (0.17, 0.24, 0.17), "a", R=R)
    lit(m, P(0, 0, 0), R, 0.15, 0.0, 0.07, 0.04)
    m.capsule(P(0, 0.05, 0.14), P(0.1, 0.24, 0.1), 0.04, 0.03, "a")
    m.capsule(P(0.1, 0.05, 0.1), P(0.02, 0.7, 0.03), 0.024, None, "metal")
    top = P(0.02, 0.62, 0.03)
    for q in range(8):
        t0, t1 = TAU * q / 8, TAU * (q + 1) / 8
        e = top + R @ V(0.5 * math.cos(t0), -0.2, 0.5 * math.sin(t0))
        md = top + R @ V(0.3 * math.cos((t0 + t1) / 2), -0.055, 0.3 * math.sin((t0 + t1) / 2))
        m.ellipsoid(md, (0.24, 0.045, 0.2), "b" if q % 2 else "c", R=R @ rot(yaw=-(t0 + t1) / 2) @ rot(pitch=-0.42), k=0.02)
        m.capsule(top, e, 0.014, 0.01, "metal")
        m.sphere(e, 0.022, "metal")
    m.capsule(top, top + R @ V(0, 0.17, 0), 0.03, 0.01, "metal")
    feet(m, s, P, ((0.02, -0.3, 0.09), (0.02, -0.3, -0.09)), "b", 0.036)
    m.hd, m.bk = (P(0, 0.05, 0), R, 0.14), (P(-0.12, -0.1, 0), R, 0.2)
    return m


def snuffer(s):
    """A brass thimble on a very long arm. It says that it is only being careful."""
    m = KModel()
    c = V(lunge(s, 0.1), 0.6 + 0.02 * s.s - 0.3 * s.dead, 0)
    R = rot(roll=0.07 * s.s + 0.8 * s.dead)
    P = frame(c, R)
    m.capsule(P(-0.04, -0.3, 0), P(0, 0.2, 0), 0.17, 0.1, "a", k=0.03)
    m.ellipsoid(P(0.03, 0.34, 0), (0.12, 0.15, 0.12), "a", R=R)
    m.cyl(P(0, 0.42, 0), P(-0.02, 0.72, 0), 0.13, "b", r2=0.09)
    m.torus(P(0, 0.44, 0), 0.14, 0.03, "b", axis=R @ Y3)
    lit(m, P(0.03, 0.34, 0), R, 0.1, 0.0, 0.05, 0.03)
    k = P(0.2, 0.2 + 0.24 * max(-s.atk, 0), -0.24)
    e = P(0.46 + 0.16 * max(s.atk, 0), 0.4 - 0.56 * max(s.atk, 0) + 0.24 * max(-s.atk, 0) + 0.03 * s.s, -0.16)
    m.capsule(P(0.02, 0.14, -0.11), k, 0.045, 0.034, "a")
    m.capsule(k, e, 0.026, 0.022, "metal")
    m.cyl(e + V(0, 0.03, 0), e + V(0.02, -0.17, 0), 0.05, "metal", r2=0.15)
    m.torus(e + V(0.02, -0.17, 0), 0.15, 0.02, "metal", axis=Y3)
    m.capsule(P(0.02, 0.14, 0.11), P(0.12, -0.12, 0.2), 0.045, 0.03, "a")
    m.capsule(P(-0.08, 0.1, 0.12), P(-0.16, -0.36, 0.14), 0.05, 0.09, "c", k=0.03)
    feet(m, s, P, ((0.0, -0.36, 0.08), (0.0, -0.36, -0.08)), "b", 0.034)
    m.hd, m.bk = (P(0.02, 0.4, 0), R, 0.15), (P(-0.12, 0, 0), R, 0.22)
    return m


def drapes(s):
    """Curtains, drawn. There is somebody behind them. There is always somebody behind them."""
    m = KModel()
    c = V(lunge(s, 0.16), 0.62 - 0.25 * s.dead, 0)
    R = rot(pitch=-0.14 * s.atk + 0.4 * s.dead, roll=0.04 * s.s)
    P = frame(c, R)
    m.capsule(P(0, 0.62, -0.62), P(0, 0.62, 0.62), 0.04, None, "metal")
    for q in (-1, 1):
        m.sphere(P(0, 0.62, 0.66 * q), 0.075, "metal")
    for q in range(10):
        z = -0.54 + 0.12 * q
        op = 0.1 * max(s.atk, 0) * (1 if z > 0 else -1)
        u = 0.05 * math.sin(TAU * s.t + q * 0.9)
        m.capsule(P(0.03 * (q % 2), 0.6, z), P(0.05 * (q % 2) + u, -0.5, z * 1.1 + op), 0.07, 0.095, "a" if q % 2 else "b", k=0.03)
        m.torus(P(0, 0.62, z), 0.055, 0.014, "metal", axis=ZA)
    for q in range(9):
        m.sphere(P(0.06, 0.47 - 0.05 * math.sin(math.pi * (q % 3) / 2), -0.52 + 0.13 * q), 0.07, "c")
    m.ellipsoid(P(0.05, 0.08, 0), (0.09, 0.2, 0.12 + 0.05 * max(s.atk, 0)), "eye", R=R)
    lit(m, P(0.05, 0.14, 0), R, 0.09, 0.0, 0.055, 0.04)
    for z in (-1, 1):
        for q in range(3):
            m.capsule(P(0.12, 0.0 + 0.045 * q, 0.13 * z), P(0.14, 0.0 + 0.05 * q, 0.06 * z), 0.018, None, "c")
    m.hd, m.bk = (P(0, 0.5, 0), R, 0.2), (P(-0.12, 0.1, 0), R, 0.3)
    return m


def yawner(s):
    """Large, soft, and extremely contagious."""
    m = KModel()
    b = 1 + 0.05 * s.s
    c = V(lunge(s, 0.16), 0.5 + 0.02 * s.s - 0.2 * s.dead, 0)
    R = rot(roll=0.07 * s.s if s.walk else 0, pitch=-0.1 * s.atk)
    P = frame(c, R)
    m.ellipsoid(P(-0.06, -0.06, 0), (0.42 * b, 0.42 - 0.12 * s.dead, 0.44 * b), "a", R=R)
    m.ellipsoid(P(0.12, -0.12, 0), (0.3 * b, 0.3, 0.33 * b), "b", R=R)
    op = 0.05 + 0.05 * (1 + s.s) + 0.12 * max(s.atk, 0)
    m.ellipsoid(P(0.34, 0.08, 0), (0.1, op, 0.11 + op * 0.3), "eye", R=R)
    m.ellipsoid(P(0.38, 0.08 - op * 0.5, 0), (0.06, 0.03, 0.07), "c", R=R)
    for z in (-1, 1):
        m.capsule(P(0.29, 0.21, 0.19 * z), P(0.32, 0.25, 0.08 * z), 0.022, None, "glow")
        m.capsule(P(-0.02, 0.02, 0.38 * z), P(0.18, -0.06 + 0.24 * max(s.atk, 0), 0.44 * z), 0.09, 0.07, "a", k=0.03)
    m.cyl(P(-0.08, 0.3, 0), P(-0.2, 0.6, 0.02), 0.25, "c", r2=0.09, k=0.03)
    m.capsule(P(-0.2, 0.6, 0.02), P(-0.42, 0.5 + 0.05 * s.s, 0.12), 0.09, 0.03, "c", k=0.04)
    m.sphere(P(-0.45, 0.46 + 0.05 * s.s, 0.14), 0.075, "white")
    m.torus(P(-0.07, 0.29, 0), 0.25, 0.05, "white", axis=R @ unit(V(-0.3, 1, 0)))
    feet(m, s, P, ((0.05, -0.38, 0.2), (0.05, -0.38, -0.2)), "b", 0.08)
    m.hd, m.bk = (P(-0.05, 0.34, 0), R, 0.26), (P(-0.3, 0, 0), R, 0.36)
    return m


def duskmoth(s):
    """It loves the lamp. That is the whole of the problem."""
    m = KModel()
    c = V(lunge(s, 0.2), 0.85 + 0.06 * s.s - 0.66 * s.dead, 0)
    R = rot(pitch=0.2, roll=0.9 * s.dead)
    P = frame(c, R)
    m.capsule(P(0.08, 0.02, 0), P(-0.26, -0.08, 0), 0.1, 0.05, "b", k=0.02)
    m.sphere(P(0.17, 0.05, 0), 0.1, "b")
    f = 0.55 * math.sin(TAU * s.t * 2) if not s.dead else -0.3
    for z in (-1, 1):
        RW = R @ rot(roll=-f * z)
        W = frame(P(0.0, 0.05, 0.05 * z), RW)
        m.ellipsoid(W(0.06, 0, 0.3 * z), (0.22, 0.02, 0.29), "a", R=RW @ rot(yaw=0.4 * z))
        m.ellipsoid(W(-0.2, -0.01, 0.2 * z), (0.17, 0.018, 0.2), "c", R=RW)
        m.ellipsoid(W(0.07, 0.02, 0.32 * z), (0.07, 0.014, 0.075), "glow", R=RW)
        m.ellipsoid(W(0.075, 0.032, 0.32 * z), (0.034, 0.01, 0.036), "eye", R=RW)
        m.capsule(P(0.22, 0.12, 0.04 * z), P(0.38, 0.28, 0.13 * z), 0.018, 0.008, "c")
        for q in range(3):
            m.capsule(P(0.27 + 0.04 * q, 0.17 + 0.04 * q, (0.07 + 0.025 * q) * z), P(0.31 + 0.04 * q, 0.15 + 0.04 * q, (0.12 + 0.03 * q) * z), 0.01, None, "c")
    lit(m, P(0.17, 0.05, 0), R, 0.07, 0.02, 0.05, 0.036, 1.1)
    m.torus(P(0.07, 0.03, 0), 0.1, 0.035, "white", axis=R @ XA)
    m.hd, m.bk = (P(0.17, 0.1, 0), R, 0.1), (P(-0.06, 0.08, 0), R, 0.14)
    return m


# ---------------------------------------------------------------- the three large ones
def powercut(s):
    """A pole, a great many wires, and a click."""
    m = KModel()
    c = V(lunge(s, 0.14), 0.95 - 0.4 * s.dead, 0)
    R = rot(roll=0.06 * s.s + 0.7 * s.dead, pitch=-0.14 * s.atk)
    P = frame(c, R)
    m.cyl(P(0, -0.7, 0), P(0, 0.75, 0), 0.12, "b", r2=0.09)
    for y, w in ((0.6, 0.62), (0.34, 0.48)):
        m.box(P(0.02, y, 0), (0.06, 0.05, w), "b", R=R, r=0.02)
        for q in (-1, -0.45, 0.45, 1):
            m.cyl(P(0.02, y + 0.04, w * 0.92 * q), P(0.02, y + 0.17, w * 0.92 * q), 0.055, "c", r2=0.04)
            m.torus(P(0.02, y + 0.1, w * 0.92 * q), 0.055, 0.018, "white", axis=R @ Y3)
    m.box(P(0.13, -0.05, 0), (0.12, 0.25, 0.22), "metal", R=R, r=0.04)
    m.box(P(0.25, -0.17, 0), (0.02, 0.07, 0.13), "eye", R=R, r=0.01)
    for q in range(5):
        m.capsule(P(0.265, -0.21, -0.1 + 0.05 * q), P(0.265, -0.13, -0.1 + 0.05 * q), 0.012, None, "metal")
    lit(m, P(0.13, 0.06, 0), R, 0.13, 0.0, 0.1, 0.055)
    m.capsule(P(0.24, 0.17, 0.02), P(0.34, 0.25 - 0.18 * max(s.atk, 0), 0.02), 0.026, 0.034, "c")
    for z in (-1, 1):                                                      # arms: two cables, sparking at the end
        p = P(0.02, 0.6, 0.57 * z)
        n = 8
        for q in range(n):
            u = (q + 1) / n
            e = P(0.02 + 0.55 * u * (0.5 + 0.5 * max(s.atk, 0)), 0.6 - 0.95 * u + 0.55 * u * max(s.atk, 0), z * (0.57 + 0.24 * math.sin(u * 3) + 0.05 * math.sin(TAU * s.t + u * 4)))
            m.capsule(p, e, 0.036, 0.034, "a", k=0.01)
            p = e
        m.sphere(p, 0.075, "glow")
        for q in range(4):
            t = TAU * (q / 4 + s.t)
            m.capsule(p, p + V(0.1 * math.cos(t), 0.12 * math.sin(t), 0.1 * z), 0.018, 0.004, "glow")
    for q in range(5):
        t = TAU * q / 5
        u = 0.05 * math.sin(TAU * s.t + q * 1.7) if s.walk else 0
        m.capsule(P(0, -0.6, 0), V(c[0] + 0.36 * math.cos(t) + u, 0.05, 0.36 * math.sin(t)), 0.07, 0.03, "a", k=0.04)
    m.hd, m.bk = (P(0, 0.72, 0), R, 0.2), (P(-0.12, 0.1, 0), R, 0.3)
    return m


def sundayeve(s):
    """It is five o'clock, it is raining, and you have not done your homework."""
    m = KModel()
    c = V(lunge(s, 0.12), 0.75 + 0.03 * s.s - 0.35 * s.dead, 0)
    R = rot(roll=0.05 * s.s, pitch=-0.12 * s.atk + 0.3 * s.dead)
    P = frame(c, R)
    m.box(P(-0.1, 0.05, 0), (0.2, 0.62, 0.58), "a", R=R, r=0.16)            # an armchair that has sat down in itself
    m.box(P(0.14, -0.3, 0), (0.34, 0.2, 0.5), "a", R=R, r=0.12)
    m.box(P(0.2, -0.12, 0), (0.26, 0.09, 0.36), "b", R=R, r=0.08)
    for z in (-1, 1):
        m.capsule(P(-0.1, 0.02, 0.56 * z), P(0.42, -0.02 + 0.3 * max(s.atk, 0), 0.56 * z), 0.16, 0.14, "a", k=0.03)
        for q in range(4):
            m.capsule(P(0.44, 0.02 + 0.3 * max(s.atk, 0), (0.48 + 0.055 * q) * z), P(0.58, -0.06 + 0.3 * max(s.atk, 0), (0.47 + 0.06 * q) * z), 0.035, 0.022, "b")
        m.sphere(P(-0.02, 0.64, 0.4 * z), 0.15, "a")
    m.ellipsoid(P(0.13, 0.28, 0), (0.1, 0.25, 0.34), "b", R=R)
    for z in (-1, 1):
        m.ellipsoid(P(0.21, 0.36, 0.14 * z), (0.04, 0.1, 0.075), "white")
        m.sphere(P(0.245, 0.31, 0.14 * z), 0.042, "eye")
        m.ellipsoid(P(0.215, 0.43, 0.14 * z), (0.045, 0.05, 0.085), "a", R=R)
    op = 0.02 + 0.09 * max(s.atk, 0)
    m.ellipsoid(P(0.21, 0.13, 0), (0.05, op, 0.13), "eye", R=R)
    m.torus(P(0.32, 0.03, 0), 0.0001, 0.0001, "b")
    m.box(P(0.3, 0.02, -0.1), (0.14, 0.012, 0.11), "white", R=R @ rot(yaw=0.3), r=0.01)     # the homework
    m.box(P(0.32, 0.036, -0.1), (0.1, 0.006, 0.07), "eye", R=R @ rot(yaw=0.3), r=0.004)
    m.ellipsoid(P(-0.05, 0.98 + 0.03 * s.s, 0), (0.34, 0.12, 0.42), "c", R=R, k=0.05)      # and its own weather
    m.ellipsoid(P(0.05, 1.07 + 0.03 * s.s, 0.12), (0.22, 0.13, 0.24), "c", R=R, k=0.05)
    for q in range(6):
        f = (s.t + q * 0.37) % 1
        z = -0.32 + 0.13 * q
        m.capsule(P(0.24, 0.9 - 0.5 * f, z), P(0.24, 0.83 - 0.5 * f, z), 0.016, 0.006, "glow")
    feet(m, s, P, ((0.36, -0.5, 0.36), (0.36, -0.5, -0.36), (-0.2, -0.5, 0.36), (-0.2, -0.5, -0.36)), "metal", 0.055)
    m.hd, m.bk = (P(0, 0.6, 0), R, 0.3), (P(-0.3, 0.1, 0), R, 0.4)
    return m


def thedark(s):
    """All of it. It has come to see what everybody is looking at."""
    m = KModel()
    c = V(lunge(s, 0.12), 0.95 + 0.05 * s.s - 0.5 * s.dead, 0)
    R = rot(roll=0.04 * s.s, pitch=-0.1 * s.atk)
    P = frame(c, R)
    m.cyl(P(0, 0.2, 0), P(-0.05, -0.75, 0), 0.32, "a", r2=0.7, k=0.08)
    wisps(m, P, s, 13, 0.72, -0.55, "a", 0.13, 0.33)
    m.ellipsoid(P(0.02, 0.42, 0), (0.36, 0.36, 0.38), "a", R=R)
    for q in range(7):
        t = -1.15 + 2.3 * q / 6
        m.capsule(P(-0.06, 0.62, 0.28 * math.sin(t)), P(-0.26, 0.9 + 0.12 * math.cos(t) + 0.04 * math.sin(TAU * s.t + q), 0.6 * math.sin(t)), 0.12, 0.015, "a", k=0.06)
    lit(m, P(0.02, 0.44, 0), R, 0.33, 0.03, 0.15, 0.085, 1.45 if not s.dead else 0.35)
    m.capsule(P(0.35, 0.24, -0.06), P(0.35, 0.24, 0.06), 0.022 + 0.04 * max(s.atk, 0), None, "eye")
    for q in range(16):                                                    # the stars have to be somewhere
        t, y = q * 2.4, -0.62 + 0.075 * q
        r = 0.7 - 0.42 * (y + 0.75) / 1.0 if y < 0.2 else 0.34
        if math.cos(t) > -0.35:
            tw = 0.018 + 0.01 * math.sin(TAU * s.t + q)
            m.sphere(P(r * math.cos(t), y, r * math.sin(t)), tw, "c")
    for z in (-1, 1):
        h = 0.55 * max(s.atk, 0)
        k = P(0.24, 0.02 + h * 0.6, 0.58 * z)
        e = P(0.58, -0.16 + h, 0.42 * z)
        m.capsule(P(0, 0.12, 0.32 * z), k, 0.12, 0.09, "a", k=0.03)
        m.capsule(k, e, 0.09, 0.07, "a", k=0.03)
        for q in range(4):
            m.capsule(e, e + R @ V(0.2, -0.1 + 0.05 * q, (0.1 - 0.07 * q) * z), 0.045, 0.012, "b")
    m.hd, m.bk = (P(0, 0.6, 0), R, 0.32), (P(-0.3, 0, 0), R, 0.5)
    return m


INKY = (292, (0.13, 0.42), 0.07)
NEW = {
    "smudge": sp(smudge, INKY, (300, (0.2, 0.5), 0.08), (320, (0.4, 0.8), 0.12), glow=95, k=1.0),
    "skitter": sp(skitter, (330, (0.16, 0.46), 0.08), (310, (0.12, 0.38), 0.05), (20, (0.4, 0.84), 0.17), glow=30, k=1.0),
    "hushling": sp(hushling, (265, (0.2, 0.56), 0.07), (270, (0.1, 0.3), 0.04), (260, (0.56, 0.9), 0.06), glow=215, k=1.15),
    "brolly": sp(brolly, INKY, (350, (0.26, 0.62), 0.15), (275, (0.22, 0.5), 0.06), glow=95, metal=80, mlight=(0.42, 0.92), k=1.15),
    "snuffer": sp(snuffer, (285, (0.14, 0.42), 0.05), (290, (0.12, 0.4), 0.03), (15, (0.3, 0.68), 0.15), glow=60, metal=85, mlight=(0.42, 0.97), k=1.2),
    "drapes": sp(drapes, (345, (0.22, 0.58), 0.14), (335, (0.16, 0.44), 0.11), (82, (0.46, 0.9), 0.12), glow=95, metal=85, mlight=(0.42, 0.95), k=1.3),
    "yawner": sp(yawner, (275, (0.2, 0.5), 0.08), (285, (0.34, 0.68), 0.07), (235, (0.32, 0.7), 0.13), glow=95, k=1.3),
    "duskmoth": sp(duskmoth, (315, (0.26, 0.64), 0.1), (300, (0.18, 0.46), 0.06), (290, (0.3, 0.7), 0.09), glow=80, k=1.1),
    "powercut": sp(powercut, (285, (0.1, 0.36), 0.04), (50, (0.2, 0.52), 0.06), (190, (0.4, 0.84), 0.09), glow=100, metal=265, mlight=(0.3, 0.84), k=1.7),
    "sundayeve": sp(sundayeve, (140, (0.2, 0.52), 0.06), (75, (0.36, 0.7), 0.06), (265, (0.4, 0.78), 0.03), glow=225, metal=60, mlight=(0.26, 0.6), k=1.75),
    "thedark": sp(thedark, (288, (0.09, 0.36), 0.08), (295, (0.2, 0.5), 0.09), (95, (0.7, 0.99), 0.08), glow=92, k=1.9),
}
M.SPECIES.update(NEW)
FOLK = {
    "lm_wick": one((265, (0.22, 0.56), 0.08), (75, (0.55, 0.96), 0.14), GREY, sex="m", hat="tophat", outfit="coat", back="lanterns", glow=80),
    "lm_pip": one((85, (0.5, 0.92), 0.15), (20, (0.36, 0.76), 0.16), RUST, hat="nightcap", outfit="tunic", fhair="twin", back="scarf", glow=80),
    "lm_una": one((200, (0.34, 0.74), 0.1), (60, (0.6, 0.96), 0.08), GREY, hat="none", outfit="coat", fhair="bun", back="scarf", glow=80),
}
M.NPCS.update(FOLK)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*NEW, *FOLK])
