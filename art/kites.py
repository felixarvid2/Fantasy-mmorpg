"""Fifth book of monsters: the Kitefall Isles, where everything that is not tied down leaves.
`python kites.py [names]` renders, `python kites.py preview out.png sp:kiteling:idle:0:2 ...` shows a few frames."""
import sys

import monsters as M
from bestiary import *


def kiteling(s):
    """A kite whose string broke a long time ago, and which has been thinking about it since."""
    m = KModel()
    x = lunge(s, 0.34)
    c = V(x, 0.86 + 0.06 * s.s - 0.72 * s.dead, 0)
    R = rot(pitch=0.3 + 0.25 * s.atk + 1.0 * s.dead, roll=0.14 * s.c)
    P = frame(c, R)
    D = R @ rot(roll=math.pi / 4)
    for (y, z), mt in (((1, 0), "a"), ((-1, 0), "a"), ((0, 1), "b"), ((0, -1), "b")):       # four panels of cloth
        m.box(P(0, 0.2 * y, 0.2 * z), (0.014, 0.142, 0.142), mt, R=D, r=0.008)
    for q in range(5):                                                    # and a longer lower half
        u = q / 4
        m.box(P(-0.01 * q, -0.28 - 0.11 * q, 0), (0.012, 0.06, 0.2 * (1 - u) + 0.02), "a" if q % 2 else "b", R=R, r=0.006)
    m.capsule(P(0.02, 0.42, 0), P(0, -0.74, 0), 0.02, 0.016, "metal")
    m.capsule(P(0.02, 0.0, -0.41), P(0.02, 0.0, 0.41), 0.02, None, "metal")
    m.sphere(P(0.03, 0.42, 0), 0.036, "gold")
    for z in (-1, 1):
        m.sphere(P(0.02, 0, 0.42 * z), 0.034, "gold")
        m.ellipsoid(P(0.035, 0.08, 0.11 * z), (0.02, 0.066, 0.052), "white", R=R)
        m.sphere(P(0.055, 0.07, 0.1 * z), 0.032, "eye")
        w = P(-0.02, 0, 0.42 * z)
        for q in range(3):
            n = P(-0.1 - 0.12 * q, -0.05 + 0.06 * math.sin(TAU * s.t + q * 1.4 + z), (0.46 + 0.03 * q) * z)
            m.capsule(w, n, 0.03, 0.02, "c", k=0.01)
            w = n
    op = 0.025 + 0.06 * max(s.atk, 0)
    m.ellipsoid(P(0.03, -0.1, 0), (0.016, op, 0.09), "eye", R=R)
    m.capsule(P(0.035, -0.07 + op * 0.4, -0.05), P(0.035, -0.07 + op * 0.4, 0.05), 0.014, None, "white")
    p = P(-0.04, -0.74, 0)
    for q in range(6):                                                    # tail with bows
        n = P(-0.14 - 0.13 * q, -0.76 + 0.03 * q + 0.05 * math.sin(TAU * s.t - q * 0.9), 0.09 * math.sin(TAU * s.t - q * 0.8))
        m.capsule(p, n, 0.014, None, "metal")
        if q % 2 == 0:
            for z in (-1, 1):
                m.capsule(n, n + V(0, 0.03, 0.1 * z), 0.018, 0.05, "c" if q % 4 else "glow", k=0.01)
        p = n
    m.hd, m.bk = (P(0, 0.12, 0), R, 0.2), (P(-0.03, 0, 0), R, 0.2)
    return m


