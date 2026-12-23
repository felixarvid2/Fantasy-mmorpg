"""Fifth book of monsters: Lanternfall, the toy village under the great tree.
`python yule.py [names]` renders, `python yule.py preview out.png sp:snowling:idle:0:2 ...` shows a few frames."""
import sys

import monsters as M
from bestiary import *


def snowling(s):
    """A snowman who hops. The hat was somebody's."""
    m = KModel()
    x = lunge(s, 0.24)
    hop = 0.2 * abs(s.s) if s.walk else 0
    sq = 1 - 0.12 * (1 - abs(s.s)) * s.walk + 0.015 * s.s
    R = rot(pitch=0.2 * s.atk, roll=1.1 * s.dead)
    c = V(x, 0.27 * sq + hop - 0.05 * s.dead, 0)
    P = frame(c, R)
    m.ellipsoid(c, (0.31, 0.27 * sq, 0.31), "a", R=R)
    m.ellipsoid(P(0, 0.36, 0), (0.22, 0.2, 0.22), "a", R=R, k=0.02)
    H = P(0.02, 0.66, 0)
    m.sphere(H, 0.18, "a", k=0.015)
    Q = frame(H, R)
    m.torus(P(0.01, 0.51, 0), 0.165, 0.052, "c", axis=R @ V(0, 1, 0))
    m.capsule(P(0.12, 0.5, 0.12), P(0.2, 0.27 + 0.04 * s.s, 0.2), 0.05, 0.045, "c", k=0.01)
    m.capsule(Q(0.15, -0.0, 0), Q(0.4, -0.03, 0.02), 0.045, 0.008, "glow")
    for z in (-1, 1):
        m.sphere(Q(0.15, 0.065, 0.07 * z), 0.03, "eye")
        for q in range(2):
            m.sphere(Q(0.165, -0.075 - 0.01 * q, (0.03 + 0.045 * q) * z) + V(0, 0.018 * q, 0), 0.016, "eye")
        up = 0.28 * max(-s.atk, 0)
        h = P(0.2 + 0.26 * max(s.atk, 0), 0.46 + up + 0.05 * s.s * z, 0.42 * z)
        m.capsule(P(0, 0.38, 0.18 * z), h, 0.026, 0.02, "b")
        for q in (-1, 0, 1):
            m.capsule(h, h + R @ V(0.07, 0.07 - 0.03 * abs(q), 0.05 * q + 0.03 * z), 0.015, 0.009, "b")
    for q in range(3):
        m.sphere(P(0.21 - 0.005 * q, 0.42 - 0.13 * q, 0) + R @ V(0.02 + 0.05 * (q == 2), 0, 0), 0.03, "eye")
    m.cyl(Q(-0.02, 0.13, 0), Q(-0.025, 0.16, 0), 0.235, "b")
    m.cyl(Q(-0.02, 0.15, 0), Q(-0.06, 0.4, 0.01), 0.15, "b", r2=0.165)
    m.torus(Q(-0.025, 0.19, 0), 0.155, 0.026, "c", axis=R @ V(0, 1, 0))
    m.hd, m.bk = (H, R, 0.18), (P(-0.06, 0.34, 0), R, 0.22)
    return m


