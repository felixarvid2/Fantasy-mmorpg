"""Third book of monsters: the Sunken Choir and the Neon Warrens.
`python depths.py [names]` renders, `python depths.py preview out.png sp:angler:idle:0:2 ...` shows a few frames."""
import sys

import bestiary as B
import monsters as M
from bestiary import *


def lantern(s):
    """A round deep-sea angler with a lamp on a stalk."""
    m = KModel()
    x = lunge(s, 0.2)
    c = V(x, 0.62 + 0.05 * s.s - 0.42 * s.dead, 0)
    R = rot(yaw=0.1 * s.s, pitch=0.1 * s.atk, roll=1.5 * s.dead)
    P = frame(c, R)
    m.ellipsoid(P(-0.02, 0, 0), (0.34, 0.31, 0.29), "a", R=R)
    m.ellipsoid(P(0.03, -0.12, 0), (0.29, 0.2, 0.25), "b", k=0.03, R=R)
    jaw = 0.05 + 0.13 * max(s.atk, 0)
    m.ellipsoid(P(0.25, -0.04, 0), (0.13, 0.06 + jaw * 0.6, 0.2), "eye", R=R)
    m.capsule(P(0.2, -0.13 - jaw, 0.17), P(0.33, -0.12 - jaw, 0), 0.05, None, "a", k=0.03)
    m.capsule(P(0.2, -0.13 - jaw, -0.17), P(0.33, -0.12 - jaw, 0), 0.05, None, "a", k=0.03)
    for q in range(5):
        z = -0.13 + 0.065 * q
        fx = 0.36 - abs(z) * 0.6
        m.capsule(P(fx, -0.1 - jaw, z), P(fx - 0.01, 0.02 - jaw * 0.5, z), 0.022, 0.003, "white")
        m.capsule(P(fx - 0.02, 0.06, z + 0.02), P(fx, -0.03, z + 0.02), 0.02, 0.003, "white")
    for z in (-1, 1):
        m.sphere(P(0.17, 0.13, 0.19 * z), 0.075, "white")
        m.sphere(P(0.225, 0.135, 0.215 * z), 0.042, "eye")
        fl = 0.12 * s.c
        for q in range(3):
            m.capsule(P(-0.03, -0.02, 0.26 * z), P(-0.17 - 0.03 * q, 0.1 - 0.1 * q + fl, (0.47 - 0.03 * q) * z), 0.05, 0.014, "c", k=0.03)
    for q in range(4):
        m.capsule(P(-0.05 - 0.07 * q, 0.25 - 0.02 * q, 0), P(-0.16 - 0.08 * q, 0.42 - 0.05 * q, 0), 0.045, 0.012, "c", k=0.03)
    w = 0.14 * s.c
    for q in (-1, 0, 1):
        m.capsule(P(-0.3, 0, 0), P(-0.56, 0.17 * q, w), 0.06, 0.025, "c", k=0.04)
    a, b = P(0.06, 0.3, 0), P(0.3, 0.56 + 0.02 * s.c, 0.03 * s.s)
    e = P(0.5 + 0.04 * s.s, 0.4 + 0.02 * s.c, 0.04 * s.s)
    m.capsule(a, b, 0.028, 0.02, "a", k=0.02)
    m.capsule(b, e, 0.02, 0.015, "a")
    m.sphere(e, 0.085, "glow")
    m.hd, m.bk = (P(0, 0.2, 0), R, 0.2), (P(-0.05, 0.05, 0), R, 0.3)
    return m


def seahorse(s):
    m = KModel()
    x = lunge(s, 0.18)
    bob = 0.05 * s.s
    dn = 0.45 * s.dead
    R = rot(roll=1.3 * s.dead, pitch=0.12 * s.atk)
    c = V(x, 0.58 + bob - dn, 0)
    P = frame(c, R)
    pts = []
    for q in range(22):                                  # neck, belly, curled tail
        t = q / 21
        if t < 0.55:
            u = t / 0.55
            pts.append((P(0.08 * math.sin(u * 3.4) + 0.02, 0.36 - 0.62 * u, 0), 0.1 + 0.075 * math.sin(u * 2.9) - 0.02 * u))
        else:
            u = (t - 0.55) / 0.45
            a = -0.4 + u * 4.6
            r = 0.17 * (1 - 0.55 * u)
            pts.append((P(-0.01 + r * math.sin(a) + 0.05 * u, -0.3 - 0.13 + r * math.cos(a) * 0.95, 0), 0.075 - 0.05 * u))
    for i, (p, r) in enumerate(pts):
        m.sphere(p, r, "a", k=0.035)
        if i % 2 == 0 and i < 13:
            m.torus(p, r * 0.93, 0.018, "gold" if i % 4 == 0 else "b", axis=R @ V(0.15, 1, 0))
        if i % 2 and i < 12:
            m.capsule(p + R @ V(-r * 0.7, 0, 0), p + R @ V(-r * 1.9, 0.06, 0), 0.035, 0.006, "c")
    H = P(0.1, 0.44, 0)
    m.ellipsoid(H, (0.13, 0.115, 0.1), "a", k=0.04, R=R)
    m.capsule(H + R @ V(0.08, -0.03, 0), H + R @ V(0.29, -0.09, 0), 0.05, 0.036, "a", k=0.03)
    m.cyl(H + R @ V(0.28, -0.085, 0), H + R @ V(0.32, -0.1, 0), 0.05, "b")
    for z in (-1, 1):
        m.sphere(H + R @ V(0.07, 0.03, 0.08 * z), 0.042, "white")
        m.sphere(H + R @ V(0.095, 0.03, 0.098 * z), 0.026, "eye")
        for q in range(4):
            a = 0.5 + q * 0.5
            m.capsule(P(-0.02, 0.03, 0.09 * z), P(-0.02 - 0.2 * math.sin(a), 0.05 + 0.18 * math.cos(a) + 0.03 * s.c, (0.27 + 0.04 * s.c) * z), 0.026, 0.01, "glow" if q == 0 else "c", k=0.02)
    for q in range(5):
        a = -0.9 + q * 0.42
        m.capsule(H + R @ V(-0.02, 0.07, 0), H + R @ V(-0.02 + 0.2 * math.sin(a), 0.1 + 0.18 * math.cos(a), 0), 0.03, 0.008, "c", k=0.01)
    m.hd, m.bk = (H, R, 0.13), (P(0, 0.1, 0), R, 0.17)
    return m


