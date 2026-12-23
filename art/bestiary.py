"""Second book of monsters: coast, caverns, clockwork, jungle and dream. Registers into monsters.SPECIES,
HUMANOID and NPCS; run `python bestiary.py [names]` or `python bestiary.py preview out.png sp:crab:idle:0:2 ...`."""
import sys

import monsters as M
from monsters import *

I3 = np.eye(3)


def frame(c, R):
    return lambda *o: c + R @ V(*o)


def lunge(s, a=0.18, h=0.07):
    return a * max(s.atk, 0) + 0.4 * a * min(s.atk, 0) - h * s.hurt


def crab(s):
    m = KModel()
    c = V(lunge(s, 0.12), 0.24 + 0.02 * s.s - 0.1 * s.dead, 0)
    R = rot(roll=(0.07 * s.s if s.walk else 0) + 2.7 * s.dead * 0.5, pitch=0.12 * s.atk)
    P = frame(c, R)
    m.ellipsoid(P(-0.04, 0.02, 0), (0.25, 0.15, 0.31), "a", R=R)
    m.ellipsoid(P(-0.03, -0.05, 0), (0.24, 0.1, 0.29), "b", R=R)
    m.torus(P(-0.03, -0.01, 0), 0.27, 0.03, "b", axis=R @ V(0, 1, 0))
    for a, d, r in ((0.4, 0.15, 0.045), (2.0, 0.18, 0.05), (3.4, 0.14, 0.055), (4.9, 0.17, 0.045), (0, 0, 0.055)):
        m.ellipsoid(P(-0.06 + d * math.cos(a), 0.155 - d * 0.22, d * math.sin(a) * 1.2), (r, r * 0.7, r), "glow", R=R)
    for z in (-1, 1):
        m.capsule(P(0.14, 0.1, 0.09 * z), P(0.2, 0.27 + 0.02 * s.c, 0.1 * z), 0.02, None, "a")
        m.sphere(P(0.205, 0.3 + 0.02 * s.c, 0.1 * z), 0.05, "white")
        m.sphere(P(0.245, 0.305 + 0.02 * s.c, 0.1 * z), 0.03, "eye")
        up = 0.22 * max(-s.atk, 0)
        e = P(0.3 + 0.12 * max(s.atk, 0), 0.05 + up, (0.4 - 0.14 * max(s.atk, 0)) * z)
        m.capsule(P(0.12, 0.02, 0.24 * z), e, 0.05, 0.055, "a")
        op = 0.055 * (1 - s.atk)
        k = 1.25 if z > 0 else 0.9
        m.ellipsoid(e + V(0.08, 0.02, 0), (0.13 * k, 0.085 * k, 0.09 * k), "a")
        m.capsule(e + V(0.1, 0.05 + op, 0.0), e + V(0.1 + 0.2 * k, 0.03 + op * 0.8, -0.04 * z), 0.05 * k, 0.012, "a")
        m.capsule(e + V(0.1, -0.03, 0.0), e + V(0.08 + 0.18 * k, -0.02 - op * 0.3, -0.03 * z), 0.04 * k, 0.01, "b")
        for q in range(3):
            u = TAU * (s.t + q / 3 + (0.5 if z > 0 else 0))
            st, lf = (0.08 * math.sin(u), 0.08 * max(0, math.cos(u))) if s.walk else (0, 0)
            hip = P(0.06 - 0.13 * q, -0.03, 0.22 * z)
            kn = hip + V(-0.02 * q, 0.1 + lf, 0.17 * z)
            m.capsule(hip, kn, 0.036, 0.03, "a")
            m.capsule(kn, V(hip[0] + st - 0.03 * q, 0.02 + lf, (abs(hip[2]) + 0.29) * z), 0.032, 0.008, "b")
    m.hd, m.bk = (P(0.05, 0.12, 0), R, 0.17), (P(-0.12, 0.08, 0), R, 0.24)
    return m


def snail(s):
    m = KModel()
    st = 0.05 * s.s if s.walk else 0.01 * s.s
    x = lunge(s, 0.12)
    dn = 1 - 0.55 * s.dead
    P = lambda *o: V(x, 0, 0) + V(*o)
    m.ellipsoid(P(-0.02, 0.08, 0), (0.4 + st, 0.085, 0.17), "b")
    m.capsule(P(0.22 + st, 0.11, 0), P(0.36 + st + 0.08 * max(s.atk, 0), 0.34 * dn, 0), 0.12, 0.1, "b", k=0.06)
    h = P(0.38 + st + 0.08 * max(s.atk, 0), 0.38 * dn, 0)
    m.ellipsoid(h, (0.125, 0.11, 0.125), "b", k=0.03)
    for z in (-1, 1):
        e = h + V(0.06, (0.24 + 0.02 * s.c) * dn, 0.1 * z)
        m.capsule(h + V(0.02, 0.07, 0.05 * z), e, 0.022, 0.018, "b")
        m.sphere(e, 0.045, "white")
        m.sphere(e + V(0.035, 0.003, 0), 0.027, "eye")
        m.ellipsoid(h + V(0.1, -0.03, 0.055 * z), (0.02, 0.012, 0.03), "c")
    c = P(-0.1, 0.36 + 0.015 * s.s, 0)
    R = rot(roll=0.06 * s.s if s.walk else 0)
    m.torus(c, 0.17, 0.125, "a", axis=R @ V(0, 0.15, 1))
    for z in (-1, 1):                                    # spiral on each side
        for q in range(9):
            a, r = q * 0.75, 0.2 - q * 0.02
            m.sphere(c + R @ V(r * math.cos(a), r * math.sin(a), (0.09 + 0.008 * q) * z), 0.055 - q * 0.0025, "metal" if q % 2 else "a")
        m.sphere(c + R @ V(0, 0, 0.165 * z), 0.05, "glow")
    for q in range(3):
        a = 1.1 + q * 0.75
        m.capsule(c + V(0.27 * math.cos(a), 0.27 * math.sin(a), 0), c + V(0.37 * math.cos(a), 0.37 * math.sin(a), 0), 0.045, 0.01, "metal")
    m.hd, m.bk = (h, I3, 0.13), (c, R, 0.27)
    return m


def ray(s):
    m = KModel()
    c = V(lunge(s, 0.22), 0.5 + 0.05 * s.s - 0.4 * s.dead, 0)
    R = rot(pitch=-0.1 - 0.3 * max(s.atk, 0) + 0.2 * min(s.atk, 0))
    P = frame(c, R)
    fl = [0.24 * math.sin(TAU * s.t - 0.9 * q) * (1 - s.dead) for q in range(5)]
    m.ellipsoid(P(0.02, 0, 0), (0.3, 0.09, 0.17), "a", R=R)
    m.ellipsoid(P(0.03, -0.035, 0), (0.27, 0.07, 0.16), "b", R=R)
    for z in (-1, 1):
        y = 0
        for q in range(5):
            y += fl[q] * 0.35
            zz = 0.12 + 0.085 * q
            m.ellipsoid(P(0.02 - 0.035 * q, y, zz * z), (0.25 - 0.043 * q, 0.042 - 0.005 * q, 0.075), "a", k=0.05, R=R)
            m.ellipsoid(P(0.02 - 0.035 * q, y - 0.02, zz * z), (0.23 - 0.043 * q, 0.032 - 0.004 * q, 0.07), "b", k=0.03, R=R)
        m.sphere(P(0.1, 0.05 + fl[0] * 0.35, 0.18 * z), 0.03, "glow")
        m.sphere(P(-0.02, 0.05 + fl[0] * 0.35, 0.24 * z), 0.026, "glow")
        m.capsule(P(0.24, 0, 0.08 * z), P(0.4, -0.02, 0.11 * z), 0.035, 0.012, "a", k=0.02)
        m.ellipsoid(P(0.24, 0.06, 0.09 * z), (0.035, 0.04, 0.03), "eye", R=R)
        m.sphere(P(0.262, 0.08, 0.1 * z), 0.013, "white")
    p = P(-0.25, 0, 0)
    for q in range(6):
        n = P(-0.25 - 0.11 * (q + 1), 0.02 * q + 0.05 * math.sin(TAU * s.t - q * 0.7), 0.05 * math.sin(TAU * s.t - q * 0.8))
        m.capsule(p, n, 0.034 - 0.004 * q, 0.03 - 0.004 * q, "a")
        p = n
    m.capsule(p, p + V(-0.12, 0.05, 0), 0.03, 0.004, "glow")
    m.hd, m.bk = (P(0.12, 0.05, 0), R, 0.14), (P(-0.08, 0.04, 0), R, 0.2)
    return m


