"""Seventh book of monsters: the Weather Orchard, where the weather is grown.
`python weather.py [names]` renders, `python weather.py preview out.png sp:cloudlamb:idle:0:2 ...` shows a few frames."""
import sys

import pioneers  # noqa: F401  registers everything before it
import monsters as M
from bestiary import *
from folk import one, GREY, STRAW, RUST

ZA = V(0, 0, 1)


def fluff(m, P, R, spots, mat="a", k=0.05):
    for (x, y, z), r in spots:
        m.ellipsoid(P(x, y, z), (r, r * 0.88, r), mat, R=R, k=k)


def cloudlamb(s):
    """A small cloud that has seen a sheep once, and liked what it saw."""
    m = KModel()
    x = lunge(s, 0.36)
    y = 0.46 + 0.03 * s.s + (0.06 * abs(s.s) if s.walk else 0) - 0.26 * s.dead
    R = rot(pitch=-0.22 * s.atk + 0.05 * s.s, roll=0.5 * s.dead)
    P = frame(V(x, y, 0), R)
    fluff(m, P, R, [((0, 0, 0), 0.25), ((-0.2, 0.03, 0.1), 0.18), ((-0.2, 0.03, -0.1), 0.18), ((0.04, 0.13, 0.12), 0.17), ((0.04, 0.13, -0.12), 0.17), ((-0.12, 0.17, 0), 0.18), ((-0.33, 0.05, 0), 0.1)])
    for ax in (-0.17, 0.12):                                              # legs of rain: they never quite land
        for z in (-1, 1):
            ph = TAU * (s.t + (ax > 0) * 0.5 + (z > 0) * 0.5)
            for q in range(2):
                d = ((s.t + q * 0.5 + (ax > 0) * 0.25) % 1) * 0.1 if not s.dead else 0
                a = P(ax + (0.05 * math.sin(ph) if s.walk else 0), -0.2 - 0.12 * q - d, 0.13 * z)
                if a[1] > 0.03:
                    m.ellipsoid(a, (0.036, 0.055, 0.036), "glow")
    H = P(0.29, 0.08 - 0.02 * s.s, 0)
    m.ellipsoid(H, (0.13, 0.115, 0.115), "b", R=R)
    fluff(m, frame(H, R), R, [((-0.03, 0.1, 0), 0.09), ((-0.02, 0.08, 0.07), 0.065), ((-0.02, 0.08, -0.07), 0.065)])
    for z in (-1, 1):
        m.ellipsoid(H + R @ V(-0.03, 0.0, 0.14 * z), (0.045, 0.03, 0.07), "b", R=R)
        m.ellipsoid(H + R @ V(0.1, 0.02, 0.055 * z), (0.024, 0.034 if not s.dead else 0.008, 0.024), "eye")
        m.sphere(H + R @ V(0.118, 0.035, 0.05 * z), 0.01, "white")
        m.sphere(H + R @ V(0.09, -0.03, 0.08 * z), 0.02, "c")
    m.hd, m.bk = (H + R @ V(0, 0.05, 0), R, 0.13), (P(-0.08, 0.14, 0), R, 0.2)
    return m