def gingerling(s):
    """Gingerbread with opinions."""
    m = KModel()
    x = lunge(s, 0.24)
    b = 0.04 * abs(s.s) if s.walk else 0.01 * s.s
    R = rot(pitch=0.16 * s.atk - 1.35 * s.dead, roll=0.1 * s.s if s.walk else 0)
    c = V(x, 0.5 + b - 0.38 * s.dead, 0)
    P = frame(c, R)
    m.ellipsoid(P(0, 0, 0), (0.1, 0.24, 0.19), "a", R=R, k=0.03)
    m.ellipsoid(P(0, 0.38, 0), (0.1, 0.23, 0.25), "a", R=R, k=0.03)
    for z in (-1, 1):
        st = 0.17 * s.s * z if s.walk else 0
        f = P(st, -0.42 + 0.04 * max(st, 0), 0.15 * z)
        m.capsule(P(0, -0.14, 0.1 * z), f, 0.1, 0.105, "a", k=0.03)
        d = unit(f - P(0, -0.14, 0.1 * z))
        m.torus(f - d * 0.03, 0.105, 0.016, "white", axis=d)
        up, dw = max(-s.atk, 0), max(s.atk, 0)
        h = P(0.06 + 0.3 * dw * (z > 0) - st, 0.05 + 0.34 * up * (z > 0) + 0.05, 0.36 * z)
        m.capsule(P(0, 0.12, 0.14 * z), h, 0.09, 0.095, "a", k=0.03)
        d = unit(h - P(0, 0.12, 0.14 * z))
        m.torus(h - d * 0.03, 0.095, 0.016, "white", axis=d)
        m.ellipsoid(P(0.095, 0.42, 0.09 * z), (0.022, 0.045, 0.036), "eye", R=R)
        if z > 0:
            e = unit(R @ V(0.35 + 0.9 * dw - 0.4 * up, 0.9 - 0.7 * dw, 0.05))
            pr = h - e * 0.1
            for q in range(8):
                n = pr + e * 0.085
                m.capsule(pr, n, 0.032, None, "white" if q % 2 else "c")
                pr = n
            for q in range(5):
                a0, a1 = q * 0.62, (q + 1) * 0.62
                sd = R @ V(0.1, 0, 0)
                o = pr + sd
                m.capsule(o - sd * math.cos(a0) + e * 0.1 * math.sin(a0), o - sd * math.cos(a1) + e * 0.1 * math.sin(a1), 0.032, None, "c" if q % 2 else "white")
    for q in range(5):
        a = (q / 4 - 0.5) * 1.7
        m.sphere(P(0.098, 0.31 - 0.055 * math.cos(a), 0.12 * math.sin(a)), 0.016, "white")
    for q in range(3):
        m.sphere(P(0.1, 0.1 - 0.12 * q, 0), 0.034, ("b", "c", "glow")[q])
    for q in range(9):                                     # icing hair
        a = -1.25 + q * 0.3125
        m.sphere(P(0.03, 0.4 + 0.2 * math.cos(a), 0.225 * math.sin(a)), 0.034, "white", k=0.012)
    m.hd, m.bk = (P(0, 0.38, 0), R, 0.24), (P(-0.06, 0.04, 0), R, 0.17)
    return m


def giftmimic(s):
    """A present that opens you."""
    m = KModel()
    x = lunge(s, 0.3)
    hop = 0.16 * abs(s.s) if s.walk else 0
    gape = 0.18 + 0.14 * abs(s.s) * s.walk + 0.7 * max(-s.atk, 0) + 0.1 * max(s.atk, 0) + 0.05 * s.c * (1 - s.walk) + 0.5 * s.dead
    R = rot(pitch=0.2 * s.atk, yaw=0.05 * s.s)
    c = V(x, 0.26 + hop, 0)
    P = frame(c, R)
    m.box(P(0, 0, 0), (0.32, 0.25, 0.32), "a", R=R, r=0.03)
    for z in (-1, 1):
        m.box(P(0, 0, 0.0), (0.33, 0.255, 0.065), "b", R=R, r=0.01)
    m.box(P(0, 0, 0), (0.065, 0.255, 0.33), "b", R=R, r=0.01)
    m.box(P(0.02, 0.235, 0), (0.27, 0.03, 0.27), "eye", R=R)
    L = R @ rot(pitch=-gape)
    hinge = P(-0.33, 0.27, 0)
    Q = frame(hinge, L)
    m.box(Q(0.34, 0.09, 0), (0.36, 0.09, 0.36), "a", R=L, r=0.03)
    m.box(Q(0.34, 0.093, 0), (0.368, 0.093, 0.07), "b", R=L, r=0.01)
    m.box(Q(0.34, 0.093, 0), (0.07, 0.093, 0.368), "b", R=L, r=0.01)
    for z in (-1, 1):                                      # the bow
        m.torus(Q(0.34, 0.27, 0.12 * z), 0.095, 0.04, "b", axis=L @ unit(V(1, 0.3 * z, 0)))
        m.capsule(Q(0.34, 0.2, 0.03 * z), Q(0.44, 0.2, 0.26 * z), 0.035, 0.03, "b")
        m.sphere(Q(0.6, -0.04, 0.15 * z), 0.058, "glow")
        m.sphere(Q(0.645, -0.045, 0.145 * z), 0.024, "eye")
    m.sphere(Q(0.34, 0.21, 0), 0.055, "b")
    for q in range(5):
        z = (q - 2) * 0.125
        m.capsule(P(0.3, 0.24, z), P(0.31, 0.35, z), 0.04, 0.004, "white")
        if q < 4:
            m.capsule(Q(0.67, 0.0, z + 0.06), Q(0.67, -0.1, z + 0.06), 0.036, 0.004, "white")
    out = 0.12 + 0.3 * max(s.atk, 0)
    m.capsule(P(0.1, 0.27, 0), P(0.36, 0.28, 0.03), 0.09, 0.08, "c", k=0.03)
    m.capsule(P(0.36, 0.28, 0.03), P(0.42 + out, 0.14 + 0.04 * s.s, 0.06), 0.08, 0.055, "c", k=0.04)
    m.hd, m.bk = (Q(0.34, 0.15, 0), L, 0.3), (P(-0.2, 0.1, 0), R, 0.3)
    return m


