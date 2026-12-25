"""Tenth book of monsters: the Long Ebb, where the sea went out on a Tuesday and has not come back.
`python ebb.py [names]` renders, `python ebb.py preview out.png sp:wadingsole:idle:0:2 ...` shows a few frames."""
import sys

import darks  # noqa: F401  registers everything before it
import monsters as M
from bestiary import *
from folk import one, GREY, STRAW, RUST, INK

UP = V(0, 1, 0)


def eyes(m, Q, x, y, z, s, r=0.035, R=I3):
    for q in (-1, 1):
        m.sphere(Q(x, y, z * q), r * 1.5, "white")
        m.ellipsoid(Q(x + r * 1.0, y, z * q), (r * 0.8, r * 1.1 if not s.dead else 0.008, r), "eye", R=R)


def legs(s, i, n=2):
    ph = TAU * (s.t + i / n)
    return (0.09 * max(0, math.sin(ph)), 0.1 * math.cos(ph)) if s.walk else (0, 0)


def deckchair(s):
    """It has been waiting for somebody to sit down since the sea went out."""
    m = KModel()
    x = lunge(s, 0.3)
    fold = 0.75 * max(s.atk, 0) - 0.25 * max(-s.atk, 0) + 0.03 * s.s
    y = 0.3 - 0.16 * s.dead + (0.05 * abs(s.s) if s.walk else 0)
    B, T = rot(pitch=0.95 - 1.25 * fold), rot(pitch=0.12 + 0.3 * fold)
    seat = frame(V(x - 0.1, y, 0), T)
    back = frame(V(x - 0.24, y + 0.04, 0), B)
    for z in (-0.3, 0.3):
        m.capsule(seat(-0.2, 0, z), seat(0.52, 0.02, z), 0.034, 0.034, "b")
        m.capsule(back(0, 0, z), back(0.86, 0, z), 0.036, 0.034, "b")
        lf, sw = legs(s, z > 0)
        m.capsule(seat(0.4, 0, z), V(x + 0.38 + sw, 0.03 + lf, z), 0.032, 0.03, "b")
        m.capsule(seat(-0.15, 0, z), V(x - 0.4 - sw, 0.03 + lf, z), 0.032, 0.03, "b")
    m.capsule(back(0.86, 0, -0.3), back(0.86, 0, 0.3), 0.036, 0.036, "b")
    m.capsule(seat(0.52, 0.02, -0.3), seat(0.52, 0.02, 0.3), 0.034, 0.034, "b")
    for q in range(6):                                          # striped canvas
        z = -0.23 + 0.092 * q
        c = "a" if q % 2 else "c"
        m.capsule(seat(-0.18, -0.03, z), seat(0.48, 0.0, z), 0.05, 0.05, c)
        m.capsule(back(0.06, -0.02, z), back(0.8, -0.0, z), 0.05, 0.05, c)
    for q in range(6):                                          # and teeth, where the knees would go
        m.capsule(seat(0.5, 0.05, -0.24 + 0.096 * q), seat(0.47, 0.17, -0.24 + 0.096 * q), 0.03, 0.006, "white")
        m.capsule(back(0.83, -0.05, -0.24 + 0.096 * q), back(0.78, -0.17, -0.24 + 0.096 * q), 0.03, 0.006, "white")
    for z in (-0.12, 0.12):
        c = back(0.56, -0.1, z)
        m.sphere(c, 0.075, "white"); m.sphere(c + V(0.055, -0.01, 0), 0.04 if not s.dead else 0.01, "eye")
    m.hd, m.bk = (back(0.9, 0, 0), B, 0.14), (seat(0, 0.1, 0), T, 0.2)
    return m