def octopus(s):
    m = KModel()
    x = lunge(s, 0.14)
    up = 1 - 0.55 * s.dead
    c = V(x, (0.5 + 0.03 * s.s) * up, 0)
    R = rot(pitch=0.12 * s.atk + 0.1 * s.dead)
    P = frame(c, R)
    m.ellipsoid(P(-0.06, 0.22, 0), (0.27, 0.32 * (1 - 0.3 * s.dead) + 0.015 * s.s, 0.26), "a", R=R)
    m.ellipsoid(P(0.04, 0.0, 0), (0.22, 0.16, 0.22), "a", k=0.06, R=R)
    for a, h, r in ((2.2, 0.38, 0.05), (3.6, 0.3, 0.06), (4.6, 0.36, 0.045), (1.2, 0.33, 0.05), (2.9, 0.18, 0.045)):
        m.ellipsoid(P(-0.06 + 0.235 * math.cos(a), h, 0.23 * math.sin(a)), (r, r, r), "b", R=R)
    for z in (-1, 1):
        m.sphere(P(0.2, 0.06, 0.12 * z), 0.07, "gold")
        m.sphere(P(0.235, 0.06, 0.13 * z), 0.055, "white")
        m.ellipsoid(P(0.28, 0.06, 0.14 * z), (0.02, 0.018, 0.034), "eye", R=R)
    m.capsule(P(0.22, 0.06, -0.06), P(0.22, 0.06, 0.06), 0.014, None, "gold")
    for q in range(8):
        a = (q + 0.5) * TAU / 8
        w = 0.5 * math.sin(TAU * s.t + q * 1.7)
        reach = 0.42 + 0.14 * max(s.atk, 0) * (math.cos(a) > 0.3)
        lift = 0.34 * max(-s.atk, 0) * (math.cos(a) > 0.3) + (0.06 * max(0, w) if s.walk else 0)
        prev = P(0.02 + 0.12 * math.cos(a), -0.06, 0.13 * math.sin(a))
        for j in range(1, 6):
            t = j / 5
            aa = a + 0.35 * t * w
            y = (0.34 * (1 - t) ** 1.6 + 0.05 + 0.13 * t ** 4) * up + lift * math.sin(t * 2.4)
            n = V(x + 0.02 + (0.12 + reach * t) * math.cos(aa), y, (0.13 + reach * t) * math.sin(aa))
            m.capsule(prev, n, 0.075 - 0.011 * (j - 1), 0.075 - 0.011 * j, "a", k=0.03)
            if j in (2, 3, 4):
                m.sphere(n + V(0.0, -0.035, 0), 0.034 - 0.004 * j, "c")
            prev = n
    m.box(P(-0.07, 0.56, 0), (0.17, 0.014, 0.17), "metal", R=R @ rot(yaw=0.4), r=0.01)
    m.cyl(P(-0.07, 0.47, 0), P(-0.07, 0.56, 0), 0.12, "metal")
    m.capsule(P(-0.07, 0.575, 0), P(0.08, 0.5, 0.16), 0.012, None, "gold")
    m.capsule(P(0.08, 0.5, 0.16), P(0.08, 0.4, 0.17), 0.02, 0.028, "glow")
    m.hd, m.bk = (P(-0.05, 0.3, 0), R, 0.22), (P(-0.05, 0.1, 0), R, 0.26)
    return m


def urchin(s):
    m = KModel()
    x = lunge(s, 0.2)
    c = V(x, 0.33 + (0.05 * abs(s.s) if s.walk else 0.012 * s.s) - 0.1 * s.dead, 0)
    R = rot(pitch=(-TAU * s.t / 6 if s.walk else 0), yaw=0.2)
    P = frame(c, I3)
    m.sphere(c, 0.235, "a")
    m.ellipsoid(P(0.13, -0.02, 0), (0.13, 0.13, 0.16), "b", k=0.02)
    g = 1.0 + 0.35 * max(-s.atk, 0) + 0.12 * s.s - 0.35 * s.dead
    n = 46
    for i in range(n):
        y = 1 - 2 * (i + 0.5) / n
        a = i * 2.39996
        d = V(math.sqrt(1 - y * y) * math.cos(a), y, math.sqrt(1 - y * y) * math.sin(a))
        d = R @ d
        if d[0] > 0.72:
            continue
        L = 0.3 * g * (1 if i % 3 else 1.35)
        m.capsule(c + d * 0.2, c + d * (0.2 + L * 0.72), 0.03, 0.014, "c")
        m.capsule(c + d * (0.2 + L * 0.7), c + d * (0.2 + L), 0.014, 0.003, "glow" if i % 3 == 0 else "white")
    eyes(m, P(0.22, 0.02, 0), 0.0, 0.075, 0.036)
    m.ellipsoid(P(0.255, -0.08, 0), (0.02, 0.02 + 0.03 * max(s.atk, 0), 0.03), "eye")
    m.hd, m.bk = (P(0, 0.1, 0), I3, 0.2), (P(0, 0, 0), I3, 0.24)
    return m


def clam(s):
    """A giant clam that walks on its foot and keeps a pearl for a tongue."""
    m = KModel()
    x = lunge(s, 0.16)
    hop = 0.14 * max(0, math.sin(TAU * s.t)) if s.walk else 0
    c = V(x, 0.14 + hop, 0)
    op = (0.42 + 0.06 * s.s + 0.5 * max(-s.atk, 0) - 0.34 * max(s.atk, 0)) * (1 - 0.9 * s.dead)
    for sign, tilt in ((-1, -0.05), (1, op)):
        R = rot(pitch=tilt)
        h = c + V(-0.3, 0.12, 0)
        F = frame(h, R)
        for q in range(9):                               # fluted ribs
            z = (q - 4) / 4
            L = 0.68 * math.cos(z * 0.95)
            mat = "a" if q % 2 == 0 else "c"
            m.capsule(F(0, 0.02 * sign, 0.07 * z), F(L * 0.55, 0.15 * sign * math.cos(z), 0.3 * z), 0.05, 0.085, mat, k=0.02)
            m.capsule(F(L * 0.55, 0.15 * sign * math.cos(z), 0.3 * z), F(L, 0.03 * sign, 0.4 * z), 0.085, 0.05, mat, k=0.02)
        m.ellipsoid(F(0.33, 0.02 * sign, 0), (0.3, 0.04, 0.3), "b", R=R)
    m.ellipsoid(c + V(0.0, 0.17, 0), (0.24, 0.07, 0.25), "b", k=0.03)
    if not s.dead:
        m.sphere(c + V(0.12 + 0.18 * max(s.atk, 0), 0.24, 0), 0.105, "glow")
        for z in (-1, 1):
            e = c + V(0.0, 0.33 + 0.15 * op, 0.13 * z)
            m.capsule(c + V(-0.03, 0.2, 0.1 * z), e, 0.028, 0.022, "b")
            m.sphere(e, 0.055, "white")
            m.sphere(e + V(0.038, 0.005, 0), 0.032, "eye")
    m.ellipsoid(c + V(0.0, -0.06, 0), (0.2, 0.08, 0.17), "b")
    m.hd, m.bk = (c + V(-0.05, 0.4, 0), I3, 0.16), (c + V(-0.1, 0.2, 0), I3, 0.26)
    return m