def nutcracker(s):
    """Painted soldier, tall as a door, jaw like a vice."""
    m = KModel()
    x = lunge(s, 0.22)
    b = 0.03 * abs(s.s) if s.walk else 0.008 * s.s
    R = rot(pitch=0.14 * s.atk - 1.4 * s.dead, yaw=0.1 * s.s if s.walk else 0)
    c = V(x, 0.86 + b - 0.68 * s.dead, 0)
    P = frame(c, R)
    for z in (-1, 1):
        st = 0.24 * s.s * z if s.walk else 0
        hip, kn, ft = P(0, -0.2, 0.11 * z), P(st * 0.6, -0.48, 0.12 * z), P(st, -0.78 + 0.05 * max(st, 0), 0.12 * z)
        m.capsule(hip, kn, 0.085, 0.08, "white")
        m.capsule(kn, ft, 0.095, 0.09, "eye")
        m.ellipsoid(ft + R @ V(0.06, -0.03, 0), (0.15, 0.06, 0.09), "eye", R=R)
        m.torus(kn, 0.09, 0.02, "gold", axis=unit(kn - ft))
    m.cyl(P(0, -0.24, 0), P(0, 0.24, 0), 0.185, "a", r2=0.225)
    m.box(P(0.01, -0.13, 0), (0.205, 0.035, 0.205), "white", R=R, r=0.02)
    m.box(P(0.2, -0.13, 0), (0.02, 0.05, 0.055), "gold", R=R, r=0.01)
    for z in (-1, 1):
        m.capsule(P(0.15, 0.22, 0.17 * z), P(0.18, -0.1, -0.12 * z), 0.028, None, "white")
        for q in range(3):
            m.sphere(P(0.215, 0.14 - 0.1 * q, 0.075 * z), 0.022, "gold")
        up, dw = max(-s.atk, 0), max(s.atk, 0)
        sh = P(0, 0.2, 0.25 * z)
        m.sphere(sh, 0.1, "gold")
        for q in range(6):
            a = q * TAU / 6
            m.capsule(sh + R @ V(0.07 * math.cos(a), 0, 0.07 * math.sin(a)), sh + R @ V(0.1 * math.cos(a), -0.11, 0.1 * math.sin(a)), 0.02, 0.014, "gold")
        sw = -0.18 * s.s * z if s.walk else 0
        el = P(0.04 + sw + 0.1 * up * (z > 0), 0.02 + 0.3 * up * (z > 0), 0.31 * z)
        h = P(0.16 + sw + 0.32 * dw * (z > 0), -0.13 + 0.62 * up * (z > 0) + 0.16 * dw * (z > 0), 0.3 * z - 0.14 * dw * (z > 0))
        m.capsule(sh, el, 0.075, 0.07, "a")
        m.capsule(el, h, 0.07, 0.065, "a")
        m.sphere(h, 0.075, "white")
        if z > 0:                                          # sabre
            d = unit(R @ V(0.45 + 1.0 * dw - 0.7 * up, 0.9 - 0.8 * dw, -0.1))
            m.capsule(h - d * 0.08, h + d * 0.06, 0.03, None, "gold")
            m.torus(h + d * 0.05, 0.07, 0.016, "gold", axis=d)
            pr = h + d * 0.06
            for q in range(5):
                n = pr + d * 0.14 + R @ V(0.012 * q, 0.006 * q, 0)
                m.capsule(pr, n, 0.036 - 0.005 * q, 0.031 - 0.005 * q, "metal")
                pr = n
    H = P(0.02, 0.5, 0)
    Q = frame(H, R)
    jaw = 0.05 + 0.1 * abs(s.atk) + 0.02 * abs(s.s)
    m.box(Q(0, 0.05, 0), (0.17, 0.17, 0.17), "c", R=R, r=0.07)
    m.box(Q(0.05, -0.12 - jaw * 0.6, 0), (0.13, 0.05, 0.12), "c", R=R, r=0.03)
    for q in range(4):
        m.box(Q(0.17, -0.055, (q - 1.5) * 0.055), (0.012, 0.035, 0.022), "white", R=R)
        m.box(Q(0.17, -0.085 - jaw * 0.6, (q - 1.5) * 0.055), (0.012, 0.022, 0.022), "white", R=R)
    m.capsule(Q(0.16, -0.16 - jaw * 0.6, 0), Q(0.2, -0.32 - jaw * 0.5, 0), 0.09, 0.02, "white")
    m.sphere(Q(0.2, 0.05, 0), 0.036, "glow")
    for z in (-1, 1):
        m.sphere(Q(0.165, 0.1, 0.075 * z), 0.04, "white")
        m.sphere(Q(0.195, 0.1, 0.075 * z), 0.022, "eye")
        m.capsule(Q(0.18, 0.165, 0.03 * z), Q(0.17, 0.18, 0.12 * z), 0.018, None, "eye")
        m.capsule(Q(0.19, 0.0, 0.02 * z), Q(0.17, 0.03, 0.15 * z), 0.028, 0.012, "eye")
        m.sphere(Q(0.0, 0.0, 0.17 * z), 0.07, "white")
    m.cyl(Q(0, 0.18, 0), Q(-0.02, 0.56, 0), 0.185, "b", r2=0.2)
    m.torus(Q(0, 0.21, 0), 0.19, 0.03, "gold", axis=R @ V(0, 1, 0))
    m.torus(Q(-0.02, 0.55, 0), 0.195, 0.026, "gold", axis=R @ V(0, 1, 0))
    m.ellipsoid(Q(0.19, 0.36, 0), (0.02, 0.06, 0.05), "gold", R=R)
    m.capsule(Q(0.14, 0.5, 0), Q(0.12, 0.76, 0), 0.04, 0.055, "glow", k=0.02)
    m.hd, m.bk = (H, R, 0.19), (P(-0.06, 0.08, 0), R, 0.2)
    return m