def wadingsole(s):
    """A flatfish that has been given a pair of boots. It has grown into them."""
    m = KModel()
    x = lunge(s, 0.24)
    y = 0.6 + 0.03 * s.s - 0.4 * s.dead
    R = rot(pitch=0.14 - 0.3 * s.atk + 1.2 * s.dead, roll=0.07 * s.s)
    P = frame(V(x, y, 0), R)
    m.ellipsoid(P(0, 0.12, 0), (0.12, 0.4, 0.33), "a", R=R)
    m.ellipsoid(P(0.05, 0.1, 0), (0.1, 0.34, 0.27), "c", R=R)
    for q in range(11):                                         # a frill all the way round
        t = -2.2 + 4.4 * q / 10
        m.ellipsoid(P(0, 0.12 + 0.4 * math.cos(t), 0.34 * math.sin(t)), (0.04, 0.08, 0.08), "b", R=R)
    m.ellipsoid(P(-0.03, 0.6, 0), (0.035, 0.12, 0.13), "b", R=R)
    for z, y2 in ((-0.1, 0.3), (0.05, 0.36)):                   # both eyes on the same side
        m.sphere(P(0.13, y2, z), 0.075, "white")
        m.ellipsoid(P(0.195, y2, z + 0.01), (0.022, 0.045 if not s.dead else 0.01, 0.036), "eye", R=R)
    m.torus(P(0.14, 0.1, -0.02), 0.06 + 0.04 * max(s.atk, 0), 0.026, "b", axis=R @ V(1, 0, 0))
    for q in range(5):
        m.sphere(P(0.12, -0.1 + 0.07 * (q % 3), -0.18 + 0.09 * q), 0.028, "a")
    for i, z in enumerate((-0.13, 0.13)):
        lf, sw = legs(s, i)
        f = V(x + sw - 0.02, 0.0 + lf, z)
        m.capsule(P(0, -0.22, z), f + V(0, 0.34, 0), 0.06, 0.06, "c")
        m.cyl(f + V(0, 0.08, 0), f + V(0, 0.36, 0), 0.105, "gold", r2=0.12)
        m.torus(f + V(0, 0.36, 0), 0.115, 0.022, "metal")
        m.ellipsoid(f + V(0.07, 0.07, 0), (0.17, 0.075, 0.1), "gold")
        m.ellipsoid(f + V(0.06, 0.015, 0), (0.18, 0.025, 0.11), "metal")
    for z in (-1, 1):
        m.ellipsoid(P(0.02 + 0.2 * max(s.atk, 0), 0.08 + 0.06 * s.s, 0.36 * z), (0.12, 0.05, 0.1), "b", R=R @ rot(yaw=0.6 * z))
    m.hd, m.bk = (P(0, 0.54, 0), R, 0.14), (P(-0.1, 0.1, 0), R, 0.2)
    return m


def bottlecrab(s):
    """A hermit crab, in a message."""
    m = KModel()
    x = lunge(s, 0.28)
    y = 0.24 + 0.02 * s.s - 0.1 * s.dead
    R = rot(pitch=0.5 - 0.25 * s.atk, roll=0.08 * s.s + 0.8 * s.dead)
    P = frame(V(x, y, 0), R)
    a = P(-0.1, 0.05, 0)
    m.ellipsoid(P(0.1, -0.02, 0), (0.2, 0.14, 0.18), "b", R=R)
    A = R @ unit(V(-0.55, 0.84, 0))
    m.capsule(a, a + A * 0.42, 0.25, 0.25, "a", k=0.02)
    m.cyl(a + A * 0.58, a + A * 0.78, 0.18, "a", r2=0.09)
    m.cyl(a + A * 0.78, a + A * 0.98, 0.085, "a"); m.torus(a + A * 0.96, 0.095, 0.028, "a", axis=A)
    m.cyl(a + A * 0.96, a + A * 1.1, 0.075, "c")
    n = unit(np.cross(A, V(0, 0, 1)))
    for q in range(4):                                          # the letter, still in it
        m.capsule(a + A * (0.08 + 0.1 * q) + n * -0.2 + V(0, 0, -0.14), a + A * (0.08 + 0.1 * q) + n * -0.2 + V(0, 0, 0.14), 0.05, 0.05, "white")
        m.capsule(a + A * (0.08 + 0.1 * q) + n * -0.25 + V(0, 0, -0.1), a + A * (0.08 + 0.1 * q) + n * -0.25 + V(0, 0, 0.06), 0.012, 0.012, "eye")
    for z in (-1, 1):
        e = P(0.26, 0.2 + 0.02 * s.s, 0.08 * z)
        m.capsule(P(0.2, 0.06, 0.06 * z), e, 0.024, 0.02, "b")
        m.sphere(e, 0.05, "white"); m.sphere(e + V(0.036, 0, 0), 0.03 if not s.dead else 0.008, "eye")
        o = 0.18 * max(s.atk, 0)
        c = P(0.36 + o, 0.0 + o * 0.5, 0.24 * z)
        m.capsule(P(0.14, -0.03, 0.14 * z), c, 0.05, 0.06, "b")
        k = 1.35 if z > 0 else 0.9
        m.ellipsoid(c + R @ V(0.1, 0.05, 0), (0.13 * k, 0.06 * k, 0.07 * k), "b", R=R @ rot(pitch=0.35)); m.ellipsoid(c + R @ V(0.1, -0.03, 0), (0.1 * k, 0.035 * k, 0.05 * k), "b", R=R)
        for i in range(3):
            lf, sw = legs(s, i + (z > 0), 3)
            kn = P(0.12 - 0.13 * i, 0.08, 0.3 * z)
            m.capsule(P(0.08 - 0.1 * i, -0.03, 0.12 * z), kn, 0.036, 0.03, "b"); m.capsule(kn, V(x + 0.16 - 0.17 * i + sw, 0.02 + lf, 0.4 * z), 0.03, 0.012, "b")
    m.hd, m.bk = (a + A * 1.05, R, 0.12), (P(-0.1, 0.3, 0), R, 0.2)
    return m


