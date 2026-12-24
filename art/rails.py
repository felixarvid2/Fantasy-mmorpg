"""Sixth book of monsters: the night train that leaves at nine forty and has never once arrived.
`python rails.py [names]` renders, `python rails.py preview out.png sp:trunkmimic:idle:0:2 ...` shows a few frames."""
import sys

import kites  # noqa: F401
import monsters as M
from bestiary import *


def trunkmimic(s):
    """Left on the rack in 1940. Nobody has come for it, so it has started to come for people."""
    m = KModel()
    x = lunge(s, 0.32)
    hop = 0.16 * abs(s.s) if s.walk else 0.01 * s.s
    R = rot(pitch=0.1 * s.s * s.walk + 0.22 * s.atk, roll=1.3 * s.dead)
    P = frame(V(x, 0.17 + hop, 0), R)
    op = 0.24 + 0.05 * s.s + 0.55 * max(s.atk, 0) + 0.2 * max(-s.atk, 0) - 0.2 * s.dead
    m.box(P(0, 0.1, 0), (0.24, 0.13, 0.36), "a", R=R, r=0.04)
    m.box(P(0, 0.235, 0), (0.2, 0.012, 0.32), "eye", R=R, r=0.02)
    RL = R @ rot(pitch=op)                                                # the lid is the upper jaw
    H = P(-0.22, 0.26, 0)
    L = frame(H, RL)
    m.box(L(0.23, 0.12, 0), (0.24, 0.12, 0.36), "a", R=RL, r=0.04)
    for z in (-0.2, 0.2):
        m.box(P(0, 0.1, z), (0.25, 0.137, 0.03), "b", R=R, r=0.012)
        m.box(L(0.23, 0.12, z), (0.25, 0.127, 0.03), "b", R=RL, r=0.012)
        m.box(P(0.25, 0.17, z), (0.016, 0.045, 0.04), "gold", R=R, r=0.01)
    for q in range(4):
        a, b = (-1 if q % 2 else 1), (-1 if q > 1 else 1)
        m.sphere(P(0.2 * a, 0.0, 0.32 * b), 0.06, "gold")
        m.sphere(L(0.23 + 0.2 * a, 0.21, 0.32 * b), 0.055, "gold")
    for q in range(7):                                                    # teeth, very well looked after
        z = -0.27 + 0.09 * q
        m.capsule(L(0.45, 0.0, z), L(0.46, -0.085 - 0.02 * (q % 2), z), 0.032, 0.006, "white")
        m.capsule(P(0.215, 0.23, z + 0.045 * (q < 6)), P(0.225, 0.31, z + 0.045 * (q < 6)), 0.028, 0.006, "white")
    for z in (-1, 1):
        m.sphere(L(0.42, 0.21, 0.15 * z), 0.075, "white")
        m.sphere(L(0.475, 0.215, 0.145 * z), 0.042, "glow")
        m.sphere(L(0.505, 0.215, 0.14 * z), 0.02, "eye")
    T = P(0.2, 0.25, 0)                                                   # a scarf, or a tongue
    p = T
    for q in range(6):
        n = P(0.28 + 0.06 * q + 0.16 * max(s.atk, 0), 0.25 - 0.045 * q * q * 0.35, 0.05 * math.sin(TAU * s.t - q))
        n = V(n[0], max(n[1], 0.03), n[2])
        m.capsule(p, n, 0.06 - 0.004 * q, 0.056 - 0.004 * q, "c", k=0.01)
        p = n
    m.torus(L(0.23, 0.27, 0), 0.09, 0.022, "b", axis=RL @ V(1, 0, 0))
    for q, (u, z, c) in enumerate(((0.08, 0.05, "glow"), (0.3, -0.1, "c"), (0.12, -0.27, "white"))):  # stickers from places
        m.ellipsoid(L(u, 0.245, z), (0.055, 0.01, 0.055), c, R=RL)
    for q in range(4):
        a, b = (-1 if q % 2 else 1), (-1 if q > 1 else 1)
        lf = 0.06 * max(0, math.sin(TAU * s.t + q * 1.6)) if s.walk else 0
        m.capsule(P(0.15 * a, -0.02, 0.24 * b), P(0.17 * a, -0.15 + lf, 0.27 * b), 0.045, 0.05, "b", k=0.01)
    m.hd, m.bk = (L(0.3, 0.2, 0), RL, 0.2), (P(-0.1, 0.2, 0), R, 0.24)
    return m


