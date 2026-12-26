"""Eleventh book of monsters: Behind the Scenery, where the sky is hung up on ropes and somebody has to shake the thunder.
`python backfolk.py [names]` renders, `python backfolk.py preview out.png sp:sandbag:idle:0:2 ...` shows a few frames."""
import sys

import ebb  # noqa: F401  registers everything before it
import monsters as M
from bestiary import *
from ebb import eyes, legs
from folk import one, GREY, STRAW, RUST, INK, PLUM


def sandbag(s):
    """It fell down once, and nobody was standing under it. It has been trying again ever since."""
    m = KModel()
    x = lunge(s, 0.2)
    hop = 0.26 * abs(s.s) if s.walk else 0.02 * s.s
    up = 0.42 * max(-s.atk, 0)
    sq = 1 - 0.14 * max(s.atk, 0) - 0.4 * s.dead
    y = 0.4 * sq + hop + up
    R = rot(roll=0.08 * s.s + 0.6 * s.dead, pitch=0.12 * s.atk)
    P = frame(V(x, y, 0), R)
    m.ellipsoid(P(0, -0.1, 0), (0.4, 0.33 * sq, 0.37), "a", R=R, k=0.05)
    m.ellipsoid(P(0, 0.18 * sq, 0), (0.28, 0.27 * sq, 0.26), "a", R=R, k=0.08)
    m.torus(P(0, 0.42 * sq, 0), 0.12, 0.05, "b", axis=R @ UPV)
    for q in range(6):                                          # the neck of the sack
        t = q * TAU / 6
        m.capsule(P(0, 0.44 * sq, 0), P(0.17 * math.cos(t), 0.62 * sq, 0.17 * math.sin(t)), 0.055, 0.04, "a")
    a = P(0, 0.44 * sq, 0)                                      # the rope it used to hang from
    for q in range(5):
        b = P(-0.12 * (q + 1), 0.5 * sq + 0.16 * math.sin(q * 1.1 + TAU * s.t * 0.5) - 0.05 * q, 0.06 * q)
        m.capsule(a, b, 0.036, 0.034, "b"); a = b
    m.box(P(0.33, -0.12, 0), (0.05, 0.13, 0.17), "white", R=R, r=0.03)
    for q in range(3):
        m.capsule(P(0.385, -0.05 - 0.07 * q, -0.1), P(0.385, -0.05 - 0.07 * q, 0.1 - 0.05 * (q == 2)), 0.014, 0.014, "eye")
    eyes(m, P, 0.25, 0.2 * sq, 0.11, s, 0.05, R)
    for z in (-1, 1):
        m.capsule(P(0.24, 0.33 * sq, 0.19 * z), P(0.29, 0.28 * sq, 0.05 * z), 0.032, 0.026, "b")
    for z in (-0.17, 0.17):
        m.ellipsoid(P(0.06, -0.4 * sq, z), (0.17, 0.07, 0.11), "b", R=R)
    m.hd, m.bk = (P(0, 0.62 * sq, 0), R, 0.14), (P(-0.24, 0, 0), R, 0.24)
    return m


UPV = V(0, 1, 0)


def cardfox(s):
    """There is only the one side of it. It will not let you walk round."""
    m = KModel()
    x = lunge(s, 0.3)
    y = 0.62 + (0.07 * abs(s.s) if s.walk else 0.012 * s.s) - 0.36 * s.dead
    R = rot(pitch=(0.14 * s.s if s.walk else 0) + 0.2 * s.atk, roll=1.2 * s.dead)
    P = frame(V(x, y, 0), R)

    def flat(c, r, mat, d=0.0, tilt=0.0):                       # a cut-out: thick at the front, bare board behind
        m.ellipsoid(P(c[0], c[1], 0.035 + d), (r[0], r[1], 0.03), mat, R=R @ rot(pitch=tilt))
        m.ellipsoid(P(c[0], c[1], -0.035 - d), (r[0], r[1], 0.03), "b", R=R @ rot(pitch=tilt))
    flat((-0.05, 0.02), (0.36, 0.2), "a")
    flat((0.24, 0.1), (0.2, 0.2), "a", tilt=0.3)
    flat((0.36, 0.3), (0.19, 0.16), "a")
    flat((0.54, 0.25), (0.14, 0.07), "c", 0.012, -0.1)
    flat((0.26, 0.0), (0.12, 0.15), "c", 0.012, 0.3)
    for d in (0.0, 0.13):
        for q in range(3):
            f = q / 3
            flat((0.25 + d + 0.02 * q, 0.44 + 0.1 * q), (0.085 * (1 - f * 0.7), 0.07), "a")
    m.sphere(P(0.67, 0.27, 0.03), 0.035, "eye")
    m.sphere(P(0.4, 0.34, 0.075), 0.042, "white"); m.sphere(P(0.415, 0.34, 0.1), 0.025 if not s.dead else 0.007, "eye")
    for q in range(5):                                          # the tail, in five pieces and a hinge
        f = q / 4
        flat((-0.4 - 0.13 * q, 0.06 + 0.14 * f + 0.08 * math.sin(TAU * s.t + f * 2)), (0.12 + 0.03 * math.sin(f * 3), 0.1 + 0.05 * math.sin(f * 3)), "c" if q > 3 else "a", tilt=0.6)
    m.sphere(P(-0.36, 0.06, 0.08), 0.04, "gold")
    for i, u in enumerate((-0.28, -0.14, 0.14, 0.27)):
        lf, sw = legs(s, i % 2 + (i > 1))
        k = V(x + u + sw * 1.3, 0.03 + lf, 0)
        m.capsule(P(u, -0.12, 0.03), k + V(0, 0, 0.03), 0.06, 0.04, "a"); m.capsule(P(u, -0.12, -0.035), k + V(0, 0, -0.035), 0.05, 0.035, "b")
        m.sphere(P(u, -0.12, 0.075), 0.03, "gold")
    m.capsule(P(-0.02, 0.1, -0.08), V(x - 0.24, 0.02, -0.4), 0.035, 0.035, "b")            # the strut that holds it up
    m.capsule(P(-0.02, -0.12, -0.08), V(x - 0.2, 0.08, -0.34), 0.026, 0.026, "b")
    m.hd, m.bk = (P(0.36, 0.5, 0), R, 0.14), (P(-0.1, 0.1, 0), R, 0.16)
    return m