def serpent(s):
    """Sea serpent rising out of the ground in three arches."""
    m = KModel()
    x = lunge(s, 0.24)
    up = 1 - 0.55 * s.dead
    pts = []
    for q in range(30):
        t = q / 29
        if t < 0.36:
            f = t / 0.36
            pts.append((V(0.14 + x * (1 - f) + 0.2 * math.sin(f * 2.6), (1.02 - 0.98 * f) * up + 0.05 * s.s * (1 - f), 0.07 * math.sin(TAU * s.t + f * 5)), 0.135 + 0.035 * f))
        else:
            f = (t - 0.36) / 0.64
            pts.append((V(0.14 - 0.06 - f * 1.0, (abs(math.sin(f * math.pi * 2)) * (0.4 - 0.22 * f)) * up + 0.02, 0.2 * math.sin(f * 7 + TAU * s.t) * f), 0.165 - 0.12 * f))
    for i, (p, r) in enumerate(pts):
        m.sphere(p, r, "a", k=0.05)
        if i < 11:
            m.sphere(p + V(0.055, -0.02, 0), r * 0.82, "b", k=0.02)
        if i % 2 == 0:
            m.capsule(p + V(-0.03 if i < 11 else 0, r * 0.7, 0), p + V(-r * 1.25 if i < 11 else -0.05, r * (0.9 if i < 11 else 1.9), 0), 0.05, 0.008, "c")
    H = pts[0][0] + V(0.12, 0.05, 0)
    R = rot(pitch=-0.15 * s.atk - 0.3 * s.dead)
    jaw = 0.12 + 0.35 * max(s.atk, 0)
    Q = frame(H, R)
    m.ellipsoid(Q(0, 0.03, 0), (0.2, 0.14, 0.16), "a", k=0.05, R=R)
    m.capsule(Q(0.1, 0.03, 0), Q(0.36, 0.04 + 0.1 * jaw, 0), 0.105, 0.07, "a", k=0.04)
    m.capsule(Q(0.06, -0.08, 0), Q(0.3, -0.1 - 0.3 * jaw, 0), 0.075, 0.05, "b", k=0.02)
    for z in (-1, 1):
        m.ellipsoid(Q(0.12, 0.1, 0.105 * z), (0.045, 0.04, 0.03), "glow", R=R)
        for q in range(3):
            m.capsule(Q(0.17 + 0.07 * q, 0.0, 0.07 * z), Q(0.18 + 0.07 * q, -0.07, 0.07 * z), 0.018, 0.003, "white")
        m.capsule(Q(-0.05, 0.12, 0.09 * z), Q(-0.32, 0.32, 0.2 * z), 0.05, 0.008, "gold")
        for q in range(4):
            a = -0.7 + q * 0.5
            m.capsule(Q(-0.05, 0.0, 0.13 * z), Q(-0.16 - 0.06 * math.cos(a), 0.26 * math.sin(a), 0.36 * z), 0.028, 0.012, "c", k=0.03)
        m.capsule(Q(0.3, 0.02, 0.05 * z), Q(0.42, -0.12 + 0.04 * s.s, 0.2 * z), 0.014, 0.006, "glow")
    m.hd, m.bk = (Q(-0.02, 0.12, 0), R, 0.17), (pts[7][0], I3, 0.2)
    return m


def raptor(s):
    m = KModel()
    x = lunge(s, 0.22)
    by = 0.55 + (0.045 * abs(s.s) if s.walk else 0.012 * s.s) - 0.32 * s.dead
    R = rot(pitch=-0.08 - 0.22 * s.atk * 0.6, roll=1.3 * s.dead)
    c = V(x, by, 0)
    P = frame(c, R)
    m.ellipsoid(P(0, 0, 0), (0.24, 0.16, 0.14), "a", R=R)
    m.ellipsoid(P(0.05, -0.05, 0), (0.19, 0.12, 0.12), "b", k=0.03, R=R)
    H = P(0.32 + 0.05 * max(s.atk, 0), 0.32, 0)
    m.capsule(P(0.15, 0.05, 0), H, 0.095, 0.075, "a", k=0.05)
    m.ellipsoid(H, (0.12, 0.1, 0.095), "a", k=0.03, R=R)
    j = 0.3 * max(s.atk, 0)
    m.capsule(H + R @ V(0.06, 0.0, 0), H + R @ V(0.27, -0.02 + 0.1 * j, 0), 0.065, 0.028, "metal")
    m.capsule(H + R @ V(0.05, -0.05, 0), H + R @ V(0.22, -0.075 - 0.25 * j, 0), 0.04, 0.02, "b")
    for z in (-1, 1):
        m.ellipsoid(H + R @ V(0.06, 0.035, 0.075 * z), (0.03, 0.034, 0.025), "glow", R=R)
        m.sphere(H + R @ V(0.078, 0.035, 0.092 * z), 0.013, "eye")
        for ph in (0,):
            u = TAU * (s.t + (0.5 if z > 0 else 0))
            st, lf = (0.2 * math.sin(u), 0.14 * max(0, math.cos(u))) if s.walk else (0.02, 0)
            hip = P(-0.03, -0.05, 0.11 * z)
            ft = V(x - 0.02 + st, 0.04 + lf, 0.13 * z) if not s.dead else P(0.1, -0.4, 0.14 * z)
            kn, f2 = ik(hip, ft + V(-0.05, 0.12, 0), 0.22, 0.24, pole=(1, 0.1, 0))
            m.capsule(hip, kn, 0.09, 0.055, "a", k=0.03)
            m.capsule(kn, f2, 0.045, 0.032, "metal")
            m.capsule(f2, ft, 0.032, 0.028, "metal")
            for q in (-1, 0, 1):
                m.capsule(ft, ft + V(0.12, -0.025, 0.045 * q), 0.026, 0.008, "metal")
        a = P(0.17, -0.04, 0.12 * z)
        b = P(0.28 + 0.1 * max(s.atk, 0), -0.1 + 0.05 * s.atk, 0.15 * z)
        m.capsule(P(0.1, 0.02, 0.12 * z), b, 0.035, 0.025, "a")
        for q in range(3):
            m.capsule(P(0.02 - 0.07 * q, 0.02, 0.13 * z), P(-0.12 - 0.09 * q, -0.02 + 0.03 * q, (0.2 - 0.01 * q) * z), 0.04, 0.01, "c")
    for q in range(4):
        m.capsule(H + R @ V(-0.02 - 0.03 * q, 0.08, 0), H + R @ V(-0.12 - 0.08 * q, 0.24 - 0.05 * q, 0), 0.035, 0.008, "c")
    p, w = P(-0.18, 0.03, 0), 0.08 * s.s
    for q in range(4):
        n = P(-0.18 - 0.14 * (q + 1), 0.03 + 0.045 * (q + 1), w * (q + 1) / 2)
        m.capsule(p, n, 0.09 - 0.018 * q, 0.075 - 0.018 * q, "a", k=0.02)
        p = n
    for q in (-1, 0, 1):
        m.capsule(p, p + V(-0.2, 0.06, 0.09 * q), 0.035, 0.008, "c")
    m.hd, m.bk = (H + R @ V(-0.02, 0.04, 0), R, 0.12), (P(-0.06, 0.06, 0), R, 0.18)
    return m


def book(s):
    m = KModel()
    c = V(lunge(s, 0.24), 0.56 + 0.05 * s.s - 0.44 * s.dead, 0)
    op = 0.62 + 0.18 * s.c - 0.45 * max(s.atk, 0) + (0.5 * s.dead)
    R = rot(pitch=0.65 - 0.65 * s.dead + 0.2 * s.atk)
    P = frame(c, R)
    for z in (-1, 1):
        S = R @ rot(roll=-op * z)
        Q = lambda *o: c + S @ V(*o)
        m.box(Q(0, -0.03, 0.19 * z), (0.25, 0.018, 0.19), "a", R=S, r=0.012)
        m.box(Q(0, 0.012, 0.175 * z), (0.225, 0.032, 0.165), "white", R=S, r=0.01)
        for q in range(4):
            m.box(Q(-0.13 + 0.085 * q, 0.047, 0.17 * z), (0.012, 0.004, 0.11), "b", R=S)
        for q in (-1, 1):
            m.box(Q(0.22 * q, -0.028, 0.35 * z), (0.045, 0.026, 0.04), "gold", R=S, r=0.01)
        m.ellipsoid(Q(0.05, 0.05, 0.12 * z), (0.05, 0.03, 0.04), "glow", R=S)
        m.sphere(Q(0.065, 0.075, 0.115 * z), 0.018, "eye")
        for q in range(3):
            m.capsule(Q(-0.2 + 0.0 * q, 0.03, (0.06 + 0.1 * q) * z), Q(-0.24, 0.12, (0.05 + 0.1 * q) * z), 0.022, 0.003, "white")
            m.capsule(Q(0.2, 0.03, (0.06 + 0.1 * q) * z), Q(0.25, 0.12, (0.05 + 0.1 * q) * z), 0.022, 0.003, "white")
    m.capsule(P(-0.25, -0.04, 0), P(0.25, -0.04, 0), 0.032, None, "a")
    m.capsule(P(0.24, -0.02, 0), P(0.4, -0.16 + 0.04 * s.s, 0.03), 0.02, 0.012, "c")
    for q in range(3):
        a = TAU * (s.t + q / 3)
        m.box(c + V(0.38 * math.cos(a), 0.26 + 0.05 * math.sin(a * 2), 0.38 * math.sin(a)), (0.028, 0.028, 0.008), "glow", R=rot(yaw=a))
    m.hd, m.bk = (P(0, 0.12, 0), R, 0.14), (P(-0.1, -0.04, 0), R, 0.2)
    return m