def stormgoat(s):
    """Stands on cliffs that nobody can climb, and makes sure that everybody notices."""
    m = KModel()
    x = lunge(s, 0.34, 0.1)
    by = 0.6 + (0.05 * abs(s.s) if s.walk else 0.01 * s.s) - 0.34 * s.dead
    R = rot(pitch=(0.07 * s.s if s.walk else 0) + 0.24 * s.atk, roll=1.4 * s.dead)
    P = frame(V(x, by, 0), R)
    m.ellipsoid(P(0, 0, 0), (0.36, 0.2, 0.2), "a", R=R)
    g = np.random.default_rng(4)
    for q in range(26):                                                   # a fleece like the weather
        a, u = q * 2.4, -0.35 + 1.35 * (q / 25)
        w = math.sqrt(max(0, 1 - min(u * u, 1)))
        m.sphere(P(-0.03 + 0.33 * math.cos(a) * w, 0.03 + 0.17 * u, 0.19 * math.sin(a) * w), 0.075 + 0.03 * g.random(), "a" if q % 3 else "b", k=0.018)
    for q in range(4):                                                    # sparks along the back
        b = P(0.2 - 0.14 * q, 0.22, 0.05 * (-1) ** q)
        m.capsule(b, b + R @ V(-0.05, 0.12 + 0.03 * s.c * (-1) ** q, 0), 0.026, 0.004, "glow")
    for z in (-1, 1):
        for fx, ph in ((0.23, 0.0 if z < 0 else 0.5), (-0.25, 0.55 if z < 0 else 0.05)):
            u = TAU * (s.t + ph)
            st, lf = (0.15 * math.sin(u), 0.12 * max(0, math.cos(u))) if s.walk else (0, 0)
            hip = P(fx, -0.1, 0.12 * z)
            ft = V(x + fx + st, 0.05 + lf, 0.13 * z) if not s.dead else P(fx, -0.5, 0.13 * z)
            kn, ft = ik(hip, ft, 0.24, 0.24, pole=(-1 if fx < 0 else 0.5, 0.1, 0))
            m.capsule(hip, kn, 0.07, 0.045, "c", k=0.02)
            m.capsule(kn, ft, 0.042, 0.036, "c")
            m.capsule(ft + V(0, -0.02, 0), ft + V(0.05, -0.03, 0), 0.045, 0.04, "eye")
    H = P(0.44 + 0.08 * max(s.atk, 0), 0.24 - 0.22 * max(s.atk, 0) + 0.06 * max(-s.atk, 0), 0)
    RH = R @ rot(pitch=0.25 + 0.9 * max(s.atk, 0))
    Q = frame(H, RH)
    m.capsule(P(0.26, 0.08, 0), H, 0.13, 0.1, "a", k=0.05)
    m.capsule(H, Q(0.2, -0.06, 0), 0.105, 0.065, "c", k=0.03)
    m.sphere(Q(0.255, -0.05, 0), 0.03, "eye")
    m.capsule(Q(0.14, -0.13, 0), Q(0.1, -0.32, 0), 0.04, 0.008, "b", k=0.02)
    for z in (-1, 1):
        m.ellipsoid(Q(0.085, 0.045, 0.085 * z), (0.03, 0.035, 0.022), "glow", R=RH)
        m.capsule(Q(-0.02, 0.02, 0.1 * z), Q(-0.07, -0.02, 0.24 * z), 0.035, 0.014, "c", k=0.01)
        p = Q(-0.01, 0.09, 0.06 * z)
        for q in range(9):                                                # one and a quarter turns of horn
            a = 1.9 + q * 0.62
            r = 0.17 - 0.009 * q
            n = Q(-0.09 + r * math.cos(a), 0.06 + r * math.sin(a), (0.09 + 0.022 * q) * z)
            m.capsule(p, n, 0.056 - 0.004 * q, 0.052 - 0.004 * q, "metal" if q % 2 else "gold", k=0.006)
            p = n
        m.sphere(p, 0.03, "glow")
    m.capsule(P(-0.34, 0.06, 0), P(-0.45, 0.14 + 0.02 * s.s, 0.03 * s.c), 0.06, 0.03, "b", k=0.03)
    m.hd, m.bk = (H, RH, 0.12), (P(-0.05, 0.1, 0), R, 0.24)
    return m