def spotling(s):
    """It is looking for somebody to look at."""
    m = KModel()
    x = lunge(s, 0.12)
    y = 0.98 + 0.03 * s.s - 0.5 * s.dead
    R = rot(pitch=-0.12 + 0.16 * s.s * (not s.walk) - 0.22 * s.atk + 0.9 * s.dead, yaw=0.12 * s.c)
    P = frame(V(x, y, 0), R)
    ax = R @ V(1, 0, 0)
    m.cyl(P(-0.26, 0, 0), P(0.2, 0, 0), 0.25, "a", r2=0.28)
    m.sphere(P(-0.26, 0, 0), 0.24, "a")
    m.torus(P(0.22, 0, 0), 0.29, 0.045, "metal", axis=ax)
    m.torus(P(-0.05, 0, 0), 0.27, 0.03, "b", axis=ax)
    m.ellipsoid(P(0.24, 0, 0), (0.09, 0.26, 0.26), "glow", R=R)
    m.sphere(P(0.32, 0, 0), 0.075 if not s.dead else 0.02, "eye")
    for q, t in enumerate((0.75, 2.4, -0.75, -2.4)):            # barn doors
        o = 0.12 + 0.05 * s.s - 0.1 * max(s.atk, 0)
        c = P(0.36, (0.31 + o) * math.sin(t), (0.31 + o) * math.cos(t))
        m.ellipsoid(c, (0.13, 0.05, 0.17) if q in (1, 3) else (0.13, 0.17, 0.05), "b", R=R)
    for q in range(3):
        m.capsule(P(-0.36 + 0.07 * q, 0.26, -0.09), P(-0.36 + 0.07 * q, 0.26, 0.09), 0.022, 0.022, "metal")
    m.capsule(P(0, 0.05, -0.32), P(0, 0.05, 0.32), 0.04, 0.04, "metal")
    base_ = V(x, y - 0.42 + 0.2 * s.dead, 0)
    for z in (-1, 1):
        m.capsule(P(0, 0.05, 0.31 * z), base_ + V(0, 0.02, 0.05 * z), 0.036, 0.036, "metal")
    m.sphere(base_, 0.075, "gold")
    for i in range(3):                                          # it stands on three legs, and thinks about each of them
        t = i * TAU / 3 + 0.5
        lf, sw = legs(s, i, 3)
        f = V(x + 0.4 * math.cos(t) + sw, 0.03 + lf, 0.4 * math.sin(t))
        m.capsule(base_, f, 0.042, 0.034, "a"); m.sphere(f, 0.055, "b")
    a = P(-0.42, 0, 0)
    for q in range(6):
        b = V(a[0] - 0.09, max(0.03, a[1] - 0.17), a[2] + 0.07 * math.sin(q + TAU * s.t))
        m.capsule(a, b, 0.024, 0.024, "eye"); a = b
    m.hd, m.bk = (P(0, 0.3, 0), R, 0.14), (P(-0.3, 0, 0), R, 0.2)
    return m