def teatrolley(s):
    """It is always four o'clock somewhere, and it is coming down the aisle."""
    m = KModel()
    x = lunge(s, 0.42)
    jig = 0.02 * s.s
    R = rot(pitch=0.1 * s.atk, roll=0.03 * s.c + 1.2 * s.dead)
    P = frame(V(x, 0.12, 0), R)
    for y, sz in ((0.2, 0.0), (0.56, 0.02)):                              # two shelves with a rail
        m.box(P(0, y, 0), (0.28 + sz, 0.02, 0.2 + sz), "a", R=R, r=0.01)
        m.box(P(0, y + 0.02, 0), (0.24, 0.012, 0.17), "white", R=R, r=0.01)
        for z in (-1, 1):
            m.capsule(P(-0.28, y + 0.07, 0.2 * z), P(0.28, y + 0.07, 0.2 * z), 0.014, None, "gold")
    for a in (-1, 1):
        for z in (-1, 1):
            m.capsule(P(0.26 * a, 0.0, 0.19 * z), P(0.26 * a, 0.63, 0.19 * z), 0.02, None, "gold")
            m.torus(P(0.26 * a, -0.03, 0.2 * z), 0.075, 0.024, "metal", axis=R @ V(0, 0, 1))
            t = TAU * s.t * 2 if s.walk else 0
            m.capsule(P(0.26 * a - 0.06 * math.cos(t), -0.03 - 0.06 * math.sin(t), 0.2 * z), P(0.26 * a + 0.06 * math.cos(t), -0.03 + 0.06 * math.sin(t), 0.2 * z), 0.012, None, "gold")
    m.capsule(P(-0.28, 0.6, -0.18), P(-0.4, 0.78, -0.18), 0.018, None, "gold")
    m.capsule(P(-0.28, 0.6, 0.18), P(-0.4, 0.78, 0.18), 0.018, None, "gold")
    m.capsule(P(-0.4, 0.78, -0.18), P(-0.4, 0.78, 0.18), 0.024, None, "b")
    tl = 0.45 * max(s.atk, 0) - 0.12 * max(-s.atk, 0)                     # the pot, who is in charge
    RT = R @ rot(pitch=-tl)
    C = P(0.02, 0.76 + abs(jig), 0)
    Q = frame(C, RT)
    m.ellipsoid(Q(0, 0, 0), (0.2, 0.17, 0.2), "b", R=RT)
    m.torus(Q(0, 0.0, 0), 0.195, 0.02, "c", axis=RT @ V(0, 1, 0))
    m.cyl(Q(0, 0.14, 0), Q(0, 0.18, 0), 0.12, "gold", r2=0.09)
    m.sphere(Q(0, 0.22 + 0.02 * abs(s.s), 0), 0.042, "c")
    p = Q(0.16, -0.05, 0)
    for u, v in ((0.27, 0.0), (0.32, 0.1), (0.4, 0.17)):
        n = Q(u, v, 0)
        m.capsule(p, n, 0.05, 0.036, "b", k=0.02)
        p = n
    for q in range(8):                                                    # handle
        a0, a1 = 1.9 + q * 0.32, 1.9 + (q + 1) * 0.32
        m.capsule(Q(-0.2 + 0.13 * math.cos(a0) * 0.9, 0.13 * math.sin(a0), 0), Q(-0.2 + 0.13 * math.cos(a1) * 0.9, 0.13 * math.sin(a1), 0), 0.024, None, "c")
    for z in (-1, 1):
        m.ellipsoid(Q(0.155, 0.05, 0.09 * z), (0.03, 0.045, 0.035), "white", R=RT)
        m.sphere(Q(0.185, 0.05, 0.088 * z), 0.022, "eye")
        m.capsule(Q(0.17, 0.12, 0.04 * z), Q(0.15, 0.115 + 0.04 * s.hurt, 0.14 * z), 0.016, 0.01, "c")
    m.capsule(Q(0.19, -0.04, -0.05), Q(0.19, -0.04, 0.05), 0.016, None, "eye")
    if not s.dead:
        for q in range(3):                                                # steam
            u = (s.t + q / 3) % 1
            m.sphere(Q(0.42 + 0.05 * math.sin(6 * u), 0.22 + 0.3 * u, 0.04 * math.sin(5 * u + q)), 0.03 + 0.04 * u, "white", k=0.02)
    if s.atk > 0.3:
        for q in range(4):
            m.sphere(Q(0.48 + 0.07 * q, 0.14 - 0.05 * q * q * 0.5, 0), 0.034 - 0.004 * q, "glow", k=0.02)
    for q, (u, z) in enumerate(((0.16, 0.1), (0.16, -0.1), (-0.14, 0.09), (-0.14, -0.1), (0.0, 0.0))):  # cups and cake below
        b = P(u, 0.24, z)
        m.cyl(b, b + R @ V(0, 0.06, 0), 0.03, "b" if q % 2 else "white", r2=0.045)
        m.sphere(b + R @ V(0, 0.07, 0), 0.034, "glow" if q % 2 else "c")
    m.hd, m.bk = (Q(0, 0.1, 0), RT, 0.17), (P(-0.1, 0.4, 0), R, 0.2)
    return m