def tindeer(s):
    """A wind-up reindeer. The key turns by itself."""
    m = KModel()
    x = lunge(s, 0.28)
    b = 0.05 * abs(s.s) if s.walk else 0.01 * s.s
    R = rot(pitch=0.14 * s.atk + (0.06 * s.c if s.walk else 0), roll=1.35 * s.dead)
    c = V(x, 0.66 + b - 0.4 * s.dead, 0)
    P = frame(c, R)
    m.ellipsoid(P(0, 0, 0), (0.42, 0.21, 0.2), "a", R=R)
    m.ellipsoid(P(0.24, 0.03, 0), (0.19, 0.2, 0.185), "a", R=R, k=0.04)
    m.torus(P(-0.05, 0, 0), 0.2, 0.02, "gold", axis=R @ V(1, 0, 0))
    m.box(P(-0.02, 0.16, 0), (0.16, 0.06, 0.17), "b", R=R, r=0.04)
    for z in (-1, 1):
        m.box(P(-0.02, 0.06, 0.19 * z), (0.15, 0.1, 0.02), "b", R=R, r=0.02)
        for q in range(3):
            m.sphere(P(-0.13 + 0.11 * q, -0.045, 0.2 * z), 0.026, "gold")
    for q, (a, z) in enumerate(((0.26, 1), (-0.27, 1), (0.26, -1), (-0.27, -1))):
        t = TAU * (s.t + (0.5 if q in (1, 2) else 0))
        sw, lf = (0.2 * math.cos(t), 0.12 * max(math.sin(t), 0)) if s.walk else (0, 0)
        kn = P(a + sw * 0.5, -0.32 + lf, 0.12 * z)
        ft = P(a + sw, -0.62 + lf * 1.3, 0.12 * z)
        m.capsule(P(a, -0.08, 0.11 * z), kn, 0.075, 0.045, "a")
        m.sphere(kn, 0.052, "gold")
        m.capsule(kn, ft, 0.042, 0.04, "a")
        m.capsule(ft, ft + V(0.03, 0.0, 0), 0.055, 0.05, "eye")
    H = P(0.52 + 0.1 * max(s.atk, 0), 0.4 - 0.26 * max(s.atk, 0) + 0.02 * s.s, 0)
    RH = R @ rot(pitch=0.25 + 0.7 * max(s.atk, 0))
    Q = frame(H, RH)
    m.capsule(P(0.3, 0.1, 0), H, 0.13, 0.1, "a", k=0.03)
    m.torus((P(0.3, 0.1, 0) + H) / 2, 0.13, 0.03, "b", axis=unit(H - P(0.3, 0.1, 0)))
    m.sphere((P(0.3, 0.1, 0) + H) / 2 + R @ V(0.12, -0.08, 0), 0.05, "gold")
    m.ellipsoid(Q(0, 0.02, 0), (0.15, 0.125, 0.12), "a", R=RH)
    m.capsule(Q(0.08, -0.01, 0), Q(0.24, -0.04, 0), 0.09, 0.075, "c", k=0.03)
    m.sphere(Q(0.32, -0.01, 0), 0.062, "glow")
    for z in (-1, 1):
        m.sphere(Q(0.1, 0.07, 0.095 * z), 0.032, "eye")
        m.ellipsoid(Q(-0.07, 0.08, 0.17 * z), (0.045, 0.035, 0.09), "a", R=RH)
        a, e, t = Q(-0.04, 0.11, 0.06 * z), Q(-0.12, 0.34, 0.2 * z), Q(0.0, 0.56, 0.28 * z)
        m.capsule(a, e, 0.028, 0.024, "gold")
        m.capsule(e, t, 0.024, 0.012, "gold")
        m.capsule(e, Q(-0.2, 0.5, 0.18 * z), 0.02, 0.01, "gold")
        m.capsule(a * 0.45 + e * 0.55, Q(0.08, 0.33, 0.2 * z), 0.02, 0.01, "gold")
        m.capsule(e * 0.45 + t * 0.55, Q(0.1, 0.49, 0.32 * z), 0.018, 0.009, "gold")
    m.sphere(P(-0.43, 0.09, 0), 0.075, "c")
    a = TAU * s.t                                          # the key
    k = P(-0.12, 0.24, 0)
    m.capsule(k, k + V(0, 0.14, 0), 0.022, None, "metal")
    for z in (-1, 1):
        m.torus(k + V(0.075 * z * math.cos(a), 0.2, 0.075 * z * math.sin(a)), 0.066, 0.022, "metal", axis=V(-math.sin(a), 0, math.cos(a)))
    m.hd, m.bk = (H, RH, 0.13), (P(-0.1, 0.12, 0), R, 0.2)
    return m