def cutstring(s):
    """Somebody let go of it. It took a while before it noticed."""
    m = KModel()
    x = lunge(s, 0.26)
    b = 0.05 * abs(s.s) if s.walk else 0.015 * s.s
    y = 0.72 + b - 0.46 * s.dead
    R = rot(pitch=0.1 + 0.22 * s.atk, roll=0.16 * s.s * (1 if s.walk else 0.4) + 0.7 * s.dead)
    P = frame(V(x, y, 0), R)
    m.cyl(P(0, -0.13, 0), P(0, 0.17, 0), 0.13, "a", r2=0.19)
    m.ellipsoid(P(0, 0.17, 0), (0.17, 0.08, 0.2), "a", R=R)
    m.ellipsoid(P(0, -0.15, 0), (0.15, 0.09, 0.16), "c", R=R)
    for q in range(3):
        m.sphere(P(0.17, 0.12 - 0.1 * q, 0), 0.03, "gold")
    H = P(0.02 + 0.04 * s.s, 0.42, 0)
    RH = R @ rot(roll=0.22 * s.c, pitch=0.12 * s.s)
    Q = frame(H, RH)
    m.capsule(P(0, 0.2, 0), H, 0.05, 0.05, "b")
    m.ellipsoid(Q(0, 0.06, 0), (0.2, 0.22, 0.19), "b", R=RH)
    jaw = 0.02 + 0.09 * max(s.atk, 0)
    m.box(Q(0.13, -0.08 - jaw, 0), (0.09, 0.055, 0.08), "b", R=RH, r=0.03)
    for z in (-1, 1):
        m.capsule(Q(0.2, 0.02, 0.075 * z), Q(0.2, -0.12, 0.075 * z), 0.009, 0.009, "eye")
        m.ellipsoid(Q(0.15, -0.0, 0.13 * z), (0.03, 0.04, 0.04), "c", R=RH)
    m.capsule(Q(0.19, 0.04, 0), Q(0.32, 0.05, 0), 0.036, 0.022, "b")
    eyes(m, Q, 0.17, 0.11, 0.075, s, 0.04, RH)
    m.cyl(Q(-0.02, 0.22, 0), Q(-0.05, 0.42, 0), 0.17, "a", r2=0.01); m.torus(Q(-0.02, 0.22, 0), 0.18, 0.035, "c", axis=RH @ UPV); m.sphere(Q(-0.05, 0.43, 0), 0.05, "gold")
    joints = [Q(0, 0.3, 0.06)]
    for z in (-1, 1):
        sh = P(0, 0.17, 0.2 * z)
        w = 0.5 * math.sin(TAU * s.t + z) if s.walk else 0.12 * s.s * z
        el = sh + R @ V(0.12 + 0.16 * max(s.atk, 0), -0.2 + 0.2 * max(s.atk, 0), 0.11 * z + 0.05 * w)
        hd = el + R @ V(0.16 + 0.16 * max(s.atk, 0), 0.02 + 0.14 * w, 0.02 * z)
        m.sphere(sh, 0.065, "b"); m.capsule(sh, el, 0.055, 0.05, "a"); m.sphere(el, 0.055, "b"); m.capsule(el, hd, 0.046, 0.04, "a"); m.sphere(hd, 0.072, "b")
        lf, sw = legs(s, z > 0)
        hp = P(0, -0.2, 0.09 * z); kn = V(x + 0.1 + sw * 0.7, y - 0.42 + lf, 0.12 * z); ft = V(x + sw * 1.3, 0.05 + lf, 0.13 * z)
        m.capsule(hp, kn, 0.06, 0.05, "c"); m.sphere(kn, 0.055, "b"); m.capsule(kn, ft, 0.048, 0.042, "c"); m.ellipsoid(ft + V(0.06, 0, 0), (0.13, 0.055, 0.075), "a")
        joints += [hd, kn]
    for q, j in enumerate(joints):                              # what is left of the strings
        a = j
        for i in range(3):
            e = a + V(-0.05 + 0.03 * math.sin(TAU * s.t + q + i), 0.13 - 0.07 * i, 0.045 * math.sin(q * 2.0 + i))
            m.capsule(a, e, 0.014, 0.012, "white"); a = e
    m.hd, m.bk = (Q(-0.03, 0.34, 0), RH, 0.18), (P(-0.18, 0.05, 0), R, 0.18)
    return m