def organcrab(s):
    """Basso, the Drowned Organ: a hermit crab that moved into a cathedral organ."""
    m = KModel()
    x = lunge(s, 0.12)
    c = V(x, 0.34 + 0.025 * s.s - 0.16 * s.dead, 0)
    R = rot(roll=(0.03 * s.s if s.walk else 0) + 0.3 * s.dead, pitch=0.06 * s.atk)
    P = frame(c, R)
    m.ellipsoid(P(0.18, 0.02, 0), (0.3, 0.2, 0.32), "a", R=R)
    m.ellipsoid(P(0.2, -0.06, 0), (0.28, 0.14, 0.3), "b", R=R)
    # the organ
    m.box(P(-0.28, 0.22, 0), (0.3, 0.28, 0.46), "c", R=R, r=0.03)
    m.box(P(-0.28, 0.52, 0), (0.34, 0.04, 0.5), "gold", R=R, r=0.02)
    m.box(P(0.05, 0.3, 0), (0.07, 0.03, 0.34), "white", R=R, r=0.01)          # keyboard
    for q in range(9):
        m.box(P(0.07, 0.335, -0.3 + 0.075 * q), (0.04, 0.012, 0.014), "eye", R=R, r=0.004)
    play = TAU * s.t
    for row, (dx, n, hh) in enumerate(((-0.12, 7, 0.55), (-0.3, 8, 0.85), (-0.48, 9, 1.1))):
        for q in range(n):
            z = (q - (n - 1) / 2) * 0.98 / n
            h = hh * (0.62 + 0.38 * abs(math.cos(q * math.pi / (n - 1)))) + 0.03 * math.sin(play + q * 1.3 + row)
            a, b = P(dx, 0.52, z), P(dx, 0.52 + h, z)
            m.cyl(a, b, 0.05, "metal" if (q + row) % 2 else "gold")
            m.torus(b, 0.045, 0.014, "gold", axis=R @ Y)
            m.sphere(b, 0.03, "eye" if not s.atk > 0.2 else "glow")
            m.box(P(dx + 0.05, 0.6, z), (0.012, 0.035, 0.018), "eye", R=R, r=0.004)
    for z in (-1, 1):                                    # stained glass on the flanks
        for q, k in enumerate(("glow", "a", "glow")):
            m.ellipsoid(P(-0.42 + 0.14 * q, 0.24, 0.465 * z), (0.055, 0.15, 0.02), k, R=R)
            m.torus(P(-0.42 + 0.14 * q, 0.24, 0.465 * z), 0.07, 0.012, "gold", axis=R @ V(0, 0, 1))
        m.capsule(P(-0.55, 0.05, 0.4 * z), P(-0.62, 0.72, 0.5 * z), 0.05, 0.03, "b")
        m.sphere(P(-0.62, 0.78, 0.5 * z), 0.07, "glow")
        # eyes and claws
        m.capsule(P(0.32, 0.14, 0.11 * z), P(0.42, 0.42 + 0.02 * s.c, 0.14 * z), 0.032, 0.026, "a")
        m.sphere(P(0.43, 0.46 + 0.02 * s.c, 0.14 * z), 0.07, "white")
        m.sphere(P(0.48, 0.465 + 0.02 * s.c, 0.14 * z), 0.042, "eye")
        up = 0.45 * max(-s.atk, 0)
        k = 1.5 if z > 0 else 1.15
        e = P(0.5 + 0.2 * max(s.atk, 0), 0.06 + up, (0.58 - 0.2 * max(s.atk, 0)) * z)
        m.capsule(P(0.2, 0.02, 0.28 * z), e, 0.075, 0.085, "a")
        m.ellipsoid(e + V(0.1, 0.03, 0), (0.17 * k, 0.115 * k, 0.12 * k), "a")
        op = 0.08 * (1 - s.atk)
        m.capsule(e + V(0.16, 0.08 + op, 0), e + V(0.16 + 0.27 * k, 0.03 + op, -0.05 * z), 0.075 * k, 0.012, "a")
        m.capsule(e + V(0.16, -0.05, 0), e + V(0.14 + 0.25 * k, -0.04 - op * 0.4, -0.04 * z), 0.06 * k, 0.01, "b")
        for q in range(3):
            m.sphere(e + V(0.02 + 0.09 * q, 0.12 * k, 0.02 * z), 0.03, "white")
            u = TAU * (s.t + q / 3 + (0.5 if z > 0 else 0))
            st, lf = (0.1 * math.sin(u), 0.11 * max(0, math.cos(u))) if s.walk else (0, 0)
            hip = P(0.14 - 0.2 * q, -0.05, 0.28 * z)
            kn = hip + V(-0.03 * q, 0.16 + lf, 0.3 * z)
            m.capsule(hip, kn, 0.06, 0.05, "a")
            m.capsule(kn, V(hip[0] + st - 0.05 * q, 0.03 + lf, (abs(hip[2]) + 0.5) * z), 0.05, 0.012, "b")
    m.hd, m.bk = (P(0.2, 0.2, 0), R, 0.2), (P(-0.3, 0.3, 0), R, 0.4)
    return m