def bauble(s):
    """An ornament that fell off the great tree and grew legs about it."""
    m = KModel()
    x = lunge(s, 0.26)
    b = 0.05 * abs(s.s) if s.walk else 0.02 * s.s
    R = rot(roll=(0.16 * s.s if s.walk else 0.03 * s.s) + 1.5 * s.dead, pitch=0.22 * s.atk)
    c = V(x, 0.5 + b - 0.16 * s.dead, 0)
    P = frame(c, R)
    m.sphere(c, 0.3, "a")
    for y in (-0.13, 0.13):
        m.torus(P(0, y, 0), 0.274, 0.02, "gold", axis=R @ V(0, 1, 0))
    for q in range(10):
        a = (q + 0.5) * TAU / 10
        m.sphere(P(0.295 * math.cos(a), 0, 0.295 * math.sin(a)), 0.036, "glow" if q % 2 else "c")
    m.cyl(P(0, 0.27, 0), P(0, 0.36, 0), 0.085, "gold")
    m.torus(P(0, 0.42, 0), 0.055, 0.016, "gold", axis=R @ V(1, 0, 0))
    for z in (-1, 1):
        m.ellipsoid(P(0.255, 0.075, 0.1 * z), (0.05, 0.062, 0.05), "white", R=R)
        m.sphere(P(0.3, 0.07, 0.095 * z), 0.026, "eye")
        st = 0.13 * s.s * z if s.walk else 0
        f = V(x + st, 0.04 + 0.05 * max(st, 0), 0.14 * z)
        m.capsule(P(0, -0.24, 0.11 * z), f, 0.028, None, "gold")
        m.ellipsoid(f + V(0.05, 0, 0), (0.11, 0.045, 0.06), "b")
        m.capsule(P(0, 0.0, 0.28 * z), P(0.12 + 0.24 * max(s.atk, 0), 0.05 + 0.2 * max(-s.atk, 0), 0.4 * z), 0.026, None, "gold")
        m.sphere(P(0.12 + 0.24 * max(s.atk, 0), 0.05 + 0.2 * max(-s.atk, 0), 0.42 * z), 0.058, "white")
    m.capsule(P(0.29, -0.09, -0.05), P(0.29, -0.09, 0.05), 0.022 + 0.02 * max(s.atk, 0), None, "eye")
    m.hd, m.bk = (P(0, 0.14, 0), R, 0.24), (P(-0.1, 0, 0), R, 0.27)
    return m