def parasol(s):
    """A jellyfish that has found out what it looks like, and has taken it up professionally."""
    m = KModel()
    x = lunge(s, 0.16)
    op = 1 + 0.1 * s.s - 0.45 * max(s.atk, 0) + 0.12 * max(-s.atk, 0)
    y = 1.12 + 0.08 * s.s - 0.8 * s.dead
    R = rot(roll=0.14 * s.c + 0.9 * s.dead, pitch=-0.2 * s.atk)
    P = frame(V(x, y, 0), R)
    n = 10
    for q in range(n):                                          # ribs and gores
        t = q * TAU / n
        for j in range(4):
            f = (j + 1) / 4
            r = 0.56 * op * math.sin(f * 1.5)
            m.ellipsoid(P(r * math.cos(t), 0.24 - 0.3 * f * f, r * math.sin(t)), (0.13 + 0.05 * f, 0.055, 0.13 + 0.05 * f), "a" if q % 2 else "c", R=R, k=0.02)
        r = 0.6 * op
        m.sphere(P(r * math.cos(t + 0.3), -0.1, r * math.sin(t + 0.3)), 0.055, "b")
    m.ellipsoid(P(0, 0.2, 0), (0.3 * op, 0.12, 0.3 * op), "a", R=R)
    m.capsule(P(0, 0.2, 0), P(0, 0.4, 0), 0.03, 0.02, "gold"); m.sphere(P(0, 0.42, 0), 0.05, "gold")
    m.ellipsoid(P(0, -0.32, 0), (0.24, 0.21, 0.24), "b", R=R)
    eyes(m, P, 0.2, -0.32, 0.09, s, 0.045, R)
    m.capsule(P(0, -0.15, 0), P(0, -0.62, 0), 0.026, 0.026, "gold")
    m.torus(P(0.06, -0.63, 0), 0.06, 0.024, "gold", axis=V(0, 0, 1))
    for q in range(6):
        t = q * TAU / 6 + 0.4
        a = P(0.18 * math.cos(t), -0.42, 0.18 * math.sin(t))
        for j in range(4):
            f = (j + 1) / 4
            b = P(0.18 * math.cos(t) * (1 + 0.3 * f) + 0.05 * math.sin(TAU * s.t + 3 * f + q) + 0.3 * max(s.atk, 0) * f, -0.42 - 0.5 * f, 0.18 * math.sin(t) * (1 + 0.3 * f))
            m.capsule(a, b, 0.036 - 0.006 * j, 0.03 - 0.006 * j, "b" if q % 2 else "glow"); a = b
    m.hd, m.bk = (P(0, 0.4, 0), R, 0.16), (P(-0.2, 0.2, 0), R, 0.2)
    return m


def foghorn(s):
    """A seal. It had a small horn, for its birthday, and it has practised."""
    m = KModel()
    x = lunge(s, 0.14)
    sq = 0.06 * s.s if s.walk else 0.02 * s.s
    P = frame(V(x, 0.32 - 0.05 * s.dead, 0), rot(roll=0.9 * s.dead))
    pts = [P(-0.72, -0.18, 0), P(-0.44, -0.08 + sq, 0), P(-0.12, 0.02 + sq, 0), P(0.12, 0.2, 0), P(0.2, 0.5 + 0.06 * max(s.atk, 0) - 0.3 * s.dead, 0)]
    for (a, b), r in zip(zip(pts, pts[1:]), ((0.12, 0.23), (0.23, 0.31), (0.31, 0.27), (0.27, 0.2))):
        m.capsule(a, b, r[0], r[1], "a", k=0.05)
    m.ellipsoid(P(0.17, 0.12, 0), (0.2, 0.3, 0.2), "b", k=0.05)
    H = pts[-1]
    R = rot(pitch=0.05 + 0.4 * s.atk)
    Q = frame(H, R)
    m.ellipsoid(Q(0.05, 0.08, 0), (0.23, 0.2, 0.2), "a", R=R, k=0.04)
    for z in (-1, 1):
        m.ellipsoid(Q(0.2, 0.02, 0.07 * z), (0.1, 0.075, 0.09), "b", R=R)
        for q in range(3):
            m.capsule(Q(0.27, 0.02 - 0.02 * q, 0.1 * z), Q(0.32, 0.0 - 0.04 * q, 0.24 * z), 0.008, 0.004, "white")
        lf, sw = legs(s, z > 0)
        m.capsule(P(0.08, 0.0, 0.24 * z), P(0.24 + sw, -0.28 + lf, 0.42 * z), 0.09, 0.05, "a", k=0.02)
        m.ellipsoid(P(-0.82, -0.2 + 0.05 * s.s, 0.12 * z), (0.18, 0.035, 0.09), "a", R=rot(yaw=0.5 * z))
    m.sphere(Q(0.28, 0.08, 0), 0.04, "eye")
    eyes(m, Q, 0.17, 0.15, 0.1, s, 0.034, R)
    b = 0.07 * max(s.atk, 0)
    m.capsule(Q(0.27, -0.04, 0), Q(0.5, -0.02, 0), 0.034, 0.045, "gold")
    m.cyl(Q(0.48, -0.02, 0), Q(0.84 + b, 0.05, 0), 0.05, "gold", r2=0.24 + b); m.torus(Q(0.84 + b, 0.05, 0), 0.245 + b, 0.03, "gold", axis=R @ unit(V(0.36, 0.07, 0)))
    m.sphere(Q(0.36, -0.12, 0), 0.075, "c")
    m.torus(P(0.17, 0.32, 0), 0.24, 0.045, "c", axis=V(0.1, 1, 0))
    if s.atk > 0.5:
        for q in range(3):
            m.torus(Q(1.05 + 0.16 * q, 0.07, 0), 0.24 + 0.08 * q, 0.018, "white", axis=R @ V(1, 0.15, 0))
    m.hd, m.bk = (Q(0, 0.24, 0), R, 0.16), (P(-0.2, 0.3, 0), I3, 0.26)
    return m