def bellowbird(s):
    """Half stork, half accordion. It breathes in, and you had better not be in front when it stops."""
    m = KModel()
    x = lunge(s, 0.22)
    sq = 1 + (0.1 * s.s if s.idle else 0.06 * s.c) + (0.35 * max(-s.atk, 0) - 0.3 * max(s.atk, 0))
    up = 0.74 - 0.5 * s.dead + (0.04 * abs(s.s) if s.walk else 0)
    R = rot(pitch=0.12 + 0.2 * s.atk, roll=1.1 * s.dead)
    P = frame(V(x, up, 0), R)
    n = 7
    for q in range(n):                                                    # the bellows
        u = (q - (n - 1) / 2) / n
        xx = 0.46 * u * sq
        m.cyl(P(xx - 0.02, 0, 0), P(xx + 0.02, 0, 0), 0.245 - 0.05 * abs(u) * 2, "a" if q % 2 else "b", r2=0.245 - 0.05 * abs(u) * 2)
        m.torus(P(xx, 0, 0), 0.235 - 0.05 * abs(u) * 2, 0.018, "gold" if q in (0, n - 1) else "a", axis=R @ V(1, 0, 0))
    m.cyl(P(-0.24 * sq, 0, 0), P(0.24 * sq, 0, 0), 0.17, "b")
    for e in (-1, 1):
        m.ellipsoid(P(0.27 * sq * e, 0, 0), (0.09, 0.2, 0.2), "c", R=R)
    H = P(0.27 * sq + 0.14 + 0.1 * max(s.atk, 0), 0.38 - 0.16 * max(s.atk, 0), 0)
    a = P(0.27 * sq, 0.08, 0)
    mid = P(0.27 * sq + 0.13, 0.2, 0)
    m.capsule(a, mid, 0.085, 0.06, "c", k=0.03)
    m.capsule(mid, H, 0.06, 0.07, "c", k=0.03)
    Q = frame(H, R)
    m.sphere(H, 0.115, "c")
    m.cyl(Q(0.07, 0, 0), Q(0.27, -0.03, 0), 0.04, "gold", r2=0.045)       # trumpet for a beak
    m.cyl(Q(0.27, -0.03, 0), Q(0.37, -0.045, 0), 0.045, "gold", r2=0.12)
    m.cyl(Q(0.355, -0.043, 0), Q(0.375, -0.046, 0), 0.09, "eye", r2=0.1)
    for z in (-1, 1):
        m.sphere(Q(0.05, 0.045, 0.085 * z), 0.035, "white")
        m.sphere(Q(0.072, 0.045, 0.1 * z), 0.022, "eye")
        w = 0.35 * s.s if s.walk else 0.08 * s.s
        sh, tp = P(0.0, 0.12, 0.22 * z), P(-0.2, 0.05 + 0.2 * w + 0.25 * max(-s.atk, 0), 0.42 * z)
        m.capsule(sh, tp, 0.05, 0.03, "c", k=0.02)
        for q in range(4):
            u = q / 3
            b = sh * (1 - u) + tp * u
            m.capsule(b, b + R @ V(-0.2, -0.05 - 0.03 * q, 0.05 * z), 0.04, 0.012, "c" if q % 2 else "b", k=0.01)
        t = TAU * (s.t + (0.5 if z > 0 else 0))
        st, lf = (0.16 * math.sin(t), 0.12 * max(0, math.cos(t))) if s.walk else (0, 0)
        hip, ft = P(-0.02, -0.2, 0.1 * z), V(x + 0.02 + st, 0.03 + lf, 0.12 * z) if not s.dead else P(-0.05, -0.6, 0.12 * z)
        kn, ft = ik(hip, ft, 0.29, 0.29, pole=(-1, 0, 0))
        m.capsule(hip, kn, 0.034, 0.026, "metal")
        m.capsule(kn, ft, 0.026, 0.024, "metal")
        for q in (-1, 0, 1):
            m.capsule(ft, ft + V(0.13, -0.01, 0.06 * q), 0.022, 0.012, "gold")
    for q in range(4):
        m.capsule(Q(-0.04, 0.09, 0), Q(-0.12 - 0.04 * q, 0.24 - 0.06 * q, 0.04 * (q % 2 - 0.5)), 0.03, 0.01, "glow" if q == 0 else "a", k=0.01)
    if s.atk > 0.4:                                                       # the note itself
        for q in range(3):
            m.torus(Q(0.5 + 0.14 * q, -0.06, 0), 0.1 + 0.05 * q, 0.018, "glow", axis=R @ V(1, 0, 0))
    m.hd, m.bk = (H, R, 0.12), (P(0, 0.1, 0), R, 0.22)
    return m


def draganchor(s):
    """It used to hold an island. The island left. It is not angry, only heavy."""
    m = KModel()
    x = lunge(s, 0.22)
    hop = 0.14 * abs(s.s) if s.walk else 0.01 * s.s
    R = rot(roll=(0.14 * s.s if s.walk else 0.03 * s.s) + 1.35 * s.dead, pitch=0.7 * s.atk)
    P = frame(V(x, 0.1 + hop, 0), R)
    m.capsule(P(0, 0.05, 0), P(0, 1.02, 0), 0.085, 0.07, "a")
    p = None
    for q in range(11):                                                   # the arms
        a = math.pi * (0.08 + 0.84 * q / 10)
        n = P(0, 0.48 - 0.44 * math.sin(a), 0.5 * math.cos(a))
        if p is not None:
            m.capsule(p, n, 0.075, 0.075, "a", k=0.01)
        p = n
    for z in (-1, 1):
        tip = P(0, 0.44, 0.5 * z)
        m.capsule(tip, P(0, 0.66, 0.42 * z), 0.075, 0.01, "metal", k=0.01)
        m.capsule(tip, P(0.02, 0.46, 0.68 * z), 0.06, 0.012, "metal", k=0.01)
        m.capsule(tip, P(0, 0.44, 0.3 * z), 0.06, 0.016, "metal", k=0.01)
        m.sphere(P(0, 0.9, 0.36 * z), 0.075, "b")
    m.capsule(P(0, 0.9, -0.36), P(0, 0.9, 0.36), 0.05, None, "b")
    for y in (0.3, 0.62):
        m.torus(P(0, y, 0), 0.085, 0.03, "gold", axis=R @ V(0, 1, 0))
    m.torus(P(0, 1.13, 0), 0.1, 0.034, "metal", axis=R @ V(1, 0, 0))
    E_ = P(0.05, 0.47, 0)                                                 # the eye, in the crossing
    m.sphere(E_, 0.135, "b")
    m.sphere(E_ + R @ V(0.06, 0, 0), 0.1, "white")
    m.sphere(E_ + R @ V(0.125, 0.01, 0), 0.05, "glow")
    m.sphere(E_ + R @ V(0.16, 0.01, 0), 0.024, "eye")
    lid = 0.05 - 0.05 * s.hurt - 0.04 * s.atk
    m.ellipsoid(E_ + R @ V(0.06, lid + 0.06, 0), (0.11, 0.06, 0.12), "b", R=R)
    for q in range(5):                                                    # weed and barnacles
        a = q * 1.3
        m.sphere(P(0.05 * math.cos(a), 0.12 + 0.16 * q, 0.07 * math.sin(a)), 0.045, "c", k=0.01)
    for q in range(4):
        z = -0.42 + 0.28 * q
        m.capsule(P(0.03, 0.9, z * 0.75), P(0.06, 0.7 - 0.05 * (q % 2) + 0.02 * s.s, z * 0.75), 0.028, 0.012, "c", k=0.01)
    pr = P(0, 1.13, 0)
    for q in range(7):                                                    # what is left of the chain
        u = (q + 1) / 7
        n = P(-0.1 - 0.5 * u, 1.16 - 1.0 * u * u + 0.05 * math.sin(TAU * s.t - q), 0.12 * math.sin(TAU * s.t - q * 0.7))
        n = V(n[0], max(n[1], 0.04), n[2])
        d = unit(n - pr)
        m.torus((pr + n) / 2, 0.055, 0.02, "metal", axis=np.cross(d, V(0, 1, 0) if q % 2 else V(0, 0.2, 1)) + 1e-3)
        pr = n
    m.hd, m.bk = (P(0, 0.95, 0), R, 0.12), (P(-0.05, 0.5, 0), R, 0.16)
    return m


