"""Those who come when they are called: a falcon, a guest, something in a jar, and a stag out of the morning. Not monsters.
`python guests.py [names]` renders, `python guests.py preview out.png sp:spiritstag:idle:0:2 ...` shows a few frames."""
import sys

import monsters as M
from gloam import sheetghost
from bestiary import *


def falcon(s):
    m = KModel()
    c = V(0.3 * max(s.atk, 0) - 0.1 * s.hurt, 0.95 + 0.06 * s.s - 0.75 * s.dead - 0.25 * max(s.atk, 0), 0)
    R = rot(pitch=0.12 + 0.55 * max(s.atk, 0), roll=1.0 * s.dead)
    P = frame(c, R)
    m.ellipsoid(P(0, 0, 0), (0.25, 0.135, 0.13), "a", R=R)
    m.ellipsoid(P(0.07, -0.035, 0), (0.17, 0.115, 0.115), "b", R=R, k=0.02)
    for q in range(4):
        m.sphere(P(0.17 - 0.08 * q, -0.12 - 0.01 * (q % 2), 0.05 * (1 if q % 2 else -1)), 0.022, "a")
    H = P(0.27, 0.1, 0)
    m.sphere(H, 0.12, "a", k=0.04)
    Q = frame(H, R)
    m.ellipsoid(Q(0.05, -0.04, 0), (0.08, 0.06, 0.085), "b", R=R, k=0.02)
    m.capsule(Q(0.1, 0.0, 0), Q(0.19, -0.02, 0), 0.04, 0.022, "gold")
    m.capsule(Q(0.19, -0.02, 0), Q(0.2, -0.075, 0), 0.022, 0.006, "gold")
    fl = [0.75, 0.2, -0.45, -0.1, 0.45, 0.75][s.i % 6] if s.walk or s.anim == "attack" else 0.32 + 0.4 * s.c
    if s.dead:
        fl = -0.6
    for z in (-1, 1):
        m.sphere(Q(0.075, 0.03, 0.083 * z), 0.03, "eye")
        m.sphere(Q(0.095, 0.04, 0.09 * z), 0.013, "glow")
        m.capsule(Q(0.07, -0.02, 0.09 * z), Q(0.04, -0.09, 0.085 * z), 0.018, 0.01, "c")
        sh, el, tip = P(0.06, 0.06, 0.1 * z), P(0.13, 0.1 + 0.28 * fl, 0.42 * z), P(-0.04, 0.1 + 0.62 * fl, 0.86 * z)
        m.capsule(sh, el, 0.05, 0.036, "a")
        m.capsule(el, tip, 0.036, 0.014, "a")
        for a, b, w, mt in ((sh, el, 0.17, "a"), (el, tip, 0.13, "c")):
            m.ellipsoid((a + b) / 2 + R @ V(-w * 0.75, -0.02, 0), (np.linalg.norm(b - a) * 0.58, 0.018, w), mt, R=basis(b - a, V(0, 1, 0)))
        for q in range(4):
            f = q / 3
            a = el * (1 - f) + tip * f
            m.capsule(a, a + R @ V(-0.24 + 0.05 * f, -0.02, 0.1 * z), 0.034, 0.012, "c")
        m.capsule(P(-0.02, -0.1, 0.06 * z), P(0.08 * max(s.atk, 0) - 0.03, -0.2, 0.07 * z), 0.03, 0.022, "b")
        for q in (-1, 0, 1):
            a = P(0.08 * max(s.atk, 0) - 0.03, -0.2, 0.07 * z)
            m.capsule(a, a + R @ V(0.055, -0.05, 0.03 * q), 0.014, 0.004, "gold")
    for q in (-1, 0, 1):
        m.capsule(P(-0.2, 0, 0.02 * q), P(-0.46, 0.0 - 0.02 * abs(q), 0.09 * q), 0.05, 0.035, "a" if q else "c", k=0.01)
    m.torus(P(0.02, -0.16, 0), 0.05, 0.012, "gold", axis=R @ V(1, 0, 0))
    m.hd, m.bk = (H, R, 0.12), (P(-0.1, 0.1, 0), R, 0.14)
    return m


