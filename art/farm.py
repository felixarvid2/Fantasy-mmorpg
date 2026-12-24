"""Farmyard animals for the scripted scenes. `python farm.py [names]` renders, `python farm.py preview out.png sp:goose:idle:0:2 ...`."""
import sys

import monsters as M
from bestiary import *


def fowl(s, neck=0.42, body=1.0, comb=False, hat=False):
    """A goose, or with less neck and more temper, a hen."""
    m = KModel()
    x = lunge(s, 0.2)
    b = 0.04 * abs(s.s) if s.walk else 0.008 * s.s
    waddle = 0.13 * s.s if s.walk else 0
    R = rot(pitch=0.06 - 0.12 * s.atk, roll=waddle + 1.35 * s.dead)
    c = V(x, 0.36 + b - 0.14 * s.dead, 0)
    P = frame(c, R)
    m.ellipsoid(P(0, 0, 0), (0.29 * body, 0.2 * body, 0.19 * body), "a", R=R @ rot(pitch=0.16))
    m.ellipsoid(P(0.13, 0.03, 0), (0.16 * body, 0.17 * body, 0.155 * body), "a", R=R, k=0.05)
    fan = 5 if comb else 3
    for q in range(fan):                                                   # tail
        u = (q - (fan - 1) / 2) / max(1, (fan - 1) / 2)
        m.capsule(P(-0.22 * body, 0.06, 0.03 * u), P(-0.4 * body, (0.3 if comb else 0.15) - 0.04 * abs(u), 0.1 * u), 0.05, 0.03, "b" if comb else "a", k=0.02)
    for z in (-1, 1):                                                      # wings, half open when cross
        op = 0.5 * max(s.atk, 0) + (0.12 * abs(s.s) if s.walk else 0) + 0.7 * s.hurt
        RW = R @ rot(roll=op * z * 1.4, pitch=0.12)
        m.ellipsoid(P(-0.03, 0.05 + 0.16 * op, (0.185 + 0.13 * op) * body * z), (0.21 * body, 0.12 * body, 0.045), "b", R=RW)
        m.ellipsoid(P(-0.17, 0.03 + 0.18 * op, (0.175 + 0.16 * op) * body * z), (0.13 * body, 0.065 * body, 0.035), "c", R=RW)
        t = TAU * (s.t + (0.5 if z > 0 else 0))
        sw, lf = (0.13 * math.cos(t), 0.08 * max(math.sin(t), 0)) if s.walk else (0, 0)
        hip, ft = P(0.0, -0.12, 0.09 * z), P(sw, -0.33 + lf, 0.1 * z)
        m.capsule(hip, ft, 0.035, 0.024, "gold")
        for q in (-1, 0, 1):
            m.capsule(ft, ft + V(0.1, -0.012, 0.045 * q), 0.022, 0.018, "gold")
    peck = max(s.atk, 0)
    H = P(0.27 + 0.2 * peck + 0.02 * s.s, 0.12 + neck - neck * 0.75 * peck, 0)
    mid = P(0.3 - 0.07 * (neck > 0.3) + 0.14 * peck, 0.1 + neck * 0.5, 0)
    m.capsule(P(0.2, 0.07, 0), mid, 0.105 if comb else 0.085, 0.08 if comb else 0.062, "a", k=0.04)
    m.capsule(mid, H, 0.08 if comb else 0.062, 0.07, "a", k=0.03)
    RH = R @ rot(pitch=0.5 * peck)
    Q = frame(H, RH)
    m.ellipsoid(Q(0.02, 0.02, 0), (0.105, 0.088, 0.082), "a", R=RH, k=0.02)
    m.capsule(Q(0.1, 0.0, 0), Q(0.2 if comb else 0.25, -0.02, 0), 0.048, 0.02 if comb else 0.036, "gold")
    m.sphere(Q(0.1, 0.035, 0), 0.04, "gold", k=0.01)
    for z in (-1, 1):
        m.sphere(Q(0.06, 0.045, 0.066 * z), 0.023, "eye")
        m.sphere(Q(0.072, 0.053, 0.078 * z), 0.009, "white")
    if comb:
        for q in range(4):
            m.sphere(Q(-0.05 + 0.045 * q, 0.105 + 0.02 * (q % 2), 0), 0.036, "glow")
        for z in (-1, 1):
            m.ellipsoid(Q(0.11, -0.075, 0.022 * z), (0.022, 0.045, 0.018), "glow", R=RH)
    if hat:                                                                # a hat of office
        m.cyl(Q(0.0, 0.085, 0), Q(-0.004, 0.105, 0), 0.15, "metal")
        m.cyl(Q(0.0, 0.1, 0), Q(-0.02, 0.25, 0), 0.09, "metal", r2=0.1)
        m.torus(Q(-0.005, 0.12, 0), 0.094, 0.017, "glow", axis=RH @ V(0, 1, 0))
    m.hd, m.bk = (H, RH, 0.1), (P(-0.06, 0.16, 0), R, 0.18)
    return m