def tvhead(s):
    """A vending drone that has only ever wanted to sell you something."""
    m = KModel()
    x = lunge(s, 0.2)
    hop = 0.05 * abs(s.s) if s.walk else 0.012 * s.s
    R = rot(roll=(0.1 * s.s if s.walk else 0) + 1.45 * s.dead, pitch=0.14 * s.atk)
    c = V(x, 0.36 + hop - 0.16 * s.dead, 0)
    P = frame(c, R)
    m.box(P(0, 0, 0), (0.13, 0.15, 0.17), "b", R=R, r=0.04)
    m.box(P(0.12, 0.01, 0), (0.02, 0.09, 0.11), "metal", R=R, r=0.01)
    m.box(P(0.14, -0.04, 0), (0.012, 0.02, 0.07), "eye", R=R, r=0.004)
    for q in range(3):
        m.sphere(P(0.145, 0.05, -0.06 + 0.06 * q), 0.02, "glow")
    H = P(0.02, 0.42, 0)
    Q = frame(H, R @ rot(yaw=0.08 * s.s))
    RR = R @ rot(yaw=0.08 * s.s)
    m.capsule(P(0, 0.14, 0), H, 0.05, None, "metal")
    m.box(Q(0, 0.02, 0), (0.2, 0.22, 0.29), "a", R=RR, r=0.05)
    m.box(Q(0.185, 0.02, 0), (0.03, 0.175, 0.235), "eye", R=RR, r=0.03)
    if not s.dead:
        for z in (-1, 1):
            if s.atk > 0.2:                              # angry eyes
                m.capsule(Q(0.222, 0.1, 0.14 * z), Q(0.222, 0.04, 0.05 * z), 0.028, None, "glow")
            else:
                m.capsule(Q(0.222, 0.075, 0.1 * z), Q(0.222, 0.03, 0.1 * z), 0.03, None, "glow")
        m.capsule(Q(0.222, -0.07, -0.08), Q(0.222, -0.1 - 0.02 * s.s, 0), 0.02, None, "glow")
        m.capsule(Q(0.222, -0.1 - 0.02 * s.s, 0), Q(0.222, -0.07, 0.08), 0.02, None, "glow")
    m.box(Q(-0.2, 0.02, 0), (0.05, 0.13, 0.17), "b", R=RR, r=0.03)
    for z in (-1, 1):
        m.capsule(Q(-0.02, 0.23, 0.05 * z), Q(-0.06, 0.47 + 0.015 * s.c, 0.2 * z), 0.016, 0.01, "metal")
        m.sphere(Q(-0.06, 0.48 + 0.015 * s.c, 0.2 * z), 0.035, "c")
        hand = P(0.16 + 0.22 * max(s.atk, 0), 0.0 + 0.12 * s.atk, 0.25 * z)
        m.capsule(P(0, 0.08, 0.17 * z), hand, 0.035, 0.03, "metal")
        m.sphere(hand, 0.06, "c")
        u = TAU * (s.t + (0.5 if z > 0 else 0))
        st, lf = (0.12 * math.sin(u), 0.08 * max(0, math.cos(u))) if s.walk else (0, 0)
        ft = V(x + 0.02 + st, 0.045 + lf, 0.1 * z) if not s.dead else P(0.05, -0.33, 0.1 * z)
        m.capsule(P(0, -0.12, 0.09 * z), ft, 0.04, 0.035, "metal")
        m.ellipsoid(ft + V(0.03, -0.005, 0), (0.09, 0.045, 0.06), "c")
    m.hd, m.bk = (H, R, 0.26), (P(-0.04, 0.05, 0), R, 0.17)
    return m


def feline(s, rat=False):
    """A sleek cat with a lit tail; with rat=True a hunched sewer rat with a cable for a tail."""
    m = KModel()
    x = 0.22 * max(s.atk, 0) + 0.06 * min(s.atk, 0) - 0.08 * s.hurt
    by = (0.24 if rat else 0.34) + (0.035 * s.c if s.walk else 0.008 * s.s) - 0.05 * max(-s.atk, 0) - 0.12 * s.dead
    R = rot(pitch=(0.07 * s.s if s.walk else 0) + 0.12 * s.atk, roll=1.4 * s.dead)
    c = V(x, by, 0)
    P = frame(c, R)
    if rat:
        m.ellipsoid(P(-0.1, 0.05, 0), (0.24, 0.18, 0.17), "a", R=R)
        m.ellipsoid(P(0.13, 0.02, 0), (0.17, 0.13, 0.13), "a", k=0.06, R=R)
    else:
        m.capsule(P(-0.2, 0.0, 0), P(0.16, 0.03, 0), 0.115, 0.12, "a", k=0.03)
        for q in range(3):
            m.torus(P(-0.16 + 0.12 * q, 0.01, 0), 0.115, 0.014, "glow" if q == 1 else "b", axis=R @ V(1, 0, 0))
    H = P(0.32, 0.06 if rat else 0.2, 0)
    m.capsule(P(0.16, 0.04, 0), H, 0.1, 0.09, "a", k=0.04)
    m.ellipsoid(H, (0.13, 0.11, 0.12), "a", k=0.02, R=R)
    F = frame(H, R)
    if rat:
        m.capsule(F(0.06, -0.02, 0), F(0.24, -0.045, 0), 0.07, 0.03, "a", k=0.03)
        m.sphere(F(0.275, -0.04, 0), 0.028, "c")
        for z in (-1, 1):
            m.capsule(F(0.23, -0.07, 0.012 * z), F(0.235, -0.13, 0.012 * z), 0.013, None, "white")
    else:
        m.ellipsoid(F(0.1, -0.035, 0), (0.06, 0.045, 0.06), "b", k=0.02, R=R)
        m.sphere(F(0.155, -0.015, 0), 0.017, "c")
    for z in (-1, 1):
        if rat:
            m.ellipsoid(F(-0.04, 0.12, 0.1 * z), (0.03, 0.09, 0.08), "a", R=R)
            m.ellipsoid(F(-0.02, 0.12, 0.1 * z), (0.02, 0.065, 0.058), "c", R=R)
        else:
            m.capsule(F(-0.02, 0.07, 0.07 * z), F(-0.03, 0.21, 0.095 * z), 0.055, 0.008, "a", k=0.01)
            m.capsule(F(0.015, 0.08, 0.072 * z), F(0.0, 0.17, 0.092 * z), 0.03, 0.006, "c")
        m.ellipsoid(F(0.1, 0.035, 0.06 * z), (0.03, 0.03, 0.03), "glow", R=R)
        m.capsule(F(0.13, -0.03, 0.04 * z), F(0.13, -0.02 + 0.01 * s.s, 0.2 * z), 0.008, 0.004, "white")
        L = 0.11 if rat else 0.17
        for fx, ph in ((0.16, 0.0 if z < 0 else 0.5), (-0.22, 0.55 if z < 0 else 0.05)):
            u = TAU * (s.t + ph)
            st, lf = (0.15 * math.sin(u), 0.1 * max(0, math.cos(u))) if s.walk else (0, 0)
            hip = P(fx, -0.03, 0.085 * z)
            ft = V(x + fx + 0.02 + st + 0.14 * max(s.atk, 0) * (fx > 0), 0.03 + lf, 0.1 * z) if not s.dead else P(fx + 0.04, -0.3, 0.1 * z)
            kn, f2 = ik(hip, ft, L, L, pole=(-1 if fx < 0 else 0.6, 0.2, 0))
            m.capsule(hip, kn, 0.062, 0.042, "a", k=0.02)
            m.capsule(kn, f2, 0.038, 0.03, "b" if not rat else "a")
            m.ellipsoid(f2 + V(0.025, 0, 0), (0.05, 0.03, 0.038), "b")
    prev = P(-0.3, 0.04, 0)
    for q in range(1, 8):
        t = q / 7
        sw = 0.12 * math.sin(TAU * s.t + t * 3) * t
        n = P(-0.3 - 0.36 * t, 0.04 + (0.02 + 0.05 * math.sin(t * 9) if rat else 0.5 * t ** 1.5), sw)
        m.capsule(prev, n, 0.04 if not rat else 0.026, 0.036 if not rat else 0.024, ("c" if q % 2 else "eye") if rat else "a")
        prev = n
    m.sphere(prev, 0.055, "glow")
    if rat:
        m.box(P(-0.12, 0.24, 0), (0.11, 0.05, 0.09), "metal", R=R, r=0.02)
        m.sphere(P(-0.05, 0.3, 0.04), 0.025, "glow")
        m.capsule(P(-0.18, 0.28, -0.05), P(-0.24, 0.46, -0.07), 0.012, None, "metal")
    m.hd, m.bk = (H, R, 0.12), (P(-0.05, 0.05, 0), R, 0.17)
    return m


