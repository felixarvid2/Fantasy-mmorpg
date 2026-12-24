"""Ninth book of monsters: what lives in the presents under the ground. Three wind-up toys, and the big one at the end of every vault.
`python toys.py [names]` renders, `python toys.py preview out.png sp:coatstand:idle:0:2 ...` shows a few frames."""
import sys

import overmorrow  # noqa: F401  registers everything before it
import monsters as M
from bestiary import *
from frontier import ring as _ring
from overmorrow import ZA, FWD, feet, face

ring = lambda n, off=0.0: [(q, ca, sa) for q, (_, ca, sa) in enumerate(_ring(n, off))]


def key(m, c, R, t, r=0.075, up=None):
    """A key in the back. It goes round while there is anything left in the spring."""
    a = V(-1, 0, 0) if up is None else up
    m.capsule(c, c + R @ (a * 0.16), 0.022, None, "gold")
    e = c + R @ (a * 0.18)
    d = V(0, math.cos(TAU * t), math.sin(TAU * t)) if up is None else V(math.cos(TAU * t), 0, math.sin(TAU * t))
    for q in (-1, 1):
        m.torus(e + R @ (d * r * 1.05 * q), r, r * 0.34, "gold", axis=R @ (np.cross(a, d)))


def windmouse(s):
    m = KModel()
    x = lunge(s, 0.36)
    R = rot(pitch=-0.18 * s.atk, roll=0.05 * s.s * s.walk + 1.4 * s.dead)
    c = V(x, 0.17 + 0.012 * s.s + 0.03 * s.dead, 0)
    P = frame(c, R)
    m.ellipsoid(P(-0.04, 0.02, 0), (0.25, 0.16, 0.17), "a", R=R)
    m.capsule(P(0.08, 0.02, 0), P(0.28, -0.03, 0), 0.12, 0.05, "a", k=0.03)
    m.sphere(P(0.34, -0.03, 0), 0.035, "c")
    m.torus(P(-0.02, 0.02, 0), 0.163, 0.014, "metal", axis=R @ FWD)
    for z in (-1, 1):
        m.cyl(P(0.03, 0.17, 0.11 * z), P(0.055, 0.17, 0.11 * z), 0.085, "b")
        m.cyl(P(0.045, 0.17, 0.11 * z), P(0.062, 0.17, 0.11 * z), 0.055, "c")
        m.sphere(P(0.2, 0.055, 0.075 * z), 0.03, "eye")
        m.sphere(P(0.215, 0.07, 0.08 * z), 0.011, "white")
        m.capsule(P(0.3, -0.03, 0.03 * z), P(0.34, -0.01, 0.14 * z), 0.007, None, "white")
        m.cyl(P(-0.1, -0.12, 0.15 * z), P(-0.1, -0.12, 0.19 * z), 0.065, "metal")
        m.cyl(P(0.12, -0.13, 0.12 * z), P(0.12, -0.13, 0.16 * z), 0.045, "metal")
    p = P(-0.27, 0.02, 0)
    for q in range(5):
        n = p + V(-0.075, 0.015 * q, 0.06 * math.sin(q * 1.3 + TAU * s.t))
        m.capsule(p, n, 0.022, 0.018, "c")
        p = n
    key(m, P(-0.06, 0.15, 0), R, s.t if not s.dead else 0.1, 0.07, V(0, 1, 0))
    m.hd, m.bk = (P(0.1, 0.1, 0), R, 0.12), (P(-0.1, 0.12, 0), R, 0.12)
    return m