def goose(s):
    return fowl(s)


def hatgoose(s):
    return fowl(s, hat=True)


def hen(s):
    return fowl(s, neck=0.24, body=1.1, comb=True)


def cow(s):
    """Two horns, four feet, no plans."""
    m = KModel()
    x = lunge(s, 0.16)
    b = 0.03 * abs(s.s) if s.walk else 0.006 * s.s
    R = rot(pitch=0.05 * s.atk, roll=1.35 * s.dead)
    c = V(x, 0.62 + b - 0.32 * s.dead, 0)
    P = frame(c, R)
    m.ellipsoid(P(0, 0, 0), (0.46, 0.26, 0.25), "a", R=R)
    m.box(P(0, 0.03, 0), (0.34, 0.17, 0.17), "a", R=R, r=0.1, k=0.05)
    for a, y, z, r in ((0.2, 0.14, 0.17, 0.12), (-0.18, 0.02, 0.215, 0.13), (-0.28, 0.17, -0.12, 0.13), (0.1, 0.0, -0.22, 0.12), (-0.02, 0.2, 0.05, 0.11)):
        m.ellipsoid(P(a, y, z), (r, r * 0.8, r * 0.55), "b", R=R)          # maps of places nobody has been
    m.ellipsoid(P(-0.16, -0.23, 0), (0.12, 0.08, 0.1), "c", R=R)
    for q, (a, z) in enumerate(((0.29, 1), (-0.31, 1), (0.29, -1), (-0.31, -1))):
        t = TAU * (s.t + (0.5 if q in (1, 2) else 0))
        sw, lf = (0.14 * math.cos(t), 0.08 * max(math.sin(t), 0)) if s.walk else (0, 0)
        ft = P(a + sw, -0.55 + lf, 0.15 * z)
        m.capsule(P(a, -0.1, 0.14 * z), ft, 0.095, 0.066, "a", k=0.02)
        m.cyl(ft, ft - R @ V(0, 0.06, 0), 0.074, "eye")
    gz = 0.24 * (s.idle and s.i in (1, 2))                                 # a look at the grass
    H = P(0.6 + 0.08 * max(s.atk, 0), 0.2 - gz * 0.4 - 0.2 * max(s.atk, 0), 0)
    RH = R @ rot(pitch=0.25 + gz + 0.4 * max(s.atk, 0))
    Q = frame(H, RH)
    m.capsule(P(0.36, 0.08, 0), H, 0.165, 0.12, "a", k=0.04)
    m.ellipsoid(Q(0.02, 0.02, 0), (0.17, 0.145, 0.14), "a", R=RH, k=0.03)
    m.ellipsoid(Q(0.0, 0.05, 0.09), (0.12, 0.11, 0.06), "b", R=RH)
    m.ellipsoid(Q(0.18, -0.045, 0), (0.105, 0.09, 0.115), "c", R=RH, k=0.03)
    for z in (-1, 1):
        m.sphere(Q(0.275, -0.03, 0.045 * z), 0.02, "eye")
        m.sphere(Q(0.105, 0.07, 0.115 * z), 0.032, "eye")
        m.sphere(Q(0.12, 0.085, 0.137 * z), 0.012, "white")
        m.ellipsoid(Q(-0.07, 0.06, 0.2 * z), (0.045, 0.04, 0.09), "b", R=RH)
        m.capsule(Q(-0.06, 0.13, 0.07 * z), Q(-0.05, 0.25, 0.13 * z), 0.034, 0.012, "gold")
    m.torus(P(0.42, 0.1, 0), 0.165, 0.024, "glow", axis=unit(H - P(0.36, 0.02, 0)))
    m.sphere(P(0.5, -0.06, 0), 0.055, "gold")
    sway = 0.12 * s.s
    m.capsule(P(-0.44, 0.1, 0), P(-0.55, -0.2, sway), 0.03, 0.022, "a")
    m.sphere(P(-0.55, -0.24, sway), 0.052, "b")
    m.hd, m.bk = (H, RH, 0.14), (P(-0.04, 0.22, 0), R, 0.24)
    return m