def hailhen(s):
    """What she lays is hail. She is very proud of every single one."""
    m = KModel()
    x = lunge(s, 0.3)
    y = 0.36 + 0.012 * s.s + (0.03 * abs(s.s) if s.walk else 0) - 0.18 * s.dead
    R = rot(pitch=-0.4 * s.atk, roll=1.1 * s.dead)
    P = frame(V(x, y, 0), R)
    m.ellipsoid(P(0, 0, 0), (0.25, 0.21, 0.2), "a", R=R)
    m.ellipsoid(P(0.12, 0.05, 0), (0.15, 0.18, 0.15), "a", R=R, k=0.06)
    for q in range(5):                                                    # a tail of icicles
        t = -0.5 + 0.25 * q
        m.capsule(P(-0.18, 0.08, 0.08 * t), P(-0.4 - 0.03 * math.cos(3 * t), 0.3 + 0.03 * s.s, 0.3 * t), 0.045, 0.008, "glow" if q % 2 else "b", k=0.01)
    for z in (-1, 1):
        fl = 0.3 * max(s.atk, 0) + (0.05 * s.s if s.walk else 0)
        for q in range(4):
            a = P(0.06 - 0.02 * q, 0.07 - 0.04 * q, 0.18 * z)
            m.capsule(a, a + R @ V(-0.22, -0.03 + fl, (0.03 + fl) * z), 0.05, 0.015, "b" if q % 2 else "a")
        ph = TAU * (s.t + (z > 0) * 0.5)
        st, lf = (0.09 * math.sin(ph), 0.06 * max(0, math.cos(ph))) if s.walk else (0, 0)
        ft = V(x + 0.03 + st, 0.02 + lf, 0.09 * z) if not s.dead else P(0.05, -0.36, 0.09 * z)
        m.capsule(P(0.0, -0.16, 0.08 * z), ft, 0.026, 0.02, "c")
        for q in (-1, 0, 1):
            m.capsule(ft, ft + V(0.09, 0, 0.045 * q), 0.018, 0.01, "c")
    r = max(s.atk, 0)
    H = P(0.23 + 0.1 * r, 0.26 - 0.08 * r, 0)
    m.capsule(P(0.14, 0.12, 0), H, 0.11, 0.085, "a", k=0.05)
    m.sphere(H, 0.105, "a", k=0.03)
    m.capsule(H + R @ V(0.07, 0, 0), H + R @ V(0.18, -0.03, 0), 0.04, 0.006, "gold")
    for q in range(3):
        c = H + R @ V(-0.06 + 0.055 * q, 0.1, 0)
        m.capsule(c, c + R @ V(-0.02, 0.09 + 0.02 * (q == 1), 0), 0.032, 0.006, "glow")
    m.ellipsoid(H + R @ V(0.07, -0.1, 0), (0.025, 0.045, 0.02), "glow")
    for z in (-1, 1):
        m.sphere(H + R @ V(0.055, 0.03, 0.075 * z), 0.026, "eye")
        m.sphere(H + R @ V(0.07, 0.042, 0.088 * z), 0.01, "white")
    if s.atk <= 0 and not s.dead:                                         # and one more
        m.sphere(V(x - 0.36, 0.07, 0.14), 0.07, "white")
    m.hd, m.bk = (H + R @ V(0, 0.03, 0), R, 0.1), (P(-0.02, 0.14, 0), R, 0.18)
    return m


def bowworm(s):
    """Seven colours, no plan. When it stretches between two bushes, people make a wish on it."""
    m = KModel()
    x = lunge(s, 0.3)
    mats = ("a", "gold", "b", "glow", "c", "a", "gold")
    up = (0.5 + 0.5 * s.s) if s.walk else 0.42 + 0.06 * s.s
    up = up * (1 - 0.85 * s.dead) + 0.25 * max(-s.atk, 0)
    span = 0.4 - 0.13 * up
    pts = []
    for q in range(7):
        f = q / 6
        pts.append(V(x + 0.28 - 2 * span * f - 0.04, 0.115 + 0.5 * up * math.sin(math.pi * min(1, f * 1.02)), 0.02 * math.sin(q * 2 + s.t * TAU)))
    for q, (p, mt) in enumerate(zip(pts, mats)):
        m.ellipsoid(p, (0.115, 0.12, 0.125), mt, k=0.015)
        if q in (1, 5, 6) and not s.dead:
            for z in (-1, 1):
                m.capsule(p + V(0, -0.06, 0.07 * z), p + V(0.01, -0.12, 0.1 * z), 0.03, 0.02, "eye")
    p = max(s.atk, 0)
    H = pts[0] + V(0.1 + 0.08 * p, 0.09 + 0.1 * (1 - p) * (1 - s.dead), 0)
    m.capsule(pts[0], H, 0.1, 0.12, "a", k=0.02)
    m.sphere(H, 0.145, "a", k=0.02)
    for z in (-1, 1):
        m.ellipsoid(H + V(0.11, 0.03, 0.07 * z), (0.045, 0.06 if not s.dead else 0.012, 0.05), "white")
        m.ellipsoid(H + V(0.145, 0.028, 0.066 * z), (0.022, 0.036 if not s.dead else 0.008, 0.026), "eye")
        m.capsule(H + V(-0.02, 0.1, 0.05 * z), H + V(0.03, 0.25 + 0.02 * s.s, 0.1 * z), 0.018, 0.014, "c")
        m.sphere(H + V(0.03, 0.26 + 0.02 * s.s, 0.1 * z), 0.035, "gold")
        m.sphere(H + V(0.09, -0.05, 0.11 * z), 0.03, "gold")
    m.ellipsoid(H + V(0.13, -0.055, 0), (0.02, 0.014 + 0.04 * p, 0.04), "eye")
    R = np.eye(3)
    m.hd, m.bk = (H + V(0, 0.05, 0), R, 0.14), (pts[3], R, 0.12)
    return m