def neonrat(s):
    return feline(s, True)


def loader(s):
    """A cargo mech with lifting forks and a worried little cab."""
    m = KModel()
    x = lunge(s, 0.14)
    by = 0.74 + (0.03 * abs(s.s) if s.walk else 0.01 * s.s) - 0.32 * s.dead
    R = rot(roll=(0.05 * s.s if s.walk else 0) + 0.35 * s.dead, pitch=0.1 * s.atk + 0.25 * s.dead)
    c = V(x, by, 0)
    P = frame(c, R)
    m.box(P(-0.04, 0.05, 0), (0.24, 0.2, 0.3), "a", R=R, r=0.05)
    m.box(P(0.16, 0.2, 0), (0.15, 0.17, 0.2), "a", R=R, r=0.05)
    m.box(P(0.28, 0.22, 0), (0.05, 0.11, 0.155), "glow", R=R, r=0.03)
    m.box(P(0.24, 0.02, 0), (0.05, 0.05, 0.2), "eye", R=R, r=0.01)
    for q in range(5):                                   # hazard stripes
        m.box(P(0.292, 0.02, -0.16 + 0.08 * q), (0.006, 0.045, 0.02), "gold", R=R @ rot(roll=0.0), r=0.003)
    m.cyl(P(-0.3, 0.05, 0.14), P(-0.3, 0.5, 0.14), 0.05, "metal")
    m.cyl(P(-0.3, 0.05, -0.14), P(-0.3, 0.42, -0.14), 0.05, "metal")
    m.sphere(P(0.12, 0.42, 0), 0.06, "c")
    m.cyl(P(0.12, 0.36, 0), P(0.12, 0.39, 0), 0.08, "metal")
    for z in (-1, 1):
        up = 0.5 * max(-s.atk, 0) - 0.28 * max(s.atk, 0)
        sh = P(0.0, 0.14, 0.38 * z)
        m.sphere(sh, 0.13, "metal")
        el = P(0.12, -0.08 + up * 0.6, 0.5 * z)
        m.capsule(sh, el, 0.085, 0.075, "a")
        ha = P(0.38 + 0.12 * max(s.atk, 0), -0.12 + up, 0.46 * z)
        m.capsule(el, ha, 0.09, 0.09, "b")
        m.box(ha + V(0.05, 0, 0), (0.05, 0.1, 0.12), "metal", r=0.02)
        for q in (-1, 1):
            m.box(ha + V(0.24, -0.07, 0.07 * q), (0.17, 0.025, 0.03), "gold", r=0.01)
        u = TAU * (s.t + (0.5 if z > 0 else 0))
        st, lf = (0.15 * math.sin(u), 0.11 * max(0, math.cos(u))) if s.walk else (0, 0)
        hip = P(-0.04, -0.14, 0.2 * z)
        ft = V(x - 0.02 + st, 0.09 + lf, 0.25 * z)
        kn, f2 = ik(hip, ft, 0.34, 0.34, pole=(1, 0.1, 0))
        m.capsule(hip, kn, 0.09, 0.075, "b")
        m.sphere(kn, 0.085, "metal")
        m.capsule(kn, f2, 0.07, 0.09, "a")
        m.box(f2 + V(0.04, -0.045, 0), (0.17, 0.05, 0.12), "b", r=0.02)
    m.hd, m.bk = (P(0.12, 0.3, 0), R, 0.2), (P(-0.1, 0.1, 0), R, 0.3)
    return m