def cat(s):
    """It was here first."""
    m = KModel()
    x = lunge(s, 0.22)
    b = 0.03 * abs(s.s) if s.walk else 0.006 * s.s
    R = rot(pitch=0.1 * s.atk, roll=1.4 * s.dead)
    c = V(x, 0.3 + b - 0.12 * s.dead, 0)
    P = frame(c, R)
    m.ellipsoid(P(-0.02, 0, 0), (0.25, 0.125, 0.12), "a", R=R)
    m.ellipsoid(P(0.13, 0.0, 0), (0.12, 0.13, 0.115), "a", R=R, k=0.04)
    m.ellipsoid(P(0.2, -0.03, 0), (0.07, 0.09, 0.08), "c", R=R, k=0.02)
    for q in range(3):
        m.torus(P(-0.14 + 0.11 * q, 0.0, 0), 0.121, 0.013, "b", axis=R @ V(1, 0, 0))
    for q, (a, z) in enumerate(((0.16, 1), (-0.18, 1), (0.16, -1), (-0.18, -1))):
        t = TAU * (s.t + (0.5 if q in (1, 2) else 0))
        sw, lf = (0.12 * math.cos(t), 0.07 * max(math.sin(t), 0)) if s.walk else (0, 0)
        ft = P(a + sw, -0.255 + lf, 0.075 * z)
        m.capsule(P(a, -0.05, 0.075 * z), ft, 0.055, 0.036, "a", k=0.015)
        m.sphere(ft + V(0.02, 0, 0), 0.042, "c")
    H = P(0.29 + 0.06 * max(s.atk, 0), 0.19 + 0.012 * s.s, 0)
    RH = R @ rot(pitch=0.1)
    Q = frame(H, RH)
    m.ellipsoid(H, (0.135, 0.12, 0.14), "a", R=RH, k=0.03)
    m.ellipsoid(Q(0.105, -0.04, 0), (0.05, 0.038, 0.062), "c", R=RH, k=0.01)
    m.sphere(Q(0.152, -0.02, 0), 0.016, "eye")
    for z in (-1, 1):
        m.ellipsoid(Q(0.115, 0.03, 0.06 * z), (0.02, 0.034, 0.028), "glow", R=RH)
        m.ellipsoid(Q(0.133, 0.03, 0.06 * z), (0.01, 0.028, 0.01), "eye", R=RH)
        m.capsule(Q(-0.01, 0.09, 0.08 * z), Q(-0.02, 0.2, 0.105 * z), 0.05, 0.008, "a")
        m.capsule(Q(0.02, 0.1, 0.082 * z), Q(0.0, 0.16, 0.1 * z), 0.026, 0.008, "c")
    pts = [P(-0.24, 0.03, 0), P(-0.37, 0.12, 0.03 * s.s), P(-0.4, 0.28, 0.07 * s.s), P(-0.33, 0.41, 0.13 * s.s)]
    for i, (u, v) in enumerate(zip(pts, pts[1:])):
        m.capsule(u, v, 0.042, 0.038, "b" if i == 1 else "a", k=0.012)
    m.hd, m.bk = (H, RH, 0.12), (P(-0.04, 0.11, 0), R, 0.13)
    return m