def puddling(s):
    """A pair of boots with the puddle still in them. It would like its feet back."""
    m = KModel()
    x = lunge(s, 0.3)
    R = rot(roll=0.8 * s.dead)
    yb = [0, 0]
    for i, z in enumerate((-1, 1)):
        ph = TAU * (s.t + (z > 0) * 0.5)
        st, lf = (0.13 * math.sin(ph), 0.12 * max(0, math.cos(ph))) if s.walk else (0, 0.0)
        c = V(x + st, lf, 0.13 * z)
        yb[i] = lf
        m.capsule(c + V(-0.02, 0.07, 0), c + V(0.13, 0.06, 0), 0.078, 0.07, "a", k=0.02)
        m.cyl(c + V(-0.03, 0.06, 0), c + V(-0.03, 0.34 - 0.12 * s.dead, 0), 0.085, "a", r2=0.1)
        m.torus(c + V(-0.03, 0.34 - 0.12 * s.dead, 0), 0.098, 0.02, "c", axis=V(0, 1, 0))
        m.box(c + V(0.04, 0.015, 0), (0.16, 0.018, 0.08), "c", r=0.012)
        m.capsule(c + V(-0.03, 0.3, 0), V(x, 0.46 - 0.2 * s.dead, 0.07 * z), 0.075, 0.1, "b", k=0.05)
    y = 0.58 + 0.02 * s.s + sum(yb) * 0.4 - 0.36 * s.dead
    P = frame(V(x - 0.02, y, 0), R @ rot(pitch=-0.3 * s.atk))
    w = 1 + 0.05 * s.s + 0.12 * max(s.atk, 0)
    m.ellipsoid(P(0, 0, 0), (0.19 * w, 0.2 / w, 0.2 * w), "b", R=R, k=0.05)
    m.capsule(P(0, 0.12, 0), P(-0.05, 0.32 + 0.02 * s.s, 0), 0.1, 0.012, "b", k=0.05)
    m.ellipsoid(P(0.06, 0.09, -0.1), (0.05, 0.03, 0.04), "white", R=R)
    for z in (-1, 1):
        r = max(s.atk, 0)
        m.capsule(P(0.03, 0.0, 0.17 * z), P(0.12 + 0.18 * r, -0.08 + 0.16 * r + 0.03 * s.s, 0.27 * z), 0.05, 0.035, "b", k=0.03)
        m.ellipsoid(P(0.165, 0.03, 0.065 * z), (0.025, 0.045 if not s.dead else 0.01, 0.03), "eye")
        m.sphere(P(0.187, 0.05, 0.058 * z), 0.012, "white")
    m.ellipsoid(P(0.18, -0.06, 0), (0.02, 0.022 + 0.03 * r, 0.03), "eye")
    for q in range(4):
        a = q * TAU / 4 + s.t * TAU
        d = P(0.28 * math.cos(a), 0.12 + 0.07 * math.sin(a * 2), 0.28 * math.sin(a))
        m.sphere(d, 0.024, "glow")
    m.hd, m.bk = (P(0, 0.14, 0), R, 0.12), (P(-0.12, 0.05, 0), R, 0.17)
    return m


