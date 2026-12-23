"""Fourth book of monsters: Gloamwick, the village where it is always a quarter past dusk.
`python gloam.py [names]` renders, `python gloam.py preview out.png sp:pumpling:idle:0:2 ...` shows a few frames."""
import sys

import monsters as M
from bestiary import *


def carved(m, P, R, r, body="a", face="glow", grin=0.0, k=1.0):
    """A ribbed pumpkin with a carved, lit face looking along +x."""
    for q in range(8):
        a = q * TAU / 8 + TAU / 16
        m.ellipsoid(P(0.42 * r * math.cos(a), 0, 0.42 * r * math.sin(a)), (0.62 * r, 0.8 * r * k, 0.62 * r), body, k=0.012, R=R)
    m.capsule(P(0, 0.7 * r * k, 0), P(-0.12 * r, 1.12 * r * k, 0.06 * r), 0.13 * r, 0.09 * r, "c", k=0.02)
    f = 0.93 * r
    for z in (-1, 1):
        m.capsule(P(f, 0.3 * r, 0.44 * r * z), P(f + 0.05 * r, 0.12 * r, 0.2 * r * z), 0.12 * r, 0.07 * r, face)
        m.capsule(P(f - 0.02 * r, 0.12 * r, 0.42 * r * z), P(f + 0.05 * r, 0.12 * r, 0.22 * r * z), 0.08 * r, 0.07 * r, face)
    pts = [(-0.5, -0.12), (-0.3, -0.34), (-0.1, -0.24), (0.1, -0.38), (0.3, -0.24), (0.5, -0.12)]
    for (z0, y0), (z1, y1) in zip(pts, pts[1:]):
        m.capsule(P(f - 0.12 * r * abs(z0) * 2, (y0 - grin * 0.1) * r, z0 * r), P(f - 0.12 * r * abs(z1) * 2, (y1 - grin * 0.1) * r, z1 * r), (0.075 + 0.05 * grin) * r, None, face)


def pumpling(s):
    m = KModel()
    x = lunge(s, 0.26)
    hop = 0.16 * abs(s.s) if s.walk else 0.015 * s.s
    R = rot(pitch=0.25 * s.atk + (0.1 * s.c if s.walk else 0), roll=1.2 * s.dead)
    c = V(x, 0.36 + hop + 0.12 * max(s.atk, 0) - 0.08 * s.dead, 0)
    P = frame(c, R)
    carved(m, P, R, 0.34, grin=max(s.atk, 0))
    for q, (a, b) in enumerate(((0.5, 1), (-0.6, 1), (0.5, -1), (-0.6, -1))):
        t = TAU * (s.t + q * 0.25)
        ft = V(x + 0.24 * a + (0.08 * math.cos(t) if s.walk else 0), 0.03 + hop * 0.6, 0.26 * b)
        md = c + V(0.26 * a, -0.2, 0.34 * b)
        m.capsule(c + R @ V(0.12 * a, -0.22, 0.12 * b), md, 0.045, 0.04, "c", k=0.02)
        m.capsule(md, ft, 0.04, 0.05, "c", k=0.02)
    m.capsule(P(-0.02, 0.32, 0.02), P(0.12, 0.44, 0.16), 0.022, 0.014, "c")
    m.ellipsoid(P(0.14, 0.43, 0.24), (0.1, 0.02, 0.08), "c", R=R @ rot(roll=0.4))
    m.hd, m.bk = (P(0, 0.22, 0), R, 0.24), (P(-0.06, 0, 0), R, 0.3)
    return m


