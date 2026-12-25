"""Eighth book of monsters: Willowware, the country that is being saved for best.
`python china.py [names]` renders, `python china.py preview out.png sp:teacrab:idle:0:2 ...` shows a few frames."""
import sys

import yard  # noqa: F401  registers everything before it
import monsters as M
from bestiary import *
from folk import one, GREY, STRAW, RUST

Y3 = V(0, 1, 0)


def dish(m, c, r, mat, R=I3, t=0.02, rim="b", up=0.05):
    """A plate that lies on its back at c."""
    n = R @ Y3
    m.cyl(c, c + n * t, r * 0.62, mat)
    m.cyl(c + n * t * 0.5, c + n * (t + up), r * 0.6, mat, r2=r)
    m.torus(c + n * (t + up), r, 0.018, rim, axis=n)


def seam(m, pts, w=0.014):
    """Somebody has mended this with gold."""
    for a, b in zip(pts, pts[1:]):
        m.capsule(a, b, w, w, "gold")


def eyes(m, H, R, x, y, z, s, r=0.03):
    for q in (-1, 1):
        m.ellipsoid(H + R @ V(x, y, z * q), (r * 0.8, r * 1.25 if not s.dead else 0.008, r), "eye")
        m.sphere(H + R @ V(x + r * 0.7, y + r * 0.6, z * q * 0.9), r * 0.36, "white")


def teacrab(s):
    """The tea is still hot. It has been hot since the reign before last."""
    m = KModel()
    x = lunge(s, 0.26)
    y = 0.42 + 0.02 * s.s + (0.03 * abs(s.s) if s.walk else 0) - 0.18 * s.dead
    R = rot(pitch=-0.42 * s.atk, roll=0.07 * (s.s if s.walk else 0) + 0.7 * s.dead)
    P = frame(V(x, y, 0), R)
    m.ellipsoid(P(0, 0, 0), (0.3, 0.25, 0.3), "a", R=R)
    m.torus(P(0, 0.03, 0), 0.3, 0.026, "b", axis=R @ Y3)
    for q in range(8):
        t = q * TAU / 8
        m.ellipsoid(P(0.285 * math.cos(t), -0.06, 0.285 * math.sin(t)), (0.035, 0.045, 0.035), "b", R=R)
    m.cyl(P(0, 0.2, 0), P(0, 0.25, 0), 0.17, "b")
    lift = 0.05 * max(s.s, 0) + 0.1 * max(s.atk, 0)
    m.ellipsoid(P(0, 0.26 + lift, 0), (0.165, 0.07, 0.165), "a", R=R)
    m.sphere(P(0, 0.36 + lift, 0), 0.05, "gold")
    m.capsule(P(0.24, -0.02, 0), P(0.42, 0.1, 0), 0.07, 0.05, "a", k=0.03)
    m.capsule(P(0.42, 0.1, 0), P(0.5, 0.25, 0), 0.05, 0.034, "a", k=0.02)
    m.torus(P(0.5, 0.25, 0), 0.036, 0.014, "b", axis=R @ unit(V(0.08, 0.15, 0)))
    for q in range(3 if s.atk <= 0.1 else 0):
        f = (s.t + q / 3) % 1
        m.sphere(P(0.53 + 0.05 * math.sin(5 * f), 0.3 + 0.3 * f, 0.03 * math.cos(6 * f)), 0.035 * (1 - f) + 0.01, "white")
    if s.atk > 0.1:
        for q in range(5):
            m.sphere(P(0.54 + 0.09 * q, 0.22 - 0.035 * q * q * 0.7, 0), 0.045 + 0.004 * q, "c", k=0.03)
    m.torus(P(-0.36, 0.03, 0), 0.13, 0.032, "a", axis=R @ V(0, 0, 1))
    for i, a in enumerate((0.16, 0.0, -0.17)):
        for z in (-1, 1):
            ph = TAU * (s.t + 0.5 * ((i + (z > 0)) % 2))
            lf, sw = (0.07 * max(0, math.sin(ph)), 0.07 * math.cos(ph)) if s.walk else (0, 0)
            k, f = P(a * 1.4, 0.02 + lf, 0.42 * z), V(x + a * 1.9 + sw, 0.02 + lf, 0.47 * z)
            m.capsule(P(a, -0.12, 0.2 * z), k, 0.045, 0.036, "b")
            m.capsule(k, f if not s.dead else k + V(0.06, -0.05, 0.1 * z), 0.036, 0.014, "b")
    for z in (-1, 1):
        o = 0.1 * max(s.atk, 0)
        c = P(0.36, -0.12 + o, 0.3 * z)
        m.capsule(P(0.2, -0.1, 0.22 * z), c, 0.045, 0.05, "b")
        m.ellipsoid(c + R @ V(0.07, 0.03, 0.03 * z), (0.1, 0.05, 0.05), "a", R=R @ rot(yaw=0.3 * z))
        m.ellipsoid(c + R @ V(0.07, -0.03, -0.03 * z), (0.08, 0.03, 0.03), "a", R=R)
    eyes(m, P(0.0, 0, 0), R, 0.27, 0.08, 0.11, s, 0.034)
    m.hd, m.bk = (P(0, 0.33 + lift, 0), R, 0.14), (P(-0.1, 0.18, 0), R, 0.2)
    return m