def balloonsquid(s):
    """Fills itself with warm air and carries off picnics."""
    m = KModel()
    x = lunge(s, 0.24)
    c = V(x, 1.02 + 0.06 * s.s - 0.72 * s.dead, 0)
    R = rot(pitch=0.05 + 0.4 * s.atk, roll=0.06 * s.c + 0.9 * s.dead)
    P = frame(c, R)
    pf = 1 + 0.04 * s.s - 0.2 * s.dead - 0.1 * max(s.atk, 0)
    for q in range(12):                                                   # the envelope, in gores
        a = q * TAU / 12
        m.ellipsoid(P(0.17 * math.cos(a) * pf, 0.17, 0.17 * math.sin(a) * pf), (0.2 * pf, 0.4 * pf, 0.2 * pf), "a" if q % 2 else "b", R=R)
    m.sphere(P(0, 0.56 * pf, 0), 0.06, "gold")
    m.torus(P(0, -0.12, 0), 0.24, 0.03, "gold", axis=R @ V(0, 1, 0))
    m.cyl(P(0, -0.3, 0), P(0, -0.1, 0), 0.15, "a", r2=0.24)
    for z in (-1, 1):
        m.ellipsoid(P(0.34, 0.04, 0.13 * z), (0.05, 0.085, 0.07), "white", R=R)
        m.ellipsoid(P(0.385, 0.035, 0.12 * z), (0.022, 0.05, 0.035), "eye", R=R)
        m.sphere(P(0.4, 0.06, 0.105 * z), 0.014, "white")
        m.capsule(P(0.37, 0.15, 0.07 * z), P(0.34, 0.16 + 0.05 * s.hurt - 0.05 * s.atk, 0.2 * z), 0.022, 0.016, "b")
    m.ellipsoid(P(0, -0.27, 0), (0.1, 0.05, 0.1), "eye", R=R)
    fl = 0.12 + 0.03 * s.c + 0.12 * max(s.atk, 0)
    if not s.dead:
        m.ellipsoid(P(0, -0.3 - fl * 0.5, 0), (0.05, fl, 0.05), "glow", R=R)
    for q in range(8):                                                    # arms
        a = q * TAU / 8 + 0.2
        d = V(math.cos(a), 0, math.sin(a))
        p = P(*(d * 0.17 + V(0, -0.24, 0)))
        rc = max(s.atk, 0) * max(0, d[0])
        for w in range(5):
            u = (w + 1) / 5
            sw = 0.05 * math.sin(TAU * s.t + q * 1.7 - w * 0.9)
            n = P(*(d * (0.17 + 0.17 * u + sw * u) + V(0.35 * rc * u, -0.24 - 0.48 * u + 0.3 * rc * u + (0.13 * u ** 4), 0)))
            n = V(n[0], max(n[1], 0.03), n[2])
            m.capsule(p, n, 0.052 - 0.007 * w, 0.045 - 0.007 * w, "a" if q % 2 else "b", k=0.01)
            if w in (1, 3):
                m.sphere(n + V(*(d * 0.02)), 0.026, "c")
            p = n
    if not s.dead:                                                        # the picnic
        b = P(0.02, -0.62, 0)
        m.cyl(b + V(0, -0.12, 0), b, 0.1, "c", r2=0.135)
        m.torus(b, 0.135, 0.02, "gold")
        m.sphere(b + V(0.04, 0.03, 0.03), 0.055, "white")
        m.sphere(b + V(-0.05, 0.03, -0.03), 0.05, "glow")
    m.hd, m.bk = (P(0, 0.35, 0), R, 0.28), (P(-0.1, 0.1, 0), R, 0.25)
    return m