def tinsoldier(s):
    m = KModel()
    x = lunge(s, 0.3)
    y = 0.4 + 0.012 * s.s + 0.03 * abs(s.s) * s.walk - 0.18 * s.dead
    R = rot(pitch=-0.14 * s.atk, roll=0.09 * s.s * s.walk + 1.4 * s.dead)
    P = frame(V(x, y, 0), R)
    m.cyl(P(0, -0.02, 0), P(0, 0.3, 0), 0.12, "a", r2=0.155)
    m.box(P(0, 0.02, 0), (0.135, 0.022, 0.14), "white", R=R, r=0.01)
    for z in (-1, 1):
        m.capsule(P(0.13, 0.27, 0.09 * z), P(0.135, 0.05, -0.08 * z), 0.017, None, "white")
        m.ellipsoid(P(0, 0.29, 0.17 * z), (0.075, 0.035, 0.065), "gold", R=R)
        for q in range(3):
            m.sphere(P(0.15, 0.1 + 0.07 * q, 0.035 * z), 0.014, "gold")
    H = P(0, 0.42, 0)
    m.sphere(H, 0.115, "white")
    m.sphere(H + R @ V(0.1, -0.03, 0.055), 0.025, "c")
    m.sphere(H + R @ V(0.1, -0.03, -0.055), 0.025, "c")
    for z in (-1, 1):
        m.sphere(H + R @ V(0.1, 0.02, 0.045 * z), 0.019, "eye")
        m.capsule(H + R @ V(0.115, -0.045, 0), H + R @ V(0.095, -0.035, 0.06 * z), 0.011, 0.004, "eye")
    m.cyl(H + R @ V(-0.005, 0.07, 0), H + R @ V(-0.01, 0.32, 0), 0.115, "b", r2=0.13)     # a hat that is nearly half of him
    m.box(H + R @ V(0.12, 0.15, 0), (0.012, 0.045, 0.045), "gold", R=R, r=0.01)
    m.capsule(H + R @ V(0.02, 0.32, 0), H + R @ V(0.03, 0.45, 0), 0.03, 0.045, "a")
    up = s.atk
    sh = P(0, 0.24, 0.17)
    hn = P(0.17 + 0.12 * max(up, 0), 0.12 + 0.3 * max(-up, 0), 0.17)
    m.capsule(sh, hn, 0.042, 0.036, "a")
    m.sphere(hn, 0.04, "white")
    b = hn + R @ rot(pitch=1.0 - 1.2 * max(up, 0) + 0.3 * max(-up, 0)) @ V(0.42, 0.0, 0)
    m.capsule(hn - (b - hn) * 0.25, hn, 0.03, None, "c")
    m.capsule(hn, b, 0.018, 0.012, "metal")
    m.capsule(P(0, 0.24, -0.17), P(0.03, 0.02, -0.19), 0.042, 0.036, "a")
    if s.dead:
        for z in (-1, 1):
            m.capsule(P(0, -0.04, 0.06 * z), P(0, -0.3, 0.06 * z), 0.05, 0.04, "b")
    else:
        feet(m, s, x, 0.07, y - 0.02, 0.05, "b", "eye")
    key(m, P(-0.13, 0.16, 0), R, s.t, 0.06)
    m.hd, m.bk = (H, R, 0.13), (P(-0.1, 0.15, 0), R, 0.17)
    return m


def jackbox(s):
    """It is out of the box. It is not coming out any further, so the box has to come along."""
    m = KModel()
    x = lunge(s, 0.18)
    hop = 0.1 * abs(s.s) * s.walk
    R = rot(roll=0.06 * s.s * s.walk)
    P = frame(V(x, 0.2 + hop, 0), R)
    m.box(P(0, 0, 0), (0.22, 0.2, 0.22), "a", R=R, r=0.02)
    for z in (-1, 1):
        m.box(P(0, 0.18 * z, 0), (0.232, 0.025, 0.232), "gold", R=R, r=0.008)
    m.ellipsoid(P(0.225, 0, 0), (0.01, 0.1, 0.1), "c", R=R)
    m.ellipsoid(P(0, 0, 0.225), (0.1, 0.1, 0.01), "c", R=R)
    m.box(P(-0.3, 0.32, 0), (0.02, 0.2, 0.2), "a", R=R @ rot(pitch=0.6), r=0.01)
    m.capsule(P(0, 0, 0.22), P(0, 0, 0.32), 0.018, None, "metal")
    m.capsule(P(0, 0, 0.32), P(0.09 * math.cos(TAU * s.t), 0.09 * math.sin(TAU * s.t), 0.32), 0.018, None, "metal")
    lean = 0.12 * s.s * s.idle + 0.5 * s.atk + 0.1 * s.hurt
    L = (0.5 + 0.1 * max(s.atk, 0) + 0.04 * s.c) * (1 - 0.72 * s.dead)
    pt = lambda f: P(lean * f * f * 0.75, 0.2 + L * f - 0.12 * max(s.atk, 0) * f * f, 0.05 * s.s * f)
    n = 26
    for q in range(n):                                                    # the spring
        a0, a1 = q / n * TAU * 5, (q + 1) / n * TAU * 5
        m.capsule(pt(q / n) + V(0.085 * math.cos(a0), 0, 0.085 * math.sin(a0)), pt((q + 1) / n) + V(0.085 * math.cos(a1), 0, 0.085 * math.sin(a1)), 0.02, None, "metal")
    T = pt(1)
    S = R @ rot(pitch=-0.5 * lean, roll=0.5 * s.dead)
    m.cyl(T + V(0, -0.02, 0), T + V(0, 0.14, 0), 0.13, "b", r2=0.08)
    H = T + V(0.02, 0.25, 0)
    for q, ca, sa in ring(9):
        m.ellipsoid(T + V(0.13 * ca, 0.13, 0.13 * sa), (0.06, 0.03, 0.06), "white" if q % 2 else "c")
    m.sphere(H, 0.145, "white")
    m.sphere(H + S @ V(0.15, 0, 0), 0.04, "a")
    for z in (-1, 1):
        m.ellipsoid(H + S @ V(0.125, 0.045, 0.06 * z), (0.02, 0.045, 0.024), "eye", R=S)
        m.capsule(H + S @ V(0.125, -0.055, 0), H + S @ V(0.095, -0.015 - 0.05 * max(s.atk, 0), 0.095 * z), 0.013, None, "a")
        m.capsule(H + S @ V(-0.02, 0.1, 0.07 * z), H + S @ V(-0.05, 0.22, 0.25 * z), 0.075, 0.03, "a" if z > 0 else "b", k=0.02)
        m.sphere(H + S @ V(-0.05, 0.19, 0.29 * z), 0.04, "gold")
        up = max(s.atk, 0)
        e = T + S @ V(0.12 + 0.2 * up, 0.06 + 0.16 * abs(s.atk), 0.24 * z)
        m.capsule(T + V(0, 0.07, 0.07 * z), e, 0.038, 0.032, "b")
        m.sphere(e, 0.05, "white")
    m.hd, m.bk = (H, S, 0.15), (T, R, 0.14)
    return m