def sheetghost(s):
    """A bedsheet with nobody in it, out looking for whoever was."""
    m = KModel()
    x = lunge(s, 0.22)
    c = V(x, 0.7 + 0.05 * s.s - 0.45 * s.dead, 0)
    R = rot(pitch=0.14 * s.atk, yaw=0.06 * s.c)
    P = frame(c, R)
    tr = 0.14 if s.walk else 0.03
    m.ellipsoid(P(0, 0.13, 0), (0.23, 0.25, 0.22), "a", R=R)
    m.capsule(P(0, 0.06, 0), P(-tr * 0.5, -0.24, 0), 0.215, 0.26, "a", k=0.05)
    for q in range(9):
        a = q * TAU / 9
        r = 0.25
        b = P(-tr * 0.6 + r * math.cos(a), -0.3, r * math.sin(a))
        m.capsule(b, b + V(-tr + 0.05 * math.cos(a), -0.15 + 0.05 * math.sin(TAU * s.t + a * 2), 0.05 * math.sin(a)), 0.09, 0.05, "a", k=0.035)
        m.capsule(P(0.19 * math.cos(a), 0, 0.19 * math.sin(a)), b, 0.03, 0.035, "b" if q % 2 else "a", k=0.03)
    for z in (-1, 1):
        m.ellipsoid(P(0.2, 0.14, 0.085 * z), (0.045, 0.075, 0.052), "eye", R=R)
        m.sphere(P(0.235, 0.16, 0.075 * z), 0.016, "glow")
    m.ellipsoid(P(0.215, -0.02 - 0.03 * max(s.atk, 0), 0), (0.04, 0.03 + 0.06 * max(s.atk, 0), 0.045), "eye", R=R)
    for z in (-1, 1):
        up = 0.2 * max(-s.atk, 0)
        h = P(0.26 + 0.16 * max(s.atk, 0), -0.02 + up + 0.03 * s.s * z, 0.25 * z)
        m.capsule(P(0.02, 0.0, 0.18 * z), h, 0.075, 0.06, "a", k=0.04)
        m.capsule(h, h + V(0.02, -0.12, 0.01 * z), 0.06, 0.035, "a", k=0.03)
    L = P(0.34 + 0.16 * max(s.atk, 0), -0.24 + 0.2 * max(-s.atk, 0), 0.25) + V(0.04 * s.s, 0, 0)
    m.capsule(L + V(-0.02, 0.18, 0), L + V(0, 0.1, 0), 0.012, None, "metal")
    m.cyl(L + V(0, 0.07, 0), L + V(0, 0.12, 0), 0.09, "metal", r2=0.03)
    m.sphere(L, 0.075, "glow")
    m.cyl(L + V(0, -0.1, 0), L + V(0, -0.07, 0), 0.085, "metal")
    for q in range(4):
        a = q * TAU / 4 + 0.6
        m.capsule(L + V(0.075 * math.cos(a), -0.08, 0.075 * math.sin(a)), L + V(0.075 * math.cos(a), 0.08, 0.075 * math.sin(a)), 0.011, None, "metal")
    m.hd, m.bk = (P(0, 0.16, 0), R, 0.23), (P(-0.06, -0.05, 0), R, 0.24)
    return m


def scarecrow(s):
    """Hops on its one pole. The crows have stopped worrying and started taking notes."""
    m = KModel()
    x = lunge(s, 0.24)
    hop = 0.14 * abs(s.s) if s.walk else 0
    sw = 0.08 * s.s + 0.2 * s.atk
    R = rot(pitch=sw, roll=1.35 * s.dead + (0.07 * s.c if s.idle else 0))
    c = V(x, 0.62 + hop - 0.45 * s.dead, 0)
    P = frame(c, R)
    m.cyl(P(0, 0.2, 0), P(0, -0.6, 0), 0.04, "b")
    m.capsule(P(0, 0.12, 0), P(0, -0.12, 0), 0.16, 0.19, "a", k=0.03)
    for q in range(7):
        a = q * TAU / 7
        m.capsule(P(0.14 * math.cos(a), -0.2, 0.14 * math.sin(a)), P(0.23 * math.cos(a), -0.4 - 0.04 * (q % 2), 0.23 * math.sin(a)), 0.055, 0.025, "a", k=0.02)
    m.torus(P(0, -0.12, 0), 0.19, 0.025, "gold", axis=R @ V(0, 1, 0))
    m.box(P(0.16, 0.06, 0.08), (0.03, 0.06, 0.05), "c", R=R, r=0.01)
    for z in (-1, 1):
        w = 0.42 * max(s.atk, 0)
        el = P(0.06 + w * 0.5, 0.16 + 0.12 * max(-s.atk, 0), 0.32 * z)
        hn = P(0.1 + w, 0.13 + 0.2 * max(-s.atk, 0) + 0.02 * s.c * z, (0.52 - 0.6 * w) * z)
        m.capsule(P(0, 0.15, 0.1 * z), el, 0.075, 0.085, "a", k=0.02)
        m.capsule(el, hn, 0.085, 0.09, "a", k=0.02)
        for q in range(5):                                   # straw fingers
            m.capsule(hn, hn + R @ V(0.12 - 0.02 * abs(q - 2), 0.09 * (q - 2) * 0.5, (0.1 - 0.02 * q) * z), 0.022, 0.008, "gold")
    H = P(0.02, 0.4, 0)
    Q = frame(H, R)
    m.ellipsoid(H, (0.17, 0.18, 0.165), "gold", R=R)
    for z in (-1, 1):
        m.sphere(Q(0.145, 0.03, 0.07 * z), 0.04, "eye")
        m.sphere(Q(0.175, 0.035, 0.07 * z), 0.02, "glow")
    for q in range(4):
        z = -0.075 + 0.05 * q
        m.capsule(Q(0.155, -0.06 - 0.015 * (q % 2), z), Q(0.15, -0.075, z + 0.045), 0.014, None, "eye")
        m.capsule(Q(0.16, -0.045, z + 0.02), Q(0.155, -0.095, z + 0.02), 0.01, None, "eye")
    m.cyl(Q(-0.01, 0.12, 0), Q(-0.01, 0.15, 0), 0.31, "c")
    m.cyl(Q(-0.01, 0.14, 0), Q(-0.06, 0.4, 0.02), 0.17, "c", r2=0.03)
    m.capsule(Q(-0.06, 0.38, 0.02), Q(-0.17, 0.43, 0.05), 0.035, 0.012, "c", k=0.02)
    m.torus(Q(-0.015, 0.17, 0), 0.165, 0.022, "glow", axis=R @ V(0, 1, 0))
    m.hd, m.bk = (H, R, 0.18), (P(-0.06, 0.05, 0), R, 0.2)
    return m