def sunpip(s):
    """The fruit of a sun tree, dropped before it was ripe. It is furious about that."""
    m = KModel()
    x = lunge(s, 0.34)
    hop = 0.14 * abs(s.s) if s.walk else 0.02 * s.s
    r = 0.25
    c = V(x, 0.37 + hop - 0.14 * s.dead, 0)
    R = rot(pitch=-0.3 * s.atk, roll=0.2 * (s.s if s.walk else 0) + 0.9 * s.dead)
    P = frame(c, R)
    m.sphere(c, r, "a")
    sp = 1 + 0.25 * max(s.atk, 0) + 0.06 * s.s - 0.4 * s.dead
    for q in range(11):                                                   # rays, all round the face
        a = q * TAU / 11 + 0.25 * s.t * TAU / 11
        d = V(-0.05, math.sin(a), math.cos(a))
        L_ = (0.2 if q % 2 else 0.13) * sp
        m.capsule(c + R @ (d * r * 0.9), c + R @ (d * (r + L_)), 0.052, 0.008, "glow" if q % 2 else "b", k=0.01)
    for z in (-1, 1):
        ph = TAU * (s.t + (z > 0) * 0.5)
        ft = V(x + 0.02 + (0.09 * math.sin(ph) if s.walk else 0), 0.03 + hop * 0.8, 0.1 * z)
        m.capsule(P(0, -0.2, 0.08 * z), ft, 0.03, 0.026, "c")
        m.ellipsoid(ft + V(0.03, 0, 0), (0.07, 0.032, 0.045), "c")
        m.ellipsoid(P(0.215, 0.05, 0.085 * z), (0.035, 0.05 if not s.dead else 0.01, 0.036), "eye")
        m.sphere(P(0.245, 0.07, 0.078 * z), 0.014, "white")
        m.capsule(P(0.225, 0.13, 0.04 * z), P(0.2, 0.17, 0.14 * z), 0.02, 0.014, "c")
        m.sphere(P(0.2, -0.04, 0.14 * z), 0.035, "b")
    m.ellipsoid(P(0.23, -0.07, 0), (0.025, 0.022 + 0.035 * max(s.atk, 0), 0.05), "eye")
    m.capsule(P(-0.03, r * 0.94, 0), P(-0.07, r + 0.16, 0.02), 0.026, 0.018, "c")
    m.ellipsoid(P(-0.12, r + 0.16, 0.06), (0.1, 0.02, 0.05), "c", R=R @ rot(yaw=0.5))
    m.hd, m.bk = (P(0, 0.1, 0), R, 0.2), (P(-0.1, 0, 0), R, 0.22)
    return m


def gustling(s):
    """A small wind with a hat. The hat belongs to somebody else, and so does the scarf."""
    m = KModel()
    x = lunge(s, 0.4)
    h = 0.92 - 0.55 * s.dead
    lean = 0.12 * s.s + 0.3 * s.atk + (0.12 if s.walk else 0)
    n = 9
    for q in range(n):
        f = q / (n - 1)
        r = 0.05 + 0.25 * f ** 1.2
        wob = 0.05 * math.sin(TAU * (s.t + f * 1.2))
        c = V(x - 0.08 + lean * f + wob, 0.05 + h * 0.74 * f, 0.05 * math.cos(TAU * (s.t + f * 1.3)) * (1 - f))
        m.torus(c, r, 0.04 + 0.014 * f, "a" if q % 2 else "b", axis=rot(pitch=0.14 * math.sin(TAU * s.t + q), roll=0.14 * math.cos(TAU * s.t + q)) @ Y, k=0.02)
    H = V(x - 0.06 + lean, 0.05 + h * 0.8, 0)
    R = rot(pitch=-0.3 * s.atk, roll=0.15 * s.s)
    P = frame(H, R)
    m.ellipsoid(H, (0.22, 0.2, 0.22), "b", k=0.05)
    m.ellipsoid(P(0.05, 0.04, 0), (0.2, 0.17, 0.19), "a", R=R)
    for z in (-1, 1):
        m.ellipsoid(P(0.21, 0.06, 0.085 * z), (0.03, 0.05 if not s.dead else 0.01, 0.036), "eye")
        m.sphere(P(0.237, 0.08, 0.075 * z), 0.013, "white")
        m.sphere(P(0.18, -0.04, 0.14 * z), 0.04, "a", k=0.03)
    p = max(s.atk, 0)
    m.torus(P(0.235, -0.05, 0), 0.03 + 0.02 * p, 0.018, "b", axis=R @ V(1, 0, 0))
    if p:
        for q in range(3):
            m.torus(P(0.36 + 0.13 * q, -0.06, 0), 0.05 + 0.035 * q, 0.016, "glow", axis=R @ V(1, 0, 0))
    m.torus(P(0, -0.17, 0), 0.2, 0.05, "c", axis=R @ Y)
    for q in range(3):
        a = P(-0.18 - 0.1 * q, -0.17 + 0.05 * math.sin(TAU * s.t + q), 0.1 + 0.02 * q)
        m.capsule(a, P(-0.28 - 0.1 * q, -0.17 + 0.05 * math.sin(TAU * s.t + q + 1), 0.12 + 0.02 * q), 0.045, 0.04, "c", k=0.02)
    T = P(-0.02, 0.2 + 0.04 * abs(s.s), 0)
    m.cyl(T - R @ V(0, 0.02, 0), T + R @ V(0, 0.015, 0), 0.23, "eye", r2=0.22)
    m.cyl(T, T + R @ V(-0.01, 0.2, 0), 0.14, "eye", r2=0.15)
    m.torus(T + R @ V(0, 0.05, 0), 0.142, 0.022, "c", axis=R @ Y)
    m.hd, m.bk = (T, R, 0.14), (P(-0.12, 0, 0), R, 0.2)
    return m