def umbrellabat(s):
    """There are forty thousand of them in the lost property office. This one got out."""
    m = KModel()
    x = lunge(s, 0.34)
    c = V(x, 0.95 + 0.07 * s.s - 0.75 * s.dead, 0)
    R = rot(pitch=0.25 + 0.7 * max(s.atk, 0) - 0.2 * max(-s.atk, 0), roll=0.08 * s.c + 0.9 * s.dead)
    P = frame(c, R)
    o = 1 + 0.16 * s.s - 0.55 * max(s.atk, 0) + 0.1 * max(-s.atk, 0) - 0.4 * s.dead
    n = 8
    for q in range(n):                                                    # eight panels
        a, b = q * TAU / n, (q + 1) * TAU / n
        mid = (a + b) / 2
        for w in range(4):
            u = (w + 0.7) / 4.2
            r = 0.52 * u * o
            y = 0.24 - 0.3 * u * u / max(o, 0.4)
            m.ellipsoid(P(r * math.cos(mid), y, r * math.sin(mid)), (0.075 + 0.05 * u, 0.022, 0.06 + 0.13 * u * o), "a" if q % 2 else "b", R=R @ rot(yaw=-mid), k=0.03)
        tip = P(0.56 * o * math.cos(a), -0.06 - 0.03 / max(o, 0.4), 0.56 * o * math.sin(a))
        m.capsule(P(0, 0.25, 0), P(0.3 * o * math.cos(a), 0.17, 0.3 * o * math.sin(a)), 0.016, None, "metal")
        m.capsule(P(0.3 * o * math.cos(a), 0.17, 0.3 * o * math.sin(a)), tip, 0.016, 0.012, "metal")
        m.capsule(tip, tip + R @ V(0.02 * math.cos(a), -0.07, 0.02 * math.sin(a)), 0.02, 0.005, "white")
    m.capsule(P(0, 0.24, 0), P(0, 0.38, 0), 0.024, 0.01, "metal")
    m.capsule(P(0, 0.22, 0), P(0, -0.5, 0), 0.024, None, "metal")
    p = P(0, -0.5, 0)
    for q in range(7):                                                    # the crook, which it uses
        a = math.pi + (q + 1) * 0.48
        nn = P(0.1 + 0.1 * math.cos(a), -0.5 + 0.1 * math.sin(a), 0)
        m.capsule(p, nn, 0.036, None, "c")
        p = nn
    F = P(0.05, -0.02, 0)                                                 # and a small, damp face
    m.sphere(F, 0.13, "c")
    Q = frame(F, R)
    for z in (-1, 1):
        m.sphere(Q(0.09, 0.03, 0.06 * z), 0.05, "glow")
        m.sphere(Q(0.13, 0.025, 0.06 * z), 0.022, "eye")
        m.capsule(Q(0.02, 0.09, 0.09 * z), Q(-0.01, 0.2, 0.13 * z), 0.05, 0.01, "c", k=0.01)
        m.capsule(Q(0.115, -0.05, 0.03 * z), Q(0.125, -0.1, 0.03 * z), 0.014, 0.004, "white")
    if not s.dead:
        for q in range(3):                                                # still dripping
            u = (s.t * 2 + q / 3) % 1
            a = q * 2.1
            m.sphere(P(0.5 * o * math.cos(a), -0.14 - 0.45 * u, 0.5 * o * math.sin(a)), 0.02, "glow")
    m.hd, m.bk = (P(0, 0.2, 0), R, 0.2), (P(-0.1, 0.0, 0), R, 0.2)
    return m