def crow(s, k3=True):
    """A three-eyed crow the size of a dog."""
    m = KModel()
    x = lunge(s, 0.3)
    c = V(x, 0.74 + 0.05 * s.s - 0.5 * s.dead, 0)
    R = rot(pitch=-0.2 + 0.4 * s.atk, roll=0.9 * s.dead)
    P = frame(c, R)
    m.ellipsoid(P(-0.02, 0, 0), (0.26, 0.17, 0.17), "a", R=R)
    m.ellipsoid(P(0.08, -0.06, 0), (0.16, 0.12, 0.13), "b", k=0.03, R=R)
    H = P(0.26, 0.15, 0)
    Q = frame(H, R)
    m.capsule(P(0.12, 0.06, 0), H, 0.12, 0.12, "a", k=0.04)
    m.sphere(H, 0.135, "a")
    op = 0.05 * max(s.atk, 0)
    m.capsule(Q(0.1, 0.0 + op, 0), Q(0.34, -0.05 + op, 0), 0.062, 0.012, "c", k=0.01)
    m.capsule(Q(0.1, -0.04 - op, 0), Q(0.27, -0.07 - op, 0), 0.045, 0.01, "c")
    for z in (-1, 1):
        m.sphere(Q(0.08, 0.045, 0.1 * z), 0.042, "glow")
        m.sphere(Q(0.105, 0.045, 0.12 * z), 0.02, "eye")
    m.sphere(Q(0.105, 0.1, 0), 0.036, "glow")
    for q in range(4):
        m.capsule(Q(-0.05 - 0.03 * q, 0.1, 0), Q(-0.16 - 0.04 * q, 0.2 - 0.05 * q, 0.02 * (q % 2)), 0.035, 0.008, "a", k=0.02)
    f = s.s if not s.dead else -0.5
    for z in (-1, 1):
        sh = P(0.04, 0.08, 0.13 * z)
        el = P(0.06, 0.1 + 0.24 * f, 0.42 * z)
        m.capsule(sh, el, 0.07, 0.055, "a", k=0.03)
        for q in range(6):
            u = q / 5
            a = sh * (1 - u) + el * u
            tip = a + R @ V(-0.3 + 0.1 * u, -0.05 + 0.18 * f * u, (0.05 + 0.34 * u * u) * z)
            m.capsule(a, tip, 0.05, 0.018, "a" if q % 2 else "b", k=0.012)
    for q in (-1, 0, 1):
        m.capsule(P(-0.22, 0, 0), P(-0.5, -0.03 + 0.02 * s.c, 0.1 * q), 0.05, 0.025, "a" if q else "b", k=0.02)
    for z in (-1, 1):
        ft = P(0.02, -0.24, 0.08 * z)
        m.capsule(P(0, -0.12, 0.07 * z), ft, 0.022, None, "c")
        for q in (-1, 0, 1):
            m.capsule(ft, ft + V(0.08, -0.03, 0.035 * q), 0.015, 0.006, "c")
    m.hd, m.bk = (Q(0, 0.03, 0), R, 0.13), (P(-0.05, 0.05, 0), R, 0.17)
    return m