def weathercock(s):
    """An iron rooster. It always knows where the wind is coming from, and it always blames you."""
    m = KModel()
    x = lunge(s, 0.3)
    hop = 0.2 * abs(s.s) if s.walk else 0
    sp_ = 0.05 * s.s + 0.16 * (1 if s.walk and abs(s.s) < 0.3 else 0)
    R = rot(roll=1.4 * s.dead, pitch=0.4 * s.atk)
    base_ = V(x, 0.04 + hop, 0)
    P = frame(base_, R)
    p = P(0.0, 0.0, 0)
    for q in range(22):                                                   # a spring for a leg
        a = q * 0.95
        n = P(0.1 * math.cos(a), 0.02 + q * (0.0165 - 0.05 * sp_ * 0.3), 0.1 * math.sin(a))
        if q:
            m.capsule(p, n, 0.02, None, "metal")
        p = n
    m.cyl(P(0, -0.03, 0), P(0, 0.02, 0), 0.15, "metal", r2=0.12)
    m.capsule(P(0, 0.34, 0), P(0, 0.62, 0), 0.026, None, "metal")
    RY = R @ rot(yaw=TAU * s.t / 4 + 0.5)
    for q in range(4):                                                    # N, E, S, W, in no special order
        d = RY @ V(math.cos(q * math.pi / 2), 0, math.sin(q * math.pi / 2))
        a = P(0, 0.42, 0)
        m.capsule(a, a + d * 0.3, 0.018, None, "gold")
        m.sphere(a + d * 0.32, 0.042, "glow" if q == 0 else "gold")
    B = frame(P(0, 0.8, 0), R)
    m.ellipsoid(B(0, 0, 0), (0.24, 0.16, 0.11), "a", R=R)
    m.capsule(B(0.12, 0.04, 0), B(0.25, 0.26, 0), 0.12, 0.075, "a", k=0.04)
    H = B(0.27 + 0.06 * max(s.atk, 0), 0.31 - 0.08 * max(s.atk, 0), 0)
    Q = frame(H, R)
    m.sphere(H, 0.09, "a")
    op = 0.05 * max(s.atk, 0)
    m.capsule(Q(0.07, 0.01 + op, 0), Q(0.2, -0.01 + op, 0), 0.035, 0.006, "gold")
    m.capsule(Q(0.07, -0.02 - op, 0), Q(0.16, -0.04 - op, 0), 0.026, 0.006, "gold")
    for q in range(4):
        m.capsule(Q(0.06 - 0.05 * q, 0.07, 0), Q(0.07 - 0.075 * q, 0.19 - 0.02 * abs(q - 1), 0), 0.036, 0.018, "c", k=0.012)
    m.capsule(Q(0.07, -0.07, 0), Q(0.08, -0.17, 0), 0.032, 0.02, "c", k=0.01)
    for z in (-1, 1):
        m.sphere(Q(0.045, 0.025, 0.07 * z), 0.028, "glow")
        m.ellipsoid(B(-0.02, 0.02, 0.1 * z), (0.15, 0.09, 0.03), "b", R=R @ rot(pitch=-0.2 + 0.9 * max(s.atk, 0)))
        for q in range(3):
            m.capsule(B(-0.02 - 0.05 * q, 0.03, 0.125 * z), B(-0.15 - 0.05 * q, -0.05 + 0.05 * q, 0.13 * z), 0.022, 0.008, "metal")
    for q in range(6):                                                    # sickle tail
        a = 0.35 + 0.34 * q
        e1 = B(-0.2 - 0.2 * math.sin(a), 0.05 + 0.3 * math.cos(a) * 0.9 + 0.08, 0.02 * (q % 2 - 0.5))
        e2 = B(-0.3 - 0.34 * math.sin(a), 0.02 + 0.3 * math.cos(a), 0.02 * (q % 2 - 0.5))
        m.capsule(B(-0.18, 0.05, 0), e1, 0.045, 0.034, "b" if q % 2 else "c", k=0.01)
        m.capsule(e1, e2, 0.034, 0.008, "b" if q % 2 else "c", k=0.01)
    m.hd, m.bk = (H, R, 0.09), (B(-0.05, 0.08, 0), R, 0.13)
    return m