def twohalves(s):
    """A horse for two people. There is nobody in it. They have not been told."""
    m = KModel()
    x = lunge(s, 0.26)
    gap = 0.07 + 0.05 * abs(s.s) + 0.14 * max(-s.atk, 0)
    yb = 0.66 - 0.34 * s.dead
    A = frame(V(x + 0.26 + gap, yb + (0.05 * s.s if s.walk else 0.012 * s.s), 0), rot(pitch=0.16 * s.atk + 0.05 * s.s, roll=0.8 * s.dead))
    B = frame(V(x - 0.3 - gap, yb - (0.05 * s.s if s.walk else 0.012 * s.s), 0), rot(pitch=-0.06 * s.s, roll=-0.7 * s.dead))
    I = rot(pitch=0.16 * s.atk + 0.05 * s.s)
    m.ellipsoid(A(0, 0, 0), (0.29, 0.25, 0.24), "a", k=0.05); m.ellipsoid(B(0, 0, 0), (0.31, 0.27, 0.26), "a", k=0.05)
    m.ellipsoid(A(-0.2, 0, 0), (0.1, 0.2, 0.2), "eye"); m.ellipsoid(B(0.22, 0, 0), (0.1, 0.21, 0.21), "eye")        # it is dark in there
    for q in range(8):
        t = q * TAU / 8                                          # buttons, undone
        m.sphere(A(-0.2, 0.22 * math.cos(t), 0.22 * math.sin(t)), 0.032, "gold"); m.sphere(B(0.23, 0.235 * math.cos(t), 0.235 * math.sin(t)), 0.032, "white")
    for u, w in ((0.05, 0.17), (-0.05, -0.16), (0.12, -0.1)):
        m.sphere(A(u, 0.17, w), 0.095, "c"); m.sphere(B(u, 0.16, w), 0.11, "c")
    N = A(0.32, 0.38, 0)
    m.capsule(A(0.14, 0.1, 0), N, 0.17, 0.13, "a", k=0.05)
    RH = I @ rot(pitch=-0.35 + 0.5 * max(s.atk, 0))
    Q = frame(N, RH)
    m.ellipsoid(Q(0.12, 0.05, 0), (0.24, 0.15, 0.14), "a", R=RH); op = 0.03 + 0.1 * max(s.atk, 0)
    m.ellipsoid(Q(0.32, 0.04, 0), (0.12, 0.09, 0.12), "c", R=RH); m.ellipsoid(Q(0.29, -0.06 - op, 0), (0.13, 0.05, 0.1), "c", R=RH)
    for q in range(5):
        m.box(Q(0.41 - 0.012 * (q - 2) ** 2, -0.02, -0.07 + 0.035 * q), (0.018, 0.035, 0.015), "white", R=RH, r=0.005)
    for z in (-1, 1):
        c = Q(0.12, 0.15, 0.12 * z); m.sphere(c, 0.085, "white"); m.sphere(c + V(0.05, 0.0, 0.035 * z), 0.048 if not s.dead else 0.01, "eye")
        for q in range(3):
            m.capsule(c + RH @ V(-0.04 + 0.04 * q, 0.08, 0.01 * z), c + RH @ V(-0.05 + 0.06 * q, 0.16, 0.03 * z), 0.012, 0.006, "eye")            # eyelashes
        m.capsule(Q(-0.04, 0.16, 0.08 * z), Q(-0.08, 0.33 + 0.02 * s.s, 0.12 * z), 0.05, 0.02, "a")
    for q in range(6):
        f = q / 5
        m.capsule(A(0.3 - 0.24 * f, 0.58 - 0.34 * f, 0), A(0.2 - 0.27 * f, 0.62 - 0.36 * f, 0.05 * (-1) ** q), 0.06, 0.03, "b")
    a = B(-0.28, 0.12, 0)
    for q in range(5):
        e = B(-0.34 - 0.05 * q, 0.1 - 0.1 * q, 0.07 * math.sin(TAU * s.t + q * 0.7)); m.capsule(a, e, 0.05, 0.045 - 0.004 * q, "b"); a = e
    for i, (F, u, z) in enumerate(((A, 0.03, 0.12), (A, 0.03, -0.12), (B, -0.03, 0.13), (B, -0.03, -0.13))):
        lf, sw = legs(s, i % 2 if i < 2 else (i + 1) % 2)
        hp = F(u, -0.14, z); f = V(hp[0] + sw * 1.4, 0.06 + lf * 1.4, z * 1.1)
        m.capsule(hp, f + V(0, 0.1, 0), 0.105, 0.095, "a"); m.ellipsoid(f, (0.13, 0.07, 0.09), "b")
        m.torus(f + V(0, 0.09, 0), 0.1, 0.025, "c")
    m.hd, m.bk = (Q(0.02, 0.24, 0), RH, 0.15), (B(-0.05, 0.27, 0), I3, 0.24)
    return m