def luckycat(s):
    """Manekitron: the lucky cat of the Warrens, four storeys of good fortune."""
    m = KModel()
    x = lunge(s, 0.1)
    by = 0.62 + 0.015 * s.s + (0.03 * abs(s.s) if s.walk else 0) - 0.2 * s.dead
    R = rot(roll=(0.05 * s.s if s.walk else 0) + 0.4 * s.dead, pitch=0.05 * s.atk)
    P = frame(V(x, by, 0), R)
    m.ellipsoid(P(-0.05, -0.08, 0), (0.42, 0.5, 0.44), "a", R=R)
    m.ellipsoid(P(0.13, -0.12, 0), (0.29, 0.38, 0.33), "white", k=0.02, R=R)
    H = P(0.05, 0.62, 0)
    HR = R @ rot(roll=0.06 * s.s)
    Q = frame(H, HR)
    m.ellipsoid(H, (0.38, 0.33, 0.42), "a", k=0.04, R=HR)
    m.torus(P(0.03, 0.34, 0), 0.31, 0.055, "c", axis=R @ V(0.12, 1, 0))
    m.sphere(P(0.35, 0.27, 0), 0.095, "gold")
    m.capsule(P(0.44, 0.25, -0.03), P(0.44, 0.25, 0.03), 0.014, None, "eye")
    # the coin
    co = P(0.42 + 0.03 * max(s.atk, 0), -0.12, 0.1)
    m.ellipsoid(co, (0.035, 0.24, 0.155), "gold", R=R)
    m.ellipsoid(co + R @ V(0.02, 0, 0), (0.025, 0.19, 0.11), "glow", R=R)
    for q in (-1, 0, 1):
        m.box(co + R @ V(0.043, 0.07 * q, 0), (0.008, 0.014, 0.05), "gold", R=R, r=0.004)
    for z in (-1, 1):
        m.capsule(Q(-0.02, 0.2, 0.25 * z), Q(-0.04, 0.5, 0.31 * z), 0.14, 0.025, "a", k=0.03)
        m.capsule(Q(0.05, 0.23, 0.255 * z), Q(0.02, 0.41, 0.3 * z), 0.08, 0.02, "c")
        if s.dead or s.hurt:
            m.capsule(Q(0.33, 0.05, 0.1 * z), Q(0.31, 0.05, 0.22 * z), 0.022, None, "eye")
        elif s.atk > 0.2:
            m.ellipsoid(Q(0.325, 0.05, 0.165 * z), (0.05, 0.085, 0.075), "glow", R=HR)
            m.ellipsoid(Q(0.37, 0.05, 0.165 * z), (0.02, 0.07, 0.014), "eye", R=HR)
        else:                                            # smiling closed eyes
            m.capsule(Q(0.335, 0.03, 0.08 * z), Q(0.335, 0.09, 0.15 * z), 0.02, None, "eye")
            m.capsule(Q(0.335, 0.09, 0.15 * z), Q(0.3, 0.03, 0.22 * z), 0.02, None, "eye")
        m.ellipsoid(Q(0.335, -0.075, 0.055 * z), (0.05, 0.05, 0.07), "white", k=0.02, R=HR)
        m.ellipsoid(Q(0.28, -0.05, 0.24 * z), (0.03, 0.035, 0.055), "c", R=HR)
        for q in range(2):
            m.capsule(Q(0.32, -0.05 - 0.05 * q, 0.14 * z), Q(0.27, -0.03 - 0.09 * q, 0.46 * z), 0.011, 0.005, "eye")
        # paws at the bottom
        u = TAU * (s.t + (0.5 if z > 0 else 0))
        st, lf = (0.13 * math.sin(u), 0.1 * max(0, math.cos(u))) if s.walk else (0, 0)
        ft = V(x + 0.17 + st, 0.13 + lf, 0.29 * z)
        m.capsule(P(0.0, -0.35, 0.27 * z), ft, 0.19, 0.15, "a", k=0.04)
        m.ellipsoid(ft + V(0.1, -0.02, 0), (0.17, 0.12, 0.16), "white", k=0.02)
        for q in (-1, 0, 1):
            m.sphere(ft + V(0.255, 0.0, 0.07 * q), 0.03, "c")
        m.box(P(-0.38, 0.05, 0.2 * z), (0.06, 0.18, 0.1), "metal", R=R, r=0.02)
        m.sphere(P(-0.45, 0.1, 0.2 * z), 0.06, "glow")
    m.sphere(Q(0.385, -0.03, 0), 0.03, "c")
    # the beckoning paw, on the left; the right one holds the coin
    wave = 0.5 * s.s * (1 - abs(s.atk)) - 1.3 * max(s.atk, 0) + 0.4 * max(-s.atk, 0)
    sh, el = P(0.05, 0.16, -0.42), P(0.12, 0.42, -0.66)
    d = V(math.sin(-wave * 0.9) * 0.36 + 0.05, math.cos(wave * 0.9) * 0.36, -0.02)
    pw = el + R @ d
    m.capsule(sh, el, 0.14, 0.12, "a", k=0.04)
    m.capsule(el, pw, 0.12, 0.13, "a", k=0.03)
    m.ellipsoid(pw + R @ (d * 0.2), (0.15, 0.15, 0.15), "white", k=0.02)
    m.torus(el + R @ (d * 0.4), 0.13, 0.03, "gold", axis=R @ d)
    for q in (-1, 0, 1):
        m.sphere(pw + R @ (d * 0.35) + R @ V(0.1, 0.0, 0.07 * q), 0.035, "c")
    m.capsule(P(0.0, 0.1, 0.42), co + R @ V(-0.02, -0.02, 0.1), 0.13, 0.11, "a", k=0.04)
    m.ellipsoid(co + R @ V(0.0, -0.05, 0.13), (0.1, 0.1, 0.08), "white", R=R)
    prev = P(-0.42, -0.3, 0)
    for q in range(1, 7):
        t = q / 6
        n = P(-0.42 - 0.24 * math.sin(t * 2.6), -0.3 + 0.75 * t, 0.2 * math.sin(TAU * s.t + t * 2) * t)
        m.capsule(prev, n, 0.085, 0.08, "a" if q % 2 else "c")
        prev = n
    m.sphere(prev, 0.1, "glow")
    m.hd, m.bk = (H, HR, 0.38), (P(-0.1, 0, 0), R, 0.45)
    return m


def heartstone(s):
    """The Heartstone of Starfall Keep: a crystal heart caught in golden ribs above its anvil."""
    m = KModel()
    m.box((0, 0.1, 0), (0.6, 0.1, 0.6), "b", r=0.04)
    m.box((0, 0.26, 0), (0.46, 0.08, 0.46), "b", r=0.03)
    m.torus((0, 0.35, 0), 0.4, 0.04, "gold")
    f = 0.05 * s.s
    if s.dead:
        for q in range(9):
            a = q * 2.4
            m.cyl((0.3 * math.cos(a), 0.36, 0.3 * math.sin(a)), (0.46 * math.cos(a), 0.62 - 0.02 * q, 0.46 * math.sin(a)), 0.1, "a", r2=0.01)
    else:
        c = V(0.05 * s.hurt, 1.02 + f, 0)
        pulse = 1 + 0.03 * s.c
        for z in (-1, 1):
            m.ellipsoid(c + V(0, 0.16, 0.145 * z), (0.22 * pulse, 0.25 * pulse, 0.24 * pulse), "a", k=0.02)
        m.cyl(c + V(0, 0.12, 0), c + V(0, -0.44, 0), 0.37 * pulse, "a", r2=0.02, k=0.04)
        m.sphere(c + V(0.19, 0.1, 0.0), 0.12, "glow", k=0.02)
        for q in range(5):
            a = q * TAU / 5 + 0.3
            m.cyl(c + V(0.1 * math.cos(a), 0.2, 0.1 * math.sin(a)), c + V(0.33 * math.cos(a), 0.55 + 0.06 * (q % 2), 0.33 * math.sin(a)), 0.09, "glow" if q % 2 else "a", r2=0.004)
        for q in range(4):
            a = q * TAU / 4 + 0.785
            p = V(0.42 * math.cos(a), 0.34, 0.42 * math.sin(a))
            for j in range(1, 9):
                t = j / 8
                r = 0.42 + 0.17 * math.sin(t * 3.0)
                n = V(r * math.cos(a), 0.34 + 1.02 * t, r * math.sin(a))
                m.capsule(p, n, 0.045 - 0.02 * t, None, "gold")
                p = n
            m.sphere(p, 0.05, "glow")
        b = TAU * s.t
        for q in range(3):
            a = b / 3 + q * TAU / 3
            m.cyl((0.78 * math.cos(a), 0.9 + f + 0.1 * math.sin(b + q), 0.78 * math.sin(a)), (0.78 * math.cos(a), 1.12 + f + 0.1 * math.sin(b + q), 0.78 * math.sin(a)), 0.07, "glow", r2=0.004)
    m.hd, m.bk = (V(0, 1.4, 0), I3, 0.2), (V(0, 1.0, 0), I3, 0.3)
    return m