def sugartong(s):
    """It only takes one lump. Then it comes back for another."""
    m = KModel()
    x = lunge(s, 0.36)
    b = 0.05 * abs(s.s) if s.walk else 0.01 * s.s
    R = rot(pitch=-0.35 * s.atk + 0.1, roll=1.3 * s.dead)
    c = V(x, 0.74 + b - 0.52 * s.dead, 0)
    P = frame(c, R)
    op = 0.13 + 0.05 * s.s * s.idle + (0.1 * s.s if s.walk else 0) - 0.08 * max(s.atk, 0)
    m.torus(P(0, 0.0, 0), 0.085, 0.032, "gold", axis=R @ V(1, 0, 0))
    m.ellipsoid(P(0, 0.05, 0), (0.12, 0.13, 0.13), "a", R=R, k=0.02)
    for z in (-1, 1):
        k = P(0.02, -0.32, (op + 0.08) * z)
        st = 0.1 * math.sin(TAU * (s.t + (z > 0) * 0.5)) if s.walk else 0
        f = P(0.03 + st, -0.68 + (0.05 * max(0, math.cos(TAU * (s.t + (z > 0) * 0.5))) if s.walk else 0), op * z)
        m.capsule(P(0, -0.04, 0.07 * z), k, 0.045, 0.036, "gold")
        m.capsule(k, f, 0.036, 0.03, "gold")
        for q in (-1, 0, 1):
            m.capsule(f, f + R @ V(0.1, -0.02, 0.045 * q), 0.022, 0.01, "gold")
        a = P(0.13 + 0.16 * max(s.atk, 0), -0.12 + 0.12 * max(s.atk, 0) + 0.02 * s.s, 0.2 * z)
        m.capsule(P(0.03, -0.05, 0.1 * z), a, 0.03, 0.025, "b")
    m.box(P(0.24 + 0.2 * max(s.atk, 0), -0.08 + 0.14 * max(s.atk, 0) + 0.02 * s.s, 0), (0.09, 0.09, 0.09), "white", R=R @ rot(yaw=0.3), r=0.02)
    m.cone(P(-0.01, 0.13, 0), P(-0.05, 0.34, 0), 0.13, 0.012, "b") if hasattr(m, "cone") else m.capsule(P(-0.01, 0.15, 0), P(-0.05, 0.36, 0), 0.11, 0.012, "b", k=0.02)
    m.sphere(P(-0.05, 0.37, 0), 0.034, "c")
    eyes(m, P(0, 0, 0), R, 0.11, 0.06, 0.055, s, 0.032)
    m.hd, m.bk = (P(0, 0.12, 0), R, 0.12), (P(-0.08, 0, 0), R, 0.1)
    return m


def cupling(s):
    """Four cups and a face. It has been told not to do that."""
    m = KModel()
    x = lunge(s, 0.3)
    hop = 0.1 * abs(s.s) if s.walk else 0
    n = 4
    p = V(x, 0.04 + hop, 0)
    dish(m, p, 0.25, "a", rot(roll=0.4 * s.dead), rim="gold")
    p = p + V(0, 0.05, 0)
    lean = 0.06 * s.s + 0.3 * s.dead + (0.05 * math.sin(TAU * s.t) if s.walk else 0)
    for q in range(n):
        R = rot(roll=lean * q + (0.35 * q * s.dead), pitch=-0.13 * s.atk * q)
        up = R @ Y3
        r = 0.19 - 0.012 * q
        m.cyl(p, p + up * 0.17, r * 0.62, "a", r2=r)
        m.torus(p + up * 0.17, r, 0.018, "gold" if q == 3 else "b", axis=up)
        m.torus(p + up * 0.09, r * 0.84, 0.016, "b" if q % 2 else "c", axis=up)
        side = 1 if q % 2 else -1
        m.torus(p + up * 0.09 + R @ V(-0.05, 0, (r + 0.03) * side), 0.055, 0.018, "a", axis=R @ V(1, 0, 0))
        if q == 2:
            H, RH = p + up * 0.1, R
        p = p + up * (0.155 + 0.02 * max(-s.atk, 0))
    m.ellipsoid(p + up * 0.02, (0.15, 0.03, 0.15), "glow", R=R)
    eyes(m, H, RH, 0.16, 0.02, 0.07, s, 0.034)
    m.ellipsoid(H + RH @ V(0.165, -0.06, 0), (0.014, 0.014 + 0.03 * max(s.atk, 0), 0.028), "eye")
    for z in (-1, 1):
        m.sphere(H + RH @ V(0.15, -0.03, 0.1 * z), 0.024, "c")
    m.hd, m.bk = (p + up * 0.03, R, 0.15), (H + RH @ V(-0.14, 0, 0), RH, 0.14)
    return m