def standmoon(s):
    """It goes on when the moon has got a cold."""
    m = KModel()
    x = lunge(s, 0.2)
    y = 0.98 + 0.07 * s.s - 0.6 * s.dead
    R = rot(pitch=0.12 * s.s - 0.3 * s.atk + 0.5 * s.dead)
    P = frame(V(x, y, 0), R)
    n = 15
    pts = []
    for q in range(n):                                          # a crescent, open to the front
        t = 0.75 + (TAU - 1.5) * q / (n - 1)
        r = 0.05 + 0.15 * math.sin(math.pi * q / (n - 1)) ** 0.8
        pts.append((P(0.36 * math.cos(t), 0.4 * math.sin(t), 0), r))
    for (a, ra), (b, rb) in zip(pts, pts[1:]):
        m.capsule(a + V(0, 0, 0.03), b + V(0, 0, 0.03), ra, rb, "a", k=0.02); m.capsule(a - V(0, 0, 0.06), b - V(0, 0, 0.06), ra * 0.8, rb * 0.8, "b")
    m.capsule(P(-0.2, 0.03, 0), P(0.06, -0.03, 0), 0.1, 0.045, "a", k=0.04)                     # its nose
    for z in (-1, 1):
        c = P(-0.17, 0.15, 0.13 * z); m.sphere(c, 0.07, "white"); m.sphere(c + V(0.05, -0.005, 0.02 * z), 0.042 if not s.dead else 0.01, "eye")
        m.ellipsoid(c + V(0.01, 0.06, 0), (0.08, 0.03, 0.08), "a", R=R)
        m.ellipsoid(P(-0.17, -0.08, 0.15 * z), (0.06, 0.05, 0.05), "c", R=R)
    o = 0.03 + 0.07 * max(s.atk, 0)
    m.ellipsoid(P(-0.1, -0.16, 0), (0.06, o, 0.08), "eye", R=R)
    for q in range(4):
        m.torus(P(-0.36 + 0.03 * q, -0.24 + 0.18 * q, 0.15), 0.045, 0.014, "b", axis=V(0, 0, 1))
    top = P(-0.05, 0.52, 0)
    for z in (-0.1, 0.1):                                       # and two strings, up to nothing at all
        m.capsule(P(-0.05 + z, 0.46, z), V(x - 0.02 + z * 1.4, y + 0.98 - 0.4 * s.dead, z), 0.012, 0.012, "white")
    m.cyl(P(-0.1, 0.52, 0), P(-0.14, 0.72, 0), 0.16, "c", r2=0.03); m.sphere(P(-0.15, 0.75, 0), 0.055, "white"); m.torus(P(-0.1, 0.52, 0), 0.16, 0.04, "white", axis=R @ UPV)        # a nightcap
    for q, (a, h) in enumerate(((0.5, 0.42), (0.56, -0.3), (-0.62, 0.3))):                       # three stars, borrowed
        c = P(a, h + 0.05 * math.sin(TAU * s.t + q * 2), 0.1 * (q - 1))
        for i in range(5):
            t = i * TAU / 5 + 0.3; m.capsule(c, c + V(0.085 * math.cos(t), 0.085 * math.sin(t), 0), 0.028, 0.008, "glow")
    m.hd, m.bk = (top, R, 0.15), (P(-0.45, 0, 0), R, 0.18)
    return m


def wigling(s):
    """It was a wig. It was left on a radiator for one night, next to a book about lions."""
    m = KModel()
    x = lunge(s, 0.3)
    y = 0.36 + (0.1 * abs(s.s) if s.walk else 0.012 * s.s) - 0.16 * s.dead
    R = rot(pitch=0.2 * s.atk, roll=0.1 * s.s)
    P = frame(V(x, y, 0), R)
    m.ellipsoid(P(-0.04, 0.02, 0), (0.33, 0.27, 0.31), "a", R=R)
    for ring, (r, h, n) in enumerate(((0.32, 0.0, 9), (0.27, 0.17, 8), (0.15, 0.3, 5))):        # curls, in rows
        for q in range(n):
            t = q * TAU / n + ring * 0.4
            if ring == 0 and abs(math.sin(t / 2)) < 0.42: continue
            c = P(-0.04 + r * math.cos(t), h, r * math.sin(t))
            m.torus(c, 0.085, 0.05, "a" if (q + ring) % 2 else "b", axis=R @ V(-math.sin(t), 0.1, math.cos(t)))
    for z in (-1, 1):                                           # two long ones, with ribbons on
        a = P(0.02, 0.02, 0.32 * z)
        for q in range(4):
            e = P(0.03 + 0.03 * math.sin(TAU * s.t + q), -0.1 - 0.09 * q, (0.36 + 0.02 * q) * z); m.capsule(a, e, 0.085 - 0.012 * q, 0.075 - 0.012 * q, "b" if q % 2 else "a"); a = e
        m.sphere(P(0.05, 0.04, 0.36 * z), 0.06, "c"); m.capsule(P(0.05, 0.04, 0.36 * z), P(0.12, 0.1, 0.44 * z), 0.05, 0.02, "c"); m.capsule(P(0.05, 0.04, 0.36 * z), P(0.0, 0.1, 0.46 * z), 0.05, 0.02, "c")
    m.ellipsoid(P(0.22, -0.04, 0), (0.12, 0.13, 0.19), "eye", R=R)
    for z in (-1, 1):
        m.sphere(P(0.32, 0.02, 0.08 * z), 0.045, "glow" if not s.dead else "eye")
    for q in range(4):
        u = P(0.33, -0.08 - 0.05 * max(s.atk, 0), -0.09 + 0.06 * q); m.capsule(u, u + V(0.02, -0.08, 0), 0.02, 0.005, "white")
    for i in range(4):
        lf, sw = legs(s, i % 2 + (i > 1))
        f = V(x + (0.16 if i < 2 else -0.2) + sw, 0.03 + lf, 0.17 * (1 if i % 2 else -1)); m.capsule(P(0.12 if i < 2 else -0.18, -0.18, 0.15 * (1 if i % 2 else -1)), f, 0.05, 0.04, "b"); m.ellipsoid(f + V(0.03, 0, 0), (0.07, 0.035, 0.05), "a")
    m.capsule(P(0.05, 0.3, 0), P(0.16, 0.42, 0.06), 0.035, 0.01, "metal"); m.sphere(P(0.04, 0.29, 0), 0.05, "gold")
    m.hd, m.bk = (P(-0.02, 0.38, 0), R, 0.16), (P(-0.32, 0.05, 0), R, 0.2)
    return m