def coffin(s):
    """Somebody's last piece of furniture, up and about."""
    m = KModel()
    x = lunge(s, 0.2)
    wb = 0.13 * s.s if s.walk else 0.03 * s.s
    R = rot(roll=wb * 0.8, pitch=0.16 * s.atk - 1.35 * s.dead)
    c = V(x - 0.1 * s.dead, 0.72 + (0.04 * abs(s.s) if s.walk else 0) - 0.5 * s.dead, 0)
    P = frame(c, R)
    op = 0.25 + 0.55 * max(s.atk, 0) + (0.06 * s.c if s.idle else 0)
    for y, h, w in ((0.36, 0.1, 0.19), (0.2, 0.12, 0.25), (-0.02, 0.13, 0.255), (-0.24, 0.13, 0.22), (-0.42, 0.1, 0.18)):
        m.box(P(-0.05, y, 0), (0.12, h, w), "a", R=R, r=0.015)
        m.box(P(0.055, y, 0), (0.03, h - 0.01, w - 0.045), "eye", R=R, r=0.01)
    m.box(P(-0.05, -0.53, 0), (0.15, 0.03, 0.2), "metal", R=R, r=0.01)
    D = P(0.09, 0, -0.24)                                   # the lid, hinged on one side
    RL = R @ rot(yaw=op)
    L = frame(D, RL)
    for y, h, w in ((0.36, 0.1, 0.19), (0.2, 0.12, 0.25), (-0.02, 0.13, 0.255), (-0.24, 0.13, 0.22), (-0.42, 0.1, 0.18)):
        m.box(L(0.02, y, 0.24), (0.03, h, w), "a", R=RL, r=0.012)
        m.box(L(0.045, y, 0.24), (0.016, h - 0.03, w - 0.06), "b", R=RL, r=0.008)
    m.box(L(0.07, 0.14, 0.24), (0.014, 0.16, 0.024), "gold", R=RL, r=0.005)
    m.box(L(0.07, 0.2, 0.24), (0.014, 0.024, 0.09), "gold", R=RL, r=0.005)
    for z, y in ((0.02, 0.24), (0.13, 0.21)):
        m.sphere(P(0.1, y, z), 0.04, "glow")
    m.capsule(P(0.1, 0.09, 0.0), P(0.1, 0.07, 0.15), 0.02, None, "glow")
    hn = P(0.24 + 0.24 * max(s.atk, 0), 0.0 + 0.2 * max(-s.atk, 0), 0.24)      # a bony hand on the rim
    m.capsule(P(0.05, -0.05, 0.12), P(0.16, -0.08, 0.26), 0.035, 0.03, "white")
    m.capsule(P(0.16, -0.08, 0.26), hn, 0.032, 0.03, "white")
    for q in range(4):
        m.capsule(hn, hn + R @ V(0.1, 0.05 - 0.03 * q, 0.03 - 0.02 * q), 0.02, 0.01, "white")
    for z in (-1, 1):
        u = TAU * (s.t + (0.5 if z > 0 else 0))
        st, lf = (0.12 * math.sin(u), 0.08 * max(0, math.cos(u))) if s.walk else (0, 0)
        if not s.dead:
            hip, ft = P(-0.03, -0.5, 0.1 * z), V(x + 0.03 + st, 0.03 + lf, 0.12 * z)
            m.capsule(hip, ft, 0.032, 0.028, "white")
            m.ellipsoid(ft + V(0.05, 0, 0), (0.09, 0.03, 0.05), "white")
    m.hd, m.bk = (P(0, 0.4, 0), R, 0.2), (P(-0.1, 0.05, 0), R, 0.24)
    return m