def grimbuck(s):
    """Father Grimbuck. He kept the list of the other children, and nobody ever crossed a name off it."""
    m = KModel()
    x = lunge(s, 0.28)
    b = 0.05 * abs(s.s) if s.walk else 0.015 * s.s
    R = rot(pitch=0.16 + 0.2 * s.atk, roll=0.05 * s.s if s.walk else 0)
    c = V(x, 1.02 + b - 0.5 * s.dead, 0)
    P = frame(c, R)
    g = np.random.default_rng(5)
    m.ellipsoid(P(0, 0, 0), (0.3, 0.38, 0.34), "a", R=R)
    m.ellipsoid(P(0.02, 0.24, 0), (0.29, 0.24, 0.43), "a", R=R, k=0.05)
    for q in range(46):                                    # shaggy coat
        a, h = g.uniform(0, TAU), g.uniform(-0.3, 0.38)
        w = 0.29 + 0.07 * (h > 0.05)
        p = P(w * 0.95 * math.cos(a), h, w * 1.18 * math.sin(a))
        m.capsule(p, p + R @ V(0.07 * math.cos(a) - 0.03, -0.17, 0.07 * math.sin(a)), 0.055, 0.008, "a", k=0.015)
    for z in (-1, 1):                                      # goat legs
        t = 0.22 * s.s * z if s.walk else 0
        hip, kn, hk, ft = P(0, -0.24, 0.18 * z), P(0.18 + t * 0.4, -0.5, 0.21 * z), V(x - 0.1 + t * 0.8, 0.27 + 0.05 * max(t, 0), 0.22 * z), V(x + 0.06 + t, 0.06 + 0.1 * max(t, 0), 0.23 * z)
        m.capsule(hip, kn, 0.17, 0.12, "a", k=0.04)
        m.capsule(kn, hk, 0.11, 0.07, "a", k=0.02)
        m.capsule(hk, ft, 0.065, 0.06, "a", k=0.02)
        m.capsule(ft, ft + V(0.07, -0.02, 0), 0.085, 0.06, "eye")
        for q in range(5):
            m.capsule(kn + V(-0.06 + 0.03 * q, -0.02, 0.07 * z), kn + V(-0.1 + 0.03 * q, -0.17, 0.09 * z), 0.04, 0.008, "a", k=0.01)
    m.torus(P(0.01, -0.17, 0), 0.34, 0.055, "b", axis=R @ V(0, 1, 0))
    m.box(P(0.36, -0.17, 0), (0.03, 0.085, 0.09), "gold", R=R, r=0.02)
    for q in range(12):                                    # chain bandolier with bells
        u = q / 11
        p = P(0.31 - 0.05 * abs(u - 0.5), 0.38 - 0.52 * u, -0.3 + 0.6 * u)
        m.torus(p, 0.036, 0.014, "metal", axis=R @ (V(1, 0, 0) if q % 2 else V(0, 1, 0.4)))
        if q % 4 == 2:
            m.sphere(p + R @ V(0.05, -0.06, 0), 0.05, "gold")
    m.torus(P(0.02, 0.41, 0), 0.27, 0.09, "white", axis=R @ V(0, 1, 0))
    H = P(0.18, 0.62 + 0.015 * s.c, 0)
    RH = R @ rot(pitch=0.12 + 0.2 * max(s.atk, 0), roll=0.05 * s.s)
    Q = frame(H, RH)
    m.ellipsoid(Q(0, 0.02, 0), (0.2, 0.2, 0.185), "a", R=RH)
    m.capsule(Q(0.08, -0.03, 0), Q(0.3, -0.1, 0), 0.13, 0.095, "c", k=0.03)
    jaw = 0.05 + 0.08 * abs(s.atk) + 0.12 * s.dead
    m.capsule(Q(0.08, -0.14, 0), Q(0.26, -0.18 - jaw, 0), 0.085, 0.06, "c", k=0.02)
    m.capsule(Q(0.2, -0.17 - jaw * 0.5, 0), Q(0.4, -0.2 - jaw, 0.02), 0.05, 0.045, "b", k=0.02)
    m.capsule(Q(0.4, -0.2 - jaw, 0.02), Q(0.44, -0.44 - jaw + 0.03 * s.s, 0.05), 0.045, 0.02, "b", k=0.02)
    for q in range(5):                                     # beard
        m.capsule(Q(0.12 + 0.03 * q, -0.21 - jaw, (q - 2) * 0.045), Q(0.12 + 0.02 * q, -0.5 - jaw + 0.05 * abs(q - 2), (q - 2) * 0.05), 0.05, 0.008, "white", k=0.02)
    for z in (-1, 1):
        m.sphere(Q(0.165, 0.055, 0.1 * z), 0.045, "glow")
        m.capsule(Q(0.2, 0.09, 0.04 * z), Q(0.15, 0.15, 0.16 * z), 0.032, 0.02, "a")
        m.capsule(Q(0.3, -0.16, 0.06 * z), Q(0.32, -0.27, 0.065 * z), 0.024, 0.004, "white")
        m.ellipsoid(Q(-0.05, 0.03, 0.27 * z), (0.05, 0.05, 0.13), "a", R=RH @ rot(roll=-0.3 * z))
        pr, n = Q(0.02, 0.15, 0.1 * z), 11                 # ram-long horns that sweep back and curl up
        for q in range(n):
            u = (q + 1) / n
            a = 0.4 + 2.5 * u
            nx = Q(0.02 - 0.36 * math.sin(a * 0.9) * u ** 0.5, 0.15 + 0.62 * u + 0.04 * math.sin(a * 2), (0.1 + 0.36 * math.sin(a * 0.75) * u ** 0.6) * z)
            m.capsule(pr, nx, 0.082 * (1.08 - u), 0.082 * (1.0 - u) + 0.006, "c" if q % 2 else "eye", k=0.006)
            pr = nx
        m.torus(Q(-0.11, 0.33, 0.235 * z), 0.075, 0.018, "gold", axis=RH @ unit(V(-0.3, 1, 0.5 * z)))
    m.sphere(Q(0.42, -0.07, 0), 0.03, "eye")
    # the sack
    S = P(-0.42, 0.22 + 0.02 * s.s, -0.12)
    m.sphere(S, 0.37, "b")
    m.ellipsoid(S + V(-0.05, -0.18, 0.02), (0.36, 0.3, 0.38), "b", k=0.08)
    m.capsule(S + V(0.05, 0.26, 0.05), P(-0.02, 0.5, -0.28), 0.14, 0.07, "b", k=0.05)
    m.torus(S + V(0.04, 0.33, 0.02), 0.13, 0.03, "gold", axis=unit(V(0.3, 1, 0)))
    for q, (o, cc) in enumerate(((V(-0.12, 0.42, 0.16), "gold"), (V(0.05, 0.47, 0.2), "glow"), (V(-0.18, 0.4, -0.08), "white"))):
        RR = rot(yaw=q * 0.7, roll=0.3)
        m.box(S + o, (0.1, 0.1, 0.1), cc, R=RR, r=0.015)
        m.box(S + o, (0.105, 0.105, 0.025), "b", R=RR)
    m.box(S + V(-0.3, -0.1, 0.18), (0.08, 0.09, 0.012), "white", R=rot(yaw=-0.7), r=0.01)
    up, dw = max(-s.atk, 0), max(s.atk, 0)
    hr = P(0.3 + 0.3 * dw, -0.06 + 0.72 * up + 0.02 * dw, 0.46 - 0.24 * dw)
    hl = P(0.1, 0.42, -0.36)
    for z, h in ((1, hr), (-1, hl)):
        sh = P(0, 0.3, 0.38 * z)
        el = P(0.08, 0.06 + 0.42 * up * (z > 0), 0.52 * z)
        m.capsule(sh, el, 0.15, 0.115, "a", k=0.03)
        m.capsule(el, h, 0.115, 0.09, "a", k=0.03)
        m.torus(h - unit(h - el) * 0.08, 0.1, 0.034, "metal", axis=unit(h - el))
        for q in range(4):
            m.capsule(el, el + R @ V(-0.09 + 0.03 * q, -0.16, 0.05 * z), 0.055, 0.008, "a", k=0.01)
            f = h + R @ V(0.07, 0.04 - 0.035 * q, 0.02 * z)
            m.capsule(h, f, 0.045, 0.035, "c", k=0.01)
            m.capsule(f, f + R @ V(0.07, -0.02, 0), 0.024, 0.004, "eye")
    d = unit(R @ V(0.35 + 1.3 * dw - 0.5 * up, 1.0 - 0.7 * dw, -0.25 * dw))  # a birch switch the size of a birch
    m.capsule(hr - d * 0.35, hr + d * 0.35, 0.045, 0.05, "c")
    m.torus(hr + d * 0.33, 0.06, 0.022, "b", axis=d)
    for q in range(13):
        a = q * 2.4
        o = R @ V(0.2 * math.cos(a), 0, 0.2 * math.sin(a)) * (0.3 + 0.7 * (q / 12))
        e = hr + d * (0.95 + 0.08 * math.sin(q * 3)) + o
        m.capsule(hr + d * 0.32, e, 0.026, 0.01, "c")
        m.sphere(e, 0.018, "white")
    for q in range(5):                                     # chain dragging from the wrist
        p = hr + V(0.02 * math.sin(TAU * s.t + q), -0.12 - 0.075 * q, 0.04)
        m.torus(p, 0.042, 0.016, "metal", axis=V(1, 0, 0) if q % 2 else V(0, 0, 1))
    m.hd, m.bk = (H, RH, 0.2), (P(-0.06, 0.05, 0), R, 0.3)
    return m