# ---------------------------------------------------------------- five big toys
def coatstand(s):
    """Coats. Only coats. There are eleven of them, and none of them is empty."""
    m = KModel()
    x = lunge(s, 0.22)
    sq = 1 + 0.03 * s.s - 0.62 * s.dead
    c = V(x, 0, 0)
    P = lambda a, b, d: c + V(a, b * sq, d)
    g = np.random.default_rng(3)
    cols = ("a", "b", "a", "c", "a", "b")
    for q, ca, sa in ring(11):                                            # hems along the floor
        r = 0.44 + 0.05 * math.sin(q * 3 + TAU * s.t)
        m.capsule(P(r * ca, 0.05, r * sa), P(0.2 * ca, 0.75, 0.24 * sa), 0.12, 0.13, cols[q % 6], k=0.04)
        m.sphere(P(r * ca * 1.02 + 0.01, 0.25, r * sa * 0.98), 0.025, "gold")
    m.ellipsoid(P(0, 0.85, 0), (0.3, 0.3, 0.36), "a", k=0.06)
    for z in (-1, 1):                                                     # collars
        m.box(P(0.2, 0.98, 0.15 * z), (0.05, 0.17, 0.1), "b", R=rot(pitch=0.3, roll=0.5 * z), r=0.02)
        m.ellipsoid(P(0, 1.02, 0.33 * z), (0.17, 0.11, 0.14), "b", k=0.04)
    F = P(0.17 + 0.05 * max(s.atk, 0), 1.1, 0)
    m.ellipsoid(F, (0.13, 0.17, 0.17), "eye")
    if s.dead < 0.9:
        for z in (-1, 1):
            m.ellipsoid(F + V(0.12, 0.02, 0.07 * z), (0.03, 0.045 + 0.02 * abs(s.atk), 0.04), "glow")
        m.ellipsoid(F + V(0.12, -0.09, 0), (0.02, 0.01 + 0.05 * max(s.atk, 0), 0.07), "glow")
    m.cyl(P(0.02, 1.22, 0), P(0.0, 1.25, 0), 0.32, "c")
    m.cyl(P(0.0, 1.24, 0), P(-0.03, 1.47, 0), 0.2, "c", r2=0.17)
    m.torus(P(0, 1.28, 0), 0.2, 0.022, "gold")
    for q in range(7):                                                    # a great many sleeves
        z = -1 if q % 2 else 1
        k = q // 2
        a = 0.25 + 0.42 * k + 0.12 * math.sin(TAU * s.t + q)
        l = 0.55 + 0.05 * k
        ro = P(0.05 - 0.05 * k, 0.9 - 0.07 * k, 0.28 * z)
        if q == 6:
            z, a = 0.05, 1.9
        el = ro + V(0.05 + 0.18 * max(s.atk, 0), l * 0.55 * math.sin(a), l * 0.62 * math.cos(a) * z)
        hn = el + V(0.18 + 0.24 * max(s.atk, 0) - 0.12 * max(-s.atk, 0), 0.02 + l * 0.3 * math.sin(a * 1.6 + s.atk), 0.16 * z)
        m.capsule(ro, el, 0.085, 0.075, cols[(q + 1) % 6])
        m.capsule(el, hn, 0.075, 0.09, cols[(q + 1) % 6])
        m.sphere(hn, 0.055, "eye")
    m.hd, m.bk = (F, I3, 0.2), (P(-0.2, 0.8, 0), I3, 0.3)
    return m