def willowdove(s):
    """It flew off a plate. The plate is still looking for it."""
    m = KModel()
    x = lunge(s, 0.4)
    y = 0.86 + 0.05 * s.s - 0.7 * s.dead
    R = rot(pitch=-0.3 * s.atk - 0.1, roll=1.1 * s.dead)
    P = frame(V(x, y, 0), R)
    m.ellipsoid(P(0, 0, 0), (0.26, 0.14, 0.14), "a", R=R)
    m.ellipsoid(P(0.05, -0.05, 0), (0.17, 0.11, 0.12), "a", R=R, k=0.03)
    fl = math.sin(TAU * s.t * (2 if s.walk else 1))
    for z in (-1, 1):
        a = P(0.06, 0.07, 0.1 * z)
        for q in range(5):
            f = q / 4
            t = V(-0.06 - 0.2 * f, (0.34 - 0.1 * f) * fl + 0.12 - 0.05 * f, (0.5 - 0.1 * f) * z)
            mid = a + R @ V(-0.05 * f, 0.16 * fl + 0.07, 0.26 * z)
            m.capsule(a + R @ V(-0.05 * q, 0, 0), mid, 0.055, 0.05, "a", k=0.02)
            m.capsule(mid, a + R @ t, 0.05, 0.016, "b" if q % 2 == 0 else "a")
    for q in range(5):
        t = (q - 2) * 0.24
        m.capsule(P(-0.2, 0.02, 0.02 * (q - 2)), P(-0.52 + 0.05 * abs(q - 2), 0.05 + 0.06 * s.s, 0.5 * math.sin(t)), 0.04, 0.018, "b" if q % 2 == 0 else "a", k=0.01)
        m.sphere(P(-0.5 + 0.05 * abs(q - 2), 0.05 + 0.06 * s.s, 0.5 * math.sin(t)), 0.032, "gold")
    H = P(0.27 + 0.05 * max(s.atk, 0), 0.13, 0)
    m.capsule(P(0.17, 0.05, 0), H, 0.09, 0.075, "a", k=0.04)
    m.sphere(H, 0.1, "a")
    m.capsule(H + R @ V(0.08, 0, 0), H + R @ V(0.19, -0.035, 0), 0.034, 0.006, "gold")
    m.torus(P(0.2, 0.08, 0), 0.085, 0.018, "b", axis=R @ unit(V(0.6, 0.6, 0)))
    for q in range(3):
        m.capsule(H + R @ V(-0.04, 0.07, 0), H + R @ V(-0.1 - 0.03 * q, 0.2 - 0.05 * q, 0), 0.02, 0.008, "b")
    eyes(m, H, R, 0.06, 0.025, 0.07, s, 0.024)
    m.hd, m.bk = (H + R @ V(0, 0.05, 0), R, 0.1), (P(-0.04, 0.12, 0), R, 0.14)
    return m