def flyrope(s):
    """It holds up a forest, on Tuesdays and Thursdays. On the other days it goes hunting."""
    m = KModel()
    x = lunge(s, 0.34)
    a = None
    n = 22
    for q in range(n):                                          # two turns on the floor, and then up
        f = q / (n - 1)
        if f < 0.62:
            t = f * 15 + (0.8 * s.s if s.walk else 0.1 * s.s); r = 0.42 - 0.16 * f
            p = V(x - 0.1 + r * math.cos(t), 0.08 + 0.2 * f, r * math.sin(t) * 0.9)
        else:
            g = (f - 0.62) / 0.38
            p = V(x - 0.02 + (0.42 * g + 0.3 * max(s.atk, 0) * g) + 0.08 * math.sin(TAU * s.t + g * 3) * (1 - s.dead), 0.2 + (0.82 - 0.7 * s.dead) * math.sin(g * 1.7) - 0.18 * max(s.atk, 0) * g, 0.1 * math.sin(TAU * s.t + g * 2) * g)
        if a is not None:
            m.capsule(a, p, 0.085, 0.085, "a", k=0.01)
            if q % 2: m.torus((a + p) / 2, 0.082, 0.022, "b", axis=unit(p - a + V(0, 1e-4, 0)))
        a = p
    R = rot(pitch=-0.25 + 0.45 * s.atk + 0.4 * s.dead)
    Q = frame(a, R)
    m.ellipsoid(Q(0.08, 0.02, 0), (0.17, 0.12, 0.13), "a", R=R)
    m.torus(Q(-0.02, 0, 0), 0.12, 0.04, "c", axis=R @ V(1, 0, 0))
    eyes(m, Q, 0.12, 0.1, 0.075, s, 0.042, R)
    j = 0.05 + 0.1 * max(s.atk, 0)
    for z in (-1, 1):                                           # the hook, or both of the fangs
        m.capsule(Q(0.2, 0.0, 0.05 * z), Q(0.36, -0.02, 0.08 * z), 0.036, 0.034, "metal"); m.capsule(Q(0.36, -0.02, 0.08 * z), Q(0.38, -0.16 - j, 0.08 * z), 0.034, 0.03, "metal"); m.capsule(Q(0.38, -0.16 - j, 0.08 * z), Q(0.29, -0.2 - j, 0.07 * z), 0.03, 0.006, "metal")
    for q in range(5):                                          # the other end has come undone
        t = q * 0.5 - 1; c = V(x - 0.1 + 0.42, 0.06, 0.02); m.capsule(c, c + V(0.14 * math.cos(t), 0.02 + 0.03 * s.s, 0.14 * math.sin(t)), 0.03, 0.012, "b")
    m.hd, m.bk = (Q(0.02, 0.16, 0), R, 0.13), (V(x - 0.1, 0.3, 0), I3, 0.2)
    return m


def ovation(s):
    """The last of the applause. Everybody went home, and it is still going."""
    m = KModel()
    x = lunge(s, 0.18)
    y = 0.8 + 0.05 * s.s - 0.45 * s.dead
    m.sphere(V(x, y, 0), 0.2, "glow"); m.ellipsoid(V(x, y, 0), (0.27, 0.23, 0.25), "b")
    n = 5
    for q in range(n):
        t = q * TAU / n + 0.35 * math.sin(TAU * s.t) * 0.3
        up = 0.35 * math.sin(q * 2.1)
        c = V(x + 0.42 * math.cos(t), y + up * 0.7, 0.42 * math.sin(t))
        clap = (0.07 + 0.11 * abs(math.sin(TAU * s.t * 2 + q)) + 0.12 * max(-s.atk, 0)) * (1 - 0.6 * max(s.atk, 0)) + 0.1 * s.dead
        out = unit(V(math.cos(t), 0.5 + up, math.sin(t)))
        side = unit(np.cross(out, V(0, 1, 0)))
        for z in (-1, 1):
            h = c + side * clap * z
            m.capsule(V(x, y, 0) + out * 0.16, h, 0.055, 0.07, "a"); m.torus(h - out * 0.02, 0.07, 0.03, "gold", axis=out)
            m.ellipsoid(h + out * 0.12, (0.085, 0.1, 0.085), "white")
            for i in range(4):
                b = h + out * 0.16 + V(0, 0.05 * (i - 1.5), 0) + np.cross(side, out) * 0.032 * (i - 1.5)
                m.capsule(b, b + out * (0.15 - 0.012 * abs(i - 1.4)), 0.03, 0.024, "white")
            m.capsule(h + out * 0.1, h + out * 0.16 - side * 0.09 * z, 0.03, 0.022, "white")
    eyes(m, frame(V(x, y, 0), I3), 0.24, 0.04, 0.085, s, 0.045)
    m.ellipsoid(V(x + 0.25, y - 0.08, 0), (0.04, 0.03 + 0.05 * max(s.atk, 0), 0.07), "eye")
    m.hd, m.bk = (V(x, y + 0.24, 0), I3, 0.16), (V(x - 0.24, y, 0), I3, 0.2)
    return m