def strongman(s):
    m = KModel()
    x = lunge(s, 0.26)
    y = 0.6 + 0.015 * s.s + 0.03 * abs(s.s) * s.walk - 0.32 * s.dead
    R = rot(pitch=-0.12 * s.atk - 0.1 * s.dead, roll=0.06 * s.s * s.walk + 0.9 * s.dead)
    P = frame(V(x, y, 0), R)
    m.cyl(P(0, -0.15, 0), P(0, 0.4, 0), 0.24, "white", r2=0.4)            # all chest
    for q in range(5):
        r = 0.255 + 0.032 * q
        m.cyl(P(0, -0.12 + 0.11 * q, 0), P(0, -0.07 + 0.11 * q, 0), r, "a", r2=r + 0.015)
    m.cyl(P(0, -0.2, 0), P(0, -0.12, 0), 0.255, "b")
    m.box(P(0.24, -0.16, 0), (0.03, 0.06, 0.08), "gold", R=R, r=0.02)
    m.ellipsoid(P(0, 0.42, 0), (0.24, 0.1, 0.4), "c", R=R)
    H = P(0.03, 0.62, 0)
    m.ellipsoid(H, (0.15, 0.17, 0.15), "c", R=R)
    m.ellipsoid(H + R @ V(-0.02, 0.13, 0), (0.13, 0.06, 0.135), "eye", R=R)
    for z in (-1, 1):
        m.sphere(H + R @ V(0.135, 0.03, 0.055 * z), 0.022, "eye")
        m.capsule(H + R @ V(0.135, 0.085, 0.09 * z), H + R @ V(0.15, 0.075 - 0.03 * abs(s.atk), 0.025 * z), 0.018, None, "eye")
        m.capsule(H + R @ V(0.155, -0.04, 0.01 * z), H + R @ V(0.14, -0.05, 0.13 * z), 0.035, 0.025, "eye")
        m.capsule(H + R @ V(0.14, -0.05, 0.13 * z), H + R @ V(0.13, 0.03, 0.2 * z), 0.025, 0.008, "eye")
        m.sphere(H + R @ V(0.12, -0.015, 0.095 * z), 0.028, "a")
    m.sphere(H + R @ V(0.16, 0.0, 0), 0.03, "a")
    lift = 1.0 if s.atk < 0 else 0.0
    hands = []
    for z in (-1, 1):
        sh = P(0, 0.4, 0.38 * z)
        if lift:
            el, hn = P(0.0, 0.62, 0.56 * z), P(0.02, 0.98 + 0.05 * abs(s.atk), 0.42 * z)
        else:
            u = max(s.atk, 0)
            el, hn = P(0.12, 0.16, 0.54 * z), P(0.36 + 0.14 * u, 0.12 - 0.26 * u, 0.4 * z)
        m.sphere(sh, 0.13, "c")
        m.capsule(sh, el, 0.115, 0.1, "c")
        m.capsule(el, hn, 0.1, 0.07, "c")
        m.torus(el + (hn - el) * 0.75, 0.08, 0.025, "b", axis=unit(hn - el))
        m.sphere(hn, 0.085, "c")
        hands.append(hn)
    a, b = hands
    d = unit(b - a)
    m.capsule(a - d * 0.28, b + d * 0.28, 0.032, None, "metal")
    for e, q in ((a - d * 0.34, -1), (b + d * 0.34, 1)):
        m.sphere(e, 0.21, "b")
        m.box(e + V(0.17, 0.02, 0), (0.05, 0.06, 0.09), "white", r=0.02)
    if not s.dead:
        for z in (-1, 1):
            u = TAU * (s.t + (0.5 if z > 0 else 0))
            st, lf = (0.12 * math.sin(u), 0.07 * max(0, math.cos(u))) if s.walk else (0, 0)
            f = V(x + st, 0.05 + lf, 0.15 * z)
            m.capsule(P(0, -0.2, 0.12 * z), f + V(0, 0.08, 0), 0.105, 0.07, "a")
            m.ellipsoid(f + V(0.04, 0, 0), (0.12, 0.055, 0.075), "eye")
    key(m, P(-0.32, 0.18, 0), R, s.t, 0.11)
    m.hd, m.bk = (H, R, 0.17), (P(-0.2, 0.2, 0), R, 0.3)
    return m