def ticketpunch(s):
    """Click. Click. It has punched every ticket there is. Now it does fingers."""
    m = KModel()
    x = lunge(s, 0.36)
    hop = 0.18 * abs(s.s) if s.walk else 0.02 * s.s
    op = 0.32 + 0.1 * s.s * s.walk + 0.5 * max(-s.atk, 0) - 0.4 * max(s.atk, 0) + 0.3 * s.dead
    R = rot(pitch=-0.35 + 0.35 * s.atk, roll=1.2 * s.dead)
    c = V(x, 0.42 + hop - 0.2 * s.dead, 0)
    P = frame(c, R)
    RU, RD = R @ rot(pitch=op * 0.6), R @ rot(pitch=-op * 0.6)            # upper and lower arm
    U, D_ = frame(c, RU), frame(c, RD)
    m.cyl(P(0, 0, -0.1), P(0, 0, 0.1), 0.085, "gold")
    m.cyl(P(0, 0, -0.12), P(0, 0, 0.12), 0.035, "metal")
    for F, sg, RR in ((U, 1, RU), (D_, -1, RD)):
        m.capsule(F(0, 0, 0), F(0.2, 0.05 * sg, 0), 0.075, 0.08, "a", k=0.02)
        m.box(F(0.38, 0.055 * sg, 0), (0.18, 0.05, 0.105), "a", R=RR, r=0.03)
        m.capsule(F(-0.02, 0, 0), F(-0.24, -0.1 * sg, 0), 0.06, 0.05, "b", k=0.02)
        m.capsule(F(-0.24, -0.1 * sg, 0), F(-0.5, -0.07 * sg, 0), 0.052, 0.045, "b", k=0.02)
        m.sphere(F(-0.52, -0.065 * sg, 0), 0.055, "gold")
        for q in range(5):
            m.capsule(F(0.27 + 0.065 * q, 0.01 * sg, 0.07), F(0.27 + 0.065 * q, -0.045 * sg, 0.07), 0.022, 0.005, "white")
            m.capsule(F(0.27 + 0.065 * q, 0.01 * sg, -0.07), F(0.27 + 0.065 * q, -0.045 * sg, -0.07), 0.022, 0.005, "white")
    m.cyl(U(0.44, 0.02, 0), U(0.44, -0.07, 0), 0.04, "metal")
    m.torus(D_(0.44, 0.0, 0), 0.05, 0.016, "metal", axis=RD @ V(0, 1, 0))
    for z in (-1, 1):
        m.sphere(U(0.27, 0.12, 0.08 * z), 0.07, "white")
        m.sphere(U(0.325, 0.125, 0.082 * z), 0.036, "glow")
        m.sphere(U(0.35, 0.125, 0.082 * z), 0.017, "eye")
        m.capsule(U(0.31, 0.19, 0.02 * z), U(0.25, 0.2 - 0.03 * s.atk, 0.14 * z), 0.02, 0.012, "a")
        m.torus(P(-0.05, 0, 0.0), 0.12, 0.018, "metal", axis=R @ V(0, 0, 1))
    if not s.dead:
        for q in range(6):                                                # confetti, of a kind
            u = (s.t + q / 6) % 1
            a = q * 2.3
            m.ellipsoid(V(x + 0.4 + 0.12 * math.cos(a) + 0.1 * u, 0.5 - 0.47 * u + 0.1, 0.18 * math.sin(a)), (0.026, 0.01, 0.026), "c", R=rot(pitch=6 * u, roll=4 * u))
    else:
        m.capsule(V(x, 0.05, -0.1), V(x, 0.05, 0.1), 0.02, None, "c")
    m.hd, m.bk = (U(0.32, 0.12, 0), RU, 0.13), (P(-0.1, 0.05, 0), R, 0.14)
    return m