def candlegolem(s):
    """Nine hundred years of altar candles, melted into one opinion."""
    m = KModel()
    x = lunge(s, 0.2)
    b = 0.02 * s.s
    dn = 0.35 * s.dead
    c = V(x, 0.5 + b - dn, 0)
    R = rot(pitch=0.16 * s.atk, roll=0.5 * s.dead)
    P = frame(c, R)
    m.ellipsoid(P(0, 0, 0), (0.29, 0.32 - 0.1 * s.dead, 0.31), "a", R=R)
    m.ellipsoid(V(x, 0.13, 0), (0.4, 0.13, 0.42), "a", k=0.08)
    for q in range(9):
        a = q * TAU / 9 + 0.2
        r0 = 0.3
        m.capsule(P(0.24 * math.cos(a), 0.16, 0.26 * math.sin(a)), V(x + 0.42 * math.cos(a), 0.05 + 0.05 * (q % 3), 0.44 * math.sin(a)), 0.05, 0.075, "a" if q % 2 else "b", k=0.05)
    H = P(0.05, 0.36, 0)
    Q = frame(H, R)
    m.ellipsoid(H, (0.19, 0.17, 0.2), "a", k=0.05, R=R)
    for z in (-1, 1):
        m.ellipsoid(Q(0.15, 0.03, 0.08 * z), (0.045, 0.05, 0.045), "eye", R=R)
        m.sphere(Q(0.185, 0.03, 0.08 * z), 0.024, "glow")
        m.capsule(Q(0.17, 0.0, 0.085 * z), Q(0.19, -0.1, 0.1 * z), 0.022, 0.03, "b", k=0.01)
    m.ellipsoid(Q(0.165, -0.08, 0), (0.04, 0.025 + 0.05 * max(s.atk, 0), 0.055), "eye", R=R)
    for q, (cx, cz, h) in enumerate(((0.0, 0.0, 0.24), (-0.1, 0.12, 0.15), (-0.1, -0.12, 0.17), (0.07, 0.12, 0.1), (0.07, -0.12, 0.12))):
        a, t = Q(cx, 0.1, cz), Q(cx * 1.1, 0.14 + h, cz * 1.15)
        m.cyl(a, t, 0.05, "c", r2=0.045)
        m.capsule(Q(cx + 0.045, 0.12 + h, cz * 1.15), Q(cx + 0.05, 0.06 + h * 0.5, cz * 1.12), 0.018, 0.025, "b")
        if not s.dead:
            fl = 0.02 * math.sin(TAU * s.t + q * 2.1)
            m.ellipsoid(t + V(fl, 0.07, 0), (0.035, 0.07 + fl, 0.035), "glow")
    for z in (-1, 1):
        up = max(-s.atk, 0)
        el = P(0.08, 0.1 + 0.2 * up, 0.38 * z)
        hn = P(0.24 + 0.24 * max(s.atk, 0), -0.05 + 0.5 * up + 0.03 * s.c * z, (0.42 - 0.2 * max(s.atk, 0)) * z)
        m.capsule(P(0, 0.12, 0.22 * z), el, 0.12, 0.1, "a", k=0.05)
        m.capsule(el, hn, 0.1, 0.13, "a", k=0.03)
        for q in range(3):
            m.capsule(hn, hn + V(0.05 * (q - 1), -0.16 - 0.03 * (q % 2), 0.02 * q * z), 0.045, 0.02, "a" if q % 2 else "b", k=0.03)
        if not s.dead:
            m.cyl(hn + V(0, 0.06, 0), hn + V(0, 0.2, 0), 0.045, "c")
            m.ellipsoid(hn + V(0, 0.26, 0), (0.03, 0.06 + 0.012 * s.c, 0.03), "glow")
    m.hd, m.bk = (H, R, 0.19), (P(-0.1, 0.05, 0), R, 0.28)
    return m