def nobodysdiver(s):
    """The suit is empty. The helmet is not. It is quite a small goldfish, and it drives."""
    m = KModel()
    x = lunge(s, 0.24)
    b = 0.03 * abs(s.s) if s.walk else 0.015 * s.s
    R = rot(roll=0.08 * (s.s if s.walk else 0), pitch=-0.12 * s.atk + 1.3 * s.dead)
    P = frame(V(x, 0.62 + b - 0.34 * s.dead, 0), R)
    m.ellipsoid(P(0, 0.06, 0), (0.24, 0.3, 0.28), "a", R=R)
    m.torus(P(0, -0.12, 0), 0.25, 0.045, "c", axis=R @ UP); m.ellipsoid(P(0.25, -0.12, 0), (0.05, 0.07, 0.08), "metal", R=R)
    for i, z in enumerate((-1, 1)):
        lf, sw = legs(s, i)
        f = V(x + sw, 0.05 + lf, 0.17 * z) if not s.dead else P(0.05, -0.56, 0.17 * z)
        m.capsule(P(0, -0.16, 0.13 * z), f + V(0, 0.12, 0), 0.12, 0.1, "a", k=0.02)
        m.ellipsoid(f + V(0.07, 0.03, 0), (0.2, 0.085, 0.12), "metal"); m.torus(f + V(0, 0.13, 0), 0.11, 0.025, "c")
        h = P(0.24 + 0.34 * max(s.atk, 0) - 0.1 * sw, -0.02 + 0.3 * max(s.atk, 0) + 0.3 * max(-s.atk, 0), 0.36 * z)
        m.capsule(P(0, 0.2, 0.24 * z), P(0.04, 0.04, 0.38 * z), 0.105, 0.095, "a", k=0.02); m.capsule(P(0.04, 0.04, 0.38 * z), h, 0.09, 0.075, "a", k=0.02)
        m.sphere(h, 0.09, "c")
    h = P(0.24 + 0.34 * max(s.atk, 0), -0.02 + 0.3 * abs(s.atk), 0.36)
    m.capsule(h + R @ V(-0.06, -0.2, 0), h + R @ V(0.12, 0.66, 0), 0.026, 0.026, "c")          # a boat-hook
    m.capsule(h + R @ V(0.12, 0.66, 0), h + R @ V(0.17, 0.84, 0), 0.034, 0.008, "metal"); m.capsule(h + R @ V(0.12, 0.64, 0), h + R @ V(0.27, 0.6, 0), 0.026, 0.008, "metal")
    m.torus(P(0, 0.34, 0), 0.23, 0.06, "gold", axis=R @ UP)
    C = P(0.01, 0.58, 0)
    m.sphere(C, 0.275, "gold")
    m.sphere(C + R @ V(0.07, 0.01, 0), 0.245, "glow")                                       # a lit bowl of water
    m.torus(C + R @ V(0.19, 0.01, 0), 0.19, 0.034, "gold", axis=R @ V(1, 0, 0))
    o = 0.05 * math.sin(TAU * s.t)
    F = C + R @ V(0.27, 0.0 + 0.03 * s.c - 0.08 * s.dead, o)
    m.ellipsoid(F, (0.075, 0.062, 0.1), "b", R=R); m.ellipsoid(F + R @ V(0.0, 0.0, -0.13), (0.03, 0.075, 0.055), "b", R=R)
    m.sphere(F + R @ V(0.065, 0.02, 0.045), 0.026, "white"); m.sphere(F + R @ V(0.085, 0.02, 0.05), 0.016, "eye")
    for z in (-1, 1):
        m.torus(C + R @ V(0.0, 0.03, 0.25 * z), 0.08, 0.024, "gold", axis=V(0, 0, 1))
    m.capsule(C + V(-0.1, 0.24, 0), C + V(-0.2, 0.36, 0), 0.04, 0.04, "metal")
    a = C + V(-0.2, 0.36, 0)
    for q in range(5):                                          # the hose goes up, and then it just stops
        c = a + V(-0.08, 0.05 - 0.07 * q, 0.05 * math.sin(TAU * s.t + q)); m.capsule(a, c, 0.036, 0.036, "c"); a = c
    m.hd, m.bk = (C + R @ V(0, 0.26, 0), R, 0.2), (P(-0.22, 0.1, 0), R, 0.22)
    return m