def stag(s):
    m = KModel()
    x = lunge(s, 0.3)
    b = 0.06 * abs(s.s) if s.walk else 0.012 * s.s
    R = rot(pitch=0.14 * s.atk + (0.06 * s.c if s.walk else 0), roll=1.35 * s.dead)
    c = V(x, 0.78 + b - 0.48 * s.dead, 0)
    P = frame(c, R)
    m.ellipsoid(P(0, 0, 0), (0.41, 0.19, 0.17), "a", R=R)
    m.ellipsoid(P(0.24, 0.03, 0), (0.19, 0.21, 0.17), "a", R=R, k=0.04)
    for q in range(6):
        a = q * 1.1
        m.sphere(P(-0.28 + 0.1 * q, 0.12 + 0.03 * math.sin(a * 2), 0.09 * math.cos(a * 1.9)), 0.03, "glow")
    for q, (a, z) in enumerate(((0.26, 1), (-0.29, 1), (0.26, -1), (-0.29, -1))):
        t = TAU * (s.t + (0.5 if q in (1, 2) else 0))
        sw, lf = (0.24 * math.cos(t), 0.14 * max(math.sin(t), 0)) if s.walk else (0, 0)
        kn, ft = P(a + sw * 0.5 + (0.02 if a > 0 else -0.05), -0.38 + lf, 0.1 * z), P(a + sw, -0.73 + lf * 1.3, 0.1 * z)
        m.capsule(P(a, -0.06, 0.09 * z), kn, 0.08, 0.04, "a")
        m.capsule(kn, ft, 0.038, 0.03, "b")
        m.capsule(ft, ft + V(0.03, 0.0, 0), 0.042, 0.036, "glow")
    H = P(0.52 + 0.12 * max(s.atk, 0), 0.5 - 0.34 * max(s.atk, 0) + 0.02 * s.s, 0)
    RH = R @ rot(pitch=0.25 - 1.0 * max(s.atk, 0))
    Q = frame(H, RH)
    m.capsule(P(0.29, 0.1, 0), H, 0.13, 0.085, "a", k=0.03)
    for q in range(5):
        f = q / 4
        m.capsule(P(0.29, 0.1, 0) * (1 - f) + H * f + R @ V(0.08, -0.05, 0), P(0.29, 0.1, 0) * (1 - f) + H * f + R @ V(0.13, -0.2 + 0.08 * f, 0), 0.055, 0.02, "b", k=0.02)
    m.ellipsoid(Q(0, 0.02, 0), (0.13, 0.1, 0.095), "a", R=RH)
    m.capsule(Q(0.08, -0.01, 0), Q(0.23, -0.05, 0), 0.07, 0.05, "b", k=0.03)
    m.sphere(Q(0.275, -0.035, 0), 0.032, "eye")
    for z in (-1, 1):
        m.sphere(Q(0.075, 0.05, 0.08 * z), 0.028, "glow")
        m.ellipsoid(Q(-0.08, 0.06, 0.15 * z), (0.04, 0.03, 0.09), "a", R=RH)
        a, e, t = Q(-0.03, 0.09, 0.05 * z), Q(-0.16, 0.38, 0.23 * z), Q(-0.02, 0.68, 0.36 * z)
        m.capsule(a, e, 0.032, 0.026, "c")
        m.capsule(e, t, 0.026, 0.012, "c")
        for u, v in ((a * 0.5 + e * 0.5, Q(0.12, 0.4, 0.17 * z)), (e, Q(-0.28, 0.58, 0.24 * z)), (e * 0.55 + t * 0.45, Q(0.12, 0.62, 0.42 * z))):
            m.capsule(u, v, 0.022, 0.009, "c")
            m.sphere(v, 0.024, "glow")
        m.sphere(t, 0.028, "glow")
    m.capsule(P(-0.4, 0.06, 0), P(-0.5, -0.02, 0), 0.06, 0.03, "b", k=0.02)
    m.hd, m.bk = (H, RH, 0.12), (P(-0.1, 0.12, 0), R, 0.18)
    return m