def regent(s):
    """The Pumpkin Regent: a crowned lantern head over a robe of roots, with the village scythe."""
    m = KModel()
    x = lunge(s, 0.2)
    b = 0.025 * s.s
    dn = 0.5 * s.dead
    c = V(x, 0.86 + b - dn, 0)
    R = rot(pitch=0.1 * s.atk + 0.5 * s.dead)
    P = frame(c, R)
    tr = 0.1 if s.walk else 0.02
    m.capsule(P(0, 0.12, 0), P(-0.03, -0.2, 0), 0.2, 0.22, "b", k=0.05)
    m.capsule(P(-0.03, -0.2, 0), V(x - tr, 0.3, 0), 0.22, 0.36, "b", k=0.06)
    for q in range(12):                                    # torn hem of the robe over root legs
        a = q * TAU / 12
        t = P(0.2 * math.cos(a), -0.15, 0.22 * math.sin(a))
        e = V(x - tr + 0.5 * math.cos(a), 0.12 + 0.05 * (q % 2) + 0.03 * math.sin(TAU * s.t + a * 2), 0.52 * math.sin(a))
        m.capsule(t, e, 0.07, 0.05, "b", k=0.03)
        if q % 2:
            e2 = V(x - tr + 0.68 * math.cos(a + 0.2 * s.s), 0.03, 0.68 * math.sin(a + 0.2 * s.s))
            m.capsule(e, e2, 0.055, 0.02, "c", k=0.03)
    for y in (0.08, -0.06):
        m.sphere(P(0.21, y, 0), 0.032, "gold")
    for q in range(9):                                     # collar of leaves
        a = q * TAU / 9 + 0.35
        m.capsule(P(0.1 * math.cos(a), 0.2, 0.12 * math.sin(a)), P(0.33 * math.cos(a), 0.3 - 0.06 * (q % 2), 0.36 * math.sin(a)), 0.055, 0.012, "c", k=0.02)
    H = P(0.05, 0.56 + 0.015 * s.c, 0)
    RH = R @ rot(roll=0.06 * s.s, pitch=0.08)
    Q = frame(H, RH)
    carved(m, Q, RH, 0.36, grin=max(s.atk, 0) + 0.3)
    for q in range(7):                                     # crown of thorns and gold
        a = q * TAU / 7
        w = V(0.21 * math.cos(a), 0.27, 0.21 * math.sin(a))
        m.capsule(Q(*w), Q(w[0] * 1.35, 0.27 + 0.2 + 0.07 * (q % 2 == 0), w[2] * 1.35), 0.04, 0.006, "gold", k=0.01)
        m.sphere(Q(w[0] * 1.1, 0.29, w[2] * 1.1), 0.026, "glow")
    m.torus(Q(0, 0.27, 0), 0.21, 0.034, "gold", axis=RH @ V(0, 1, 0))
    for z in (-1, 1):                                      # antlers of dry vine
        a, bb, d = Q(-0.06, 0.24, 0.17 * z), Q(-0.12, 0.5, 0.36 * z), Q(-0.04, 0.78, 0.42 * z)
        m.capsule(a, bb, 0.04, 0.032, "c", k=0.02)
        m.capsule(bb, d, 0.032, 0.01, "c", k=0.02)
        m.capsule(bb, Q(-0.16, 0.58, 0.58 * z), 0.028, 0.008, "c", k=0.02)
        m.capsule(bb * 0.4 + d * 0.6, Q(0.12, 0.76, 0.5 * z), 0.022, 0.006, "c", k=0.02)
        m.sphere(Q(-0.16, 0.5, 0.58 * z), 0.045, "glow")
        m.capsule(Q(-0.16, 0.58, 0.58 * z), Q(-0.16, 0.54, 0.58 * z), 0.01, None, "metal")
    up, dw = max(-s.atk, 0), max(s.atk, 0)
    hr = P(0.24 + 0.24 * dw, 0.02 + 0.42 * up - 0.06 * dw, 0.4 - 0.28 * dw)
    hl = P(0.24, -0.02 + 0.2 * up + 0.02 * s.s, -0.42)
    for z, h in ((1, hr), (-1, hl)):
        el = P(0.02, 0.04 + 0.25 * up * (z > 0), 0.4 * z)
        m.capsule(P(0, 0.17, 0.17 * z), el, 0.095, 0.085, "b", k=0.04)
        m.capsule(el, h, 0.085, 0.12, "b", k=0.03)
        for q in range(4):
            m.capsule(h, h + R @ V(0.12, 0.05 - 0.035 * q, -0.03 * z), 0.03, 0.014, "c")
    d = unit(V(0.1 + 1.3 * dw, 1.0 - 0.55 * dw, 0.12 - 0.5 * dw))
    top, bot = hr + d * 0.8, hr - d * 0.62
    m.capsule(bot, top, 0.028, None, "metal")
    f = unit(np.cross(V(0, 0, 1), d) * -1 + V(0, 0, -0.2))
    pr = top
    for q in range(6):
        u = (q + 1) / 6
        nx = top + f * (0.62 * u) - d * (0.34 * u * u)
        m.capsule(pr, nx, 0.062 * (1.15 - u), 0.062 * (1.05 - u) + 0.006, "white", k=0.012)
        pr = nx
    m.sphere(top, 0.055, "gold")
    if not s.dead:                                         # three lights that follow like dogs
        for q in range(3):
            a = TAU * (s.t / 3 + q / 3)
            o = P(0.62 * math.cos(a), 0.2 + 0.1 * math.sin(a * 2), 0.66 * math.sin(a))
            m.ellipsoid(o, (0.05, 0.075, 0.05), "glow")
    m.hd, m.bk = (H, RH, 0.34), (P(-0.08, 0.05, 0), R, 0.24)
    return m