def spinner(s, big=False):
    """A clockwork top: gear rings about a ticking face."""
    m = KModel()
    hv = 0.5 + 0.03 * s.s - 0.3 * s.dead + (0.12 if big else 0)
    c = V(lunge(s, 0.26), hv, 0)
    R = rot(roll=0.12 * s.s + 0.8 * s.dead, pitch=0.12 * s.c - 0.2 * max(s.atk, 0))
    P = frame(c, R)
    a0 = TAU * s.t / 8 * (1 if not s.anim == "attack" else 2)
    m.cyl(P(0, 0.02, 0), P(0, -0.4, 0), 0.13, "metal", r2=0.01, k=0.02)
    m.ellipsoid(P(0, 0.02, 0), (0.23, 0.2, 0.23), "a", R=R)
    m.torus(P(0, -0.02, 0), 0.31, 0.04, "gold", axis=R @ V(0, 1, 0))
    for q in range(8):
        a = a0 + q * TAU / 8
        m.box(P(0.37 * math.cos(a), -0.02, 0.37 * math.sin(a)), (0.05, 0.04, 0.045), "gold", R=R @ rot(yaw=-a), r=0.01)
    for q in range(4):
        a = -a0 + q * TAU / 4
        m.capsule(P(0.19 * math.cos(a), -0.02, 0.19 * math.sin(a)), P(0.3 * math.cos(a), -0.02, 0.3 * math.sin(a)), 0.024, None, "b")
    m.cyl(P(0.13, 0.05, 0), P(0.235, 0.07, 0), 0.14, "gold")
    m.cyl(P(0.2, 0.065, 0), P(0.25, 0.073, 0), 0.115, "white")
    f = V(0.262, 0.075, 0)
    for l, a in ((0.09, a0 * 8), (0.06, a0 * 2 + 1)):
        m.capsule(c + R @ f, c + R @ (f + V(0, l * math.cos(a), l * math.sin(a))), 0.014, 0.01, "eye")
    m.cyl(P(0, 0.2, 0), P(0, 0.32, 0), 0.03, "metal")
    for z in (-1, 1):
        m.torus(P(0, 0.37, 0.06 * z), 0.05, 0.02, "gold", axis=R @ V(1, 0, 0))
    if big:
        for q, (r, t, w, col) in enumerate(((0.56, 0.35, 1, "gold"), (0.72, -0.5, -0.7, "metal"), (0.86, 0.18, 0.5, "gold"))):
            ax = R @ rot(pitch=t, roll=-t * 0.7) @ V(0, 1, 0)
            m.torus(c, r, 0.022, col, axis=ax)
            a = a0 * 8 * w / max(abs(w), 0.5) + q * 2
            u = np.cross(ax, V(1, 0, 0.01)); u = u / np.linalg.norm(u); v = np.cross(ax, u)
            m.sphere(c + r * (math.cos(a) * u + math.sin(a) * v), (0.11, 0.085, 0.13)[q], ("glow", "c", "a")[q])
            m.sphere(c - r * (math.cos(a) * u + math.sin(a) * v), 0.05, ("a", "glow", "c")[q])
    m.hd, m.bk = (P(0, 0.2, 0), R, 0.17), (P(-0.1, 0, 0), R, 0.2)
    return m


def orrery(s):
    return spinner(s, True)


def owl(s):
    m = KModel()
    fly = s.walk
    c = V(lunge(s, 0.2), 0.32 + (0.12 + 0.04 * s.c if fly else 0.01 * s.s) - 0.12 * s.dead, 0)
    R = rot(pitch=0.05 - 0.35 * max(s.atk, 0), roll=1.4 * s.dead)
    P = frame(c, R)
    m.ellipsoid(P(-0.02, 0, 0), (0.2, 0.25, 0.2), "a", R=R)
    m.ellipsoid(P(0.06, -0.03, 0), (0.15, 0.19, 0.15), "b", k=0.02, R=R)
    for r_ in range(3):
        for q in range(-1, 2):
            m.ellipsoid(P(0.19 - 0.02 * abs(q), 0.05 - 0.08 * r_, 0.06 * q), (0.025, 0.035, 0.03), "c", R=R)
    T = R @ rot(yaw=0.25 * s.s if s.idle else 0)
    h = P(0.01, 0.3, 0)
    m.ellipsoid(h, (0.2, 0.17, 0.21), "a", k=0.04, R=T)
    for z in (-1, 1):
        m.cyl(h + T @ V(0.1, 0.01, 0.09 * z), h + T @ V(0.19, 0.01, 0.1 * z), 0.095, "gold")
        m.cyl(h + T @ V(0.15, 0.01, 0.095 * z), h + T @ V(0.2, 0.01, 0.105 * z), 0.072, "glow")
        m.sphere(h + T @ V(0.19, 0.01, 0.1 * z), 0.036, "eye")
        m.capsule(h + T @ V(0.02, 0.12, 0.12 * z), h + T @ V(-0.03, 0.27, 0.19 * z), 0.05, 0.008, "a", k=0.02)
        fl = (0.75 * s.s if fly else -0.1 + (1.0 if s.atk < -0.7 else 0)) * (1 - s.dead)
        S = R @ rot(roll=-fl * z)
        sh = P(-0.02, 0.12, 0.17 * z)
        L = 0.17 if fly or s.atk < -0.7 else 0.08
        for q in range(4):
            m.ellipsoid(sh + S @ V(-0.04 - 0.05 * q, -0.06 - 0.045 * q if L < 0.1 else -0.02 * q, (0.06 + L * (0.5 + 0.45 * q)) * z), (0.1, 0.05 if L > 0.1 else 0.13, 0.09 if L > 0.1 else 0.045), "metal" if q % 2 else "a", R=S)
        m.capsule(P(0.03, -0.22, 0.08 * z), V(c[0] + 0.05, max(0.03, c[1] - 0.29), 0.09 * z), 0.035, 0.03, "gold")
        for q in (-1, 0, 1):
            b = V(c[0] + 0.05, max(0.03, c[1] - 0.29), 0.09 * z)
            m.capsule(b, b + V(0.08, -0.01, 0.035 * q), 0.022, 0.008, "gold")
    m.capsule(h + T @ V(0.17, -0.03, 0), h + T @ V(0.25, -0.1, 0), 0.04, 0.008, "gold")
    m.capsule(P(-0.16, -0.14, 0), P(-0.32, -0.24, 0), 0.07, 0.03, "metal")
    m.torus(P(-0.24, 0.02, 0), 0.055, 0.018, "gold", axis=R @ V(1, 0, 0))
    m.hd, m.bk = (h, T, 0.19), (P(-0.12, 0.02, 0), R, 0.2)
    return m