def misstaken(s):
    """A doll in five skirts. Her face is a looking glass, and she has painted another one on it."""
    m = KModel()
    x = lunge(s, 0.2)
    y = 0.72 + 0.015 * s.s - 0.4 * s.dead
    R = rot(pitch=-0.1 * s.atk, roll=0.05 * s.c + 0.7 * s.dead, yaw=0.12 * s.s)
    P = frame(V(x, y, 0), R)
    for q in range(5):
        r = 0.5 - 0.075 * q
        yy = 0.08 + 0.13 * q
        m.cyl(V(x, yy * (1 - 0.5 * s.dead), 0), V(x, (yy + 0.14) * (1 - 0.5 * s.dead), 0), r, "a" if q % 2 else "b", r2=r - 0.09)
        for k, ca, sa in ring(16 - 2 * q, 0.1 * math.sin(TAU * s.t)):
            m.sphere(V(x + r * ca, (yy + 0.01) * (1 - 0.5 * s.dead), r * sa), 0.04, "white" if q % 2 else "c")
    m.cyl(P(0, 0.0, 0), P(0, 0.3, 0), 0.115, "a", r2=0.15)
    for q in range(3):
        m.sphere(P(0.145, 0.06 + 0.08 * q, 0), 0.02, "gold")
    m.torus(P(0, 0.32, 0), 0.12, 0.035, "white", axis=R @ Y)
    H = P(0.02, 0.58, 0)
    m.ellipsoid(H, (0.17, 0.21, 0.19), "white", R=R)
    m.ellipsoid(H + R @ V(0.075, 0, 0), (0.115, 0.175, 0.15), "glow", R=R)
    m.torus(H + R @ V(0.1, 0, 0), 0.155, 0.025, "gold", axis=R @ FWD)
    for z in (-1, 1):
        m.ellipsoid(H + R @ V(0.18, 0.035, 0.06 * z), (0.018, 0.045 - 0.02 * s.hurt, 0.028), "eye", R=R)
        for k in (-1, 0, 1):
            m.capsule(H + R @ V(0.185, 0.075, 0.06 * z), H + R @ V(0.19, 0.115, 0.06 * z + 0.025 * k), 0.007, None, "eye")
        m.sphere(H + R @ V(0.17, -0.045, 0.1 * z), 0.03, "c")
    m.ellipsoid(H + R @ V(0.185, -0.085, 0), (0.015, 0.018 + 0.04 * max(s.atk, 0), 0.035), "a", R=R)
    for q, (a, b, r) in enumerate(((-0.05, 0.2, 0.15), (-0.08, 0.36, 0.12), (-0.09, 0.49, 0.085))):       # hair in three storeys
        m.sphere(H + R @ V(a, b, 0), r, "c", k=0.02)
    for z in (-1, 1):
        for q in range(3):
            m.sphere(H + R @ V(-0.05, 0.06 - 0.12 * q, 0.2 * z), 0.06 - 0.008 * q, "c")
        up = s.atk
        e = P(0.12, 0.16, 0.27 * z)
        h = P(0.3 + 0.2 * max(up, 0), 0.24 + 0.32 * max(-up, 0) + 0.1 * max(up, 0), 0.24 * z)
        m.capsule(P(0, 0.27, 0.13 * z), e, 0.055, 0.045, "b")
        m.capsule(e, h, 0.04, 0.032, "white")
        m.sphere(h, 0.045, "white")
        if z > 0:
            m.capsule(h, h + R @ V(0.03, 0.14, 0), 0.02, None, "gold")
            m.cyl(h + R @ V(0.015, 0.27, 0), h + R @ V(0.045, 0.27, 0), 0.13, "gold")
            m.cyl(h + R @ V(0.03, 0.27, 0), h + R @ V(0.055, 0.27, 0), 0.105, "glow")
    m.sphere(H + R @ V(-0.02, 0.6, 0), 0.045, "gold")
    key(m, P(-0.13, 0.18, 0), R, s.t, 0.085)
    m.hd, m.bk = (H, R, 0.19), (P(-0.12, 0.15, 0), R, 0.2)
    return m