ORANGE = (52, (0.36, 0.84), 0.17)
NEW = {
    "pumpling": sp(pumpling, ORANGE, (40, (0.3, 0.6), 0.12), (140, (0.26, 0.62), 0.1), glow=95, k=1.0),
    "lampghost": sp(sheetghost, (270, (0.56, 0.98), 0.04), (280, (0.4, 0.78), 0.07), glow=85, k=1.1, metal=60, mlight=(0.22, 0.7)),
    "haycrow": sp(scarecrow, (15, (0.26, 0.62), 0.12), (55, (0.24, 0.56), 0.07), (290, (0.16, 0.44), 0.09), glow=30, k=1.2),
    "omencrow": sp(crow, (285, (0.13, 0.46), 0.06), (300, (0.24, 0.6), 0.09), (60, (0.3, 0.7), 0.1), glow=20, k=1.1),
    "gravehound": sp(M.rustwolf, (150, (0.24, 0.62), 0.05), (90, (0.56, 0.95), 0.04), glow=145, k=1.05, metal=95, mlight=(0.4, 0.96)),
    "waxgolem": sp(candlegolem, (85, (0.46, 0.96), 0.06), (70, (0.4, 0.86), 0.08), (20, (0.3, 0.68), 0.16), glow=70, k=1.15),
    "coffinwalk": sp(coffin, (45, (0.2, 0.5), 0.07), (30, (0.28, 0.64), 0.09), glow=145, k=1.2),
    "pumpkinregent": sp(regent, ORANGE, (300, (0.13, 0.44), 0.09), (110, (0.22, 0.54), 0.08), glow=95, k=1.5),
}
M.SPECIES.update(NEW)
NEW_HU = {
    "mourner": dict(style="staff", outfit="robe", c1=(285, (0.12, 0.4), 0.05), c2=(330, (0.24, 0.6), 0.1), glow=145, metal=280, mlight=(0.2, 0.7), hat="hood", mask="c2", sleeve="c1", weapon="staff", pads="mantle", back="ragged", core=True, skinhue=190),
    "sexton": dict(style="slash", outfit="coat", c1=(150, (0.2, 0.5), 0.05), c2=(70, (0.34, 0.7), 0.09), glow=145, metal=70, mlight=(0.22, 0.72), hat="hood", trim="c2", skirt="c1", pads="plate", weapon="hammer", back="ragged", strap="leather", boot="metal", skinhue=140),
}
M.HUMANOID.update(NEW_HU)
NEW_NPC = {
    "candler": dict(style="none", outfit="coat", c1=(300, (0.22, 0.56), 0.1), c2=(60, (0.5, 0.92), 0.15), glow=70, hat="hood", trim="c2", skirt="c1", strap="leather", sex="f", fhair="long", bare=True, hair=(80, (0.6, 0.97), 0.04)),
    "gravekeeper": dict(style="none", outfit="coat", c1=(150, (0.24, 0.56), 0.06), c2=(35, (0.34, 0.72), 0.12), glow=95, hat="cap", trim="c2", skirt="c1", strap="leather", sex="m", bare=True, hair=(270, (0.4, 0.8), 0.02)),
}
M.NPCS.update(NEW_NPC)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*NEW, *NEW_HU, *NEW_NPC])