def thunderdrum(s):
    """Nobody plays it. It plays."""
    m = KModel()
    x = lunge(s, 0.18)
    c = V(x, 0.74 + 0.05 * s.s - 0.4 * s.dead, 0)
    R = rot(pitch=0.12 * s.atk - 0.9 * s.dead, roll=0.05 * s.c)
    P = frame(c, R)
    for q in range(5):                                                    # barrel of staves
        xx = -0.2 + 0.1 * q
        r = 0.34 - 0.05 * ((q - 2) / 2) ** 2
        m.cyl(P(xx - 0.05, 0, 0), P(xx + 0.05, 0, 0), r, "a")
    for e in (-1, 1):
        m.cyl(P(0.25 * e, 0, 0), P(0.275 * e, 0, 0), 0.29, "b")
        m.torus(P(0.245 * e, 0, 0), 0.3, 0.036, "gold", axis=R @ V(1, 0, 0))
    for q in range(14):
        a = q * TAU / 14
        m.sphere(P(0.245, 0.33 * math.cos(a), 0.33 * math.sin(a)), 0.024, "metal")
        m.capsule(P(0.22, 0.32 * math.cos(a), 0.32 * math.sin(a)), P(-0.22, 0.32 * math.cos(a + 0.45), 0.32 * math.sin(a + 0.45)), 0.012, None, "c")
    pu = 0.03 * max(s.atk, 0)
    for z in (-1, 1):                                                     # the face on the skin
        m.capsule(P(0.285 + pu, 0.13, 0.05 * z), P(0.285 + pu, 0.17 - 0.05 * s.atk, 0.19 * z), 0.03, 0.016, "eye")
        m.ellipsoid(P(0.285 + pu, 0.06, 0.115 * z), (0.02, 0.05, 0.055), "glow", R=R)
        m.sphere(P(0.3 + pu, 0.055, 0.11 * z), 0.022, "eye")
        m.torus(P(0.284 + pu, -0.03, 0.2 * z), 0.036, 0.011, "c", axis=R @ V(1, 0, 0))
        m.capsule(P(0.29 + pu, -0.12, 0.09 * z), P(0.295 + pu, -0.06, 0.1 * z), 0.022, 0.006, "white")
    m.ellipsoid(P(0.286 + pu, -0.12, 0), (0.016, 0.035 + 0.05 * max(s.atk, 0), 0.12), "eye", R=R)
    m.ellipsoid(P(0.286, -0.0, 0), (0.03, 0.03, 0.035), "c", R=R)
    m.torus(P(-0.05, 0.36, 0), 0.09, 0.026, "gold", axis=R @ V(1, 0, 0))
    for z in (-1, 1):                                                     # two sticks and nobody
        up = max(-s.atk, 0) if z > 0 else max(-s.atk, 0) * 0.6
        dw = max(s.atk, 0)
        bt = 0.05 * s.s * z
        a = P(0.2 + 0.05 * dw, 0.32 + 0.3 * up + bt - 0.1 * dw, (0.52 - 0.1 * dw) * z)
        b = P(0.36 + 0.02 * dw, 0.14 + 0.44 * up + bt * 2 - 0.08 * dw, (0.3 - 0.12 * dw) * z)
        if s.dead:
            a, b = V(x + 0.1, 0.05, 0.5 * z), V(x + 0.4, 0.05, 0.36 * z)
        m.capsule(a, b, 0.024, 0.026, "metal")
        m.sphere(b, 0.062, "c")
        m.sphere(a, 0.034, "glow")
    if not s.dead:
        for q in range(5):                                                # a small storm of its own
            a = TAU * (q / 5 + s.t / 5)
            m.ellipsoid(P(0.24 * math.cos(a) - 0.06, -0.42 + 0.02 * (q % 2), 0.28 * math.sin(a)), (0.14, 0.075, 0.13), "white", k=0.05)
        for q in range(2):
            z = 0.12 * (-1) ** q
            y = -0.46
            k_ = 0.05 * (1 if (s.i + q) % 2 else -1)
            m.capsule(P(0, y, z), P(0.05 + k_, y - 0.1, z), 0.02, None, "glow")
            m.capsule(P(0.05 + k_, y - 0.1, z), P(-0.02 + k_, y - 0.2, z), 0.018, 0.005, "glow")
    m.hd, m.bk = (P(0, 0.28, 0), R, 0.22), (P(-0.2, 0, 0), R, 0.3)
    return m