def gravyhound(s):
    """A gravy boat that has learnt to fetch. What it fetches is you."""
    m = KModel()
    x = lunge(s, 0.42)
    b = 0.05 * abs(s.s) if s.walk else 0.01 * s.s
    R = rot(pitch=0.12 * s.atk, roll=1.2 * s.dead)
    c = V(x, 0.52 + b - 0.24 * s.dead, 0)
    P = frame(c, R)
    m.ellipsoid(P(0, 0, 0), (0.42, 0.19, 0.2), "a", R=R)
    m.ellipsoid(P(-0.02, 0.13, 0), (0.33, 0.045, 0.135), "c", R=R)          # gravy
    m.torus(P(-0.02, 0.11, 0), 0.2, 0.024, "b", axis=R @ Y3)
    for a in (-0.22, 0.0, 0.2):
        for z in (-1, 1):
            m.ellipsoid(P(a, -0.01, 0.185 * z), (0.055, 0.045, 0.02), "b", R=R)
    m.torus(P(-0.43, 0.1, 0), 0.12, 0.032, "a", axis=R @ V(0, 0, 1))
    m.sphere(P(-0.47, 0.24 + 0.03 * s.s, 0), 0.035, "gold")
    for q, (a, z) in enumerate(((0.24, 1), (-0.26, 1), (0.24, -1), (-0.26, -1))):
        t = TAU * (s.t + (0.5 if q in (1, 2) else 0))
        sw, lf = (0.18 * math.cos(t), 0.1 * max(math.sin(t), 0)) if s.walk else (0, 0)
        k, f = P(a + sw * 0.4 - 0.03, -0.26 + lf, 0.13 * z), P(a + sw, -0.49 + lf, 0.13 * z)
        m.capsule(P(a, -0.08, 0.12 * z), k, 0.07, 0.045, "a", k=0.02)
        m.capsule(k, f, 0.045, 0.04, "b")
        m.ellipsoid(f + R @ V(0.03, 0, 0), (0.065, 0.034, 0.05), "gold")
    j = max(s.atk, 0)
    H, RH = P(0.52 + 0.06 * j, 0.2 + 0.02 * s.s, 0), R @ rot(pitch=0.12 + 0.3 * j)
    Q = frame(H, RH)
    m.capsule(P(0.32, 0.06, 0), H, 0.13, 0.11, "a", k=0.04)
    m.ellipsoid(Q(0, 0, 0), (0.15, 0.12, 0.115), "a", R=RH, k=0.02)
    m.capsule(Q(0.08, 0.0, 0), Q(0.28, -0.0 + 0.03 * j, 0), 0.075, 0.05, "a", k=0.02)
    m.capsule(Q(0.08, -0.07 - 0.03 * j, 0), Q(0.24, -0.07 - 0.1 * j, 0), 0.045, 0.035, "a")
    m.sphere(Q(0.32, 0.02 + 0.03 * j, 0), 0.036, "b")
    for z in (-1, 1):
        m.capsule(Q(-0.05, 0.08, 0.08 * z), Q(-0.12 - 0.04 * s.s, -0.04, 0.17 * z), 0.05, 0.034, "b", k=0.01)
    if j > 0.1:
        for q in range(4):
            m.sphere(Q(0.34 + 0.08 * q, -0.04 - 0.03 * q * q * 0.6, 0.02 * (q % 2)), 0.045, "c", k=0.02)
    eyes(m, H, RH, 0.11, 0.055, 0.065, s, 0.028)
    m.hd, m.bk = (Q(-0.02, 0.09, 0), RH, 0.12), (P(-0.04, 0.17, 0), R, 0.2)
    return m


def mantelcat(s):
    """There are always two of them. The other one is behind you."""
    m = KModel()
    x = lunge(s, 0.32)
    b = 0.04 * abs(s.s) if s.walk else 0.008 * s.s
    R = rot(pitch=0.12 * s.atk, roll=1.1 * s.dead)
    P = frame(V(x, 0.05 + b, 0), R)
    m.ellipsoid(P(-0.08, 0.24, 0), (0.27, 0.27, 0.23), "a", R=R)
    m.ellipsoid(P(0.03, 0.44, 0), (0.18, 0.25, 0.17), "a", R=R, k=0.06)
    for q, (a, h, z) in enumerate(((-0.18, 0.3, 0.19), (-0.02, 0.19, 0.22), (-0.24, 0.2, -0.16), (0.02, 0.5, -0.14), (-0.08, 0.44, 0.15))):
        m.ellipsoid(P(a, h, z), (0.07, 0.07, 0.035), "c" if q % 2 else "b", R=R)
        m.sphere(P(a, h, z * 1.12), 0.022, "gold")
    for z in (-1, 1):
        ph = TAU * (s.t + (z > 0) * 0.5)
        st, lf = (0.1 * math.cos(ph), 0.08 * max(math.sin(ph), 0)) if s.walk else (0, 0)
        r = max(s.atk, 0) * (z > 0)
        m.capsule(P(0.12, 0.38, 0.1 * z), P(0.2 + st + 0.2 * r, 0.03 + lf + 0.4 * r, 0.1 * z), 0.065, 0.055, "a", k=0.02)
        m.ellipsoid(P(-0.02 - st, 0.05, 0.19 * z), (0.14, 0.055, 0.07), "a", R=R)
    for q in range(6):
        t = q / 5
        m.sphere(P(-0.3 - 0.1 * math.sin(t * 3), 0.1 + 0.5 * t, 0.1 * s.s * t), 0.05 - 0.012 * t, "a" if q % 2 else "b", k=0.03)
    H, RH = P(0.1 + 0.05 * max(s.atk, 0), 0.76, 0), R @ rot(roll=0.08 * s.s)
    Q = frame(H, RH)
    m.ellipsoid(Q(0, 0, 0), (0.18, 0.165, 0.2), "a", R=RH)
    m.torus(P(0.06, 0.6, 0), 0.14, 0.03, "gold", axis=R @ Y3)
    m.sphere(P(0.21, 0.56, 0), 0.05, "gold")
    for z in (-1, 1):
        m.capsule(Q(-0.02, 0.11, 0.12 * z), Q(-0.03, 0.27, 0.15 * z), 0.07, 0.012, "b", k=0.01)
        m.sphere(Q(0.13, -0.05, 0.1 * z), 0.032, "c")
        for q in (-1, 1):
            m.capsule(Q(0.16, -0.04, 0.05 * z), Q(0.17, -0.04 + 0.03 * q, 0.22 * z), 0.009, 0.006, "eye")
    m.ellipsoid(Q(0.18, -0.02, 0), (0.02, 0.018, 0.026), "c")
    eyes(m, H, RH, 0.155, 0.035, 0.085, s, 0.036)
    m.hd, m.bk = (Q(0, 0.12, 0), RH, 0.16), (P(-0.22, 0.42, 0), R, 0.2)
    return m