def ape(s, kind="ape"):
    m = KModel()
    x = lunge(s, 0.14)
    y = 0.03 * abs(s.s) if s.walk else 0.012 * s.s
    R = rot(pitch=0.02 - 0.24 * s.atk, yaw=0.12 * s.s if s.walk else 0, roll=1.2 * s.dead)
    c = V(x, 0.46 + y - 0.22 * s.dead, 0)
    P = frame(c, R)
    m.ellipsoid(P(-0.1, -0.06, 0), (0.22, 0.21, 0.21), "a", R=R)
    m.ellipsoid(P(0.06, 0.13, 0), (0.24, 0.23, 0.29), "a", k=0.08, R=R)
    m.ellipsoid(P(0.19, 0.1, 0), (0.13, 0.17, 0.2), "b", k=0.03, R=R)
    hd = P(0.22, 0.43, 0)
    m.ellipsoid(hd, (0.16, 0.16, 0.155), "a", k=0.03, R=R)
    m.ellipsoid(hd + R @ V(0.08, -0.03, 0), (0.1, 0.1, 0.11), "b", k=0.01, R=R)
    m.ellipsoid(hd + R @ V(0.12, -0.075, 0), (0.09, 0.055 + 0.02 * max(s.atk, 0), 0.085), "b", R=R)
    m.box(hd + R @ V(0.1, 0.06, 0), (0.06, 0.025, 0.12), "a", R=R, r=0.02)
    for z in (-1, 1):
        m.ellipsoid(hd + R @ V(0.155, 0.02, 0.05 * z), (0.022, 0.024, 0.028), "glow", R=R)
        m.capsule(hd + R @ V(0.18, -0.09, 0.045 * z), hd + R @ V(0.2, -0.03, 0.05 * z), 0.02, 0.005, "white")
        m.sphere(hd + R @ V(-0.02, 0.0, 0.16 * z), 0.05, "b")
        u = TAU * (s.t + (0.5 if z > 0 else 0))
        st, lf = (0.11 * math.sin(u), 0.09 * max(0, math.cos(u))) if s.walk else (0, 0)
        ft = V(x - 0.13 + st, 0.05 + lf, 0.17 * z)
        m.capsule(P(-0.13, -0.12, 0.13 * z), ft + V(-0.02, 0.08, 0), 0.11, 0.075, "a", k=0.03)
        m.ellipsoid(ft + V(0.05, -0.01, 0), (0.12, 0.05, 0.07), "b")
        lift, hit = max(-s.atk, 0), max(s.atk, 0)
        sh = P(0.06, 0.24, 0.28 * z)
        hn = V(x + 0.26 - (st if s.walk else 0) + 0.12 * hit - 0.1 * lift, 0.08 + (0.09 * max(0, -math.cos(u)) if s.walk else 0) + 0.95 * lift + 0.06 * hit, (0.36 - 0.12 * hit) * z)
        if s.dead:
            hn = P(0.2, -0.2, 0.4 * z)
        el, h2 = ik(sh, hn, 0.3, 0.32, pole=(-0.3, 0.1, z))
        m.capsule(sh, el, 0.115, 0.09, "a", k=0.04)
        m.capsule(el, h2, 0.1, 0.095, "a", k=0.02)
        m.ellipsoid(h2, (0.1, 0.085, 0.09), "b", k=0.01)
        m.torus((el + h2) / 2, 0.105, 0.022, "gold", axis=h2 - el)
        if kind == "cap":
            m.ellipsoid(sh + R @ V(-0.02, 0.12, 0.02 * z), (0.15, 0.07, 0.14), "c", R=R)
            m.sphere(sh + R @ V(0.02, 0.18, 0.05 * z), 0.04, "glow")
    if kind == "cap":
        m.ellipsoid(hd + R @ V(-0.05, 0.16, 0), (0.29, 0.05, 0.29), "white", R=R)
        m.ellipsoid(hd + R @ V(-0.06, 0.19, 0), (0.32, 0.17, 0.32), "c", R=R)
        for a, d in ((0.2, 0.23), (1.5, 0.22), (2.8, 0.24), (4.0, 0.2), (5.2, 0.23), (0, 0)):
            m.ellipsoid(hd + R @ V(-0.05 + d * math.cos(a), 0.35 - d * 0.42, d * math.sin(a)), (0.06, 0.04, 0.06), "glow", R=R)
    if kind == "root":
        for q in range(7):
            a = q * 0.9 + 0.3
            b = P(-0.14 + 0.08 * math.cos(a), 0.3, 0.22 * math.sin(a))
            t = b + R @ V(-0.1 + 0.12 * math.cos(a), 0.28 + 0.07 * (q % 3), 0.18 * math.sin(a))
            m.capsule(b, t, 0.045, 0.018, "metal")
            m.ellipsoid(t, (0.15, 0.1, 0.15), "c", k=0.04)
            m.sphere(t + V(0.05, 0.08, 0.04), 0.035, "glow")
        for z in (-1, 1):
            m.capsule(hd + R @ V(0, 0.1, 0.08 * z), hd + R @ V(-0.02, 0.3, 0.22 * z), 0.045, 0.03, "metal")
            m.capsule(hd + R @ V(-0.02, 0.3, 0.22 * z), hd + R @ V(0.1, 0.44, 0.24 * z), 0.03, 0.006, "metal")
        m.box(hd + R @ V(0.17, 0.0, 0), (0.03, 0.12, 0.1), "gold", R=R, r=0.02)
        for z in (-1, 1):
            m.ellipsoid(hd + R @ V(0.21, 0.02, 0.045 * z), (0.016, 0.022, 0.028), "glow", R=R)
    m.hd, m.bk = (hd, R, 0.16), (P(-0.04, 0.2, 0), R, 0.27)
    return m


def capbrute(s):
    return ape(s, "cap")


def rootfather(s):
    return ape(s, "root")


def flytrap(s):
    m = KModel()
    x = lunge(s, 0.3)
    for q in range(6):
        a = q * TAU / 6 + 0.3
        t = V(0.36 * math.cos(a), 0.05 + 0.02 * math.sin(TAU * s.t + q), 0.36 * math.sin(a))
        m.capsule(V(0, 0.08, 0), t, 0.07, 0.02, "a", k=0.03)
        m.ellipsoid(t * 0.7 + V(0, 0.03, 0), (0.12, 0.022, 0.12), "c")
    dn = 1 - 0.75 * s.dead
    p = V(0, 0.06, 0)
    for q in range(5):
        f = (q + 1) / 5
        n = V((-0.16 * math.sin(f * 3) + f * x) + 0.02 * s.s * f, 0.06 + 0.5 * f * dn, 0.05 * math.sin(TAU * s.t + f * 3) * f)
        m.capsule(p, n, 0.075 - 0.03 * f, 0.07 - 0.03 * f, "a", k=0.02)
        p = n
    H = p + V(0.05, 0.03, 0)
    op = 0.5 + 0.06 * s.s - 0.42 * max(s.atk, 0) + 0.3 * max(-s.atk, 0)
    for sg in (1, -1):
        S = rot(pitch=op * sg * (1 if sg > 0 else 0.8))
        Q = lambda *o: H + S @ V(*o)
        m.ellipsoid(Q(0.2, 0.05 * sg, 0), (0.25, 0.07, 0.2), "a", R=S)
        m.ellipsoid(Q(0.2, 0.018 * sg, 0), (0.22, 0.055, 0.17), "b", R=S)
        for q in range(7):
            a = -1.35 + q * 0.45
            b = V(0.2 + 0.24 * math.cos(a), 0.03 * sg, 0.19 * math.sin(a))
            m.capsule(Q(*b), Q(b[0] + 0.05 * math.cos(a), -0.1 * sg, b[2] + 0.02 * math.sin(a)), 0.022, 0.003, "white")
        if sg > 0:
            for z in (-1, 1):
                m.sphere(Q(0.14, 0.11, 0.11 * z), 0.05, "glow")
                m.sphere(Q(0.175, 0.125, 0.12 * z), 0.024, "eye")
    m.sphere(H + V(0.1, 0, 0), 0.05, "glow")
    for z in (-1, 1):
        a = V(0, 0.3 * dn, 0)
        b = a + V(0.16 + 0.12 * max(s.atk, 0), 0.12 + 0.03 * s.c, 0.26 * z)
        m.capsule(a, b, 0.028, 0.02, "a")
        m.ellipsoid(b, (0.11, 0.03, 0.07), "c", R=rot(roll=0.3 * z))
    m.hd, m.bk = (H + V(0.02, 0.1, 0), I3, 0.15), (V(0, 0.2, 0), I3, 0.16)
    return m