def thunderhead(s):
    """The late storm. It was ordered for a Tuesday in spring, and nobody came to collect it."""
    m = KModel()
    x = lunge(s, 0.3)
    y = 1.02 + 0.03 * s.s - 0.56 * s.dead
    R = rot(pitch=-0.16 * s.atk, roll=0.22 * s.dead + 0.02 * s.s)
    P = frame(V(x, y, 0), R)
    g = np.random.default_rng(8)
    fluff(m, P, R, [((0, 0, 0), 0.44), ((-0.12, 0.08, 0.34), 0.31), ((-0.12, 0.08, -0.34), 0.31), ((0.02, 0.3, 0.2), 0.27), ((0.02, 0.3, -0.2), 0.27), ((-0.26, 0.22, 0), 0.31), ((0, 0.46, 0), 0.24), ((-0.04, -0.12, 0.5), 0.2), ((-0.04, -0.12, -0.5), 0.2)], "a", 0.07)
    fluff(m, P, R, [((0.05, -0.24, 0.18), 0.24), ((0.05, -0.24, -0.18), 0.24), ((-0.16, -0.24, 0), 0.26), ((0.0, -0.2, 0.42), 0.17), ((0.0, -0.2, -0.42), 0.17)], "b", 0.06)
    for q, (a, z) in enumerate(((0.08, 0.32), (0.08, -0.32), (-0.2, 0.2), (-0.2, -0.2))):      # it walks on lightning
        ph = TAU * (s.t + q * 0.25)
        st, lf = (0.13 * math.sin(ph), 0.13 * max(0, math.cos(ph))) if s.walk else (0, 0)
        p0, ft = P(a, -0.36, z), V(x + a + 0.04 + st, 0.02 + lf, z * 1.25)
        k1, k2 = p0 * 0.62 + ft * 0.38 + V(0.1, 0, 0.05), p0 * 0.4 + ft * 0.6 + V(-0.07, 0.05, -0.04)
        for u, w, r0, r1 in ((p0, k1, 0.055, 0.045), (k1, k2, 0.045, 0.04), (k2, ft, 0.04, 0.008)):
            m.capsule(u, w, r0, r1, "glow")
    for z in (-1, 1):
        m.ellipsoid(P(0.39, 0.09, 0.16 * z), (0.05, 0.07 if not s.dead else 0.012, 0.075), "glow", R=R)
        m.ellipsoid(P(0.43, 0.08, 0.145 * z), (0.026, 0.04 if not s.dead else 0.01, 0.03), "eye")
        m.capsule(P(0.41, 0.17, 0.07 * z), P(0.36, 0.25, 0.28 * z), 0.05, 0.03, "b")                    # brows
        for q in range(5):                                                                          # a moustache of icicles
            u = P(0.42 - 0.03 * q, -0.05 - 0.004 * q, (0.04 + 0.075 * q) * z)
            m.capsule(u, u + R @ V(0.02, -0.2 + 0.024 * q, 0.03 * z), 0.042, 0.006, "white")
        for q in range(3):                                                                          # horns: forked
            pass
        a, b, c = P(-0.02, 0.44, 0.2 * z), P(-0.04, 0.68, 0.36 * z), P(0.04, 0.9, 0.3 * z)
        m.capsule(a, b, 0.055, 0.045, "glow")
        m.capsule(b, c, 0.045, 0.008, "glow")
        m.capsule(b, P(-0.04, 0.8, 0.52 * z), 0.036, 0.006, "glow")
    m.ellipsoid(P(0.41, -0.16, 0), (0.05, 0.03 + 0.09 * max(s.atk, 0), 0.12), "eye", R=R)
    m.torus(P(-0.02, 0.6, 0), 0.16, 0.035, "gold", axis=R @ Y)                                       # and a crown: somebody's weather vane
    for q in range(4):
        a = q * TAU / 4 + 0.6 * s.s
        m.capsule(P(-0.02, 0.62, 0), P(-0.02 + 0.25 * math.cos(a), 0.68, 0.25 * math.sin(a)), 0.02, 0.012, "gold")
    m.capsule(P(-0.02, 0.6, 0), P(-0.02, 0.86, 0), 0.024, 0.02, "gold")
    for q in range(9):                                                                              # and rain, whatever else happens
        a, rr = g.uniform(0, TAU), g.uniform(0.15, 0.5)
        yy = (g.random() + s.t) % 1
        p = V(x + rr * math.cos(a) * 0.7, 0.06 + 0.6 * (1 - yy), rr * math.sin(a) * 1.1)
        if s.dead < 0.9:
            m.ellipsoid(p, (0.016, 0.05, 0.016), "c")
    m.hd, m.bk = (P(0, 0.42, 0), R, 0.22), (P(-0.26, 0.2, 0), R, 0.3)
    return m