def exmachina(s):
    """The Happy Ending. It is let down from above, when nobody can think of anything else."""
    m = KModel()
    x = lunge(s, 0.14)
    y = 0.95 + 0.06 * s.s - 0.45 * s.dead
    R = rot(pitch=0.07 * s.s + 0.12 * s.atk, roll=0.06 * s.c + 0.3 * s.dead)
    P = frame(V(x, y, 0), R)
    for q, (a, z, r) in enumerate(((0, 0, 0.52), (0.45, 0.25, 0.36), (0.42, -0.3, 0.36), (-0.45, 0.3, 0.38), (-0.45, -0.28, 0.38), (0.05, 0.52, 0.34), (0.05, -0.54, 0.34), (0.7, 0, 0.27), (-0.75, 0, 0.27))):
        m.ellipsoid(P(a, -0.28 + 0.04 * math.sin(TAU * s.t + q), z), (r, r * 0.62, r), "white", R=R, k=0.04)        # a cloud, in plywood and wool
    for q in range(10):
        t = q * TAU / 10; m.capsule(P(0.72 * math.cos(t), -0.44, 0.6 * math.sin(t)), P(0.66 * math.cos(t), -0.62 - 0.05 * (q % 2), 0.55 * math.sin(t)), 0.05, 0.03, "gold")
    m.cyl(P(0, -0.2, 0), P(0, 0.42, 0), 0.4, "a", r2=0.23)                                       # the robe
    for q in range(9):
        t = q * TAU / 9; m.capsule(P(0.4 * math.cos(t), -0.18, 0.4 * math.sin(t)), P(0.24 * math.cos(t), 0.4, 0.24 * math.sin(t)), 0.05, 0.03, "b")
    m.torus(P(0, 0.1, 0), 0.32, 0.045, "gold", axis=R @ UPV); m.ellipsoid(P(0, 0.42, 0), (0.22, 0.12, 0.27), "a", R=R)
    H = P(0.03, 0.74, 0)
    n = 16
    for q in range(n):                                          # the sun, with a face, and rays that turn
        t = q * TAU / n + TAU * s.t / n * 2
        l = 0.56 if q % 2 else 0.44
        c = H + R @ V(-0.06, 0.3 * math.sin(t), 0.3 * math.cos(t)); m.capsule(c, H + R @ V(-0.08, l * math.sin(t), l * math.cos(t)), 0.055, 0.012, "gold")
    m.ellipsoid(H, (0.17, 0.32, 0.32), "gold", R=R); m.ellipsoid(H + R @ V(0.05, 0, 0), (0.15, 0.27, 0.27), "c", R=R)
    m.ellipsoid(H + R @ V(0.2, -0.0, 0), (0.07, 0.06, 0.045), "c", R=R)
    for z in (-1, 1):
        c = H + R @ V(0.16, 0.08, 0.11 * z); m.sphere(c, 0.062, "white"); m.sphere(c + V(0.042, 0, 0), 0.036 if not s.dead else 0.008, "eye")
        m.capsule(c + R @ V(0.0, 0.1, 0.06 * z), c + R @ V(0.03, 0.085 - 0.04 * max(s.atk, 0), -0.04 * z), 0.024, 0.02, "b")
        m.sphere(H + R @ V(0.15, -0.06, 0.16 * z), 0.05, "b")
        sh = P(0, 0.4, 0.25 * z); w = 0.3 * max(s.atk, 0)
        el = sh + R @ V(0.12, 0.02 + 0.2 * w, 0.26 * z); hd = el + R @ V(0.22 + w, 0.26 - 0.3 * w + 0.04 * s.s, 0.05 * z)
        m.capsule(sh, el, 0.1, 0.13, "a"); m.capsule(el, hd, 0.14, 0.09, "a"); m.sphere(hd, 0.085, "c")
        if z > 0:                                               # one hand has got the lightning, the other has got a wedding cake
            a = hd
            for i in range(4):
                e = hd + R @ V(0.13 * (1 if i % 2 else -0.4), 0.16 * (i + 1), 0.02); m.capsule(a, e, 0.05, 0.04 - 0.008 * i, "glow"); a = e
        else:
            for i, r in enumerate((0.17, 0.12, 0.075)):
                m.cyl(hd + V(0, 0.07 + 0.1 * i, 0), hd + V(0, 0.16 + 0.1 * i, 0), r, "white"); m.torus(hd + V(0, 0.16 + 0.1 * i, 0), r, 0.02, "b")
            m.sphere(hd + V(0, 0.42, 0), 0.05, "gold")
    m.capsule(H + R @ V(0.2, -0.13, -0.09), H + R @ V(0.22, -0.16 - 0.05 * max(s.atk, 0), 0), 0.02, 0.022, "eye"); m.capsule(H + R @ V(0.22, -0.16 - 0.05 * max(s.atk, 0), 0), H + R @ V(0.2, -0.13, 0.09), 0.022, 0.02, "eye")
    for u, z in ((0.6, 0.45), (0.6, -0.45), (-0.65, 0.42), (-0.65, -0.42)):                      # the ropes, and the wheel they run over
        m.capsule(P(u, -0.2, z), V(x + 0.1 * u, y + 1.42 - 0.3 * s.dead, 0.1 * z), 0.024, 0.02, "metal")
    top = V(x, y + 1.46 - 0.3 * s.dead, 0)
    m.torus(top, 0.13, 0.05, "metal", axis=V(0, 0, 1)); m.sphere(top, 0.06, "gold")
    m.hd, m.bk = (H + V(0, 0.42, 0), R, 0.24), (P(-0.5, 0.1, 0), R, 0.4)
    return m