def mended(s):
    """It has been broken nineteen times. It is not going to be careful with you."""
    m = KModel()
    x = lunge(s, 0.3)
    b = 0.03 * abs(s.s) if s.walk else 0.012 * s.s
    R = rot(pitch=-0.16 * s.atk, roll=0.04 * (s.s if s.walk else 0) + 0.95 * s.dead)
    P = frame(V(x, 0.34 + b - 0.12 * s.dead, 0), R)
    m.cyl(P(0, 0.0, 0), P(0, 0.12, 0), 0.24, "a", r2=0.2)
    m.cyl(P(0, 0.1, 0), P(0, 0.62, 0), 0.22, "a", r2=0.42, k=0.05)
    m.ellipsoid(P(0, 0.66, 0), (0.43, 0.24, 0.43), "a", R=R, k=0.05)
    m.cyl(P(0, 0.8, 0), P(0, 1.02, 0), 0.24, "a", r2=0.19, k=0.04)
    m.cyl(P(0, 1.02, 0), P(0, 1.12, 0), 0.19, "a", r2=0.29)
    m.torus(P(0, 1.12, 0), 0.29, 0.028, "b", axis=R @ Y3)
    for h, r in ((0.86, 0.255), (0.42, 0.345), (0.13, 0.225)):
        m.torus(P(0, h, 0), r, 0.024, "b", axis=R @ Y3)
    for q in range(9):
        t = q * TAU / 9
        m.ellipsoid(P(0.42 * math.cos(t), 0.68, 0.42 * math.sin(t)), (0.05, 0.075, 0.05), "b", R=R)
    f = lambda t, h: P((0.445 if h > 0.5 else 0.28 + 0.27 * h) * math.cos(t), h, (0.445 if h > 0.5 else 0.28 + 0.27 * h) * math.sin(t))
    seam(m, [f(0.2, 0.8), f(0.5, 0.7), f(0.25, 0.58), f(0.62, 0.44), f(0.4, 0.28), f(0.7, 0.14)], 0.02)
    seam(m, [f(0.5, 0.7), f(1.0, 0.74), f(1.35, 0.62), f(1.7, 0.7)], 0.02)
    seam(m, [f(-0.2, 0.8), f(-0.45, 0.62), f(-0.9, 0.66), f(-1.2, 0.5), f(-1.6, 0.6)], 0.02)
    seam(m, [f(-0.45, 0.62), f(-0.3, 0.4), f(-0.6, 0.2)], 0.02)
    r = max(s.atk, 0)
    for z in (-1, 1):
        sh = P(0.02, 0.76, 0.42 * z)
        el = P(0.12 + 0.2 * r, 0.52 + 0.4 * r, 0.62 * z)
        ha = P(0.3 + 0.36 * r, 0.24 + 0.4 * r - 0.4 * max(-s.atk, 0) * -1 + 0.03 * s.s, 0.56 * z)
        m.sphere(sh, 0.13, "a", k=0.02)
        m.capsule(sh, el, 0.085, 0.075, "a")
        m.torus(el, 0.08, 0.022, "gold", axis=unit(ha - sh))
        m.capsule(el, ha, 0.08, 0.115, "a")
        m.sphere(ha, 0.135, "a", k=0.02)
        m.torus(ha + (el - ha) * 0.3, 0.105, 0.022, "b", axis=unit(ha - el))
        ph = TAU * (s.t + (z > 0) * 0.5)
        st, lf = (0.13 * math.sin(ph), 0.1 * max(0, math.cos(ph))) if s.walk else (0, 0)
        ft = V(x + st, 0.06 + lf, 0.18 * z)
        m.capsule(P(0, 0.05, 0.14 * z), ft + V(0, 0.08, 0), 0.1, 0.1, "a")
        m.ellipsoid(ft + V(0.04, 0, 0), (0.15, 0.07, 0.11), "b")
    for z in (-1, 1):                                                       # it looks out through what is left of the pattern
        m.ellipsoid(P(0.4, 0.7, 0.13 * z), (0.05, 0.06 if not s.dead else 0.012, 0.06), "eye", R=R)
        m.sphere(P(0.435, 0.71, 0.125 * z), 0.03 if not s.dead else 0.001, "glow")
    m.capsule(P(0.43, 0.55, -0.09), P(0.43, 0.55 + 0.02, 0.09), 0.018, 0.018, "eye")
    m.sphere(P(0, 1.1, 0), 0.15, "glow")
    m.hd, m.bk = (P(0, 1.14, 0), R, 0.26), (P(-0.3, 0.7, 0), R, 0.34)
    return m