def signaleye(s):
    """It has told ten thousand trains to stop. Nobody has ever told it that it may."""
    m = KModel()
    x = lunge(s, 0.16)
    R = rot(roll=0.05 * s.s + 1.35 * s.dead, pitch=0.16 * s.atk)
    P = frame(V(x, 0.02 + (0.05 * abs(s.s) if s.walk else 0), 0), R)
    for q in range(3):                                                    # tripod legs
        a = q * TAU / 3 + 0.5
        lf = 0.08 * max(0, math.sin(TAU * s.t + q * TAU / 3)) if s.walk else 0
        ft = P(0.26 * math.cos(a), 0.02 + lf, 0.26 * math.sin(a))
        kn = P(0.2 * math.cos(a), 0.3 + lf * 0.5, 0.2 * math.sin(a))
        m.capsule(P(0, 0.42, 0), kn, 0.045, 0.035, "b", k=0.02)
        m.capsule(kn, ft, 0.035, 0.028, "b")
        m.sphere(ft, 0.055, "gold")
    m.capsule(P(0, 0.38, 0), P(0, 0.78, 0), 0.06, 0.055, "b")
    for y in (0.46, 0.6, 0.74):
        m.torus(P(0, y, 0), 0.062, 0.018, "white", axis=R @ V(0, 1, 0))
    m.box(P(0, 1.08, 0), (0.09, 0.29, 0.17), "a", R=R, r=0.06)
    m.box(P(-0.015, 1.08, 0), (0.02, 0.35, 0.23), "b", R=R, r=0.05)
    hot = s.atk > 0.2 or s.hurt > 0.3                                     # red on top, green below; one of them is looking at you
    for y, on in ((1.21, not s.dead), (0.95, not s.dead and not hot)):
        m.cyl(P(0.08, y, 0), P(0.12, y, 0), 0.105, "b")
        m.sphere(P(0.11, y, 0), 0.085, ("c" if y > 1.1 else "glow") if on else "eye")
        m.ellipsoid(P(0.15, y + 0.095, 0), (0.1, 0.018, 0.11), "b", R=R)
    m.sphere(P(0.18, 1.21, 0), 0.03, "eye")
    m.sphere(P(0.2, 1.235, 0.015), 0.011, "white")
    up = 0.75 * math.sin(TAU * s.t) * 0.3 + 1.0 * max(-s.atk, 0) - 0.8 * max(s.atk, 0)
    A = P(0, 0.86, 0.18)                                                  # the semaphore arm
    B = A + R @ V(0.02, 0.42 * math.sin(up), 0.42 * math.cos(up))
    m.capsule(A, B, 0.045, None, "c")
    m.capsule(A * 0.45 + B * 0.55, A * 0.3 + B * 0.7, 0.05, None, "white")
    m.sphere(A, 0.06, "gold")
    A2 = P(0, 0.86, -0.18)
    B2 = A2 + R @ V(0.06, -0.2 + 0.05 * s.s, -0.14)
    m.capsule(A2, B2, 0.03, None, "b")
    m.cyl(B2 + V(0, -0.13, 0), B2 + V(0, -0.02, 0), 0.055, "gold")
    m.sphere(B2 + V(0, -0.075, 0), 0.062, "glow")
    m.hd, m.bk = (P(0, 1.3, 0), R, 0.15), (P(-0.05, 0.9, 0), R, 0.14)
    return m