def quarterpast(s):
    """A cuckoo clock with a moustache. In the attack the bird comes out, and that is the only time that he stands still."""
    m = KModel()
    x = lunge(s, 0.2)
    y = 0.86 + 0.015 * s.s + 0.05 * abs(s.s) * s.walk - 0.42 * s.dead
    R = rot(pitch=-0.1 * s.atk, roll=0.08 * s.s * s.walk + 0.8 * s.dead)
    P = frame(V(x, y, 0), R)
    m.box(P(0, 0, 0), (0.2, 0.34, 0.31), "a", R=R, r=0.02)
    for z in (-1, 1):                                                     # the roof
        S = R @ rot(roll=0.78 * z)
        m.box(P(0.02, 0.45, 0.2 * z), (0.28, 0.035, 0.32), "b", R=S, r=0.012)
        for q in range(4):
            m.ellipsoid(P(0.25, 0.27 + 0.11 * q, (0.44 - 0.12 * q) * z), (0.03, 0.05, 0.06), "c", R=S)
        m.capsule(P(0.215, -0.3, 0.28 * z), P(0.215, 0.24, 0.28 * z), 0.03, None, "b")
    m.box(P(0.02, 0.42, 0), (0.17, 0.13, 0.16), "a", R=R, r=0.02)
    m.cyl(P(0.19, -0.04, 0), P(0.225, -0.04, 0), 0.24, "gold")
    m.cyl(P(0.21, -0.04, 0), P(0.24, -0.04, 0), 0.2, "white")
    for q in range(12):
        a = q * TAU / 12
        m.sphere(P(0.242, -0.04 + 0.165 * math.cos(a), 0.165 * math.sin(a)), 0.02 if q % 3 == 0 else 0.01, "eye")
    for z in (-1, 1):
        m.ellipsoid(P(0.245, 0.02, 0.07 * z), (0.015, 0.035, 0.024), "eye", R=R)
    for a, l, r in ((TAU / 4 + 0.05 * s.s, 0.16, 0.028), (TAU * 0.52, 0.0, 0.03)):
        m.capsule(P(0.255, -0.05, 0), P(0.255, -0.05 + l * math.cos(a), l * math.sin(a)), r, 0.012, "eye")
    for z in (-1, 1):                                                     # the hands of the clock are the moustache
        m.capsule(P(0.26, -0.07, 0.01 * z), P(0.255, -0.1 + 0.02 * s.c, 0.16 * z), 0.034, 0.02, "b")
        m.capsule(P(0.255, -0.1 + 0.02 * s.c, 0.16 * z), P(0.25, -0.02, 0.2 * z), 0.02, 0.006, "b")
    out = 1.0 if s.atk < 0 else 0.0
    m.box(P(0.2, 0.42, 0), (0.015, 0.09, 0.08), "eye", R=R, r=0.01)
    for z in (-1, 1):
        m.box(P(0.215 + 0.06 * out, 0.42, (0.045 + 0.075 * out) * z), (0.008 + 0.03 * out, 0.085, 0.04 - 0.03 * out), "c", R=R, r=0.006)
    if out:
        m.capsule(P(0.1, 0.42, 0), P(0.42, 0.42, 0), 0.022, None, "metal")
        b = P(0.48, 0.46, 0)
        m.ellipsoid(b, (0.1, 0.075, 0.07), "glow", R=R)
        m.sphere(b + R @ V(0.08, 0.07, 0), 0.06, "glow")
        m.capsule(b + R @ V(0.12, 0.09, 0), b + R @ V(0.2, 0.11, 0), 0.025, 0.006, "gold")
        m.capsule(b + R @ V(0.12, 0.06, 0), b + R @ V(0.19, 0.03, 0), 0.02, 0.006, "gold")
        for z in (-1, 1):
            m.sphere(b + R @ V(0.11, 0.09, 0.04 * z), 0.013, "eye")
            m.capsule(b, b + R @ V(-0.04, 0.09, 0.13 * z), 0.04, 0.012, "glow")
    pend = 0.35 * s.s
    pp = P(0.0, -0.34, 0)
    pe = pp + R @ V(0, -0.24 * math.cos(pend), 0.24 * math.sin(pend))
    m.capsule(pp, pe, 0.014, None, "gold")
    m.cyl(pe + V(-0.02, 0, 0), pe + V(0.02, 0, 0), 0.085, "gold")
    for z in (-1, 1):
        sh, u = P(0, 0.12, 0.31 * z), s.atk
        el = P(0.1, -0.1, 0.46 * z)
        hn = P(0.28 + 0.16 * max(u, 0), 0.0 + 0.05 * u, 0.42 * z)
        m.capsule(sh, el, 0.045, 0.04, "b")
        m.capsule(el, hn, 0.04, 0.035, "b")
        m.sphere(hn, 0.06, "white")
        m.capsule(P(-0.02, -0.34, 0.2 * z), P(-0.02, -0.52, 0.2 * z), 0.01, None, "metal")
        m.ellipsoid(P(-0.02, -0.57, 0.2 * z), (0.04, 0.09, 0.04), "c", R=R)
    if not s.dead:
        feet(m, s, x, 0.13, y - 0.32, 0.04, "b", "eye")
    m.hd, m.bk = (P(0, 0.5, 0), R, 0.2), (P(-0.2, 0.05, 0), R, 0.3)
    return m