def kelpie(s):
    """A pony, more or less. It is made of what the ponies used to be frightened by."""
    m = KModel()
    x = lunge(s, 0.22)
    y = 0.66 + (0.05 * abs(s.s) if s.walk else 0.012 * s.s) - 0.4 * s.dead
    R = rot(pitch=0.3 * max(s.atk, 0) + 0.05 * (s.c if s.walk else 0), roll=1.2 * s.dead)
    P = frame(V(x, y, 0), R)
    m.ellipsoid(P(0, 0.02, 0), (0.4, 0.21, 0.2), "a", R=R); m.ellipsoid(P(-0.26, 0.05, 0), (0.22, 0.22, 0.21), "a", R=R, k=0.05)
    H = P(0.52, 0.42 - 0.05 * s.s, 0)
    m.capsule(P(0.26, 0.08, 0), H, 0.17, 0.11, "a", k=0.05)
    RH = R @ rot(pitch=-0.5)
    Q = frame(H, RH)
    m.capsule(Q(0, 0.03, 0), Q(0.28, -0.0, 0), 0.115, 0.075, "a", k=0.03)
    for z in (-1, 1):
        m.capsule(Q(-0.05, 0.1, 0.07 * z), Q(-0.09, 0.24, 0.09 * z), 0.04, 0.012, "a")
        m.sphere(Q(0.08, 0.07, 0.095 * z), 0.042, "glow"); m.sphere(Q(0.27, 0.03, 0.05 * z), 0.018, "eye")
    for q in range(4):
        z = 1 if q % 2 else -1
        fx_ = 0.27 if q < 2 else -0.3
        lf, sw = legs(s, (q in (1, 2)))
        k = P(fx_ + 0.03, -0.26, 0.13 * z); f = V(x + fx_ + sw * 1.4, 0.05 + lf, 0.14 * z) if not s.dead else P(fx_ + 0.1, -0.5, 0.13 * z)
        m.capsule(P(fx_, -0.02, 0.12 * z), k, 0.085, 0.055, "a", k=0.02); m.capsule(k, f, 0.05, 0.04, "a"); m.cyl(f - V(0, 0.05, 0), f + V(0, 0.05, 0), 0.07, "c", r2=0.055)
        for j in range(3):
            m.capsule(f + V(0.0, 0.1, 0), f + V(-0.1 + 0.06 * j, 0.0, 0.08 * z), 0.03, 0.01, "b")
    for q in range(7):                                          # mane: kelp, with its floats
        f = q / 6
        a = H * (1 - f) + P(0.12, 0.2, 0) * f + V(-0.05, 0.1, 0)
        for z in (-1, 1):
            e = a + V(-0.2 - 0.05 * s.s, -0.16 - 0.08 * (q % 2), 0.15 * z + 0.04 * math.sin(TAU * s.t + q))
            m.capsule(a, e, 0.045, 0.02, "b"); m.sphere(e, 0.034, "c") if q % 2 else None
    a = P(-0.45, 0.14, 0)
    for q in range(5):
        c = P(-0.52 - 0.09 * q, 0.12 - 0.11 * q, 0.07 * math.sin(TAU * s.t + 0.8 * q)); m.capsule(a, c, 0.085 - 0.01 * q, 0.075 - 0.01 * q, "b"); a = c
    for q in range(4):
        m.sphere(P(0.2 - 0.17 * q, 0.2, 0.08 * (1 if q % 2 else -1)), 0.05, "gold")          # barnacles, for a saddle
    m.hd, m.bk = (Q(0, 0.12, 0), RH, 0.12), (P(-0.05, 0.22, 0), R, 0.24)
    return m


def urchinball(s):
    """It rolls. It says that it is not on purpose."""
    m = KModel()
    x = lunge(s, 0.34)
    y = 0.34 - 0.06 * s.dead + 0.03 * abs(s.s)
    a = -TAU * s.t / 4 if s.walk else 0.9 * -s.atk
    R = rot(pitch=a)
    m.sphere(V(x, y, 0), 0.24, "a")
    g = np.random.default_rng(3)
    for q in range(46):
        t, u = q * 2.39996, 1 - 2 * (q + 0.5) / 46
        n = V(math.sqrt(1 - u * u) * math.cos(t), u, math.sqrt(1 - u * u) * math.sin(t))
        if n[0] > 0.72 and abs(n[2]) < 0.5 and not s.walk:
            continue
        L = (0.42 + 0.05 * g.random() + 0.08 * max(s.atk, 0)) * (1 - 0.35 * s.dead)
        n = R @ n
        m.capsule(V(x, y, 0) + n * 0.2, V(x, y, 0) + n * L, 0.036, 0.006, "b" if q % 3 else "c")
    if not s.walk:
        eyes(m, frame(V(x, y, 0), I3), 0.2, 0.05, 0.085, s, 0.042)
        m.capsule(V(x + 0.235, y - 0.07, -0.05), V(x + 0.235, y - 0.07, 0.05), 0.014, 0.014, "eye")
    m.hd, m.bk = (V(x, y + 0.3, 0), I3, 0.14), (V(x - 0.2, y + 0.1, 0), I3, 0.2)
    return m