def cloudwhale(s):
    """Old Mother Windrose. There is a house on her back. There is a light on in the house."""
    m = KModel()
    x = lunge(s, 0.26)
    c = V(x, 0.92 + 0.05 * s.s - 0.52 * s.dead, 0)
    R = rot(pitch=-0.05 + 0.3 * s.atk, roll=0.05 * s.c + 0.35 * s.dead)
    P = frame(c, R)
    for q in range(9):                                                    # the body tapers into the tail
        u = q / 8
        xx = 0.42 - 1.0 * u
        w = 0.06 * math.sin(TAU * s.t - u * 3) * u
        r = 0.36 * math.sin(math.pi * (0.32 + 0.62 * (1 - u))) ** 0.8 * (1 - 0.42 * u) + 0.03
        m.ellipsoid(P(xx, 0.02 + w + 0.06 * u, 0), (0.24, r * 0.86, r), "a", k=0.06, R=R)
        if q < 6:
            m.ellipsoid(P(xx + 0.03, -0.1 + w, 0), (0.22, r * 0.72, r * 0.86), "b", k=0.03, R=R)
    op = 0.05 + 0.16 * max(s.atk, 0)
    m.ellipsoid(P(0.52, 0.03 + op * 0.3, 0), (0.24, 0.2, 0.29), "a", k=0.06, R=R)
    m.ellipsoid(P(0.5, -0.17 - op, 0), (0.23, 0.12, 0.27), "b", k=0.03, R=R)
    m.ellipsoid(P(0.62, -0.1 - op * 0.4, 0), (0.13, 0.03 + op * 0.55, 0.22), "eye", R=R)
    for q in range(9):                                                    # baleen, pleats
        z = -0.2 + 0.05 * q
        m.capsule(P(0.72 - 0.5 * z * z, -0.06, z), P(0.7 - 0.5 * z * z, -0.1 - op * 0.6, z), 0.016, 0.008, "white")
        if q % 2:
            m.capsule(P(0.68 - z * z, -0.22 - op, z), P(0.1, -0.33, z * 1.2), 0.012, None, "c")
    for z in (-1, 1):
        m.sphere(P(0.47, 0.02, 0.27 * z), 0.05, "eye")
        m.sphere(P(0.495, 0.03, 0.295 * z), 0.024, "glow")
        m.capsule(P(0.4, 0.09, 0.27 * z), P(0.56, 0.08, 0.26 * z), 0.028, 0.02, "a", k=0.01)
        f = math.sin(TAU * s.t) * 0.3 * (1 - s.dead) + 0.35 * max(-s.atk, 0)
        p, r = P(0.18, -0.16, 0.26 * z), 0.13
        for q in range(5):                                                # fins like sails
            u = (q + 1) / 5
            n = P(0.18 - 0.28 * u, -0.16 + f * u * u - 0.05 * u, (0.26 + 0.6 * u) * z)
            m.capsule(p, n, r, r - 0.02, "a", k=0.03)
            m.ellipsoid(n + V(0, 0.0, 0), (0.13 - 0.014 * q, 0.03, 0.09), "b", k=0.03)
            p, r = n, r - 0.02
        t0 = P(-0.66, 0.1 + 0.06 * math.sin(TAU * s.t - 3), 0)
        t1 = P(-0.94, 0.17 + 0.16 * math.sin(TAU * s.t - 3.6), 0.3 * z)
        m.capsule(t0, t1, 0.085, 0.045, "a", k=0.04)
        m.capsule(t1, t1 + R @ V(-0.08, 0.02, 0.12 * z), 0.05, 0.015, "a", k=0.02)
        for q in range(4):
            m.sphere(P(0.28 - 0.17 * q, -0.02, (0.34 - 0.035 * q) * z), 0.026, "glow")
    g = np.random.default_rng(9)
    for q in range(16):                                                   # meadow on her back
        a, rr = q * 2.4, 0.25 * math.sqrt(q / 16)
        m.ellipsoid(P(0.05 + 1.25 * rr * math.cos(a), 0.32 - 0.4 * rr * rr + 0.012 * (q % 3), 0.85 * rr * math.sin(a)), (0.1, 0.045, 0.09), "c", k=0.03, R=R)
        if q % 2:
            b = P(0.05 + 1.2 * rr * math.cos(a), 0.35 - 0.4 * rr * rr, 0.85 * rr * math.sin(a))
            m.capsule(b, b + R @ V(0.02 * s.s, 0.06 + 0.03 * g.random(), 0.01), 0.012, 0.004, "c")
    hB = P(0.12, 0.44, -0.04)                                             # the house
    m.box(hB, (0.085, 0.08, 0.08), "white", R=R, r=0.01)
    for z in (-1, 1):
        m.box(hB + R @ V(0, 0.115, 0.045 * z), (0.105, 0.012, 0.075), "gold", R=R @ rot(roll=0.75 * z), r=0.005)
    m.box(hB + R @ V(0.087, 0.0, 0.03), (0.01, 0.035, 0.025), "glow", R=R, r=0.004)
    m.box(hB + R @ V(0.02, 0.0, 0.083), (0.03, 0.03, 0.01), "glow", R=R, r=0.004)
    m.box(hB + R @ V(-0.05, 0.17, -0.03), (0.02, 0.05, 0.02), "metal", R=R, r=0.004)
    m.capsule(P(-0.12, 0.34, 0.03), P(-0.17, 0.62, 0.05), 0.026, 0.016, "metal")
    for q in range(6):
        a = q * TAU / 6
        m.sphere(P(-0.18 + 0.075 * math.cos(a), 0.64 + 0.03 * (q % 2), 0.05 + 0.08 * math.sin(a)), 0.07, "c", k=0.02)
    for q in range(8):                                                    # and the weather underneath
        a = q * TAU / 8
        if not s.dead:
            m.ellipsoid(P(-0.06 + 0.5 * math.cos(a), -0.44 + 0.03 * math.sin(TAU * s.t + a), 0.34 * math.sin(a)), (0.2, 0.09, 0.16), "white", k=0.06)
    m.hd, m.bk = (P(0.5, 0.1, 0), R, 0.24), (P(-0.1, 0.1, 0), R, 0.3)
    return m