def skybear(s):
    """A great bear the colour of night, with a constellation lit along its back."""
    m = KModel()
    up = max(s.atk, 0)                                    # rears up to strike
    x = 0.16 * up + 0.08 * min(s.atk, 0) - 0.08 * s.hurt
    by = 0.5 + (0.03 * s.c if s.walk else 0.012 * s.s) + 0.1 * up - 0.26 * s.dead
    R = rot(pitch=(0.05 * s.s if s.walk else 0) - 0.42 * up + 0.12 * max(-s.atk, 0), roll=1.4 * s.dead)
    c = V(x, by, 0)
    P = frame(c, R)
    m.ellipsoid(P(-0.2, 0.02, 0), (0.33, 0.29, 0.28), "a", R=R)
    m.ellipsoid(P(0.14, 0.07, 0), (0.29, 0.3, 0.27), "a", k=0.08, R=R)
    m.ellipsoid(P(0.08, 0.27, 0), (0.17, 0.12, 0.15), "a", k=0.09, R=R)        # shoulder hump
    m.ellipsoid(P(0.33, -0.02, 0), (0.15, 0.17, 0.16), "b", k=0.05, R=R)       # pale chest
    m.sphere(P(-0.52, 0.12, 0), 0.075, "a", k=0.03)
    H = P(0.5, 0.2 - 0.03 * s.c * s.walk, 0)
    m.capsule(P(0.26, 0.14, 0), H, 0.2, 0.17, "a", k=0.05)
    m.ellipsoid(H, (0.2, 0.18, 0.2), "a", k=0.03, R=R)
    F = frame(H, R)
    m.capsule(F(0.12, -0.05, 0), F(0.24, -0.065, 0), 0.105, 0.085, "b", k=0.03)
    m.ellipsoid(F(0.325, -0.03, 0), (0.035, 0.032, 0.045), "eye", R=R)
    if up > 0.2:
        m.ellipsoid(F(0.22, -0.16, 0), (0.09, 0.03, 0.06), "b", R=R @ rot(pitch=-0.3))
        m.ellipsoid(F(0.23, -0.125, 0), (0.07, 0.03, 0.05), "eye", R=R)
        for z in (-1, 1):
            m.capsule(F(0.28, -0.1, 0.045 * z), F(0.285, -0.16, 0.045 * z), 0.014, 0.004, "white")
    for z in (-1, 1):
        m.sphere(F(-0.03, 0.17, 0.14 * z), 0.075, "a", k=0.01)
        m.sphere(F(0.015, 0.17, 0.14 * z), 0.046, "c")
        m.ellipsoid(F(0.165, 0.045, 0.085 * z), (0.03, 0.035, 0.03), "glow", R=R)
        for fx, ph in ((0.2, 0.0 if z < 0 else 0.5), (-0.3, 0.55 if z < 0 else 0.05)):
            u = TAU * (s.t + ph)
            st, lf = (0.15 * math.sin(u), 0.1 * max(0, math.cos(u))) if s.walk else (0, 0)
            hip = P(fx, -0.1, 0.17 * z)
            if s.dead:
                ft = P(fx + 0.05, -0.42, 0.18 * z)
            elif fx > 0 and up:
                ft = V(x + fx + 0.02 + 0.34 * up, 0.05 + (0.75 if z > 0 else 0.5) * up, 0.2 * z)
            else:
                ft = V(x + fx + 0.02 + st, 0.05 + lf, 0.19 * z)
            kn, f2 = ik(hip, ft, 0.25, 0.25, pole=(-1 if fx < 0 else 0.7, 0.2, 0))
            m.capsule(hip, kn, 0.145, 0.11, "a", k=0.05)
            m.capsule(kn, f2, 0.11, 0.095, "a", k=0.03)
            m.ellipsoid(f2 + V(0.045, 0, 0), (0.12, 0.055, 0.1), "b", k=0.02)
            for q in (-1, 0, 1):
                m.capsule(f2 + V(0.14, 0.0, 0.045 * q), f2 + V(0.2, -0.02, 0.05 * q), 0.018, 0.005, "white")
    stars = [P(0.3, 0.37, 0.05), P(0.1, 0.41, -0.06), P(-0.08, 0.33, 0.07), P(-0.26, 0.31, -0.05), P(-0.42, 0.22, 0.05)]
    for q, a in enumerate(stars):
        m.sphere(a, 0.045 + 0.012 * math.sin(TAU * s.t + q * 1.7), "glow")
        if q:
            m.capsule(stars[q - 1], a, 0.013, None, "glow")
    m.hd, m.bk = (H, R, 0.19), (P(0, 0.1, 0), R, 0.29)
    return m