def wreckwalker(s):
    """It was on its way home when the sea went out. It has not let that stop it."""
    m = KModel()
    x = lunge(s, 0.2)
    y = 0.86 + 0.03 * s.s - 0.5 * s.dead
    R = rot(pitch=0.08 + 0.12 * s.atk + 0.04 * (s.c if s.walk else 0), roll=0.12 + 0.05 * s.s + 0.35 * s.dead)
    P = frame(V(x, y, 0), R)
    for j in range(5):                                          # planks, bow to stern
        h = -0.24 + 0.12 * j
        w = 0.2 + 0.07 * j
        for z in (-1, 1):
            m.capsule(P(-0.66, h, w * z), P(0.3, h, w * z), 0.066, 0.066, "a" if j % 2 else "b")
            m.capsule(P(0.3, h, w * z), P(0.78 + 0.03 * j, h + 0.05, 0.02 * z), 0.066, 0.06, "a" if j % 2 else "b")
        m.capsule(P(-0.68, h, -w), P(-0.68, h, w), 0.064, 0.064, "b" if j % 2 else "a")
    m.ellipsoid(P(-0.1, -0.06, 0), (0.6, 0.2, 0.26), "eye", R=R)
    for z in (-1, 1):
        m.capsule(P(-0.7, 0.3, 0.5 * z), P(0.3, 0.3, 0.5 * z), 0.05, 0.05, "c"); m.capsule(P(0.3, 0.3, 0.5 * z), P(0.92, 0.38, 0.02 * z), 0.05, 0.05, "c")
    m.capsule(P(0.86, 0.36, 0), P(1.25, 0.58, 0), 0.05, 0.03, "a")
    m.capsule(P(-0.05, 0.1, 0), P(-0.02, 1.2, 0.06), 0.06, 0.04, "b"); m.capsule(P(-0.03, 0.86, -0.4), P(-0.03, 0.94, 0.42), 0.034, 0.034, "b")
    for q in range(6):                                          # what is left of the sail
        z = -0.34 + 0.135 * q
        m.capsule(P(-0.03, 0.86 + 0.01 * q, z), P(0.06 + 0.05 * s.s, 0.4 + 0.12 * ((q * 7) % 3), z), 0.066, 0.05, "white")
    for z in (-1, 1):                                           # two portholes, and somebody is at home
        c = P(0.5, 0.06, 0.27 * z); m.sphere(c, 0.1, "gold"); m.sphere(c + R @ V(0.03, 0.01, 0.05 * z), 0.082, "glow")
        for i in range(3):
            lf, sw = legs(s, i + (z > 0), 2)
            bx = 0.36 - 0.42 * i
            k = P(bx * 1.15, 0.12 + lf, 0.86 * z)
            m.capsule(P(bx, -0.12, 0.24 * z), k, 0.1, 0.08, "metal"); f = V(x + bx * 1.3 + sw * 1.4, 0.03 + lf * 1.4, 1.0 * z)
            m.capsule(k, f, 0.085, 0.03, "metal"); m.sphere(k, 0.1, "c")
        o = 0.3 * max(s.atk, 0)
        c = P(0.86 + o, -0.16 + o * 0.6, 0.46 * z)
        m.capsule(P(0.46, -0.14, 0.24 * z), c, 0.1, 0.1, "metal"); m.ellipsoid(c + R @ V(0.16, 0.09, 0), (0.22, 0.09, 0.12), "metal", R=R @ rot(pitch=0.4)); m.ellipsoid(c + R @ V(0.16, -0.05, 0), (0.18, 0.05, 0.09), "metal", R=R)
    for q in range(7):
        m.sphere(P(-0.6 + 0.17 * q, -0.2 + 0.1 * (q % 3), (0.32 + 0.05 * (q % 3)) * (1 if q % 2 else -1)), 0.05, "white")
    m.hd, m.bk = (P(-0.02, 1.2, 0.06), R, 0.2), (P(-0.4, 0.3, 0), R, 0.36)
    return m