def nineforty(s):
    """The Nine Forty. It left. That was the easy part."""
    m = KModel()
    x = lunge(s, 0.34)
    chug = 0.02 * s.s
    R = rot(pitch=0.06 * s.atk - 0.05 * max(-s.atk, 0) + 0.03 * s.c * s.walk, roll=0.02 * s.c + 0.32 * s.dead)
    P = frame(V(x - 0.12, 0.3 + abs(chug) - 0.12 * s.dead, 0), R)
    m.cyl(P(-0.55, 0.42, 0), P(0.42, 0.42, 0), 0.37, "a")                 # boiler
    for u in (-0.42, -0.1, 0.2):
        m.torus(P(u, 0.42, 0), 0.372, 0.022, "gold", axis=R @ V(1, 0, 0))
    m.cyl(P(0.4, 0.42, 0), P(0.5, 0.42, 0), 0.4, "b", r2=0.37)            # smokebox door, which is a face
    m.torus(P(0.49, 0.42, 0), 0.37, 0.032, "gold", axis=R @ V(1, 0, 0))
    m.ellipsoid(P(0.5, 0.42, 0), (0.05, 0.33, 0.33), "metal", R=R)
    for q in range(12):
        a = q * TAU / 12
        m.sphere(P(0.515, 0.42 + 0.315 * math.cos(a), 0.315 * math.sin(a)), 0.02, "gold")
    op = 0.03 + 0.1 * max(s.atk, 0) + 0.02 * s.s
    lid = 0.02 * s.s + 0.05 * s.hurt + 0.12 * s.dead
    for z in (-1, 1):
        m.ellipsoid(P(0.535, 0.52, 0.135 * z), (0.035, 0.085 - lid * 0.4, 0.08), "white", R=R)
        m.sphere(P(0.565, 0.51, 0.12 * z), 0.042, "glow")
        m.sphere(P(0.6, 0.51, 0.115 * z), 0.02, "eye")
        m.capsule(P(0.56, 0.64 - 0.06 * max(s.atk, 0), 0.05 * z), P(0.54, 0.655 + 0.03 * s.hurt, 0.23 * z), 0.028, 0.016, "b")
        m.capsule(P(0.545, 0.33, 0.02 * z), P(0.525, 0.3 + 0.02 * s.s, 0.25 * z), 0.036, 0.01, "gold", k=0.01)   # a moustache of brass
    m.ellipsoid(P(0.535, 0.24 - op * 0.4, 0), (0.03, op + 0.02, 0.14), "eye", R=R)
    if s.atk > 0.2 or s.dead == 0:
        m.ellipsoid(P(0.528, 0.23 - op * 0.4, 0), (0.026, op * 0.8, 0.11), "glow", R=R)
    m.sphere(P(0.57, 0.42, 0), 0.052, "b")
    m.cyl(P(0.5, 0.86, 0), P(0.6, 0.86, 0), 0.1, "gold", r2=0.12)         # the lamp
    m.sphere(P(0.59, 0.86, 0), 0.09, "glow")
    m.box(P(0.46, 0.79, 0), (0.05, 0.03, 0.06), "b", R=R, r=0.01)
    m.cyl(P(0.2, 0.74, 0), P(0.2, 1.06, 0), 0.095, "b", r2=0.11)          # chimney, with a crown
    m.cyl(P(0.2, 1.04, 0), P(0.2, 1.12, 0), 0.12, "gold", r2=0.16)
    m.cyl(P(-0.12, 0.76, 0), P(-0.12, 0.86, 0), 0.12, "gold")
    m.ellipsoid(P(-0.12, 0.87, 0), (0.12, 0.07, 0.12), "gold", R=R)
    m.capsule(P(-0.3, 0.76, 0.0), P(-0.3, 0.95, 0), 0.024, None, "gold")   # whistle
    m.sphere(P(-0.3, 0.98, 0), 0.04, "gold")
    m.box(P(-0.68, 0.66, 0), (0.17, 0.4, 0.38), "c", R=R, r=0.03)          # cab, and somebody has left the light on
    m.box(P(-0.68, 1.1, 0), (0.26, 0.035, 0.46), "b", R=R, r=0.03)
    for z in (-1, 1):
        m.box(P(-0.68, 0.8, 0.385 * z), (0.1, 0.12, 0.015), "glow", R=R, r=0.02)
        m.box(P(-0.505, 0.86, 0.22 * z), (0.015, 0.09, 0.09), "glow", R=R, r=0.02)
        m.box(P(0.05, 0.13, 0.36 * z), (0.6, 0.03, 0.07), "c", R=R, r=0.02)
        t = TAU * s.t * (1 if s.walk or s.atk else 0.25)
        for q, u in enumerate((-0.46, -0.06, 0.32)):                       # wheels
            w = P(u, -0.06, 0.37 * z)
            r = 0.215 if q < 2 else 0.16
            m.torus(w, r, 0.036, "c", axis=R @ V(0, 0, 1))
            m.torus(w, r + 0.03, 0.016, "metal", axis=R @ V(0, 0, 1))
            for k_ in range(3):
                a = t + k_ * math.pi / 3
                d = R @ V(math.cos(a) * r, math.sin(a) * r, 0)
                m.capsule(w - d, w + d, 0.02, None, "gold")
            m.sphere(w, 0.05, "gold")
        cr = R @ V(math.cos(t) * 0.1, math.sin(t) * 0.1, 0.05 * z)
        m.capsule(P(-0.46, -0.06, 0.37 * z) + cr, P(-0.06, -0.06, 0.37 * z) + cr, 0.03, None, "metal")
        m.capsule(P(-0.06, -0.06, 0.37 * z) + cr, P(0.36, 0.06, 0.42 * z), 0.026, None, "metal")
        m.cyl(P(0.3, 0.07, 0.4 * z), P(0.52, 0.07, 0.4 * z), 0.085, "b")
        if not s.dead:
            for q in range(3):                                             # steam from the cylinders
                u = (s.t * 1.0 + q / 3 + 0.2 * z) % 1
                m.sphere(P(0.5 + 0.12 * u, 0.0 + 0.06 * u, (0.46 + 0.26 * u) * z), 0.05 + 0.07 * u, "white", k=0.03)
    for q in range(7):                                                     # cow-catcher, or lower jaw
        z = -0.33 + 0.11 * q
        m.capsule(P(0.47, 0.1, z * 0.8), P(0.74 - 0.55 * z * z - 0.04 * max(s.atk, 0), -0.23 - 0.0 * q, z), 0.034, 0.02, "metal" if q % 2 else "gold")
    m.capsule(P(0.62, -0.23, -0.33), P(0.74, -0.24, 0), 0.03, None, "metal")
    m.capsule(P(0.74, -0.24, 0), P(0.62, -0.23, 0.33), 0.03, None, "metal")
    if not s.dead:
        for q in range(6):                                                 # smoke, going over its shoulder
            u = (s.t + q / 6) % 1
            m.sphere(P(0.2 - 0.75 * u, 1.18 + 0.42 * u ** 0.6, 0.06 * math.sin(7 * u + q)), 0.07 + 0.12 * u, "white" if u > 0.25 else "glow", k=0.04)
    m.hd, m.bk = (P(0.3, 0.9, 0), R, 0.24), (P(-0.4, 0.7, 0), R, 0.3)
    return m


