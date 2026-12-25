"""Ninth book of monsters: the hotel that only goes down. Everything in it has been told that the guest is always right, and has had enough.
`python hotel.py [names]` renders, `python hotel.py preview out.png sp:minibar:idle:0:2 ...` shows a few frames."""
import sys

import china  # noqa: F401  registers everything before it
import monsters as M
from bestiary import *
from folk import one, GREY, STRAW, RUST, INK
from china import dish, eyes, Y3

ZA = V(0, 0, 1)
XA = V(1, 0, 0)


def feet(m, s, P, pts, mat, r=0.04, up=0.05):
    for q, (a, h, b) in enumerate(pts):
        u = TAU * (s.t + q * 0.5 + (q // 2) * 0.25)
        lf = up * max(0, math.sin(u)) if s.walk else 0
        fx = 0.06 * math.cos(u) if s.walk else 0
        hip = P(a, h, b)
        ft = V(hip[0] + fx, 0.03 + lf, hip[2] * 1.08)
        m.capsule(hip, ft, r, r * 0.9, mat)
        m.ellipsoid(ft + V(0.03, 0, 0), (r * 1.7, r * 0.8, r * 1.2), mat)


def towelswan(s):
    """Folded by hand, every morning, for nobody."""
    m = KModel()
    x = lunge(s, 0.34)
    y = 0.36 + 0.03 * s.s + (0.1 * abs(s.s) if s.walk else 0) - 0.16 * s.dead
    R = rot(roll=0.06 * s.s + 1.0 * s.dead, pitch=-0.2 * s.atk)
    P = frame(V(x, y, 0), R)
    m.ellipsoid(P(-0.04, -0.06, 0), (0.33, 0.2, 0.24), "a", R=R)
    for q in range(3):
        m.torus(P(-0.05 - 0.02 * q, -0.1 + 0.07 * q, 0), 0.26 - 0.05 * q, 0.03, "b" if q == 1 else "a", axis=R @ Y3)
    for z in (-1, 1):
        fl = 0.35 * s.s * (1 if s.walk else 0.4) + 0.9 * max(s.atk, 0)
        for q in range(4):
            a = P(-0.02 - 0.07 * q, 0.02 + 0.03 * q, 0.2 * z)
            b = P(-0.24 - 0.09 * q, 0.2 + 0.09 * q + 0.14 * fl, (0.3 + 0.03 * q + 0.1 * fl) * z)
            m.capsule(a, b, 0.075, 0.035, "b" if q % 2 else "a", k=0.02)
    pts = [P(0.24, 0.0, 0), P(0.36, 0.16, 0), P(0.27, 0.36, 0), P(0.3, 0.54, 0), P(0.42 + 0.12 * max(s.atk, 0), 0.6 - 0.08 * max(s.atk, 0), 0)]
    for q, (a, b) in enumerate(zip(pts, pts[1:])):
        m.capsule(a, b, 0.095 - 0.012 * q, 0.085 - 0.012 * q, "a", k=0.03)
        m.torus((a + b) / 2, 0.088 - 0.011 * q, 0.012, "b", axis=unit(b - a))
    h = pts[-1]
    m.capsule(h, h + R @ V(0.16, -0.04, 0), 0.05, 0.016, "c")
    for z in (-1, 1):
        m.sphere(h + R @ V(0.03, 0.04, 0.06 * z), 0.022, "eye")
        m.capsule(h + R @ V(0.05, 0.085, 0.03 * z), h + R @ V(0, 0.09, 0.075 * z), 0.013, None, "eye")
    m.ellipsoid(P(-0.02, 0.17, 0), (0.06, 0.025, 0.045), "glow", R=R)
    m.hd, m.bk = (h, R, 0.12), (P(-0.12, 0.08, 0), R, 0.24)
    return m


def welcomemat(s):
    """It says WELCOME. It does not say to what."""
    m = KModel()
    x = lunge(s, 0.3)
    w = TAU * s.t
    op = 0.35 + 0.1 * s.s + 0.8 * max(s.atk, 0) + 0.35 * max(-s.atk, 0) - 0.3 * s.dead
    for i in range(6):
        for j in range(5):
            a, b = -0.42 + 0.12 * i, -0.3 + 0.15 * j
            y = 0.06 + (0.05 * (1 + math.sin(w * (1 if s.walk else 0.5) - i * 0.9)) if not s.dead else 0)
            m.box(V(x + a, y, b), (0.068, 0.03, 0.082), "b" if i in (0, 5) or j in (0, 4) else "a", r=0.02, k=0.01)
    RL = rot(pitch=op)
    L = frame(V(x - 0.36, 0.13, 0), RL)
    for i in range(6):
        for j in range(5):
            m.box(L(0.06 + 0.12 * i, 0.02, -0.3 + 0.15 * j), (0.068, 0.028, 0.082), "b" if i in (0, 5) or j in (0, 4) else "a", R=RL, r=0.02, k=0.01)
    for q in range(7):
        z = -0.27 + 0.09 * q
        m.capsule(L(0.7, -0.01, z), L(0.71, -0.1 - 0.03 * (q % 2), z), 0.032, 0.006, "white")
        m.capsule(V(x + 0.24, 0.09, z + 0.04), V(x + 0.25, 0.18, z + 0.04), 0.028, 0.006, "white")
    for q, (i, j) in enumerate(((0.2, -0.16), (0.2, 0.0), (0.2, 0.16), (0.34, -0.08), (0.34, 0.08))):
        m.box(L(i, 0.055, j), (0.04, 0.008, 0.05), "c", R=RL, r=0.008)
    for z in (-1, 1):
        m.sphere(L(0.56, 0.08, 0.14 * z), 0.07, "white")
        m.sphere(L(0.61, 0.1, 0.135 * z), 0.036, "eye")
    for j in range(9):
        m.capsule(V(x - 0.48, 0.05, -0.32 + 0.08 * j), V(x - 0.57, 0.02, -0.34 + 0.085 * j), 0.018, 0.008, "c")
    m.ellipsoid(V(x, 0.11, 0), (0.2, 0.02, 0.16), "glow")
    m.hd, m.bk = (L(0.55, 0.12, 0), RL, 0.16), (L(0.2, 0.08, 0), RL, 0.2)
    return m


def laundrychute(s):
    """A brass mouth in the wall, that somebody has taught to walk. It has not learned yet."""
    m = KModel()
    sh = 0.03 * s.s + 0.07 * abs(s.atk)
    R = rot(pitch=0.1 * s.s * 0.4 + 0.5 * s.dead)
    P = frame(V(sh, 0.55 - 0.2 * s.dead, 0), R)
    m.box(P(0, 0, 0), (0.26, 0.55, 0.4), "a", R=R, r=0.05)
    m.box(P(0.03, 0.56, 0), (0.3, 0.06, 0.45), "metal", R=R, r=0.03)
    m.box(P(0.24, 0.14, 0), (0.06, 0.27, 0.32), "eye", R=R, r=0.03)
    RD = R @ rot(pitch=-0.55 - 0.1 * s.s - 0.5 * max(s.atk, 0))
    m.box(P(0.38, -0.16, 0), (0.05, 0.2, 0.33), "metal", R=RD, r=0.03)
    for z, c in ((-0.18, "c"), (0.02, "b"), (0.19, "c")):
        m.capsule(P(0.2, 0.06, z), P(0.42, -0.02 - 0.04 * s.s, z + 0.03), 0.1, 0.085, c)
    m.box(P(0.27, -0.42, 0), (0.03, 0.05, 0.16), "metal", R=R, r=0.02)
    return m


def minibar(s):
    """One small bottle of water: forty credits. It is not sorry."""
    m = KModel()
    x = lunge(s, 0.24)
    y = 0.42 + 0.02 * s.s - 0.14 * s.dead
    R = rot(roll=(0.08 * s.s if s.walk else 0) + 1.1 * s.dead, pitch=0.14 * min(s.atk, 0))
    P = frame(V(x, y, 0), R)
    m.box(P(0, 0, 0), (0.23, 0.3, 0.27), "a", R=R, r=0.045)
    m.box(P(0.2, 0.0, 0), (0.05, 0.25, 0.22), "eye", R=R, r=0.02)
    m.box(P(0.215, -0.02, 0), (0.05, 0.012, 0.21), "metal", R=R, r=0.006)
    for q, (h, z, c) in enumerate(((0.04, -0.13, "c"), (0.04, -0.03, "glow"), (0.05, 0.08, "b"), (-0.18, -0.1, "glow"), (-0.18, 0.02, "c"), (-0.18, 0.13, "b"))):
        m.capsule(P(0.24, h - 0.01, z), P(0.24, h + 0.07, z), 0.036, 0.034, c)
        m.capsule(P(0.24, h + 0.08, z), P(0.24, h + 0.13, z), 0.015, None, c)
    a = 0.55 + 0.12 * s.s + 1.0 * max(s.atk, 0)
    RD = R @ rot(yaw=a)
    D_ = frame(P(0.24, 0, 0.26), RD)
    m.box(D_(0.02, 0, -0.25), (0.035, 0.29, 0.25), "a", R=RD, r=0.03)
    m.capsule(D_(0.075, -0.1, -0.44), D_(0.075, 0.12, -0.44), 0.02, None, "metal")
    for z in (-1, 1):
        m.sphere(P(0.12, 0.35, 0.12 * z), 0.075, "white")
        m.sphere(P(0.18, 0.355, 0.115 * z), 0.04, "eye")
        m.capsule(P(0.14, 0.43, 0.19 * z), P(0.19, 0.4, 0.05 * z), 0.02, None, "b")
    for q in range(4):
        f = (s.t + q / 4) % 1
        m.sphere(P(0.32 + 0.16 * f, -0.2 - 0.05 * f, -0.12 + 0.09 * q), 0.05 * (1 - f) + 0.012, "white")
    feet(m, s, P, ((0.1, -0.28, 0.16), (0.1, -0.28, -0.16), (-0.12, -0.28, 0.16), (-0.12, -0.28, -0.16)), "metal", 0.035)
    m.hd, m.bk = (P(0, 0.33, 0), R, 0.18), (P(-0.22, 0.05, 0), R, 0.24)
    return m


def dustdevourer(s):
    """It was only ever asked to do the stairs."""
    m = KModel()
    x = lunge(s, 0.1)
    R = rot(roll=1.1 * s.dead)
    P = frame(V(x - 0.16, 0.26 + 0.015 * s.s - 0.05 * s.dead, 0), R)
    puff = 1 + 0.08 * s.s + 0.16 * max(-s.atk, 0)
    m.ellipsoid(P(-0.06, 0.04, 0), (0.27 * puff, 0.23 * puff, 0.24 * puff), "a", R=R)
    m.torus(P(-0.06, 0.02, 0), 0.25 * puff, 0.032, "metal", axis=R @ Y3)
    m.ellipsoid(P(-0.12, 0.2, 0), (0.15, 0.1, 0.13), "c", R=R)
    for z in (-1, 1):
        for a in (-0.2, 0.12):
            m.torus(P(a, -0.17, 0.2 * z), 0.06, 0.03, "b", axis=R @ ZA)
    p = P(0.16, 0.06, 0)
    n = 9
    for q in range(n):
        u = (q + 1) / n
        up = math.sin(u * math.pi * 0.92) * (0.62 - 0.3 * max(s.atk, 0) - 0.5 * s.dead)
        e = P(0.16 + 0.5 * u + 0.22 * max(s.atk, 0) * u - 0.15 * max(-s.atk, 0) * u, 0.06 + up - 0.06 * u, 0.12 * math.sin(TAU * s.t + u * 5) * (1 - 0.4 * u))
        e = V(e[0], max(e[1], 0.06), e[2])
        m.capsule(p, e, 0.055, 0.055, "b", k=0.01)
        m.torus((p + e) / 2, 0.056, 0.014, "metal", axis=unit(e - p))
        p = e
    for z in (-1, 1):
        m.capsule(p, p + V(0.1, -0.04 - 0.06 * max(s.atk, 0), 0.12 * z), 0.05, 0.035, "a", k=0.02)
    m.box(p + V(0.09, -0.02, 0), (0.05, 0.045, 0.2), "a", r=0.03, k=0.02)
    m.box(p + V(0.13, -0.035, 0), (0.03, 0.028, 0.16), "eye", r=0.01)
    for q in range(6):
        m.capsule(p + V(0.15, -0.01, -0.14 + 0.056 * q), p + V(0.17, -0.07, -0.14 + 0.056 * q), 0.016, 0.004, "white")
    for z in (-1, 1):
        m.sphere(p + V(0.03, 0.09, 0.075 * z), 0.05, "glow")
        m.sphere(p + V(0.07, 0.095, 0.075 * z), 0.025, "eye")
    c = P(-0.3, 0.1, 0)
    for q in range(5):
        e = c + V(-0.07, 0.05 * math.sin(TAU * s.t + q), 0.07 * math.cos(TAU * s.t * 1 + q * 1.3))
        m.capsule(c, e, 0.014, None, "eye")
        c = e
    m.hd, m.bk = (p + V(0, 0.1, 0), I3, 0.12), (P(-0.14, 0.2, 0), R, 0.24)
    return m


def keymoth(s):
    """Room 6, room 9, room 6 again, and one that nobody has got a door for."""
    m = KModel()
    x = lunge(s, 0.4)
    y = 0.82 + 0.06 * s.s - 0.72 * s.dead
    R = rot(pitch=-0.3 * s.atk + 0.25, roll=0.8 * s.dead)
    P = frame(V(x, y, 0), R)
    m.capsule(P(-0.16, 0, 0), P(0.1, 0.02, 0), 0.075, 0.09, "a", k=0.02)
    for q in range(3):
        m.torus(P(-0.14 + 0.08 * q, 0, 0), 0.082, 0.014, "b", axis=R @ XA)
    h = P(0.2, 0.06, 0)
    m.sphere(h, 0.11, "a")
    for z in (-1, 1):
        m.sphere(h + R @ V(0.05, 0.03, 0.075 * z), 0.056, "glow")
        m.sphere(h + R @ V(0.095, 0.035, 0.085 * z), 0.022, "eye")
        m.capsule(h + R @ V(0.02, 0.09, 0.04 * z), h + R @ V(0.14, 0.24, 0.12 * z), 0.013, 0.006, "b")
        fl = math.sin(TAU * s.t * 2) * 0.6 + 0.35
        for q in range(4):                                                # a wing is four keys
            a = 0.5 - 0.42 * q
            d = R @ unit(V(math.sin(a) * 0.8, fl * 0.75, z * math.cos(a) * 0.9))
            p = P(0.02 - 0.05 * q, 0.05, 0.06 * z)
            L = 0.46 - 0.05 * q
            m.capsule(p, p + d * L, 0.024, 0.022, "gold")
            m.torus(p + d * (L + 0.07), 0.075, 0.025, "gold", axis=unit(np.cross(d, V(0.3, 0.1, 1))))
            t = unit(np.cross(d, Y3))
            for k in (0.3, 0.45):
                m.capsule(p + d * L * k, p + d * L * k + t * 0.07 * (1 if q % 2 else -1), 0.018, None, "gold")
            m.ellipsoid(p + d * L * 0.62, (0.07, 0.012, 0.06), "c")
    t = P(-0.2, -0.05, 0)
    m.torus(t, 0.055, 0.014, "gold", axis=R @ ZA)
    m.box(t + V(-0.02, -0.17 + 0.02 * s.s, 0), (0.05, 0.1, 0.03), "c", r=0.03)
    m.hd, m.bk = (h + V(0, 0.08, 0), R, 0.1), (P(-0.05, 0.08, 0), R, 0.16)
    return m


def tubcrab(s):
    """Hermit crabs move into whatever is empty. This one runs itself a bath first."""
    m = KModel()
    x = lunge(s, 0.18)
    y = 0.36 + 0.02 * s.s - 0.14 * s.dead
    R = rot(roll=(0.06 * s.s if s.walk else 0) + 0.5 * s.dead, pitch=-0.12 * s.atk)
    P = frame(V(x, y, 0), R)
    m.ellipsoid(P(-0.04, 0.0, 0), (0.36, 0.22, 0.27), "a", R=R)
    m.ellipsoid(P(-0.04, 0.12, 0), (0.29, 0.1, 0.2), "glow", R=R)
    m.torus(P(-0.04, 0.12, 0), 0.0, 0.0, "a")
    for q in range(16):
        t = q * TAU / 16
        a, b = P(-0.04 + 0.35 * math.cos(t), 0.13, 0.26 * math.sin(t)), P(-0.04 + 0.35 * math.cos(t + TAU / 16), 0.13, 0.26 * math.sin(t + TAU / 16))
        m.capsule(a, b, 0.04, None, "a")
    for q in range(7):
        f = (s.t * 0.5 + q * 0.37) % 1
        m.sphere(P(-0.22 + 0.075 * q, 0.19 + 0.05 * math.sin(TAU * (s.t + q * 0.3)), 0.12 * math.sin(q * 2.4)), 0.06 + 0.025 * math.sin(q * 1.9), "white")
    p = P(-0.36, 0.1, 0)
    for a in (V(-0.42, 0.34, 0), V(-0.36, 0.52, 0), V(-0.2, 0.55, 0)):
        n = P(*a)
        m.capsule(p, n, 0.024, None, "metal")
        p = n
    m.cyl(p, p + R @ V(0.03, -0.06, 0), 0.03, "metal", r2=0.085)
    if s.atk > 0.1:
        for q in range(8):
            m.capsule(p + V(0.02 + 0.07 * q, -0.1 - 0.02 * q, 0.05 * math.sin(q * 2)), p + V(0.07 + 0.07 * q, -0.16 - 0.02 * q, 0.06 * math.sin(q * 2)), 0.022, 0.01, "glow")
    for z in (-1, 1):
        e = P(0.36, 0.26 + 0.02 * s.c, 0.09 * z)
        m.capsule(P(0.28, 0.02, 0.08 * z), e, 0.026, None, "c")
        m.sphere(e, 0.052, "white")
        m.sphere(e + V(0.035, 0.005, 0), 0.028, "eye")
        up = 0.2 * max(-s.atk, 0)
        c = P(0.46 + 0.14 * max(s.atk, 0), 0.02 + up, (0.3 - 0.12 * max(s.atk, 0)) * z)
        m.capsule(P(0.22, -0.06, 0.2 * z), c, 0.05, 0.055, "c")
        m.ellipsoid(c + V(0.07, 0.02, 0), (0.13, 0.085, 0.085), "c")
        m.capsule(c + V(0.1, 0.07, 0), c + V(0.27, 0.05, -0.03 * z), 0.045, 0.01, "c")
        m.capsule(c + V(0.1, -0.03, 0), c + V(0.25, -0.02, -0.02 * z), 0.036, 0.01, "c")
        for q in range(3):
            u = TAU * (s.t + q / 3 + (0.5 if z > 0 else 0))
            st, lf = (0.07 * math.sin(u), 0.07 * max(0, math.cos(u))) if s.walk else (0, 0)
            hip = P(0.12 - 0.16 * q, -0.12, 0.2 * z)
            kn = hip + V(-0.01 * q, 0.07 + lf, 0.17 * z)
            m.capsule(hip, kn, 0.036, 0.03, "c")
            m.capsule(kn, V(hip[0] + st, 0.02 + lf, (abs(hip[2]) + 0.27) * z), 0.032, 0.01, "c")
    m.hd, m.bk = (P(0.1, 0.22, 0), R, 0.17), (P(-0.14, 0.2, 0), R, 0.24)
    return m


def bedsidelamp(s):
    """Switch it off, and it is offended. Leave it on, and it looks at you."""
    m = KModel()
    x = lunge(s, 0.12)
    hop = 0.1 * abs(s.s) if s.walk else 0
    R = rot(roll=0.08 * s.s + 1.2 * s.dead, pitch=-0.35 * max(s.atk, 0) + 0.25 * max(-s.atk, 0))
    m.cyl(V(x, 0.02 + hop, 0), V(x, 0.07 + hop, 0), 0.2, "metal", r2=0.17)
    m.torus(V(x, 0.07 + hop, 0), 0.15, 0.02, "metal")
    p = V(x, 0.08 + hop, 0)
    P = frame(p, R)
    prev = P(0, 0, 0)
    for q in range(5):
        n = P(0.05 * math.sin(q * 0.8 + TAU * s.t * 0.5), 0.15 * (q + 1), 0)
        m.capsule(prev, n, 0.034 if q % 2 else 0.045, None, "metal")
        m.sphere(n, 0.05, "metal")
        prev = n
    H = frame(prev, R)
    m.sphere(H(0, 0.14, 0), 0.12, "glow")
    m.cyl(H(0, 0.02, 0), H(0, 0.36, 0), 0.32, "a", r2=0.17)
    m.torus(H(0, 0.02, 0), 0.32, 0.026, "b", axis=R @ Y3)
    m.torus(H(0, 0.36, 0), 0.17, 0.022, "b", axis=R @ Y3)
    for q in range(12):
        t = q * TAU / 12
        c = H(0.32 * math.cos(t), 0.0, 0.32 * math.sin(t))
        m.capsule(c, c - V(0, 0.08, 0), 0.02, 0.008, "c")
    eyes(m, H(0.0, 0.2, 0), R, 0.245, 0, 0.09, s, 0.045)
    m.capsule(H(0.27, 0.115, -0.05), H(0.27, 0.115, 0.05), 0.015, None, "eye")
    c = H(0.1, 0.0, 0.17)
    m.capsule(c, c - V(0, 0.2 + 0.02 * s.s, 0), 0.01, None, "metal")
    m.sphere(c - V(0, 0.22 + 0.02 * s.s, 0), 0.03, "gold")
    m.hd, m.bk = (H(0, 0.36, 0), R, 0.18), (H(-0.2, 0.15, 0), R, 0.2)
    return m


def wetfloor(s):
    """Two languages, one falling man. The falling man is new."""
    m = KModel()
    x = lunge(s, 0.36)
    hop = 0.12 * abs(s.s) if s.walk else 0
    sp_ = 0.3 + 0.12 * s.s * (1 if s.walk else 0.2) + 0.9 * s.dead
    top = V(x - 0.02, 0.78 + hop - 0.5 * s.dead + 0.1 * max(-s.atk, 0), 0)
    for sgn in (1, -1):
        R = rot(pitch=sp_ * sgn - 0.35 * max(s.atk, 0))
        L = frame(top, R)
        m.box(L(0, -0.38, 0), (0.035, 0.36, 0.24), "a", R=R, r=0.04)
        m.box(L(0.02 * sgn, -0.38, 0), (0.035, 0.29, 0.18), "b" if sgn > 0 else "a", R=R, r=0.03)
        for z in (-1, 1):
            m.ellipsoid(L(0, -0.75, 0.18 * z), (0.07, 0.035, 0.06), "eye", R=R)
        if sgn > 0:
            F, RF = L, R
    m.capsule(top + V(0, 0.02, -0.16), top + V(0, 0.02, 0.16), 0.05, None, "a")
    m.torus(top + V(0, 0.08, 0), 0.075, 0.022, "a", axis=XA)
    f = lambda a, b: F(0.075, a, b)
    for z in (-1, 1):
        m.sphere(f(-0.2, 0.085 * z), 0.058, "white")
        m.sphere(f(-0.2, 0.085 * z) + V(0.04, 0, 0), 0.028, "eye")
    for q in range(6):
        m.capsule(f(-0.36, -0.12 + 0.048 * q), f(-0.42 - 0.03 * (q % 2) - 0.05 * max(s.atk, 0), -0.12 + 0.048 * q), 0.025, 0.006, "white")
    m.capsule(f(-0.35, -0.14), f(-0.35, 0.14), 0.02, None, "eye")
    m.ellipsoid(V(x + 0.05, 0.012, 0), (0.42 + 0.04 * s.s, 0.012, 0.36), "glow")
    m.hd, m.bk = (top + V(0, 0.05, 0), I3, 0.12), (top - V(0.12, 0.2, 0), I3, 0.2)
    return m


def lostluggage(s):
    """All of it. Everything that was ever put on the wrong coach is in here, and it has got a label with your name on it."""
    m = KModel()
    x = lunge(s, 0.22)
    hop = 0.07 * abs(s.s) if s.walk else 0
    P0 = V(x, 0.24 + hop, 0)
    L = [(0.36, 0.17, 0.46, "a", 0.1), (0.3, 0.14, 0.38, "b", -0.22), (0.33, 0.15, 0.4, "c", 0.16), (0.22, 0.12, 0.3, "a", -0.1)]
    y = 0
    for q, (a, h, b, c, yw) in enumerate(L):
        sw = 0.05 * math.sin(TAU * s.t + q * 0.9) * (q + 1) * 0.6
        R = rot(yaw=yw + 0.1 * s.s * (q % 2), roll=0.06 * math.sin(TAU * s.t + q) + 0.5 * s.dead * (q % 2 * 2 - 1), pitch=-0.12 * q * s.atk)
        c0 = P0 + V(0.12 * q * max(s.atk, 0) + (0.3 * q * s.dead), y * (1 - 0.6 * s.dead), sw + 0.35 * s.dead * (q % 2 * 2 - 1))
        B = frame(c0, R)
        m.box(B(0, 0, 0), (a, h, b), c, R=R, r=0.045)
        for z in (-0.55, 0.55):
            m.box(B(0, 0, b * z), (a + 0.012, h + 0.012, 0.035), "metal", R=R, r=0.012)
            m.box(B(a + 0.01, 0.02, b * z), (0.02, 0.05, 0.045), "gold", R=R, r=0.01)
        for i in (-1, 1):
            for j in (-1, 1):
                m.sphere(B(a * 0.94 * i, h * 0.9, b * 0.95 * j), 0.055, "gold")
        m.box(B(0, 0.0, 0), (a + 0.006, 0.014, b + 0.006), "eye", R=R, r=0.006)
        if q == 0:
            for t in range(8):
                z = -0.36 + 0.103 * t
                m.capsule(B(a + 0.01, 0.03, z), B(a + 0.05, -0.05 - 0.03 * (t % 2) - 0.05 * max(s.atk, 0), z), 0.04, 0.008, "white")
            for z in (-1, 1):
                m.capsule(B(-0.1, 0, (b + 0.02) * z), B(0.2 + 0.25 * max(s.atk, 0), -0.03 + 0.2 * max(-s.atk, 0), (b + 0.22) * z), 0.05, 0.06, "metal")
                m.sphere(B(0.24 + 0.28 * max(s.atk, 0), -0.03 + 0.2 * max(-s.atk, 0), (b + 0.24) * z), 0.1, "gold")
        if q == 2:
            for z in (-1, 1):
                m.sphere(B(a + 0.02, 0.0, 0.17 * z), 0.105, "white")
                m.sphere(B(a + 0.1, 0.0, 0.165 * z), 0.055, "glow")
                m.sphere(B(a + 0.14, 0.0, 0.16 * z), 0.028, "eye")
                m.capsule(B(a + 0.05, 0.15, 0.28 * z), B(a + 0.1, 0.08, 0.06 * z), 0.032, None, "metal")
        if q == 3:
            H, RH = B(0, h, 0), R
            m.torus(B(0, h + 0.03, 0), 0.1, 0.025, "metal", axis=R @ XA)
            tg = B(a, 0, 0.2)
            m.capsule(tg, tg + V(0.08, -0.1, 0.05), 0.01, None, "white")
            m.box(tg + V(0.1, -0.19 + 0.02 * s.s, 0.06), (0.012, 0.09, 0.055), "white", r=0.01)
        for k, (u, z, cc) in enumerate(((0.5, 0.2, "glow"), (-0.3, -0.3, "white"))):
            m.ellipsoid(B(a * u, h + 0.004, b * z), (0.075, 0.01, 0.06), cc, R=R)
        y += h + (L[q + 1][1] if q < 3 else 0) + 0.012
    for i in (-1, 1):
        for j in (-1, 1):
            m.torus(P0 + V(0.24 * i, -0.18 - hop, 0.32 * j), 0.05, 0.03, "metal", axis=ZA)
    m.hd, m.bk = (H, RH, 0.2), (P0 + V(-0.3, 0.4, 0), I3, 0.3)
    return m


def thegrand(s):
    """It has eighty-eight teeth, and it is always in tune. Requests are not taken. Guests are."""
    m = KModel()
    x = lunge(s, 0.18)
    y = 0.5 + 0.02 * s.s - 0.24 * s.dead
    R = rot(roll=0.03 * s.s + 0.3 * s.dead, pitch=0.1 * min(s.atk, 0) - 0.06 * max(s.atk, 0))
    P = frame(V(x, y, 0), R)
    m.box(P(0.06, 0, 0), (0.24, 0.12, 0.62), "a", R=R, r=0.05)
    for a, b, w in ((-0.2, -0.12, 0.5), (-0.4, -0.22, 0.38), (-0.56, -0.3, 0.26)):
        m.box(P(a, 0, b), (0.15, 0.12, w), "a", R=R, r=0.07, k=0.03)
    m.box(P(0.34, -0.03, 0), (0.14, 0.05, 0.56), "a", R=R, r=0.02)
    n = 13
    jaw = 0.03 + 0.12 * max(s.atk, 0)
    for q in range(n):
        z = -0.5 + q * 1.0 / (n - 1)
        dip = 0.03 if (q + s.i) % 4 == 0 else 0
        m.box(P(0.38, 0.045 - dip, z), (0.125, 0.026, 0.037), "white", R=R, r=0.008)
        if q % 7 not in (2, 6) and q < n - 1:
            m.box(P(0.33, 0.085 - dip * 0.5, z + 0.041), (0.075, 0.024, 0.02), "eye", R=R, r=0.006)
        m.capsule(P(0.32, 0.2 + jaw, z), P(0.42, 0.13 + jaw * 0.4, z), 0.035, 0.008, "white")
    RL = R @ rot(roll=0.0, pitch=0.0)
    m.box(P(0.24, 0.24 + jaw, 0), (0.08, 0.07, 0.58), "a", R=R, r=0.03)
    for z in (-1, 1):
        m.sphere(P(0.3, 0.33 + jaw, 0.24 * z), 0.105, "white")
        m.sphere(P(0.38, 0.33 + jaw, 0.23 * z), 0.056, "glow")
        m.sphere(P(0.425, 0.33 + jaw, 0.225 * z), 0.026, "eye")
        m.capsule(P(0.3, 0.47 + jaw, 0.38 * z), P(0.4, 0.4 + jaw, 0.1 * z), 0.03, None, "gold")
        # a candle on either side
        c = P(0.12, 0.16, 0.56 * z)
        m.capsule(c, c + R @ V(0.06, 0.16, 0.06 * z), 0.022, None, "gold")
        c = c + R @ V(0.06, 0.18, 0.06 * z)
        m.cyl(c, c + R @ V(0, 0.03, 0), 0.05, "gold")
        m.cyl(c + R @ V(0, 0.03, 0), c + R @ V(0, 0.15, 0), 0.028, "white")
        m.capsule(c + R @ V(0, 0.17, 0), c + V(0, 0.27 + 0.02 * s.s, 0), 0.034, 0.005, "glow")
    op = 0.75 + 0.05 * s.s + 0.25 * max(s.atk, 0) - 0.6 * s.dead
    RT = R @ np.array(((1, 0, 0), (0, math.cos(op), math.sin(op)), (0, -math.sin(op), math.cos(op))))
    T = frame(P(-0.12, 0.14, -0.52), RT)
    for a, w in ((0.14, 0.52), (-0.08, 0.45), (-0.3, 0.33), (-0.46, 0.22)):
        m.box(T(a, 0.02, w), (0.13, 0.022, w), "a", R=RT, r=0.02, k=0.02)
    m.capsule(P(-0.1, 0.12, 0.3), T(-0.05, 0.0, 0.62), 0.02, None, "gold")
    m.box(P(-0.2, 0.11, -0.12), (0.3, 0.02, 0.34), "c", R=R, r=0.02)
    for q in range(9):
        z = -0.4 + 0.075 * q
        m.capsule(P(0.12, 0.14, z), P(-0.42 + 0.03 * q, 0.14, z * 0.9 - 0.03), 0.009, None, "gold")
    for a, b in ((0.16, 0.5), (0.16, -0.5), (-0.5, -0.3)):
        u = TAU * s.t + a * 9 + b
        lf = 0.08 * max(0, math.sin(u)) if s.walk else 0
        t = P(a, -0.1, b)
        k_ = V(t[0], 0.28 + lf, t[2] * 1.05)
        m.capsule(t, k_, 0.07, 0.05, "a")
        m.sphere(k_, 0.065, "gold")
        m.capsule(k_, V(t[0] + 0.02, 0.07 + lf, t[2] * 1.08), 0.045, 0.034, "a")
        m.sphere(V(t[0] + 0.02, 0.05 + lf, t[2] * 1.08), 0.05, "gold")
    m.hd, m.bk = (P(0.24, 0.42, 0), R, 0.24), (P(-0.3, 0.2, 0), R, 0.4)
    return m


def nightmanager(s):
    """A desk, a bell, six arms, and a bill. Behind it there is nobody, and has not been for years."""
    m = KModel()
    x = lunge(s, 0.12)
    y = 0.36 - 0.12 * s.dead
    R = rot(roll=0.02 * s.s + 0.2 * s.dead)
    P = frame(V(x, y, 0), R)
    for q in range(7):                                                    # the counter bends round it
        t = -0.96 + 0.32 * q
        c = P(0.42 * math.cos(t) - 0.12, 0, 0.62 * math.sin(t))
        RC = R @ rot(yaw=-t)
        m.box(c, (0.09, 0.3, 0.12), "a", R=RC, r=0.03, k=0.01)
        m.box(c + RC @ V(0.07, 0.02, 0), (0.03, 0.2, 0.075), "b", R=RC, r=0.02)
        m.box(c + V(0, 0.32, 0), (0.14, 0.035, 0.15), "c", R=RC, r=0.02, k=0.01)
        m.box(c - V(0, 0.29, 0), (0.12, 0.04, 0.14), "gold", R=RC, r=0.02)
    # a mouth in the woodwork
    for q in range(8):
        t = -0.42 + 0.12 * q
        c = P(0.41 * math.cos(t) - 0.0, 0.1, 0.62 * math.sin(t))
        m.capsule(c, c - V(0, 0.09 + 0.09 * max(s.atk, 0) + 0.03 * (q % 2), 0), 0.04, 0.008, "white")
    B = P(-0.12, 0.42, 0)
    m.capsule(P(-0.12, 0, 0), B, 0.2, 0.17, "eye")
    m.capsule(B + V(0, -0.02, 0), B + V(0, 0.16, 0), 0.19, 0.11, "eye", k=0.03)
    m.box(B + V(0.13, 0.02, 0), (0.04, 0.12, 0.05), "white", r=0.02)
    for z in (-1, 1):
        m.capsule(B + V(0.17, 0.1, 0), B + V(0.17, 0.1, 0.09 * z), 0.02, 0.045, "glow")
    H = B + V(0.02, 0.4 + 0.03 * s.s, 0)                                  # a bell for a head
    RH = rot(roll=0.12 * math.sin(TAU * s.t) + 0.25 * s.atk)
    Q = frame(H, RH)
    m.cyl(Q(0, -0.16, 0), Q(0, -0.12, 0), 0.31, "eye")
    m.cyl(Q(0, -0.12, 0), Q(0, 0.02, 0), 0.3, "gold", r2=0.25)
    m.ellipsoid(Q(0, 0.02, 0), (0.25, 0.17, 0.25), "gold", R=RH)
    m.cyl(Q(0, 0.18, 0), Q(0, 0.23 - 0.03 * max(s.atk, 0), 0), 0.045, "gold")
    m.sphere(Q(0, 0.24 - 0.03 * max(s.atk, 0), 0), 0.055, "gold")
    for z in (-1, 1):
        m.ellipsoid(Q(0.265, -0.02, 0.1 * z), (0.03, 0.05, 0.04), "glow", R=RH)
        m.capsule(Q(0.25, 0.07, 0.17 * z), Q(0.28, 0.035, 0.045 * z), 0.017, None, "eye")
    hold = ("stamp", "bill", "key", "quill", "stamp", "lamp")
    for q in range(6):
        z = -1 if q % 2 else 1
        k = q // 2
        w = math.sin(TAU * s.t + q * 1.1)
        sh = P(-0.12, 0.26 + 0.12 * k, 0.14 * z)
        el = sh + V(-0.04 + 0.1 * k, 0.08 + 0.12 * k + 0.05 * w, (0.34 + 0.06 * k) * z)
        up = 0.34 * max(-s.atk, 0) - 0.18 * max(s.atk, 0) if k != 1 else 0.05 * w
        hn = el + V(0.3 + 0.2 * max(s.atk, 0), 0.06 + 0.13 * k + up - 0.3 * s.dead, (0.02 + 0.1 * k) * z)
        m.capsule(sh, el, 0.06, 0.05, "eye")
        m.capsule(el, hn, 0.05, 0.042, "eye")
        m.torus(hn - unit(hn - el) * 0.05, 0.05, 0.016, "white", axis=unit(hn - el))
        m.sphere(hn, 0.062, "white")
        o = hold[q]
        if o == "stamp":
            m.capsule(hn + V(0.02, 0.06, 0), hn + V(0.02, -0.06, 0), 0.03, 0.026, "a")
            m.box(hn + V(0.02, -0.1, 0), (0.07, 0.035, 0.06), "b", r=0.01)
        elif o == "bill":
            for i in range(5):
                m.box(hn + V(0.05 + 0.02 * math.sin(i), 0.02 - 0.09 * i, 0), (0.014, 0.05, 0.08), "white", r=0.01)
                m.box(hn + V(0.066 + 0.02 * math.sin(i), 0.02 - 0.09 * i, 0.01), (0.006, 0.008, 0.05), "eye", r=0.004)
        elif o == "key":
            m.torus(hn + V(0.06, 0.06, 0), 0.05, 0.018, "gold", axis=ZA)
            m.capsule(hn + V(0.06, 0.01, 0), hn + V(0.08, -0.16, 0), 0.02, None, "gold")
            m.capsule(hn + V(0.08, -0.13, 0), hn + V(0.14, -0.13, 0), 0.018, None, "gold")
        elif o == "quill":
            m.capsule(hn + V(0.05, -0.08, 0), hn + V(-0.08, 0.26, 0), 0.012, 0.055, "b")
        else:
            m.cyl(hn + V(0.02, 0.04, 0), hn + V(0.02, 0.2, 0), 0.13, "b", r2=0.07)
            m.sphere(hn + V(0.02, 0.05, 0), 0.06, "glow")
    m.hd, m.bk = (Q(0, 0.2, 0), RH, 0.22), (B + V(-0.2, 0, 0), I3, 0.3)
    return m


NEW = {
    "towelswan": sp(towelswan, (240, (0.62, 0.995), 0.02), (12, (0.5, 0.88), 0.12), (55, (0.5, 0.88), 0.15), glow=350, k=1.1),
    "welcomemat": sp(welcomemat, (55, (0.32, 0.7), 0.09), (28, (0.26, 0.6), 0.13), (90, (0.6, 0.95), 0.1), glow=25, k=1.1),
    "laundrychute": sp(laundrychute, (355, (0.3, 0.62), 0.06), (210, (0.6, 0.95), 0.06), (45, (0.75, 0.98), 0.1), glow=40, metal=70, mlight=(0.42, 0.95), k=1.25),
    "minibar": sp(minibar, (235, (0.3, 0.72), 0.05), (25, (0.4, 0.8), 0.17), (150, (0.4, 0.82), 0.14), glow=205, metal=85, mlight=(0.42, 0.95), k=1.2),
    "dustdevourer": sp(dustdevourer, (18, (0.3, 0.74), 0.17), (265, (0.2, 0.52), 0.03), (70, (0.44, 0.84), 0.08), glow=95, metal=245, mlight=(0.42, 0.96), k=1.2),
    "keymoth": sp(keymoth, (300, (0.32, 0.72), 0.09), (330, (0.48, 0.88), 0.1), (18, (0.42, 0.8), 0.16), glow=95, metal=88, mlight=(0.42, 0.95), k=1.15),
    "tubcrab": sp(tubcrab, (235, (0.6, 0.995), 0.015), (235, (0.5, 0.9), 0.03), (28, (0.4, 0.8), 0.17), glow=205, metal=85, mlight=(0.42, 0.95), k=1.25),
    "bedsidelamp": sp(bedsidelamp, (12, (0.42, 0.88), 0.14), (88, (0.5, 0.9), 0.12), (88, (0.6, 0.95), 0.1), glow=88, metal=80, mlight=(0.36, 0.92), k=1.2),
    "wetfloor": sp(wetfloor, (95, (0.5, 0.94), 0.17), (90, (0.6, 0.98), 0.12), (20, (0.4, 0.8), 0.15), glow=215, k=1.15),
    "lostluggage": sp(lostluggage, (45, (0.28, 0.68), 0.11), (18, (0.3, 0.68), 0.14), (165, (0.28, 0.62), 0.08), glow=75, metal=86, mlight=(0.42, 0.95), k=1.75),
    "thegrand": sp(thegrand, (290, (0.1, 0.5), 0.035), (20, (0.3, 0.7), 0.15), (45, (0.36, 0.76), 0.12), glow=55, metal=86, mlight=(0.42, 0.95), k=1.8),
    "nightmanager": sp(nightmanager, (35, (0.22, 0.58), 0.09), (15, (0.28, 0.66), 0.15), (45, (0.4, 0.8), 0.1), glow=25, metal=88, mlight=(0.42, 0.97), k=1.8),
}
M.SPECIES.update(NEW)
NEW_HU = {
    "bellhop": dict(style="slash", outfit="coat", c1=(20, (0.3, 0.72), 0.17), c2=(88, (0.56, 0.96), 0.13), glow=85, metal=88, mlight=(0.42, 0.96), hat="cap", weapon="doorkey", off="goldlid", trim="gold", glove="white", skinhue=88, sex="m"),
    "longstay": dict(style="none", outfit="robe", c1=(215, (0.5, 0.95), 0.05), c2=(330, (0.5, 0.9), 0.08), glow=200, hat="nightcap", trim="white", bare=True, hair=(240, (0.6, 0.98), 0.02), sex="m", skinhue=210),
}
FOLK = {
    "ht_bell": one((18, (0.3, 0.7), 0.17), (88, (0.56, 0.98), 0.13), RUST, hat="beret", outfit="coat", fhair="bun", glow=88, metal=88),
    "ht_cinder": one((25, (0.36, 0.8), 0.2), (60, (0.55, 0.96), 0.16), INK, hat="opera", outfit="gown", fhair="long", glow=45),
    "ht_hale": one((235, (0.3, 0.68), 0.1), (215, (0.7, 0.99), 0.04), GREY, sex="m", hat="earhat", outfit="coat", back="scarf", glow=215, skinhue=225),
    "ht_ohm": one((95, (0.5, 0.94), 0.16), (265, (0.26, 0.58), 0.06), STRAW, hat="goggles", outfit="tunic", fhair="twin", back="battery", glow=95),
    "ht_mallow": one((140, (0.28, 0.66), 0.12), (320, (0.46, 0.86), 0.12), GREY, sex="m", hat="tophat", outfit="robe", back="flasks", glow=140, skinhue=140),
    "ht_ambrose": one((300, (0.12, 0.46), 0.07), (305, (0.5, 0.86), 0.12), INK, hat="veil", outfit="gown", fhair="bun", glow=300),
    "ht_edwin": one((230, (0.42, 0.84), 0.1), (90, (0.66, 0.99), 0.1), STRAW, sex="m", hat="nightcap", outfit="robe", back="lanterns", glow=90),
    "ht_grist": one((15, (0.34, 0.74), 0.16), (250, (0.66, 0.98), 0.02), RUST, sex="m", hat="bowler", outfit="tunic", off="gauntlet", glow=30),
    "ht_twelve": one((285, (0.2, 0.52), 0.06), (35, (0.5, 0.88), 0.16), (45, (0.4, 0.8), 0.14), sex="f", hat="foxhood", outfit="coat", back="tail", glow=145),
}
M.HUMANOID.update(NEW_HU)
M.NPCS.update(FOLK)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*NEW, *NEW_HU, *FOLK])