def wooden(s, done=False):
    """A man who was going to sit in the hall. One arm, no face, a hat, and very good boots."""
    m = KModel()
    sit = s.walk * 0 + (0.45 if done else 0)
    x = lunge(s, 0.14)
    y = 0.78 + 0.02 * s.s * (1 if done else 1.6) + 0.04 * abs(s.s) * s.walk - 0.42 * s.dead - sit * 0
    R = rot(pitch=-0.12 * s.atk + 0.25 * s.dead, roll=(0.03 if done else 0.1) * s.s, yaw=0 if done else 0.1 * s.c)
    P = frame(V(x, y, 0), R)
    wood = "a"
    m.box(P(0, 0.12, 0), (0.2, 0.32, 0.31), wood if not done else "c", R=R, r=0.06)
    if done:                                                              # his coat. It was hanging on the nail
        for z in (-1, 1):
            m.box(P(0.2, 0.1, 0.1 * z), (0.02, 0.3, 0.07), "b", R=R @ rot(roll=0.12 * z), r=0.01)
        m.box(P(0.19, 0.2, 0), (0.02, 0.2, 0.05), "white", R=R, r=0.01)
        m.capsule(P(0.21, 0.36, 0), P(0.215, 0.12, 0), 0.028, 0.045, "glow")
    else:
        for q in range(4):
            m.box(P(0.2, 0.34 - 0.15 * q, 0), (0.012, 0.012, 0.29), "b", R=R, r=0.0)
        for a, b in ((0.1, 0.2), (-0.05, -0.18), (0.3, -0.1)):            # nails
            m.capsule(P(0.18, a, b), P(0.3, a + 0.02, b), 0.016, None, "metal")
            m.sphere(P(0.31, a + 0.02, b), 0.032, "metal")
        for q in range(5):                                                # pencil lines, where the pocket was going to be
            m.capsule(P(0.215, 0.18 - 0.03 * q, 0.06), P(0.215, 0.18 - 0.03 * q, 0.15), 0.006, None, "glow")
    m.cyl(P(0, 0.42, 0), P(0, 0.5, 0), 0.09, wood)
    H = P(0.02, 0.68, 0)
    m.ellipsoid(H, (0.2, 0.22, 0.2), wood, R=R)
    if done:
        for z in (-1, 1):
            m.ellipsoid(H + R @ V(0.18, 0.04, 0.07 * z), (0.025, 0.035, 0.026), "eye", R=R)
            m.sphere(H + R @ V(0.2, 0.055, 0.06 * z), 0.009, "white")
            m.capsule(H + R @ V(0.18, 0.1 + (0.03 if z > 0 else 0), 0.11 * z), H + R @ V(0.2, 0.11, 0.035 * z), 0.02, 0.015, "b")
            m.capsule(H + R @ V(0.2, -0.07, 0), H + R @ V(0.17, -0.035, 0.09 * z), 0.013, None, "eye")
            m.sphere(H + R @ V(0.165, -0.02, 0.115 * z), 0.03, "glow")
            m.capsule(H + R @ V(0.195, -0.045, 0.01 * z), H + R @ V(0.17, -0.055, 0.12 * z), 0.03, 0.012, "b")
        m.box(H + R @ V(0.2, -0.085, 0.03), (0.008, 0.014, 0.012), "white", R=R @ rot(roll=0.3), r=0.002)     # a crooked tooth
        m.ellipsoid(H + R @ V(0.215, 0.0, 0), (0.05, 0.04, 0.035), wood, R=R)
    else:                                                                 # a line, where a face was going to be
        for q in range(9):
            a = q / 9 * TAU * 0.86
            m.sphere(H + R @ V(0.185, 0.11 * math.cos(a), 0.1 * math.sin(a)), 0.011, "glow")
        m.capsule(H + R @ V(0.2, 0.05, 0), H + R @ V(0.2, -0.07, 0), 0.007, None, "glow")
        m.capsule(H + R @ V(0.2, 0.0, -0.07), H + R @ V(0.2, 0.0, 0.07), 0.007, None, "glow")
    m.cyl(H + R @ V(0, 0.14, 0), H + R @ V(-0.01, 0.17, 0), 0.31, "b")
    m.cyl(H + R @ V(0, 0.16, 0), H + R @ V(-0.03, 0.36, 0), 0.2, "b", r2=0.17)
    m.torus(H + R @ V(-0.005, 0.19, 0), 0.198, 0.022, "gold", axis=R @ Y)
    m.capsule(H + R @ V(-0.04, 0.09, 0.21), H + R @ V(0.16, 0.14, 0.23), 0.016, None, "gold")
    m.sphere(H + R @ V(-0.05, 0.088, 0.21), 0.02, "glow")
    u = s.atk
    arms = (-1, 1) if done else (1,)
    for z in arms:
        sh = P(0, 0.34, 0.34 * z)
        el = P(0.08, 0.06 + 0.4 * max(-u, 0), 0.5 * z)
        hn = P(0.32 + 0.26 * max(u, 0), 0.0 + 0.75 * max(-u, 0) - 0.12 * max(u, 0), 0.44 * z)
        m.sphere(sh, 0.11, "metal" if not done else "c")
        m.capsule(sh, el, 0.085, 0.075, wood if not done else "c")
        m.sphere(el, 0.08, "metal" if not done else "c")
        m.capsule(el, hn, 0.075, 0.065, wood if not done else "c")
        m.ellipsoid(hn, (0.1, 0.07, 0.09), wood, R=R)
        for q in range(4):
            m.capsule(hn, hn + R @ V(0.14, -0.02, 0.05 * (q - 1.5)), 0.026, 0.022, wood)
    if not done:                                                          # and the other one is a hole with a peg in it
        m.cyl(P(0, 0.34, -0.29), P(0, 0.34, -0.33), 0.1, "eye")
        m.capsule(P(0, 0.34, -0.3), P(0, 0.34, -0.42), 0.035, None, "b")
        key(m, P(-0.21, 0.15, 0), R, s.t * 0.5, 0.1)
    for z in (-1, 1):
        t_ = TAU * (s.t + (0.5 if z > 0 else 0))
        st, lf = (0.14 * math.sin(t_), 0.08 * max(0, math.cos(t_))) if s.walk else (0, 0)
        f = V(x + st + 0.35 * s.dead, 0.07 + lf, 0.17 * z)
        m.capsule(P(0, -0.2, 0.15 * z), f + V(0, 0.2, 0), 0.09, 0.08, wood if not done else "b")
        m.cyl(f + V(0, 0.0, 0), f + V(0, 0.27, 0), 0.12, "eye", r2=0.14)
        m.ellipsoid(f + V(0.09, -0.01, 0), (0.19, 0.08, 0.115), "eye")
        m.torus(f + V(0, 0.27, 0), 0.135, 0.025, "gold")
    m.hd, m.bk = (H, R, 0.2), (P(-0.2, 0.15, 0), R, 0.3)
    return m