def forbest(s):
    """A dinner service for forty, saved for best. Nobody was ever good enough. It has got a head now."""
    m = KModel()
    x = lunge(s, 0.26)
    b = 0.04 * s.s
    D = s.dead
    R = rot(pitch=-0.1 * s.atk)
    P = frame(V(x, 0.5 + 0.3 * b - 0.22 * D, 0), R)
    m.ellipsoid(P(-0.12, 0, 0), (0.62, 0.42, 0.5), "a", R=R)                 # the tureen
    m.torus(P(-0.12, 0.12, 0), 0.54, 0.04, "gold", axis=R @ Y3)
    m.ellipsoid(P(-0.12, 0.24, 0), (0.5, 0.26, 0.44), "a", R=R)
    m.sphere(P(-0.12, 0.54, 0), 0.085, "gold")
    for q in range(12):
        t = q * TAU / 12
        m.ellipsoid(P(-0.12 + 0.6 * math.cos(t), -0.03, 0.49 * math.sin(t)), (0.06, 0.09, 0.06), "b", R=R)
    for a, z in ((0.26, 1), (-0.5, 1), (0.26, -1), (-0.5, -1)):
        ph = TAU * (s.t + (0.5 if (a > 0) == (z > 0) else 0))
        lf, sw = (0.1 * max(0, math.sin(ph)), 0.12 * math.cos(ph)) if s.walk else (0, 0)
        f = V(x + a + sw, 0.07 + lf, 0.48 * z)
        m.capsule(P(a, -0.16, 0.34 * z), f + V(-0.04, 0.12, 0), 0.13, 0.1, "a", k=0.02)
        m.ellipsoid(f, (0.16, 0.08, 0.13), "gold")
        for q in (-1, 0, 1):
            m.capsule(f + V(0.1, 0, 0.06 * q), f + V(0.24, -0.04, 0.09 * q), 0.03, 0.008, "metal")   # forks
    n, j = 9, max(s.atk, 0)
    pts = []
    for q in range(n + 1):                                                  # a neck of cups, one in the other
        f = q / n
        px = 0.36 + 0.34 * math.sin(f * 2.4) + 0.42 * j * f
        py = 0.08 + 1.12 * f * (1 - 0.75 * D) + 0.05 * b * f - 0.36 * j * f * f
        pts.append(P(px - 0.16 * f * f * (1 - j), py, 0.1 * math.sin(f * 3 + s.s) * f))
    for q in range(n):
        a, c = pts[q], pts[q + 1]
        ax = unit(c - a)
        r = 0.23 - 0.009 * q
        m.cyl(a, a + ax * 0.16, r * 0.68, "a", r2=r)
        m.torus(a + ax * 0.16, r, 0.022, "gold" if q % 3 == 1 else "b", axis=ax)
    H = pts[-1] + R @ V(0.1, 0.05, 0)
    RH = R @ rot(pitch=0.16 + 0.24 * j - 0.3 * max(-s.atk, 0))
    Q = frame(H, RH)
    m.ellipsoid(Q(0, 0, 0), (0.26, 0.2, 0.22), "a", R=RH)
    m.capsule(Q(0.12, 0.0, 0), Q(0.42, 0.0 + 0.06 * j, 0), 0.14, 0.1, "a", k=0.04)
    m.capsule(Q(0.08, -0.13 - 0.05 * j, 0), Q(0.36, -0.13 - 0.18 * j, 0), 0.09, 0.07, "a", k=0.02)
    m.torus(Q(0.3, 0.0, 0), 0.115, 0.02, "b", axis=RH @ V(1, 0, 0))
    for z in (-1, 1):
        for q in range(4):
            m.capsule(Q(0.18 + 0.075 * q, -0.05, 0.095 * z), Q(0.18 + 0.075 * q, -0.13, 0.095 * z), 0.02, 0.006, "metal")
        m.ellipsoid(Q(0.14, 0.09, 0.15 * z), (0.05, 0.055 if D < 0.5 else 0.01, 0.04), "eye", R=RH)
        m.sphere(Q(0.16, 0.095, 0.17 * z), 0.032 if D < 0.5 else 0.001, "glow")
        m.capsule(Q(-0.08, 0.13, 0.12 * z), Q(-0.34, 0.42, 0.26 * z), 0.035, 0.03, "metal")            # and horns: the good spoons
        m.ellipsoid(Q(-0.38, 0.47, 0.28 * z), (0.1, 0.045, 0.075), "metal", R=RH @ rot(pitch=0.7))
        sp_ = 0.14 * s.s + 0.5 * j
        for q in range(4):                                                  # wings of plates
            t = 0.5 + 0.34 * q
            c = P(-0.2 - 0.17 * q, 0.42 + (0.34 + 0.14 * sp_) * math.sin(t) * (1 + 0.2 * q) * (1 - 0.7 * D), (0.42 + 0.23 * q) * z)
            nrm = rot(roll=z * (0.75 + 0.25 * sp_), pitch=0.5)
            m.capsule(P(-0.2, 0.2, 0.36 * z), c, 0.04, 0.03, "gold")
            dish(m, c, 0.3 - 0.035 * q, "a", nrm, 0.02, "b" if q % 2 else "gold", 0.04)
            m.ellipsoid(c + nrm @ V(0, 0.035, 0), (0.11, 0.012, 0.11), "b", R=nrm)
    for q in range(6):                                                      # tail: saucers on a string
        f = q / 5
        dish(m, P(-0.72 - 0.42 * f, 0.02 + 0.3 * f * f, 0.28 * math.sin(f * 3 + TAU * s.t) * f), 0.2 - 0.02 * q, "a", rot(roll=0.3 * s.s, pitch=1.2 - f), 0.02, "b" if q % 2 else "gold", 0.03)
    for q in range(3):
        f = (s.t + q / 3) % 1
        m.sphere(P(-0.12 + 0.08 * math.sin(6 * f + q), 0.6 + 0.4 * f, 0.06 * math.cos(5 * f + q)), 0.07 * (1 - f) + 0.015, "white")
    m.hd, m.bk = (Q(-0.02, 0.16, 0), RH, 0.2), (P(-0.2, 0.4, 0), R, 0.4)
    return m