def moth(s, queen=False):
    m = KModel()
    c = V(lunge(s, 0.2), 0.6 + 0.06 * s.s - 0.5 * s.dead, 0)
    R = rot(pitch=0.45 - 0.5 * max(s.atk, 0) - 0.45 * s.dead)
    P = frame(c, R)
    m.ellipsoid(P(0.05, 0.03, 0), (0.14, 0.12, 0.12), "white", R=R)
    m.ellipsoid(P(-0.18, -0.03, 0), (0.2, 0.09, 0.09), "a", k=0.02, R=R)
    for q in range(3):
        m.torus(P(-0.12 - 0.08 * q, -0.02 - 0.012 * q, 0), 0.085 - 0.012 * q, 0.018, "b", axis=R @ V(1, 0.12, 0))
    h = P(0.2, 0.08, 0)
    m.sphere(h, 0.1, "a", k=0.02)
    fl = (0.55 * s.c + 0.15) * (1 - s.dead)
    for z in (-1, 1):
        m.ellipsoid(h + R @ V(0.05, 0.02, 0.065 * z), (0.05, 0.06, 0.045), "glow", R=R)
        p = h + R @ V(0.04, 0.08, 0.03 * z)
        for q in range(4):
            n = p + R @ V(0.05 - 0.02 * q, 0.06, 0.03 * z)
            m.capsule(p, n, 0.014, 0.012, "b")
            m.capsule(n, n + R @ V(0.03, 0.0, 0.05 * z), 0.012, 0.004, "b")
            p = n
        S = R @ rot(roll=-fl * z)
        Q = lambda *o: P(0.03, 0.06, 0.05 * z) + S @ V(*o)
        for (dx, dz, rx, rz, mat, y) in ((0.05, 0.26, 0.19, 0.25, "a", 0), (-0.03, 0.27, 0.12, 0.16, "c", 0.014), (0.09, 0.42, 0.13, 0.12, "a", 0), (-0.2, 0.19, 0.17, 0.18, "a", -0.01), (-0.22, 0.2, 0.1, 0.1, "c", 0.006)):
            m.ellipsoid(Q(dx, y, dz * z), (rx, 0.02, rz), mat, R=S @ rot(yaw=0.4 * z))
        for dx, dz, r in ((0.05, 0.36, 0.055), (-0.21, 0.22, 0.042)):
            m.ellipsoid(Q(dx, 0.024, dz * z), (r, 0.022, r), "glow", R=S)
            m.ellipsoid(Q(dx, 0.032, dz * z), (r * 0.45, 0.022, r * 0.45), "eye", R=S)
        m.capsule(Q(-0.3, 0, 0.25 * z), Q(-0.48, -0.03, 0.29 * z), 0.03, 0.008, "a")
        for q in range(3):
            m.capsule(P(0.08 - 0.06 * q, -0.05, 0.06 * z), P(0.12 - 0.06 * q, -0.17, 0.1 * z), 0.016, 0.008, "b")
    if queen:
        for q in range(5):
            a = -1 + q * 0.5
            m.capsule(h + R @ V(-0.02, 0.08, 0.06 * a), h + R @ V(-0.05, 0.23 - 0.04 * abs(a), 0.13 * a), 0.022, 0.008, "gold")
            m.sphere(h + R @ V(-0.05, 0.24 - 0.04 * abs(a), 0.13 * a), 0.022, "glow")
        for q in range(4):
            m.sphere(P(-0.38 - 0.1 * q, -0.08 - 0.04 * q + 0.03 * math.sin(TAU * s.t + q), 0.03 * math.sin(q * 2)), 0.06 - 0.008 * q, "glow" if q % 2 else "a")
    m.hd, m.bk = (h, R, 0.11), (P(-0.02, 0.06, 0), R, 0.14)
    return m


def queenmoth(s):
    return moth(s, True)


def lizard(s):
    m = KModel()
    x = lunge(s, 0.22)
    c = V(x, 0.2 + 0.01 * s.s - 0.05 * s.dead, 0)
    w = 0.12 * s.s if s.walk else 0.03 * s.s
    R = rot(roll=2.6 * s.dead * 0.5)
    P = frame(c, R)
    m.ellipsoid(P(0.08, 0, 0), (0.2, 0.11, 0.15), "a", R=R)
    m.ellipsoid(P(-0.14, 0, 0.3 * w), (0.2, 0.11, 0.14), "a", k=0.06, R=R)
    m.ellipsoid(P(-0.02, -0.04, 0), (0.28, 0.08, 0.12), "b", k=0.02, R=R)
    H = P(0.36, 0.09, -0.4 * w)
    m.capsule(P(0.2, 0.03, 0), H, 0.1, 0.095, "a", k=0.04)
    j = 0.05 + 0.3 * max(s.atk, 0)
    m.ellipsoid(H + V(0.06, 0.02 + 0.08 * j, 0), (0.17, 0.065, 0.115), "a", k=0.02)
    m.ellipsoid(H + V(0.06, -0.04 - 0.16 * j, 0), (0.15, 0.04, 0.1), "b")
    p, prev = P(-0.3, 0.0, 0.5 * w), None
    for q in range(5):
        n = P(-0.3 - 0.11 * (q + 1), 0.0 + 0.012 * q, 0.5 * w + 0.12 * math.sin(TAU * s.t - q * 0.8) * (q + 1) / 5)
        m.capsule(p, n, 0.085 - 0.014 * q, 0.072 - 0.014 * q, "a", k=0.02)
        m.capsule(n + V(0, 0.05, 0), n + V(-0.05, 0.13 - 0.012 * q, 0), 0.026, 0.005, "glow")
        p = n
    for q in range(4):
        m.capsule(P(0.18 - 0.12 * q, 0.09, 0), P(0.13 - 0.12 * q, 0.22, 0), 0.036, 0.006, "glow")
    for z in (-1, 1):
        m.sphere(H + V(0.06, 0.08 + 0.08 * j, 0.085 * z), 0.045, "gold")
        m.ellipsoid(H + V(0.08, 0.09 + 0.08 * j, 0.115 * z), (0.024, 0.028, 0.014), "eye")
        m.capsule(H + V(-0.04, 0.03, 0.09 * z), H + V(-0.16, 0.1, 0.24 * z), 0.03, 0.008, "c")
        m.capsule(H + V(-0.05, 0.0, 0.09 * z), H + V(-0.18, 0.02, 0.24 * z), 0.03, 0.008, "c")
        for fx, ph in ((0.14, 0 if z < 0 else 0.5), (-0.2, 0.5 if z < 0 else 0)):
            u = TAU * (s.t + ph)
            st, lf = (0.11 * math.sin(u), 0.06 * max(0, math.cos(u))) if s.walk else (0, 0)
            k = P(fx, 0.0, 0.24 * z)
            ft = V(x + fx + st + 0.04, 0.03 + lf, 0.3 * z) if not s.dead else P(fx, -0.16, 0.25 * z)
            m.capsule(P(fx, -0.02, 0.1 * z), k, 0.05, 0.042, "a")
            m.capsule(k, ft, 0.04, 0.034, "a")
            for q in (-1, 0, 1):
                m.capsule(ft, ft + V(0.07, -0.01, 0.035 * q), 0.018, 0.006, "metal")
    m.hd, m.bk = (H + V(0, 0.05, 0), R, 0.12), (P(-0.04, 0.05, 0), R, 0.18)
    return m


def sheep(s):
    m = KModel()
    hop = abs(s.s) * 0.13 if s.walk else 0
    c = V(lunge(s, 0.22), 0.42 + hop + 0.012 * s.s - 0.2 * s.dead, 0)
    R = rot(pitch=(-0.12 * s.c if s.walk else 0) - 0.25 * max(s.atk, 0), roll=1.4 * s.dead)
    P = frame(c, R)
    m.ellipsoid(P(-0.05, 0, 0), (0.27, 0.2, 0.22), "a", R=R)
    g = np.random.default_rng(3)
    for q in range(26):
        a, b = q * 2.4, 1 - 2 * (q + 0.5) / 26
        r = math.sqrt(1 - b * b)
        m.sphere(P(-0.05 + 0.26 * r * math.cos(a), 0.19 * b + 0.02, 0.21 * r * math.sin(a)), 0.085 + 0.02 * g.random(), "a", k=0.012)
    h = P(0.29, 0.13, 0)
    m.ellipsoid(h, (0.14, 0.12, 0.11), "b", R=R)
    m.ellipsoid(h + R @ V(0.09, -0.04, 0), (0.07, 0.06, 0.075), "b", k=0.02, R=R)
    for q in range(5):
        m.sphere(h + R @ V(-0.03 + 0.03 * (q % 2), 0.1, -0.08 + 0.04 * q), 0.055, "a", k=0.01)
    for z in (-1, 1):
        m.capsule(h + R @ V(0.085, 0.035, 0.055 * z), h + R @ V(0.075, 0.03, 0.09 * z), 0.014, None, "glow")      # shut, dreaming eyes
        m.ellipsoid(h + R @ V(-0.03, 0.02, 0.15 * z), (0.03, 0.03, 0.07), "b", R=R @ rot(roll=0.4 * z))
        p = h + R @ V(-0.04, 0.07, 0.09 * z)
        for q in range(6):
            a = q * 0.85
            n = h + R @ V(-0.05 - 0.09 * math.sin(a), 0.03 + 0.09 * math.cos(a), (0.11 + 0.022 * q) * z)
            m.capsule(p, n, 0.042 - 0.005 * q, 0.037 - 0.005 * q, "gold")
            p = n
        for fx, ph in ((0.12, 0), (-0.2, 0.5)):
            u = TAU * (s.t + ph)
            st = 0.1 * math.sin(u) if s.walk else 0
            m.capsule(P(fx, -0.12, 0.11 * z), P(fx + st, -0.36, 0.11 * z), 0.045, 0.036, "b")
            m.sphere(P(fx + st, -0.37, 0.11 * z), 0.042, "eye")
    m.sphere(P(-0.35, 0.05, 0), 0.075, "a")
    for q in range(3):
        a = TAU * (s.t + q / 3)
        m.sphere(c + V(0.4 * math.cos(a), 0.3 + 0.05 * math.sin(a * 2), 0.4 * math.sin(a)), 0.03, "glow")
    m.hd, m.bk = (h, R, 0.12), (P(-0.06, 0.08, 0), R, 0.26)
    return m