def magpie(s):
    """Black, white, long in the tail, and it has got something of yours."""
    m = KModel()
    x = lunge(s, 0.14)
    b = 0.06 * abs(s.s) if s.walk else 0.008 * s.s
    R = rot(pitch=0.12 - 0.35 * max(s.atk, 0) + (0.4 if s.idle and s.i in (1, 2) else 0) * 0.5, roll=1.4 * s.dead)
    c = V(x, 0.36 + b - 0.2 * s.dead, 0)
    P = frame(c, R)
    m.ellipsoid(P(0, 0, 0), (0.23, 0.17, 0.165), "b", R=R)
    m.ellipsoid(P(0.05, 0.07, 0), (0.17, 0.12, 0.155), "a", R=R, k=0.03)
    fl = 0.5 * max(s.atk, 0) + (0.25 * abs(s.s) if s.walk else 0)
    for z in (-1, 1):
        m.ellipsoid(P(-0.05, 0.05 + fl * 0.22, (0.15 + fl * 0.12) * z), (0.2, 0.1, 0.045), "a", R=R @ rot(roll=-(0.15 + fl) * z))
        m.ellipsoid(P(0.03, 0.06 + fl * 0.22, (0.185 + fl * 0.12) * z), (0.09, 0.055, 0.02), "b", R=R @ rot(roll=-(0.15 + fl) * z))
        t = TAU * (s.t + (0.5 if z > 0 else 0))
        ft = V(x + 0.02 + (0.09 * math.cos(t) if s.walk else 0), 0.02 + (0.05 * max(math.sin(t), 0) if s.walk else 0), 0.075 * z)
        m.capsule(P(0, -0.12, 0.07 * z), ft, 0.02, None, "eye")
        m.capsule(ft, ft + V(0.09, 0, 0.02 * z), 0.018, None, "eye")
    tip = P(-0.66, 0.1 + 0.05 * s.s, 0)
    m.capsule(P(-0.18, 0.03, 0), tip, 0.06, 0.035, "a", k=0.02)
    m.capsule(P(-0.3, 0.075, 0), tip + R @ V(0, 0.03, 0), 0.03, 0.02, "c")
    H = P(0.2, 0.2, 0)
    m.sphere(H, 0.125, "a", k=0.03)
    Q = frame(H, R)
    m.cyl(Q(0.1, -0.01, 0), Q(0.27, -0.035, 0), 0.042, "eye", r2=0.008)
    for z in (-1, 1):
        m.sphere(Q(0.07, 0.035, 0.085 * z), 0.03, "glow")
        m.sphere(Q(0.085, 0.037, 0.103 * z), 0.018, "eye")
    m.torus(Q(0.24, -0.09, 0), 0.05, 0.014, "metal")
    m.hd, m.bk = (H, R, 0.12), (P(-0.02, 0.14, 0), R, 0.14)
    return m


sp, LT, DK = M.sp, (0.6, 0.99), M.DK
FARM = {
    "goose": sp(goose, (240, LT, 0.012), (240, (0.5, 0.94), 0.02), (250, (0.4, 0.8), 0.025), glow=25, k=1.15),
    "hatgoose": sp(hatgoose, (240, LT, 0.012), (240, (0.5, 0.94), 0.02), (250, (0.4, 0.8), 0.025), glow=25, k=1.15, metal=280, mlight=(0.14, 0.52)),
    "hen": sp(hen, (55, (0.5, 0.95), 0.07), (35, (0.3, 0.72), 0.12), (25, (0.2, 0.5), 0.09), glow=25, k=1.2),
    "magpie": sp(magpie, (262, (0.14, 0.42), 0.05), (240, LT, 0.012), (190, (0.34, 0.8), 0.12), glow=90, metal=85, k=1.15),
    "cow": sp(cow, (70, LT, 0.02), (40, (0.18, 0.46), 0.05), (15, (0.55, 0.88), 0.09), glow=25, k=1.05),
    "cat": sp(cat, (62, (0.4, 0.86), 0.14), (45, (0.26, 0.58), 0.12), (80, (0.7, 0.98), 0.04), glow=135, k=1.05),
}
M.SPECIES.update(FARM)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or list(FARM))