NEW = {
    "heartstone": sp(heartstone, (15, (0.34, 0.84), 0.2), (265, (0.24, 0.62), 0.05), glow=350, k=1.35),
    # ---- The Sunken Choir
    "lanternfish": sp(lantern, (250, (0.2, 0.58), 0.09), (200, (0.36, 0.78), 0.08), (330, (0.34, 0.74), 0.15), glow=85, k=1.05),
    "spinechant": sp(urchin, (305, (0.24, 0.6), 0.13), (320, (0.5, 0.9), 0.08), (290, (0.16, 0.5), 0.1), glow=190, k=1.05),
    "brineprancer": sp(seahorse, (55, (0.42, 0.9), 0.14), (30, (0.36, 0.76), 0.15), (190, (0.4, 0.86), 0.12), 180, 1.25),
    "inkscholar": sp(octopus, (15, (0.32, 0.78), 0.16), (355, (0.26, 0.62), 0.15), (40, (0.6, 0.95), 0.07), glow=70, k=1.05),
    "pearlmaw": sp(clam, (285, (0.36, 0.84), 0.08), (10, (0.44, 0.86), 0.12), (195, (0.3, 0.76), 0.1), glow=210, k=1.05),
    "voltaiceel": sp(serpent, (265, (0.2, 0.56), 0.13), (185, (0.45, 0.88), 0.12), (95, (0.5, 0.94), 0.16), 100, 0.92),
    "basso": sp(organcrab, (20, (0.28, 0.72), 0.16), (45, (0.36, 0.76), 0.1), (300, (0.18, 0.46), 0.09), 195, 1.5, metal=85, mlight=(0.34, 0.95)),
    # ---- The Neon Warrens
    "spambot": sp(tvhead, (350, (0.4, 0.84), 0.15), (270, (0.22, 0.52), 0.06), (185, (0.4, 0.86), 0.13), glow=185, k=1.1),
    "neonrat": sp(neonrat, (290, (0.18, 0.5), 0.05), (280, (0.12, 0.34), 0.04), (345, (0.42, 0.82), 0.16), glow=140, k=1.15),
    "glitchcat": sp(feline, (280, (0.14, 0.42), 0.07), (285, (0.24, 0.6), 0.09), (345, (0.44, 0.84), 0.17), glow=190, k=1.2),
    "roachnine": sp(M.crawler, (35, (0.22, 0.58), 0.1), (40, (0.14, 0.4), 0.06), glow=345, k=1.1, metal=60, mlight=(0.22, 0.7)),
    "holosiren": sp(M.icewraith, (190, (0.4, 0.94), 0.13), (330, (0.36, 0.84), 0.17), glow=330, k=1.1, gear=("rings",), metal=200, mlight=(0.4, 0.98)),
    "loadmaster": sp(loader, (75, (0.4, 0.88), 0.15), (265, (0.18, 0.44), 0.04), (25, (0.44, 0.84), 0.19), glow=185, k=1.2),
    "riotunit": sp(M.walker, (255, (0.2, 0.56), 0.07), (260, (0.14, 0.36), 0.04), glow=20, k=1.35, gear=("tank",), metal=250, mlight=(0.26, 0.82)),
    "manekitron": sp(luckycat, (85, (0.62, 0.99), 0.03), (30, (0.3, 0.7), 0.15), (20, (0.42, 0.8), 0.2), glow=75, k=1.55),
    # ---- spirits that answer a Wildcaller (not monsters)
    "spiritwolf": sp(M.rustwolf, (180, (0.42, 0.96), 0.1), (200, (0.3, 0.7), 0.11), glow=165, k=1.0, metal=170, mlight=(0.5, 0.99)),
    "spiritmoth": sp(M.bat, (150, (0.5, 0.97), 0.1), (90, (0.6, 0.98), 0.06), (170, (0.45, 0.94), 0.12), 95, 0.95, ("halo",)),
    "spiritbear": sp(skybear, (255, (0.24, 0.68), 0.12), (200, (0.42, 0.92), 0.08), (300, (0.4, 0.8), 0.14), glow=175, k=1.45),
}
M.SPECIES.update(NEW)
NEW_HU = {
    "keepguard": dict(style="slash", outfit="plate", c1=(265, (0.22, 0.54), 0.05), c2=(25, (0.38, 0.74), 0.18), glow=30, metal=250, mlight=(0.24, 0.84), hat="crownhelm", pads="grand", weapon="starblade", off="kite", back="cape", tabard="c2", boot="metal", skinhue=50),
    "chorister": dict(style="staff", outfit="robe", c1=(210, (0.3, 0.76), 0.08), c2=(300, (0.26, 0.62), 0.11), glow=190, metal=80, hat="hood", mask="c2", sleeve="c1", weapon="staff", pads="mantle", back="ragged", core=True, skinhue=185),
    "tideguard": dict(style="slash", outfit="plate", c1=(195, (0.26, 0.62), 0.09), c2=(35, (0.4, 0.78), 0.14), glow=185, metal=180, mlight=(0.28, 0.84), hat="crownhelm", pads="grand", weapon="starblade", off="kite", back="longcape", tabard="c2", boot="metal", skinhue=190),
    "streetronin": dict(style="slash", outfit="coat", c1=(280, (0.16, 0.42), 0.07), c2=(345, (0.4, 0.8), 0.19), glow=345, hat="visor", mask="c2", weapon="starblade", trim="c2", skirt="c1", pads="plate", strap="leather", skinhue=60),
    "chromepunk": dict(style="bow", outfit="tunic", c1=(190, (0.28, 0.72), 0.13), c2=(320, (0.38, 0.82), 0.18), glow=140, hat="goggles", mask="c2", weapon="bow", back="pack", strap="leather", skirt="c2", pads="small", skinhue=40),
}
M.HUMANOID.update(NEW_HU)
NEW_NPC = {
    "cantor": dict(style="staff", outfit="robe", c1=(200, (0.5, 0.94), 0.05), c2=(80, (0.45, 0.88), 0.12), glow=190, hat="halocrown", weapon="staff", sleeve="c1", pads="mantle", back="cape", cape="c2", sex="f", fhair="long", bare=True, hair=(185, (0.4, 0.86), 0.1)),
    "fixer": dict(style="none", outfit="coat", c1=(345, (0.32, 0.72), 0.17), c2=(185, (0.4, 0.86), 0.13), glow=185, hat="visor", trim="c2", skirt="c1", strap="leather", sex="f", fhair="bob", bare=True, hair=(185, (0.45, 0.9), 0.14)),
    "noodler": dict(style="none", outfit="tunic", c1=(25, (0.36, 0.76), 0.17), c2=(80, (0.55, 0.95), 0.05), glow=70, hat="bandana", skirt="c2", sex="m", bare=True, hair=(280, (0.18, 0.46), 0.04)),
    "steward": dict(style="none", outfit="coat", c1=(165, (0.28, 0.64), 0.09), c2=(80, (0.5, 0.9), 0.12), glow=80, hat="cap", trim="gold", skirt="c1", strap="leather", sex="f", fhair="bob", bare=True, hair=(30, (0.34, 0.7), 0.13)),
    "warmaster": dict(style="slash", outfit="plate", c1=(25, (0.3, 0.64), 0.17), c2=(280, (0.16, 0.4), 0.06), glow=70, metal=70, mlight=(0.3, 0.92), hat="crownhelm", pads="grand", back="longcape", tabard="c1", weapon="runesword", off="tower", sex="m", bare=True, hair=(60, (0.5, 0.92), 0.05)),
}
M.NPCS.update(NEW_NPC)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        preview(sys.argv[2], sys.argv[3:])
    else:
        main(sys.argv[1:] or [*NEW, *NEW_HU, *NEW_NPC])