NEW = {
    "kiteling": sp(kiteling, (20, (0.36, 0.84), 0.17), (85, (0.5, 0.95), 0.12), (205, (0.42, 0.9), 0.12), glow=90, k=1.0, metal=60, mlight=(0.28, 0.72)),
    "stormgoat": sp(stormgoat, (255, (0.42, 0.95), 0.035), (250, (0.3, 0.72), 0.06), (270, (0.2, 0.5), 0.05), glow=95, k=1.05),
    "bellowbird": sp(bellowbird, (345, (0.3, 0.74), 0.16), (20, (0.2, 0.5), 0.08), (215, (0.4, 0.86), 0.08), glow=75, k=1.12),
    "draganchor": sp(draganchor, (235, (0.2, 0.62), 0.05), (30, (0.24, 0.6), 0.1), (150, (0.3, 0.7), 0.1), glow=40, k=1.35, metal=40, mlight=(0.24, 0.7)),
    "balloonsquid": sp(balloonsquid, (15, (0.36, 0.84), 0.18), (75, (0.5, 0.95), 0.13), (45, (0.3, 0.7), 0.09), glow=55, k=1.05),
    "weathercock": sp(weathercock, (165, (0.24, 0.72), 0.08), (180, (0.32, 0.84), 0.09), (28, (0.34, 0.78), 0.18), glow=100, k=1.15),
    "thunderdrum": sp(thunderdrum, (22, (0.26, 0.68), 0.16), (80, (0.52, 0.96), 0.05), (255, (0.28, 0.66), 0.14), glow=98, k=1.1),
    "windrose": sp(cloudwhale, (240, (0.3, 0.86), 0.085), (225, (0.5, 0.98), 0.04), (145, (0.34, 0.8), 0.14), glow=88, k=1.9),
}
M.SPECIES.update(NEW)
NEW_HU = {
    "skycorsair": dict(style="slash", outfit="coat", c1=(20, (0.24, 0.62), 0.14), c2=(80, (0.5, 0.94), 0.13), glow=200, metal=245, mlight=(0.3, 0.95), hat="bandana", trim="c2", skirt="c1", weapon="saber", strap="leather", boot="leather", hair=(45, (0.2, 0.56), 0.08), sex="f"),
    "skygunner": dict(style="bow", outfit="tunic", c1=(215, (0.26, 0.64), 0.09), c2=(50, (0.4, 0.8), 0.14), glow=60, metal=60, mlight=(0.28, 0.86), hat="goggles", trim="c2", weapon="rifle", strap="leather", boot="leather", hair=(20, (0.3, 0.72), 0.15), sex="m"),
}
M.HUMANOID.update(NEW_HU)
NEW_NPC = {
    "kitemaker": dict(style="none", outfit="coat", c1=(350, (0.34, 0.78), 0.16), c2=(85, (0.56, 0.96), 0.13), glow=85, trim="c2", skirt="c1", strap="leather", sex="f", fhair="tail", bare=True, hair=(260, (0.6, 0.98), 0.01)),
    "aeronaut": dict(style="none", outfit="coat", c1=(40, (0.3, 0.66), 0.09), c2=(205, (0.46, 0.9), 0.11), glow=200, hat="goggles", trim="c2", skirt="c1", strap="leather", sex="m", bare=True, hair=(28, (0.34, 0.78), 0.16)),
    "windle": dict(style="none", outfit="coat", c1=(205, (0.36, 0.74), 0.07), c2=(20, (0.6, 0.97), 0.08), glow=40, trim="c2", skirt="c2", sex="f", fhair="bun", bare=True, hair=(270, (0.56, 0.94), 0.012)),
}
M.NPCS.update(NEW_NPC)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*NEW, *NEW_HU, *NEW_NPC])