def fathom(s):
    """Old Fathom, in his bath. It is the last of the sea, and he is not getting out."""
    m = KModel()
    x = lunge(s, 0.16)
    b = 0.05 * abs(s.s) if s.walk else 0.012 * s.s
    R = rot(roll=0.05 * (s.s if s.walk else 0) + 0.12 * s.dead, pitch=0.06 * s.atk)
    P = frame(V(x, 0.62 + b - 0.22 * s.dead, 0), R)
    n = 26
    for q in range(n):                                          # the tub
        t = q * TAU / n
        c, z = math.cos(t), math.sin(t)
        m.capsule(P(0.62 * c, -0.26, 0.4 * z), P(0.92 * c, 0.3 + 0.08 * (c < -0.6), 0.6 * z), 0.12, 0.09, "white", k=0.02)
        m.capsule(P(0.94 * c, 0.34 + 0.08 * (c < -0.6), 0.62 * z), P(0.94 * math.cos(t + TAU / n), 0.34 + 0.08 * (math.cos(t + TAU / n) < -0.6), 0.62 * math.sin(t + TAU / n)), 0.085, 0.085, "gold")
    m.ellipsoid(P(0, -0.22, 0), (0.7, 0.16, 0.46), "white", R=R)
    m.ellipsoid(P(0, 0.26, 0), (0.88, 0.06, 0.55), "glow", R=R)
    for q, (a, z) in enumerate(((0.55, 1), (0.55, -1), (-0.55, 1), (-0.55, -1))):           # it has always had feet. Now it uses them
        lf, sw = legs(s, q in (1, 2))
        f = V(x + a * 1.15 + sw * 1.2, 0.07 + lf, 0.42 * z)
        m.capsule(P(a, -0.26, 0.3 * z), f, 0.13, 0.1, "gold", k=0.02)
        for j in range(3):
            m.capsule(f, f + V(0.15, -0.03, 0.09 * (j - 1)), 0.07, 0.03, "gold")
    m.capsule(P(-0.9, 0.36, -0.12), P(-0.86, 0.62, -0.12), 0.05, 0.05, "gold"); m.capsule(P(-0.86, 0.62, -0.12), P(-0.68, 0.6, -0.12), 0.05, 0.05, "gold")
    for z in (-0.3, 0.08):
        m.torus(P(-0.92, 0.5, z), 0.07, 0.026, "gold", axis=V(1, 0, 0))
    j = max(s.atk, 0)                                           # and the fish
    F = P(-0.04, 0.56 + 0.05 * s.s - 0.14 * s.dead, 0)
    RF = R @ rot(pitch=0.12 + 0.28 * j)
    Q = frame(F, RF)
    m.ellipsoid(Q(0, 0.12, 0), (0.58, 0.5, 0.5), "a", R=RF); m.ellipsoid(Q(-0.36, 0.14, 0), (0.36, 0.34, 0.34), "a", R=RF, k=0.08)
    op = 0.12 + 0.24 * j
    m.ellipsoid(Q(0.38, 0.02 - op * 0.4, 0), (0.3, 0.12 + op, 0.42), "eye", R=RF)
    m.ellipsoid(Q(0.36, -0.14 - op, 0), (0.36, 0.13, 0.46), "a", R=RF @ rot(pitch=-0.2 - op * 0.6), k=0.03)
    for q in range(9):                                          # teeth, all of them his own
        t = -1.15 + 2.3 * q / 8
        u = Q(0.36 + 0.33 * math.cos(t), 0.16 + 0.05 * math.cos(t), 0.42 * math.sin(t)); m.capsule(u, u + RF @ V(0.02, -0.17 - 0.05 * (q % 2), 0), 0.036, 0.006, "white")
        u = Q(0.38 + 0.33 * math.cos(t), -0.1 - op, 0.42 * math.sin(t)); m.capsule(u, u + RF @ V(0.03, 0.19 + 0.05 * ((q + 1) % 2), 0), 0.04, 0.006, "white")
    for z in (-1, 1):
        c = Q(0.3, 0.42, 0.26 * z); m.sphere(c, 0.12, "white"); m.sphere(c + RF @ V(0.075, 0.0, 0.03 * z), 0.066 if not s.dead else 0.01, "eye")
        m.capsule(c + RF @ V(-0.04, 0.16, 0.08 * z), c + RF @ V(0.13, 0.09, -0.08 * z), 0.05, 0.04, "c")                      # eyebrows
        m.ellipsoid(Q(-0.1, 0.02 + 0.1 * s.s, 0.54 * z), (0.22, 0.05, 0.18), "b", R=RF @ rot(yaw=0.5 * z, roll=0.3 * z))
    for q in range(5):
        m.capsule(Q(0.0 - 0.14 * q, 0.56 - 0.03 * q * q * 0.6, 0), Q(-0.09 - 0.15 * q, 0.82 - 0.06 * q + 0.03 * s.s, 0), 0.055, 0.016, "b")
    m.ellipsoid(Q(-0.74, 0.3, 0), (0.12, 0.3, 0.06), "b", R=RF @ rot(pitch=0.4, yaw=0.3 * s.s))
    a = Q(0.12, 0.58, 0)                                        # the lamp he reads by
    for q in range(5):
        f = (q + 1) / 5
        c = Q(0.12 + 0.62 * f, 0.58 + 0.42 * math.sin(f * 2.3) + 0.03 * s.s, 0.05 * math.sin(TAU * s.t) * f); m.capsule(a, c, 0.045 - 0.004 * q, 0.04 - 0.004 * q, "b"); a = c
    m.sphere(a, 0.13, "gold"); m.sphere(a + V(0.05, -0.02, 0), 0.115, "glow")
    m.ellipsoid(Q(-0.06, 0.66, 0), (0.3, 0.1, 0.3), "c", R=RF); m.ellipsoid(Q(-0.1, 0.76, 0), (0.2, 0.12, 0.2), "c", R=RF); m.sphere(Q(-0.12, 0.88, 0), 0.05, "white")     # a bathing cap
    for q in range(5):
        t = q * 1.3 + 0.4; m.sphere(P(0.78 * math.cos(t), 0.36 + 0.03 * math.sin(TAU * s.t + q), 0.48 * math.sin(t)), 0.075 + 0.02 * (q % 2), "white")
    m.hd, m.bk = (Q(-0.1, 0.8, 0), RF, 0.26), (P(-0.5, 0.5, 0), R, 0.5)
    return m