def bull(s):
    """Horace. He is wearing slippers. He is doing his very best."""
    m = KModel()
    x = lunge(s, 0.12)
    b = 0.02 * abs(s.s) if s.walk else 0.008 * s.s
    R = rot(pitch=0.04 * s.atk, roll=1.35 * s.dead)
    P = frame(V(x, 0.74 + b - 0.4 * s.dead, 0), R)
    m.ellipsoid(P(0.04, 0.05, 0), (0.55, 0.36, 0.34), "a", R=R)
    m.ellipsoid(P(0.26, 0.17, 0), (0.33, 0.34, 0.32), "a", R=R, k=0.06)
    for q, (a, z) in enumerate(((0.34, 1), (-0.34, 1), (0.34, -1), (-0.34, -1))):
        t = TAU * (s.t + (0.5 if q in (1, 2) else 0))
        sw, lf = (0.11 * math.cos(t), 0.12 * max(math.sin(t), 0)) if s.walk else (0, 0)
        ft = P(a + sw, -0.62 + lf, 0.18 * z)
        m.capsule(P(a, -0.1, 0.17 * z), ft, 0.12, 0.07, "a", k=0.03)
        m.ellipsoid(ft + R @ V(0.04, -0.03, 0), (0.14, 0.075, 0.1), "c", R=R)   # felt slippers
        m.sphere(ft + R @ V(0.14, 0.03, 0), 0.036, "white")
    H = P(0.68 + 0.05 * max(s.atk, 0), 0.24 + 0.02 * s.s, 0)
    RH = R @ rot(pitch=0.2)
    Q = frame(H, RH)
    m.capsule(P(0.4, 0.2, 0), H, 0.24, 0.17, "a", k=0.05)
    m.ellipsoid(Q(0.02, 0.02, 0), (0.2, 0.18, 0.17), "a", R=RH, k=0.03)
    m.ellipsoid(Q(0.2, -0.07, 0), (0.12, 0.105, 0.13), "b", R=RH, k=0.03)
    m.torus(Q(0.31, -0.11, 0), 0.045, 0.014, "gold", axis=RH @ V(0, 0, 1))
    for z in (-1, 1):
        m.sphere(Q(0.3, -0.045, 0.05 * z), 0.022, "eye")
        m.capsule(Q(-0.04, 0.14, 0.1 * z), Q(-0.02, 0.2, 0.28 * z), 0.05, 0.04, "b")
        m.capsule(Q(-0.02, 0.2, 0.28 * z), Q(0.05, 0.36, 0.33 * z), 0.04, 0.03, "b")
        m.sphere(Q(0.055, 0.38, 0.332 * z), 0.05, "white")                   # corks
        m.ellipsoid(Q(-0.09, 0.05, 0.23 * z), (0.045, 0.045, 0.1), "a", R=RH)
        m.capsule(Q(0.1, 0.13, 0.05 * z), Q(0.09, 0.17 + 0.02 * s.s, 0.12 * z), 0.018, 0.012, "eye")
    eyes(m, H, RH, 0.145, 0.05, 0.1, s, 0.034)
    m.torus(P(0.46, 0.18, 0), 0.25, 0.03, "c", axis=unit(H - P(0.4, 0.1, 0)))
    sw = 0.05 * s.s
    m.capsule(P(-0.5, 0.16, 0), P(-0.6, -0.24, sw), 0.036, 0.024, "a")
    m.sphere(P(-0.6, -0.29, sw), 0.062, "b")
    m.hd, m.bk = (Q(0, 0.1, 0), RH, 0.16), (P(0, 0.36, 0), R, 0.3)
    return m