def crane(s):
    """Folded paper bird: flat facets, sharp points."""
    m = KModel()
    c = V(lunge(s, 0.26), 0.62 + 0.05 * s.s - 0.48 * s.dead, 0)
    R = rot(pitch=0.1 - 0.35 * max(s.atk, 0), roll=0.8 * s.dead)
    P = frame(c, R)
    m.box(P(0, 0, 0), (0.17, 0.09, 0.07), "a", R=R @ rot(pitch=0.25), r=0.0)
    m.box(P(0.01, -0.05, 0), (0.12, 0.09, 0.04), "b", R=R @ rot(pitch=0.78), r=0.0)
    m.cyl(P(0.1, 0.02, 0), P(0.34, 0.33, 0), 0.055, "a", r2=0.025)
    m.cyl(P(0.33, 0.33, 0), P(0.52, 0.24, 0), 0.04, "b", r2=0.004)
    m.sphere(P(0.36, 0.34, 0.03), 0.016, "eye")
    m.sphere(P(0.36, 0.34, -0.03), 0.016, "eye")
    m.cyl(P(-0.1, 0.02, 0), P(-0.44, 0.3, 0), 0.06, "a", r2=0.004)
    fl = (0.6 * s.c + 0.1) * (1 - s.dead)
    for z in (-1, 1):
        S = R @ rot(roll=-fl * z)
        for q in range(5):
            f = q / 5
            S2 = S @ rot(roll=0.35 * fl * f * z)
            m.box(P(0, 0.05, 0) + S @ V(0.03 - 0.05 * q, 0.012 * q, (0.08 + 0.105 * q) * z), (0.19 - 0.034 * q, 0.012, 0.056), "a" if q % 2 == 0 else "b", R=S2, r=0.0)
        m.box(P(0, 0.07, 0) + S @ V(-0.02, 0.02, 0.2 * z), (0.03, 0.01, 0.12), "glow", R=S @ rot(yaw=0.3 * z))
    m.hd, m.bk = (P(0.33, 0.35, 0), R, 0.07), (P(0, 0.06, 0), R, 0.12)
    return m


def plush(s):
    m = KModel()
    x = lunge(s, 0.18)
    b = 0.05 * abs(s.s) if s.walk else 0.01 * s.s
    R = rot(roll=(0.16 * s.s if s.walk else 0.03 * s.s) + 1.4 * s.dead, pitch=-0.25 * s.atk)
    c = V(x, 0.3 + b - 0.12 * s.dead, 0)
    P = frame(c, R)
    m.ellipsoid(P(0, 0, 0), (0.18, 0.21, 0.19), "a", R=R)
    m.ellipsoid(P(0.08, -0.01, 0), (0.12, 0.15, 0.13), "b", k=0.01, R=R)
    h = P(0.02, 0.38, 0)
    m.ellipsoid(h, (0.22, 0.2, 0.23), "a", R=R)
    m.ellipsoid(h + R @ V(0.17, -0.05, 0), (0.08, 0.065, 0.085), "b", R=R)
    m.ellipsoid(h + R @ V(0.245, -0.025, 0), (0.025, 0.02, 0.032), "eye", R=R)
    m.cyl(h + R @ V(0.18, 0.05, -0.09), h + R @ V(0.215, 0.055, -0.095), 0.048, "glow")       # one button, one stitched eye
    m.sphere(h + R @ V(0.22, 0.055, -0.096), 0.018, "eye")
    for q in (-1, 1):
        m.capsule(h + R @ V(0.2, 0.05 + 0.035 * q, 0.06), h + R @ V(0.2, 0.05 - 0.035 * q, 0.12), 0.012, None, "eye")
    for q in range(5):
        m.capsule(h + R @ V(0.06 - 0.06 * q, 0.2 - 0.012 * q * q, 0.06), h + R @ V(0.06 - 0.06 * q, 0.2 - 0.012 * q * q, -0.02), 0.011, None, "white")
    for z in (-1, 1):
        m.sphere(h + R @ V(-0.02, 0.18, 0.16 * z), 0.085, "a")
        m.ellipsoid(h + R @ V(0.03, 0.18, 0.165 * z), (0.05, 0.055, 0.055), "c", R=R)
        up = 0.32 * max(-s.atk, 0)
        m.capsule(P(0.02, 0.12, 0.17 * z), P(0.12 + 0.18 * max(s.atk, 0), 0.0 + up + 0.08 * max(s.atk, 0) + (0.05 * s.s * z if s.walk else 0), (0.28 - 0.06 * max(s.atk, 0)) * z), 0.075, 0.08, "a")
        u = TAU * (s.t + (0.5 if z > 0 else 0))
        st, lf = (0.09 * math.sin(u), 0.06 * max(0, math.cos(u))) if s.walk else (0.03, 0)
        f = P(0.06 + st, -0.22 + lf, 0.11 * z)
        m.ellipsoid(f, (0.11, 0.08, 0.08), "a", R=R)
        m.ellipsoid(f + R @ V(0.075, 0, 0), (0.04, 0.05, 0.05), "c", R=R)
    m.torus(P(0, 0.19, 0), 0.13, 0.03, "glow", axis=R @ V(0, 1, 0))
    m.sphere(P(-0.2, -0.08, 0), 0.06, "a")
    m.hd, m.bk = (h, R, 0.21), (P(-0.08, 0.02, 0), R, 0.2)
    return m


def mask(s):
    m = KModel()
    c = V(lunge(s, 0.28), 0.62 + 0.06 * s.s - 0.45 * s.dead, 0)
    R = rot(yaw=0.15 * s.s, pitch=-0.3 * max(s.atk, 0) + 0.6 * s.dead, roll=0.1 * s.c)
    P = frame(c, R)
    m.ellipsoid(P(0, 0, 0), (0.12, 0.27, 0.22), "white", R=R)
    m.ellipsoid(P(-0.06, 0.02, 0), (0.12, 0.29, 0.24), "a", R=R)
    m.torus(P(-0.02, 0, 0), 0.235, 0.03, "gold", axis=R @ V(1, 0, 0))
    for z in (-1, 1):
        m.ellipsoid(P(0.1, 0.07, 0.09 * z), (0.03, 0.035, 0.055), "eye", R=R @ rot(pitch=0, roll=0) @ rot(yaw=0))
        m.ellipsoid(P(0.118, 0.07, 0.09 * z), (0.022, 0.02, 0.026), "glow", R=R)
        for q in range(4):
            m.sphere(P(0.112 - 0.012 * q, -0.115 + 0.014 * q * q, 0.022 * z + 0.034 * q * z), 0.02, "c")
        m.capsule(P(0.105, 0.0, 0.1 * z), P(0.07, -0.16, 0.115 * z), 0.013, 0.006, "glow")
        p = P(-0.04, 0.2, 0.13 * z)
        for q in range(5):
            n = p + R @ V(-0.02, 0.08 - 0.045 * q, 0.075 * z)
            m.capsule(p, n, 0.055 - 0.007 * q, 0.05 - 0.007 * q, "a" if q % 2 else "b", k=0.01)
            p = n
        m.sphere(p, 0.045, "gold")
        hd = c + V(0.2 + 0.2 * max(s.atk, 0), -0.12 + 0.2 * max(-s.atk, 0) + 0.04 * s.c * z, 0.36 * z)
        m.ellipsoid(hd, (0.06, 0.065, 0.04), "white")
        for q in range(4):
            m.capsule(hd, hd + V(0.05 + 0.02 * q, 0.07 - 0.035 * q, 0.02 * z), 0.018, 0.01, "white")
    for q in range(5):
        f = q / 5
        m.capsule(P(-0.1, -0.12 - 0.02 * q, 0.1 * (q - 2) / 2), c + V(-0.22 - 0.05 * f, -0.42 + 0.05 * math.sin(TAU * s.t + q), 0.15 * (q - 2) / 2), 0.07, 0.012, "a" if q % 2 else "b", k=0.02)
    m.hd, m.bk = (P(-0.03, 0.12, 0), R, 0.2), (P(-0.1, 0, 0), R, 0.18)
    return m