def jar(s):
    """It lives in a jar. The jar has feet. Nobody designed this."""
    m = KModel()
    x = lunge(s, 0.26)
    b = 0.05 * abs(s.s) if s.walk else 0.0
    R = rot(roll=(0.13 * s.s if s.walk else 0) + 1.45 * s.dead, pitch=0.25 * s.atk)
    c = V(x, 0.46 + b - 0.16 * s.dead, 0)
    P = frame(c, R)
    sq = 0.04 * s.c
    m.cyl(P(0, -0.27, 0), P(0, -0.21, 0), 0.25, "metal")
    m.capsule(P(0, -0.12, 0), P(0, 0.05, 0), 0.245, 0.235, "c")
    for y, r in ((-0.2, 0.25), (0.23, 0.17), (0.28, 0.17)):
        m.torus(P(0, y, 0), r, 0.026, "metal", axis=R @ V(0, 1, 0))
    top = P(0, 0.4 + sq + 0.06 * max(s.atk, 0), 0)
    m.capsule(P(0, 0.2, 0), top, 0.15, 0.2, "a", k=0.03)         # what leans out over the rim
    Q = frame(top, R)
    m.sphere(Q(0.03, 0.12, -0.13), 0.07, "a", k=0.05)
    m.sphere(Q(-0.05, 0.15, 0.1), 0.055, "a", k=0.05)
    for q in range(4):
        m.sphere(P(0.2 * math.cos(q * 1.6), -0.12 + 0.09 * q + 0.02 * s.s, 0.2 * math.sin(q * 1.6)), 0.035, "glow")
    for z in (-1, 1):
        m.ellipsoid(Q(0.17, 0.02, 0.085 * z), (0.035, 0.06, 0.045), "eye", R=R)
        m.sphere(Q(0.2, 0.045, 0.075 * z), 0.017, "white")
        up = 0.25 * max(-s.atk, 0)
        h = P(0.2 + 0.24 * max(s.atk, 0), 0.24 + up + 0.05 * s.s * z, 0.3 * z)
        m.capsule(P(0.02, 0.27, 0.13 * z), h, 0.06, 0.055, "a", k=0.02)
        m.sphere(h, 0.075, "a", k=0.02)
        t = TAU * (s.t + (0.5 if z > 0 else 0))
        f = V(x + (0.14 * math.cos(t) if s.walk else 0), 0.05 + (0.08 * max(math.sin(t), 0) if s.walk else 0), 0.12 * z)
        if not s.dead:
            m.capsule(P(0, -0.26, 0.12 * z), f, 0.045, 0.045, "metal")
            m.ellipsoid(f + V(0.04, 0, 0), (0.1, 0.05, 0.065), "b")
    m.ellipsoid(Q(0.19, -0.06, 0), (0.02, 0.015 + 0.03 * max(s.atk, 0), 0.04), "eye", R=R)
    m.box(P(0.235, -0.05, 0), (0.02, 0.07, 0.1), "white", R=R, r=0.01)
    m.capsule(P(0.258, -0.05, -0.05), P(0.258, -0.05, 0.05), 0.012, None, "b")
    m.hd, m.bk = (top, R, 0.2), (P(-0.2, 0, 0), R, 0.2)
    return m


NEW = {
    "spiritfalcon": sp(falcon, (50, (0.26, 0.74), 0.1), (85, (0.62, 0.98), 0.05), (30, (0.2, 0.52), 0.08), glow=90, k=1.05),
    "spiritgeist": sp(sheetghost, (225, (0.48, 0.97), 0.08), (300, (0.36, 0.78), 0.12), glow=80, k=0.98, metal=80, mlight=(0.3, 0.9)),
    "spiritjar": sp(jar, (145, (0.4, 0.95), 0.17), (60, (0.3, 0.66), 0.09), (195, (0.5, 0.96), 0.07), glow=110, k=1.0, metal=70, mlight=(0.34, 0.96)),
    "spiritstag": sp(stag, (85, (0.5, 0.98), 0.07), (60, (0.7, 0.99), 0.03), (90, (0.5, 0.96), 0.13), glow=95, k=1.12),
}
M.SPECIES.update(NEW)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        preview(sys.argv[2], sys.argv[3:])
    else:
        main(sys.argv[1:] or [*NEW])