WH, CO = (250, (0.62, 0.995), 0.02), (264, (0.3, 0.66), 0.17)
NEW = {
    "teacrab": sp(teacrab, WH, CO, (62, (0.4, 0.78), 0.13), glow=70, metal=88, mlight=(0.45, 0.95), k=1.1),
    "sugartong": sp(sugartong, WH, (350, (0.44, 0.84), 0.13), (20, (0.5, 0.86), 0.15), glow=85, metal=90, mlight=(0.42, 0.95), k=1.05),
    "cupling": sp(cupling, WH, CO, (8, (0.56, 0.86), 0.12), glow=62, metal=88, mlight=(0.45, 0.95), k=1.05),
    "willowdove": sp(willowdove, WH, CO, (230, (0.5, 0.85), 0.1), glow=230, metal=88, mlight=(0.45, 0.95), k=1.05),
    "gravyhound": sp(gravyhound, WH, (170, (0.36, 0.7), 0.1), (50, (0.3, 0.6), 0.1), glow=60, metal=88, mlight=(0.45, 0.95), k=1.1),
    "mantelcat": sp(mantelcat, WH, (28, (0.42, 0.78), 0.17), (5, (0.6, 0.88), 0.12), glow=90, metal=88, mlight=(0.45, 0.95), k=1.15),
    "mended": sp(mended, (240, (0.56, 0.97), 0.02), CO, (200, (0.4, 0.7), 0.1), glow=85, metal=86, mlight=(0.5, 0.97), k=1.35),
    "forbest": sp(forbest, WH, CO, (12, (0.5, 0.84), 0.14), glow=62, metal=88, mlight=(0.45, 0.97), k=1.7),
    "wl_bull": sp(bull, (40, (0.22, 0.56), 0.06), (70, (0.56, 0.9), 0.05), (15, (0.45, 0.8), 0.16), glow=25, metal=88, mlight=(0.45, 0.95), k=1.25),
}
M.SPECIES.update(NEW)
NEW_HU = {
    "shepherdess": dict(style="staff", outfit="gown", c1=(350, (0.56, 0.95), 0.09), c2=(250, (0.62, 0.99), 0.03), glow=85, metal=88, mlight=(0.45, 0.95), hat="strawhat", fhair="long", hc=(95, (0.7, 0.97), 0.09), weapon="crook", skinhue=300, trim="metal", sex="f"),
    "cabinetknight": dict(style="slash", outfit="plate", c1=(250, (0.6, 0.99), 0.02), c2=(264, (0.3, 0.66), 0.17), glow=230, metal=88, mlight=(0.45, 0.95), hat="fullhelm", weapon="sword", off="tower", pads="big", trim="metal"),
}
FOLK = {
    "wl_keeper": one((264, (0.24, 0.56), 0.12), (250, (0.7, 0.99), 0.02), GREY, hat="nightcap", fhair="bun", outfit="gown", back="pack", glow=230),
    "wl_mender": one((88, (0.36, 0.74), 0.09), (20, (0.4, 0.7), 0.1), GREY, hat="goggles", fhair="bun", outfit="robe", glow=88),
    "wl_steep": one((150, (0.26, 0.6), 0.08), (62, (0.5, 0.84), 0.12), RUST, sex="m", hat="gambler", outfit="coat", glow=62),
    "wl_linnet": one((264, (0.4, 0.8), 0.14), (250, (0.7, 0.99), 0.02), (264, (0.24, 0.5), 0.12), sex="f", outfit="gown", hat="circlet", fhair="long", glow=230, skinhue=264),
    "wl_rill": one((264, (0.32, 0.7), 0.15), (250, (0.7, 0.99), 0.02), (264, (0.2, 0.46), 0.12), sex="m", outfit="robe", glow=230, skinhue=264),
    "wl_pim": one((20, (0.46, 0.84), 0.15), (88, (0.6, 0.95), 0.12), STRAW, sex="m", hat="hood", outfit="tunic", glow=20),
    "wl_gran": one((330, (0.34, 0.7), 0.1), (88, (0.6, 0.95), 0.09), GREY, fhair="bun", outfit="gown", glow=330),
}
M.HUMANOID.update(NEW_HU)
M.NPCS.update(FOLK)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*NEW, *NEW_HU, *FOLK])