def whale(s):
    """The dream whale: a night sky with fins, carrying a small moon."""
    m = KModel()
    c = V(lunge(s, 0.2), 0.78 + 0.05 * s.s - 0.45 * s.dead, 0)
    R = rot(pitch=0.06 * s.c - 0.2 * max(s.atk, 0), roll=0.5 * s.dead)
    P = frame(c, R)
    m.ellipsoid(P(0.12, 0, 0), (0.44, 0.29, 0.31), "a", R=R)
    m.ellipsoid(P(-0.2, 0.02, 0), (0.4, 0.21, 0.22), "a", k=0.12, R=R)
    j = 0.16 * max(s.atk, 0)
    m.ellipsoid(P(0.2, -0.1 - j, 0), (0.37, 0.18, 0.27), "b", k=0.01, R=R)
    for q in range(6):
        z = -0.18 + 0.072 * q
        m.capsule(P(0.5 - abs(z) * 0.6, -0.12 - j, z), P(-0.02, -0.255 - j, z * 0.8), 0.014, None, "c")
    p = P(-0.46, 0.05, 0)
    for q in range(4):
        n = P(-0.46 - 0.12 * (q + 1), 0.05 + 0.03 * q + 0.07 * (q + 1) / 3 * math.sin(TAU * s.t - 0.8), 0)
        m.capsule(p, n, 0.14 - 0.022 * q, 0.12 - 0.022 * q, "a", k=0.05)
        p = n
    for z in (-1, 1):
        for q in range(3):
            m.ellipsoid(p + V(-0.05 - 0.05 * q, 0.02 + 0.02 * q, (0.08 + 0.09 * q) * z), (0.11 - 0.02 * q, 0.03, 0.08), "a", k=0.04, R=rot(yaw=0.4 * z))
        f = 0.25 * math.sin(TAU * s.t)
        S = R @ rot(roll=(0.25 + f) * z, yaw=0.4 * z)
        for q in range(4):
            m.ellipsoid(P(0.14, -0.1, 0.27 * z) + S @ V(-0.05 * q, 0, (0.05 + 0.11 * q) * z), (0.13 - 0.022 * q, 0.035, 0.09), "a" if q < 3 else "c", k=0.04, R=S)
        m.ellipsoid(P(0.4, 0.02, 0.225 * z), (0.04, 0.035, 0.025), "glow", R=R)
        m.sphere(P(0.415, 0.025, 0.245 * z), 0.018, "eye")
    g = np.random.default_rng(11)
    for q in range(24):
        a, b = g.uniform(-0.9, 0.9), g.uniform(-1.25, 1.25)
        m.sphere(P(0.12 + 0.43 * math.sin(a), 0.285 * math.cos(a) * math.cos(b), 0.305 * math.cos(a) * math.sin(b)), 0.012 + 0.012 * g.random(), "glow")
    mo = P(-0.02, 0.52 + 0.03 * s.c, 0)
    m.sphere(mo, 0.13, "gold")
    m.sphere(mo + V(0.03, 0.03, 0.09), 0.035, "white")
    m.torus(mo, 0.2, 0.014, "glow", axis=(0.3, 1, 0.2))
    for q in range(5):
        a = TAU * (q / 5) + TAU * s.t / 5
        m.sphere(c + V(0.7 * math.cos(a), 0.05 + 0.1 * math.sin(a * 2), 0.6 * math.sin(a)), 0.035, "glow" if q % 2 else "gold")
    m.hd, m.bk = (P(0.2, 0.2, 0), R, 0.2), (P(-0.1, 0.15, 0), R, 0.25)
    return m