NEW = {
    "trunkmimic": sp(trunkmimic, (48, (0.26, 0.64), 0.1), (30, (0.18, 0.44), 0.07), (15, (0.36, 0.78), 0.19), glow=195, k=1.0),
    "teatrolley": sp(teatrolley, (30, (0.24, 0.6), 0.09), (235, (0.5, 0.97), 0.05), (258, (0.34, 0.72), 0.15), glow=70, k=1.05, metal=250),
    "umbrellabat": sp(umbrellabat, (265, (0.16, 0.5), 0.07), (320, (0.24, 0.6), 0.13), (45, (0.28, 0.66), 0.1), glow=200, k=1.02),
    "ticketpunch": sp(ticketpunch, (20, (0.34, 0.8), 0.18), (255, (0.2, 0.56), 0.06), (90, (0.6, 0.97), 0.1), glow=95, k=0.95),
    "signaleye": sp(signaleye, (260, (0.16, 0.46), 0.05), (265, (0.24, 0.62), 0.04), (25, (0.42, 0.9), 0.21), glow=150, k=1.05),
    "nineforty": sp(nineforty, (165, (0.2, 0.6), 0.1), (265, (0.14, 0.42), 0.05), (20, (0.3, 0.7), 0.17), glow=60, k=1.75, metal=250, mlight=(0.3, 0.92)),
}
M.SPECIES.update(NEW)
NEW_HU = {
    "nightrider": dict(style="slash", outfit="coat", c1=(265, (0.2, 0.52), 0.05), c2=(235, (0.5, 0.92), 0.08), glow=200, metal=250, mlight=(0.36, 0.9), skirt="c1", trim="c2", weapon="cane", hair=(250, (0.62, 0.96), 0.02), sex="m"),
    "inspector": dict(style="slash", outfit="coat", c1=(262, (0.16, 0.46), 0.09), c2=(82, (0.5, 0.94), 0.13), glow=25, metal=80, mlight=(0.4, 0.95), hat="cap", skirt="c1", trim="c2", weapon="hammer", strap="leather", boot="leather", hair=(40, (0.3, 0.6), 0.05), sex="m"),
}
M.HUMANOID.update(NEW_HU)
NEW_NPC = {
    "editor": dict(style="none", outfit="coat", c1=(265, (0.2, 0.5), 0.05), c2=(90, (0.62, 0.98), 0.05), glow=90, hat="cap", trim="c2", skirt="c1", strap="leather", sex="m", bare=True, hair=(265, (0.6, 0.96), 0.01)),
    "railguard": dict(style="none", outfit="coat", c1=(20, (0.26, 0.64), 0.16), c2=(85, (0.55, 0.96), 0.13), glow=85, hat="cap", trim="c2", skirt="c1", strap="leather", sex="f", bare=True, hair=(255, (0.55, 0.95), 0.015)),
}
M.NPCS.update(NEW_NPC)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*NEW, *NEW_HU, *NEW_NPC])