BR = dict(metal=62, mlight=(0.34, 0.9))
NEW = {
    "sandbag": sp(sandbag, (75, (0.36, 0.78), 0.06), (52, (0.24, 0.6), 0.08), (20, (0.4, 0.8), 0.14), glow=60, k=1.0),
    "cardfox": sp(cardfox, (45, (0.44, 0.84), 0.17), (68, (0.34, 0.7), 0.07), (85, (0.68, 0.99), 0.04), glow=60, k=1.0),
    "spotling": sp(spotling, (262, (0.18, 0.5), 0.04), (22, (0.34, 0.74), 0.17), (85, (0.6, 0.96), 0.06), glow=92, k=1.0, metal=255, mlight=(0.3, 0.86)),
    "cutstring": sp(cutstring, (195, (0.34, 0.76), 0.1), (62, (0.5, 0.86), 0.08), (12, (0.4, 0.78), 0.17), glow=60, k=1.05),
    "twohalves": sp(twohalves, (55, (0.44, 0.84), 0.1), (30, (0.26, 0.62), 0.12), (85, (0.7, 0.99), 0.04), glow=60, k=1.12),
    "standmoon": sp(standmoon, (92, (0.6, 0.98), 0.11), (62, (0.34, 0.68), 0.06), (268, (0.38, 0.78), 0.13), glow=92, k=1.05),
    "wigling": sp(wigling, (85, (0.6, 0.98), 0.05), (70, (0.46, 0.86), 0.09), (350, (0.44, 0.84), 0.17), glow=140, k=0.95, **BR),
    "flyrope": sp(flyrope, (72, (0.42, 0.82), 0.08), (55, (0.28, 0.62), 0.08), (20, (0.4, 0.8), 0.17), glow=60, k=1.05, metal=250, mlight=(0.24, 0.8)),
    "ovation": sp(ovation, (275, (0.2, 0.56), 0.12), (320, (0.26, 0.62), 0.14), (85, (0.6, 0.96), 0.06), glow=340, k=1.08, **BR),
    "exmachina": sp(exmachina, (300, (0.3, 0.74), 0.14), (22, (0.42, 0.84), 0.16), (85, (0.62, 0.98), 0.1), glow=100, k=1.55, metal=255, mlight=(0.24, 0.8)),
}
M.SPECIES.update(NEW)
FOLK = {
    "bk_cue": one((285, (0.16, 0.46), 0.03), (25, (0.4, 0.82), 0.17), GREY, hat="goggles", fhair="bun", outfit="coat", glow=140),
    "bk_daub": one((85, (0.6, 0.96), 0.03), (240, (0.42, 0.86), 0.14), STRAW, sex="m", hat="bandana", outfit="tunic", glow=240),
    "bk_dolly": one((262, (0.26, 0.6), 0.09), (95, (0.56, 0.95), 0.14), RUST, hat="bandana", fhair="twin", outfit="tunic", glow=95),
    "bk_tacker": one((140, (0.28, 0.62), 0.07), (55, (0.44, 0.84), 0.13), INK, sex="m", outfit="coat", back="pack", glow=55),
    "bk_whisper": one((330, (0.24, 0.6), 0.09), (85, (0.58, 0.94), 0.06), GREY, fhair="bob", hat="goggles", outfit="robe", glow=85),
    "bk_ned": one((25, (0.38, 0.8), 0.16), (85, (0.56, 0.94), 0.12), RUST, sex="m", hat="plume", outfit="tunic", glow=85),
    "bk_watch": one((250, (0.24, 0.54), 0.06), (62, (0.46, 0.82), 0.09), GREY, sex="m", hat="cap", outfit="coat", glow=62),
    "bk_usher": one((15, (0.28, 0.66), 0.17), (85, (0.56, 0.94), 0.13), INK, sex="m", hat="cap", outfit="coat", glow=92),
}
M.NPCS.update(FOLK)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*NEW, *FOLK])