NEW = {
    "snowling": sp(snowling, (240, (0.58, 0.99), 0.03), (285, (0.16, 0.46), 0.06), (22, (0.34, 0.74), 0.18), glow=55, k=1.0),
    "gingerling": sp(gingerling, (58, (0.3, 0.72), 0.1), (145, (0.36, 0.78), 0.15), (22, (0.4, 0.78), 0.18), glow=230, k=1.05),
    "giftmimic": sp(giftmimic, (150, (0.26, 0.68), 0.12), (85, (0.5, 0.95), 0.14), (10, (0.36, 0.76), 0.18), glow=90, k=1.05),
    "nutcracker": sp(nutcracker, (22, (0.3, 0.68), 0.18), (265, (0.2, 0.54), 0.13), (60, (0.6, 0.95), 0.06), glow=20, k=1.15, metal=240, mlight=(0.36, 0.98)),
    "tindeer": sp(tindeer, (45, (0.28, 0.72), 0.09), (22, (0.32, 0.7), 0.18), (80, (0.6, 0.97), 0.04), glow=22, k=1.1, metal=85, mlight=(0.34, 0.96)),
    "bauble": sp(bauble, (330, (0.34, 0.8), 0.17), (285, (0.22, 0.54), 0.12), (200, (0.5, 0.95), 0.12), glow=85, k=1.0),
    "grimbuck": sp(grimbuck, (285, (0.1, 0.42), 0.035), (22, (0.24, 0.62), 0.17), (45, (0.2, 0.52), 0.05), glow=85, k=1.5, metal=260, mlight=(0.24, 0.84)),
}
M.SPECIES.update(NEW)
NEW_HU = {
    "coalimp": dict(style="slash", outfit="coat", c1=(290, (0.12, 0.38), 0.04), c2=(25, (0.32, 0.68), 0.17), glow=50, metal=260, mlight=(0.2, 0.7), hat="hood", mask="c1", trim="c2", sleeve="c2", skirt="c1", weapon="hammer", back="ragged", strap="leather"),
}
NEW_NPC = {
    "postmaster": dict(style="none", outfit="coat", c1=(22, (0.3, 0.7), 0.18), c2=(85, (0.62, 0.98), 0.05), glow=90, hat="hood", trim="c2", skirt="c1", strap="leather", sex="m", bare=True, hair=(270, (0.6, 0.98), 0.01)),
    "toymaker": dict(style="none", outfit="coat", c1=(150, (0.24, 0.6), 0.12), c2=(22, (0.36, 0.76), 0.17), glow=90, hat="cap", trim="c2", skirt="c1", strap="leather", sex="f", fhair="long", bare=True, hair=(35, (0.34, 0.74), 0.14)),
}
M.HUMANOID.update(NEW_HU)
M.NPCS.update(NEW_NPC)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*NEW, *NEW_HU, *NEW_NPC])