NEW = {
    "cloudlamb": sp(cloudlamb, (240, (0.66, 1.0), 0.035), (275, (0.4, 0.74), 0.06), (10, (0.62, 0.92), 0.1), glow=225, k=1.05),
    "hailhen": sp(hailhen, (225, (0.6, 1.0), 0.05), (232, (0.42, 0.86), 0.09), (60, (0.44, 0.84), 0.14), glow=200, k=1.0),
    "bowworm": sp(bowworm, (22, (0.42, 0.84), 0.19), (145, (0.42, 0.84), 0.17), (305, (0.4, 0.8), 0.17), glow=225, k=1.2, metal=95, mlight=(0.5, 0.95)),
    "puddling": sp(puddling, (95, (0.5, 0.92), 0.16), (232, (0.4, 0.92), 0.13), (28, (0.4, 0.78), 0.18), glow=215, k=1.05),
    "sunpip": sp(sunpip, (85, (0.6, 0.98), 0.16), (55, (0.5, 0.86), 0.18), (135, (0.36, 0.72), 0.13), glow=72, k=1.0),
    "gustling": sp(gustling, (195, (0.66, 0.99), 0.05), (190, (0.48, 0.86), 0.09), (20, (0.42, 0.82), 0.17), glow=190, k=1.1),
    "thunderhead": sp(thunderhead, (275, (0.3, 0.78), 0.06), (285, (0.2, 0.56), 0.07), (232, (0.5, 0.94), 0.1), glow=95, k=1.75),
}
M.SPECIES.update(NEW)
NEW_HU = {
    "rainpoacher": dict(style="guns", outfit="coat", c1=(235, (0.24, 0.62), 0.09), c2=(90, (0.5, 0.9), 0.15), glow=215, metal=55, mlight=(0.32, 0.88), hat="hood", mask="c2", trim="c2", weapon="longirons", back="tank", strap="leather", boot="c2", bootcuff="c2", hair=(50, (0.3, 0.6), 0.08), sex="f"),
}
M.HUMANOID.update(NEW_HU)
FOLK = {
    "wo_grower": one((150, (0.34, 0.76), 0.1), (90, (0.58, 0.97), 0.14), GREY, hat="strawhat", fhair="bun", outfit="gown", back="pack", glow=90),
    "wo_forecaster": dict(style="none", outfit="exo", c1=(85, (0.5, 0.95), 0.13), c2=(235, (0.4, 0.86), 0.09), glow=190, hat="visor", trim="metal", pads="small", sex="m", skinhue=230, back="satellite", metal=235, mlight=(0.36, 0.94)),
    "wo_pedlar": one((285, (0.24, 0.62), 0.1), (195, (0.54, 0.95), 0.1), GREY, sex="m", hat="opera", outfit="coat", back="scrolls", glow=195),
    "wo_inspector": one((55, (0.26, 0.62), 0.06), (90, (0.62, 0.97), 0.05), GREY, sex="m", hat="gambler", outfit="coat", off="bigbook", glow=60),
    "wo_wick": one((90, (0.56, 0.98), 0.15), (232, (0.36, 0.8), 0.12), STRAW, sex="m", hat="hood", outfit="tunic", boot="c1", glow=95),
}
M.NPCS.update(FOLK)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*NEW, *NEW_HU, *FOLK])