NEW = {
    "windmouse": sp(windmouse, (225, (0.34, 0.84), 0.1), (250, (0.28, 0.7), 0.08), (5, (0.5, 0.88), 0.13), glow=60, k=1.05),
    "tinsoldier": sp(tinsoldier, (25, (0.32, 0.78), 0.18), (260, (0.16, 0.5), 0.07), (15, (0.44, 0.82), 0.16), glow=60, k=1.12),
    "jackbox": sp(jackbox, (15, (0.34, 0.8), 0.18), (255, (0.3, 0.76), 0.13), (145, (0.4, 0.84), 0.13), glow=85, k=1.05),
    "coatstand": sp(coatstand, (275, (0.12, 0.5), 0.08), (330, (0.16, 0.5), 0.09), (250, (0.12, 0.42), 0.06), glow=90, k=1.45),
    "strongman": sp(strongman, (22, (0.32, 0.78), 0.18), (262, (0.12, 0.44), 0.04), (55, (0.5, 0.93), 0.085), glow=60, k=1.45),
    "misstaken": sp(misstaken, (345, (0.36, 0.84), 0.15), (300, (0.34, 0.8), 0.13), (60, (0.42, 0.86), 0.13), glow=200, k=1.4),
    "quarterpast": sp(quarterpast, (60, (0.3, 0.72), 0.1), (30, (0.2, 0.52), 0.09), (145, (0.32, 0.72), 0.12), glow=95, k=1.4),
    "unfinished": sp(wooden, (72, (0.42, 0.92), 0.09), (50, (0.22, 0.56), 0.08), (250, (0.26, 0.6), 0.09), glow=250, k=1.55),
    "finished": sp(lambda s: wooden(s, True), (72, (0.46, 0.94), 0.09), (45, (0.2, 0.52), 0.07), (240, (0.22, 0.58), 0.09), glow=20, k=1.55),
}
M.SPECIES.update(NEW)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*NEW])