DK2 = (0.2, 0.52)
NEW = {
    # ---- Tidewreck Coast
    "shellmop": sp(glimmop, (195, (0.4, 0.93), 0.11), (40, (0.4, 0.85), 0.07), glow=20, gear=("helm",), metal=50, mlight=(0.42, 0.95)),
    "pebblecrab": sp(crab, (22, (0.36, 0.8), 0.15), (60, (0.5, 0.94), 0.06), glow=70, k=0.95),
    "driftjelly": sp(M.jelly, (215, (0.42, 0.92), 0.12), (230, (0.34, 0.72), 0.1), (340, (0.5, 0.92), 0.1), 330, 0.95),
    "skimray": sp(ray, (235, (0.3, 0.74), 0.11), (220, (0.6, 0.96), 0.03), glow=190),
    "coralling": sp(M.thornling, (10, (0.42, 0.84), 0.14), (330, (0.36, 0.7), 0.12), (40, (0.5, 0.9), 0.13), 190, 0.95),
    "tidesnail": sp(snail, (190, (0.32, 0.78), 0.1), (55, (0.48, 0.9), 0.07), (10, (0.4, 0.75), 0.12), 100, metal=310, mlight=(0.5, 0.95)),
    "reefraptor": sp(raptor, (180, (0.3, 0.76), 0.12), (60, (0.55, 0.94), 0.06), (25, (0.4, 0.82), 0.17), 90, metal=60, mlight=(0.36, 0.86)),
    "tidemaw": sp(serpent, (205, (0.24, 0.68), 0.12), (75, (0.48, 0.92), 0.07), (330, (0.36, 0.78), 0.16), 95, 1.35),
    # ---- Glowcap Caverns
    "glowmoth": sp(moth, (265, (0.28, 0.72), 0.11), (290, DK2, 0.06), (185, (0.45, 0.9), 0.12), 180, 1.2),
    "cavelizard": sp(lizard, (175, (0.24, 0.6), 0.07), (60, (0.45, 0.85), 0.07), (340, (0.4, 0.8), 0.16), 175, 1.1),
    "gemsnail": sp(snail, (290, (0.3, 0.74), 0.13), (240, (0.3, 0.66), 0.05), (330, (0.4, 0.75), 0.14), 320, 1.15, ("crystals",), metal=200, mlight=(0.4, 0.95)),
    "capbrute": sp(capbrute, (60, (0.32, 0.72), 0.04), (75, (0.5, 0.9), 0.05), (195, (0.3, 0.74), 0.13), 170, 1.05),
    "gemspider": sp(M.crawler, (200, (0.26, 0.66), 0.09), (230, DK2, 0.05), glow=325, k=1.05, gear=("crystals",), metal=240, mlight=(0.2, 0.7)),
    "cavebat": sp(M.bat, (190, (0.2, 0.5), 0.06), (60, (0.4, 0.8), 0.06), (175, (0.3, 0.72), 0.13), 170, 1.0),
    "lumora": sp(queenmoth, (305, (0.34, 0.84), 0.13), (280, DK2, 0.08), (75, (0.5, 0.94), 0.13), 185, 2.1),
    # ---- Brass Reliquary
    "tomeling": sp(book, (15, (0.26, 0.62), 0.15), (270, (0.25, 0.5), 0.05), (20, (0.4, 0.75), 0.18), 200, 1.35),
    "gearspin": sp(spinner, (45, (0.32, 0.8), 0.12), (30, DK2, 0.07), glow=60, k=1.2),
    "clockowl": sp(owl, (60, (0.3, 0.72), 0.09), (80, (0.5, 0.92), 0.08), (45, (0.4, 0.78), 0.11), 195, 1.05, metal=50, mlight=(0.28, 0.82)),
    "brassraptor": sp(raptor, (65, (0.34, 0.82), 0.12), (40, DK2, 0.07), (190, (0.35, 0.8), 0.1), 200, 1.1, ("armor",), metal=70, mlight=(0.3, 0.92)),
    "inkmop": sp(glimmop, (280, (0.14, 0.44), 0.07), (280, (0.3, 0.7), 0.1), glow=60, k=1.2, gear=("crown",)),
    "chestling": sp(M.mimic, (30, (0.26, 0.62), 0.12), (60, (0.35, 0.75), 0.11), (340, (0.36, 0.7), 0.16), 60, 1.05),
    "orrery": sp(orrery, (250, (0.24, 0.62), 0.11), (40, (0.32, 0.72), 0.12), (15, (0.4, 0.8), 0.17), 200, 1.45),
    # ---- Verdant Dome
    "vinepanther": sp(M.rustwolf, (165, (0.17, 0.46), 0.06), (140, (0.3, 0.7), 0.15), glow=100, k=1.12, gear=("leaves",), metal=150, mlight=(0.2, 0.55)),
    "snapjaw": sp(flytrap, (135, (0.28, 0.7), 0.14), (5, (0.4, 0.78), 0.19), (155, (0.32, 0.74), 0.13), 90, 1.1),
    "dartfrog": sp(M.toad, (250, (0.32, 0.78), 0.18), (90, (0.5, 0.92), 0.16), (350, (0.4, 0.75), 0.15), 60, 0.95),
    "orchidmantis": sp(M.mantis, (345, (0.46, 0.93), 0.1), (330, (0.36, 0.74), 0.15), (355, (0.55, 0.96), 0.09), 90, 1.15, ("flower",)),
    "canopyraptor": sp(raptor, (145, (0.3, 0.74), 0.15), (90, (0.5, 0.92), 0.12), (20, (0.4, 0.84), 0.19), 60, 1.15, metal=60, mlight=(0.3, 0.8)),
    "pollenmoth": sp(moth, (100, (0.38, 0.88), 0.14), (60, DK2, 0.06), (30, (0.48, 0.9), 0.15), 330, 1.3),
    "domeape": sp(ape, (55, (0.24, 0.58), 0.07), (45, (0.42, 0.8), 0.07), glow=140, k=1.12, gear=("leaves",)),
    "rootfather": sp(rootfather, (125, (0.22, 0.56), 0.09), (70, (0.36, 0.74), 0.07), (140, (0.3, 0.74), 0.15), 330, 1.75, metal=50, mlight=(0.24, 0.62)),
    # ---- The Hollow Dream
    "lullsheep": sp(sheep, (300, (0.6, 0.98), 0.05), (285, (0.24, 0.5), 0.07), glow=200, k=1.05),
    "papercrane": sp(crane, (230, (0.62, 0.99), 0.03), (350, (0.5, 0.88), 0.12), glow=340, k=1.1),
    "plushling": sp(plush, (30, (0.42, 0.84), 0.09), (70, (0.55, 0.95), 0.05), (340, (0.5, 0.88), 0.12), 5, 1.1),
    "grinmask": sp(mask, (305, (0.24, 0.62), 0.14), (75, (0.45, 0.88), 0.14), (10, (0.36, 0.7), 0.18), 190, 1.1),
    "slumberray": sp(ray, (285, (0.24, 0.66), 0.14), (330, (0.5, 0.92), 0.1), glow=75, k=1.45, gear=("halo",)),
    "hourowl": sp(owl, (270, (0.28, 0.7), 0.12), (310, (0.5, 0.92), 0.08), (190, (0.45, 0.88), 0.1), 75, 1.35, ("halo",), metal=260, mlight=(0.36, 0.9)),
    "nightmare": sp(M.froststalker, (280, (0.1, 0.36), 0.06), (350, (0.3, 0.66), 0.18), glow=345, k=1.45, gear=("horns", "wings"), metal=290, mlight=(0.14, 0.5)),
    "dreamgolem": sp(M.crystalgolem, (320, (0.45, 0.92), 0.09), (200, (0.36, 0.78), 0.1), glow=75, k=1.2, gear=("rings",)),
    "oneiros": sp(whale, (280, (0.16, 0.56), 0.13), (300, (0.45, 0.88), 0.08), (190, (0.45, 0.9), 0.11), 80, 1.55),
}
M.SPECIES.update(NEW)
NEW_HU = {
    "wrecker": dict(style="slash", outfit="tunic", c1=(200, (0.3, 0.72), 0.09), c2=(20, (0.32, 0.66), 0.16), glow=90, hat="bandana", mask="c2", weapon="runesword", strap="leather", skirt="c2", pads="small", skinhue=170),
    "gloomminer": dict(style="hammer", outfit="tunic", c1=(265, (0.24, 0.58), 0.05), c2=(60, (0.35, 0.72), 0.09), glow=170, hat="goggles", mask="c1", weapon="hammer", back="pack", pads="plate", strap="leather", skinhue=190),
    "clockguard": dict(style="slash", outfit="plate", c1=(20, (0.28, 0.66), 0.16), c2=(45, (0.3, 0.6), 0.08), glow=60, metal=65, mlight=(0.32, 0.94), hat="crownhelm", pads="grand", weapon="runesword", off="kite", core=True, tabard="c1", boot="metal", glove="metal", skinhue=70),
    "archivist": dict(style="staff", outfit="robe", c1=(40, (0.26, 0.62), 0.11), c2=(200, (0.35, 0.8), 0.1), glow=190, metal=70, hat="visor", mask="c1", sleeve="c1", weapon="staff", off=None, pads="mantle", back="ragged", core=True, skinhue=60),
    "domehunter": dict(style="bow", outfit="tunic", c1=(135, (0.26, 0.64), 0.12), c2=(15, (0.34, 0.74), 0.17), glow=60, hat="bandana", mask="c2", weapon="bow", back="quiver", strap="leather", skirt="c2", pads="small", skinhue=150),
    "dreamjester": dict(style="dual", outfit="coat", c1=(320, (0.34, 0.82), 0.16), c2=(195, (0.36, 0.86), 0.12), glow=80, hat="witch", mask="c2", weapon="daggers", trim="c2", skirt="c2", pads="mantle", skinhue=300),
    "mirrorknight": dict(style="slash", outfit="plate", c1=(230, (0.5, 0.96), 0.04), c2=(320, (0.36, 0.76), 0.14), glow=320, metal=230, mlight=(0.42, 0.99), hat="fullhelm", pads="grand", weapon="starblade", off="tower", back="longcape", tabard="c1", boot="metal", glove="metal", core=True),
}
M.HUMANOID.update(NEW_HU)
NEW_NPC = {
    "angler": dict(style="none", outfit="tunic", c1=(210, (0.32, 0.74), 0.1), c2=(60, (0.4, 0.8), 0.09), glow=190, hat="cap", strap="leather", back="pack", sex="m", bare=True, hair=(60, (0.6, 0.97), 0.02)),
    "artificer": dict(style="hammer", outfit="tunic", c1=(300, (0.28, 0.64), 0.11), c2=(60, (0.34, 0.7), 0.1), glow=60, hat="goggles", weapon="wrench", strap="leather", sex="f", fhair="tail", hair=(20, (0.3, 0.74), 0.17)),
    "harbormaster": dict(style="none", outfit="coat", c1=(265, (0.24, 0.6), 0.1), c2=(75, (0.5, 0.92), 0.12), glow=70, hat="crownhelm", trim="c2", skirt="c1", pads="grand", back="cape", cape="c1", sex="f", fhair="long", hair=(290, (0.2, 0.52), 0.05)),
    "tailor": dict(style="none", outfit="robe", c1=(350, (0.38, 0.84), 0.13), c2=(290, (0.3, 0.7), 0.12), glow=330, hat=None, sleeve="c2", sex="m", bare=True, hair=(310, (0.36, 0.86), 0.15)),
    "keeper": dict(style="staff", outfit="robe", c1=(130, (0.3, 0.68), 0.1), c2=(80, (0.45, 0.88), 0.1), glow=120, hat="hood", weapon="staff", sleeve="c1", pads="mantle", sex="f", fhair="twin", bare=True, hair=(130, (0.36, 0.8), 0.13)),
    "archkeeper": dict(style="none", outfit="robe", c1=(255, (0.26, 0.62), 0.1), c2=(65, (0.45, 0.88), 0.12), glow=60, hat="visor", off="tome", sleeve="c1", pads="mantle", sex="m", bare=True, hair=(250, (0.66, 0.98), 0.02)),
    "sleeper": dict(style="staff", outfit="robe", c1=(290, (0.42, 0.9), 0.08), c2=(200, (0.4, 0.86), 0.1), glow=300, hat="halocrown", weapon="singularity", sleeve="c1", back="longcape", sex="m", bare=True, hair=(200, (0.55, 0.96), 0.07)),
    "towerkeeper": dict(style="slash", outfit="plate", c1=(285, (0.26, 0.6), 0.12), c2=(280, (0.2, 0.45), 0.06), glow=185, hat="crownhelm", pads="grand", back="longcape", tabard="c1", weapon="starblade", off="kite", sex="f", fhair="long", hair=(200, (0.6, 0.97), 0.04), core=True),
    "beastkeeper": dict(style="none", outfit="tunic", c1=(95, (0.36, 0.78), 0.12), c2=(30, (0.34, 0.68), 0.1), glow=330, hat="cap", strap="leather", back="pack", skirt="c2", sex="f", fhair="bob", bare=True, hair=(45, (0.4, 0.86), 0.13)),
}
M.NPCS.update(NEW_NPC)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        preview(sys.argv[2], sys.argv[3:])
    else:
        main(sys.argv[1:] or [*NEW, *NEW_HU, *NEW_NPC])