BR = dict(metal=62, mlight=(0.34, 0.9))
NEW = {
    "deckchair": sp(deckchair, (22, (0.44, 0.84), 0.16), (62, (0.36, 0.74), 0.09), (95, (0.66, 0.99), 0.05), glow=60, k=1.0),
    "wadingsole": sp(wadingsole, (60, (0.32, 0.72), 0.08), (45, (0.26, 0.6), 0.09), (85, (0.56, 0.94), 0.06), glow=60, metal=260, mlight=(0.2, 0.5), k=1.0),
    "bottlecrab": sp(bottlecrab, (160, (0.36, 0.86), 0.11), (24, (0.38, 0.78), 0.17), (62, (0.36, 0.7), 0.08), glow=160, k=1.0),
    "parasol": sp(parasol, (350, (0.5, 0.9), 0.14), (285, (0.5, 0.9), 0.1), (95, (0.72, 1.0), 0.05), glow=330, k=1.05, **BR),
    "foghorn": sp(foghorn, (245, (0.26, 0.66), 0.05), (85, (0.56, 0.92), 0.03), (20, (0.42, 0.8), 0.17), glow=60, k=1.1, **BR),
    "nobodysdiver": sp(nobodysdiver, (78, (0.42, 0.84), 0.06), (42, (0.54, 0.88), 0.19), (40, (0.26, 0.6), 0.1), glow=205, metal=255, mlight=(0.24, 0.66), k=1.15),
    "kelpie": sp(kelpie, (165, (0.2, 0.56), 0.07), (130, (0.32, 0.72), 0.13), (85, (0.44, 0.84), 0.11), glow=170, k=1.2),
    "urchinball": sp(urchinball, (310, (0.24, 0.56), 0.12), (290, (0.26, 0.66), 0.14), (330, (0.44, 0.84), 0.13), glow=330, k=0.95),
    "wreckwalker": sp(wreckwalker, (55, (0.26, 0.6), 0.06), (45, (0.2, 0.5), 0.06), (160, (0.34, 0.68), 0.08), glow=75, metal=28, mlight=(0.32, 0.74), k=1.3),
    "fathom": sp(fathom, (255, (0.2, 0.6), 0.09), (330, (0.36, 0.74), 0.13), (15, (0.46, 0.84), 0.15), glow=195, k=1.6, **BR),
}
M.SPECIES.update(NEW)
FOLK = {
    "eb_tilda": one((250, (0.24, 0.56), 0.1), (62, (0.5, 0.88), 0.13), GREY, hat="cap", fhair="bun", outfit="coat", glow=62),
    "eb_corwin": one((75, (0.52, 0.92), 0.13), (250, (0.24, 0.5), 0.08), GREY, sex="m", hat="souwester", outfit="coat", glow=75),
    "eb_limpet": one((165, (0.32, 0.68), 0.09), (22, (0.44, 0.8), 0.15), RUST, fhair="bun", outfit="robe", back="pack", glow=165),
    "eb_bo": one((20, (0.46, 0.86), 0.17), (250, (0.4, 0.8), 0.12), STRAW, sex="m", hat="goggles", outfit="tunic", glow=205),
    "eb_anselm": one((85, (0.42, 0.8), 0.06), (42, (0.36, 0.74), 0.13), INK, sex="m", outfit="robe", glow=42),
    "eb_sea": one((215, (0.36, 0.86), 0.12), (190, (0.66, 1.0), 0.05), (205, (0.4, 0.92), 0.11), fhair="long", outfit="gown", glow=195, skinhue=215),
}
M.NPCS.update(FOLK)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*NEW, *FOLK])
