"""Eighth book of monsters: the Leftover Days, the Nightglass Sea, the Hush, and whoever is standing in the way of tomorrow.
`python overmorrow.py [names]` renders, `python overmorrow.py preview out.png sp:rsvp:idle:0:2 ...` shows a few frames."""
import sys

import morrow  # noqa: F401  registers everything before it
import monsters as M
from bestiary import *
from bestiary import crab, ray, moth, mask
from frontier import ring
from gloam import sheetghost
from morrow import fold, stoneface

ZA = V(0, 0, 1)
FWD = V(1, 0, 0)


def feet(m, s, x, w=0.1, top=0.2, r=0.035, mat="b", shoe="eye", fx=0.0):
    """Two legs that walk. Nearly everything here has decided to have legs."""
    for z in (-1, 1):
        u = TAU * (s.t + (0.5 if z > 0 else 0))
        st, lf = (0.13 * math.sin(u), 0.08 * max(0, math.cos(u))) if s.walk else (0, 0)
        f = V(x + fx + st, 0.035 + lf, w * z)
        m.capsule(V(x + fx, top, w * 0.8 * z), f, r, r * 0.8, mat)
        m.ellipsoid(f + V(0.035, 0, 0), (0.075, 0.035, 0.045), shoe)


def face(m, P, R, e=0.07, r=0.03, mouth=0.0, w=0.05, mat="eye"):
    for z in (-1, 1):
        m.ellipsoid(P(0, 0, e * z), (r * 0.5, r * 1.35, r), mat, R=R)
    m.ellipsoid(P(0, -0.09, 0), (0.012, 0.01 + mouth, w), mat, R=R)


# ---------------------------------------------------------------- the Leftover Days
def rsvp(s):
    """An invitation. It has been waiting for an answer for so long that it has grown legs."""
    m = KModel()
    x = lunge(s, 0.3)
    y = 0.4 + 0.02 * s.s - 0.3 * s.dead
    R = rot(pitch=-0.16 * s.atk, roll=0.1 * s.s * s.walk + 1.35 * s.dead)
    P = frame(V(x, y, 0), R)
    m.box(P(0, 0, 0), (0.035, 0.19, 0.29), "a", R=R, r=0.01)
    op = 0.25 + 0.75 * max(s.atk, 0) + 0.1 * s.s * s.idle
    for q in range(6):                                                    # the flap, which is also its eyebrow
        f = q / 5
        a = 0.2 + op * 1.1
        m.box(P(0.03 + 0.17 * f * math.sin(a), 0.19 - 0.17 * f * math.cos(a) * (1 if op < 0.9 else -0.4), 0), (0.014, 0.022, 0.28 * (1 - f) + 0.02), "a", R=R, r=0.005)
    m.sphere(P(0.05 + 0.17 * math.sin(0.2 + op * 1.1), 0.02 + 0.1 * op, 0), 0.045, "c")
    for z in (-1, 1):
        m.capsule(P(0.036, -0.17, 0.27 * z), P(0.036, 0.02, 0.05 * z), 0.01, None, "b")
        el = P(0.05, -0.1 + 0.12 * max(s.atk, 0), 0.38 * z)
        m.capsule(P(0, -0.02, 0.28 * z), el, 0.022, None, "b")
        m.capsule(el, P(0.18 + 0.12 * max(s.atk, 0), 0.0 + 0.12 * s.atk, 0.36 * z), 0.022, 0.028, "b")
    face(m, frame(P(0.045, -0.045, 0), R), R, 0.09, 0.032, 0.02 * max(s.atk, 0), 0.05)
    if s.dead < 0.9:
        feet(m, s, x, 0.11, y - 0.18, 0.026, "b", "c")
    m.hd, m.bk = (P(0, 0.12, 0), R, 0.15), (P(-0.05, 0, 0), R, 0.18)
    return m


def snapchair(s):
    """It was going to be such a nice afternoon."""
    m = KModel()
    x = lunge(s, 0.34)
    sq = 1 - 0.35 * max(s.atk, 0) - 0.75 * s.dead + 0.04 * s.s
    hop = 0.12 * abs(s.s) * s.walk
    P = lambda *o: V(x, hop, 0) + V(*o)
    for z in (-1, 1):
        m.capsule(P(-0.32 / sq ** 0.3, 0.03, 0.24 * z), P(0.24, 0.5 * sq, 0.24 * z), 0.03, None, "b")
        m.capsule(P(0.34 / sq ** 0.3, 0.03, 0.2 * z), P(-0.34, 0.86 * sq, 0.2 * z), 0.03, None, "b")
        m.sphere(P(0.0, 0.34 * sq, 0.24 * z), 0.045, "gold")
    m.capsule(P(-0.34, 0.86 * sq, -0.24), P(-0.34, 0.86 * sq, 0.24), 0.03, None, "b")
    m.capsule(P(0.24, 0.5 * sq, -0.26), P(0.24, 0.5 * sq, 0.26), 0.03, None, "b")
    for q in range(9):                                                    # the canvas, and what is in it
        t = q / 8
        c = P(0.24 - 0.58 * t, (0.5 - 0.62 * t * (1 - t) + 0.36 * t * t) * sq, 0)
        m.box(c, (0.045, 0.02, 0.19), "a" if q % 2 else "white", R=rot(pitch=0.9 * (t - 0.4)), r=0.008)
    if s.dead < 0.9:
        for z in (-1, 1):
            e = P(-0.16, 0.72 * sq, 0.085 * z)
            m.sphere(e, 0.058, "white")
            m.sphere(e + V(0.042, -0.004, 0), 0.032, "eye")
        for q in range(6):                                                # teeth, where one's knees would go
            m.capsule(P(0.24, 0.49 * sq, -0.17 + 0.068 * q), P(0.27, (0.4 + 0.07 * max(s.atk, 0)) * sq, -0.17 + 0.068 * q), 0.024, 0.004, "white")
    m.hd, m.bk = (P(-0.3, 0.84 * sq, 0), I3, 0.15), (P(-0.2, 0.6 * sq, 0), I3, 0.18)
    return m


def pinata(s):
    """It has been hit with sticks by experts."""
    m = KModel()
    x = lunge(s, 0.34)
    by = 0.42 + 0.02 * s.s + 0.05 * abs(s.s) * s.walk - 0.22 * s.dead
    R = rot(pitch=-0.22 * s.atk, roll=1.4 * s.dead)
    P = frame(V(x, by, 0), R)
    cols = ("a", "white", "c", "b")
    for q in range(9):                                                    # paper fringes in rows, all over
        t = q / 8
        r = 0.15 + 0.045 * math.sin(math.pi * t)
        m.cyl(P(-0.32 + 0.6 * t - 0.035, 0, 0), P(-0.32 + 0.6 * t + 0.045, -0.012, 0), r, cols[q % 4], r2=r * 1.13)
    n0, H = P(0.22, 0.08, 0), P(0.4 + 0.06 * max(s.atk, 0), 0.36 - 0.05 * s.atk, 0)
    for q in range(4):
        a, b = n0 + (H - n0) * q / 4, n0 + (H - n0) * (q + 1) / 4
        m.cyl(a, b, 0.105 - 0.008 * q, cols[(q + 1) % 4], r2=0.115 - 0.008 * q)
    m.ellipsoid(H + R @ V(0.02, 0.02, 0), (0.12, 0.11, 0.1), "a", R=R)
    m.capsule(H + R @ V(0.06, -0.01, 0), H + R @ V(0.21, -0.07, 0), 0.075, 0.065, "white")
    m.box(H + R @ V(0.27, -0.095 - 0.03 * max(s.atk, 0), 0), (0.015, 0.012, 0.045), "eye", R=R)
    for z in (-1, 1):
        m.capsule(H + R @ V(-0.03, 0.09, 0.055 * z), H + R @ V(-0.07, 0.3, 0.1 * z), 0.042, 0.014, "c")
        m.sphere(H + R @ V(0.085, 0.045, 0.08 * z), 0.032, "eye")
        for fx, ph in ((0.2, 0.0 if z < 0 else 0.5), (-0.24, 0.5 if z < 0 else 0.0)):
            u = TAU * (s.t + ph)
            st, lf = (0.13 * math.sin(u), 0.08 * max(0, math.cos(u))) if s.walk else (0, 0)
            kick = max(s.atk, 0) * (fx > 0)
            f = V(x + fx + st + 0.2 * kick, 0.04 + lf + 0.22 * kick, 0.11 * z) if not s.dead else P(fx, -0.36, 0.11 * z)
            h = P(fx, -0.08, 0.1 * z)
            for j in range(3):
                m.cyl(h + (f - h) * j / 3, h + (f - h) * (j + 1) / 3, 0.05, cols[(j + (fx > 0)) % 4], r2=0.062)
    p = P(-0.36, 0.06, 0)
    for q in range(4):
        m.capsule(p, p + V(-0.12, -0.12 - 0.03 * q, 0.05 * (q - 1.5) + 0.05 * s.s), 0.022, 0.012, cols[q])
    m.capsule(P(-0.02, 0.17, 0), P(-0.02, 0.36, 0), 0.012, None, "b")
    if s.atk > 0.3 or s.dead:
        for q in range(7):
            a = q * 2.3
            m.sphere(P(0.05 + 0.32 * math.cos(a), -0.12 + 0.1 * math.sin(a * 2), 0.32 * math.sin(a)), 0.034, ("glow", "gold", "c")[q % 3])
    m.hd, m.bk = (H, R, 0.13), (P(-0.05, 0.08, 0), R, 0.17)
    return m


def candleimp(s):
    """It would like to be blown out. It would also like you to catch fire. It cannot decide."""
    m = KModel()
    x = lunge(s, 0.24)
    sq = 1 + 0.05 * s.s - 0.45 * s.dead - 0.12 * max(-s.atk, 0)
    R = rot(pitch=-0.25 * s.atk, roll=0.12 * s.s * s.walk + 0.9 * s.dead)
    P = frame(V(x, 0.12, 0), R)
    h = 0.5 * sq
    m.cyl(P(0, 0, 0), P(0, h, 0), 0.13, "a", r2=0.12)
    for q in range(10):
        a, b = q * 0.95, (q + 1) * 0.95
        m.capsule(P(0.128 * math.cos(a), h * q / 10, 0.128 * math.sin(a)), P(0.126 * math.cos(b), h * (q + 1) / 10, 0.126 * math.sin(b)), 0.024, None, "b")
    for q, ca, sa in ring(5, 0.4):
        m.capsule(P(0.11 * ca, h, 0.11 * sa), P(0.13 * ca, h - 0.07 - 0.05 * (q % 3), 0.13 * sa), 0.03, 0.022, "white")
    m.capsule(P(0, h, 0), P(0.01, h + 0.07, 0), 0.012, None, "eye")
    fl = 0.2 + 0.04 * s.c + 0.14 * max(s.atk, 0) - 0.2 * s.dead
    if fl > 0.05:
        m.ellipsoid(P(0.01, h + 0.13, 0), (0.07, 0.09, 0.07), "glow", k=0.04)
        m.capsule(P(0.01, h + 0.13, 0), P(0.02 - 0.05 * s.s, h + 0.13 + fl, 0.03 * s.c), 0.055, 0.008, "glow", k=0.04)
    face(m, frame(P(0.125, h * 0.62, 0), R), R, 0.052, 0.028, 0.03 * max(s.atk, 0), 0.036)
    for z in (-1, 1):
        m.capsule(P(0, h * 0.5, 0.12 * z), P(0.1 + 0.14 * max(s.atk, 0), h * (0.5 + 0.35 * abs(s.atk)), 0.25 * z), 0.028, 0.034, "a")
    if not s.dead:
        feet(m, s, x, 0.06, 0.16, 0.03, "a", "b")
    m.hd, m.bk = (P(0, h * 0.8, 0), R, 0.12), (P(-0.06, h * 0.4, 0), R, 0.14)
    return m


def raincheck(s):
    """A cloud. It was asked to come back another day, and this is the day."""
    m = KModel()
    x = lunge(s, 0.22)
    c = V(x, 0.62 + 0.04 * s.s - 0.46 * s.dead, 0)
    for a, b, r in ((0, 0, 0.21), (-0.2, -0.03, 0.15), (0.19, -0.02, 0.15), (0.02, 0.1, 0.16)):
        for z in (-0.12, 0.12):
            m.sphere(c + V(b + z * 0.2, a * 0.0 + (0.1 if a == 0.02 else 0), a * 1.3 + z), r, "a", k=0.08)
    m.ellipsoid(c - V(0, 0.09, 0), (0.22, 0.08, 0.36), "b", k=0.05)
    for z in (-1, 1):
        m.ellipsoid(c + V(0.235, 0.05, 0.09 * z), (0.03, 0.045, 0.034), "eye")
        m.capsule(c + V(0.24, 0.13, 0.14 * z), c + V(0.255, 0.115 - 0.05 * max(s.atk, 0), 0.05 * z), 0.014, None, "eye")
    m.ellipsoid(c + V(0.24, -0.04, 0), (0.02, 0.012 + 0.03 * max(s.atk, 0), 0.04), "eye")
    if not s.dead:
        for q in range(8):
            u = (s.t + q * 0.37) % 1
            a = q * 2.4
            p = c + V(0.17 * math.cos(a), -0.13 - 0.42 * u, 0.28 * math.sin(a))
            m.capsule(p, p + V(0, 0.07, 0), 0.02, 0.006, "glow")
    if s.atk > 0.4:
        p = c + V(0.12, -0.12, 0)
        for d in ((0.1, -0.14, 0.05), (0.02, -0.03, -0.09), (0.1, -0.2, 0.05)):
            m.capsule(p, p + V(*d), 0.026, 0.018, "gold")
            p = p + V(*d)
    m.hd, m.bk = (c + V(0, 0.12, 0), I3, 0.2), (c, I3, 0.2)
    return m


def birthday(s):
    """The cake got bigger every year. Then it learned to stand up."""
    m = KModel()
    x = lunge(s, 0.2)
    sq = 1 + 0.03 * s.s - 0.4 * s.dead
    R = rot(pitch=-0.12 * s.atk, roll=0.06 * s.s * s.walk + 0.4 * s.dead)
    P = frame(V(x, 0.14, 0), R)
    y = 0
    for t, (r, h, c) in enumerate(((0.4, 0.22, "a"), (0.3, 0.2, "b"), (0.2, 0.17, "a"))):
        h *= sq
        m.cyl(P(0, y, 0), P(0, y + h, 0), r, c, r2=r * 0.98)
        n = 13 - 3 * t
        for q, ca, sa in ring(n, t):
            m.ellipsoid(P(r * ca, y + h - 0.02, r * sa), (0.055, 0.045 + 0.03 * (q % 3), 0.055), "white")
            if q % 2 and ca < 0.75:
                m.sphere(P(r * 1.01 * ca, y + h * 0.35, r * 1.01 * sa), 0.03, ("c", "gold", "glow")[int(q) % 3])
        y += h
    for q, ca, sa in ring(5, 0.3):                                        # candles, and it is counting
        b = P(0.13 * ca, y, 0.13 * sa)
        t = P(0.14 * ca, y + 0.14, 0.14 * sa)
        m.cyl(b, t, 0.02, "c" if q % 2 else "gold")
        if not s.dead:
            m.capsule(t + V(0, 0.02, 0), t + V(-0.02 * s.s, 0.1 + 0.08 * max(s.atk, 0), 0), 0.028, 0.005, "glow")
    f = frame(P(0.41, 0.13 * sq, 0), R)
    op = 0.02 + 0.07 * max(s.atk, 0)
    m.ellipsoid(f(-0.005, -0.03, 0), (0.03, op + 0.018, 0.17), "eye", R=R)
    for q in range(6):
        z = -0.125 + 0.05 * q
        m.capsule(f(0.01, op - 0.02, z), f(0.018, op - 0.06, z), 0.018, 0.004, "white")
    g = frame(P(0.305, 0.33 * sq, 0), R)
    for z in (-1, 1):
        m.sphere(g(0.0, 0, 0.1 * z), 0.062, "white")
        m.sphere(g(0.045, -0.005, 0.095 * z), 0.032, "eye")
        m.capsule(g(0.03, 0.1, 0.16 * z), g(0.05, 0.07 + 0.03 * s.s * s.idle, 0.05 * z), 0.017, None, "c")
        el = P(0.12, 0.2 + 0.2 * abs(s.atk), 0.55 * z)                    # it has got a knife, and a fork
        hn = P(0.32 + 0.2 * max(s.atk, 0), 0.18 + 0.42 * max(-s.atk, 0), 0.46 * z)
        m.capsule(P(0, 0.24, 0.36 * z), el, 0.05, None, "white")
        m.capsule(el, hn, 0.05, 0.06, "white")
        d = R @ unit(V(0.5 + 0.5 * max(s.atk, 0), 0.9 - 0.8 * max(s.atk, 0), 0))
        m.capsule(hn - d * 0.1, hn + d * 0.3, 0.022, None, "metal")
        if z < 0:
            m.box(hn + d * 0.42, (0.03, 0.15, 0.012), "metal", R=rot(pitch=-math.atan2(d[0], d[1])), r=0.006)
        else:
            for q in (-1, 0, 1):
                m.capsule(hn + d * 0.3, hn + d * 0.36 + V(0, 0, 0.045 * q), 0.014, None, "metal")
                m.capsule(hn + d * 0.36 + V(0, 0, 0.045 * q), hn + d * 0.5 + V(0, 0, 0.045 * q), 0.014, 0.006, "metal")
    if not s.dead:
        feet(m, s, x, 0.17, 0.16, 0.06, "white", "c")
    m.hd, m.bk = (P(0, y * 0.8, 0), R, 0.2), (P(-0.2, 0.2, 0), R, 0.3)
    return m


# ---------------------------------------------------------------- the Nightglass Sea
def lampfish(s):
    """It has got the only lamp for forty miles, and a great many teeth to show you with it."""
    m = KModel()
    x = lunge(s, 0.32)
    R = rot(pitch=-0.12 * s.atk + 0.06 * s.s, yaw=0.12 * s.c * s.walk, roll=1.5 * s.dead)
    P = frame(V(x, 0.56 + 0.05 * s.s - 0.36 * s.dead, 0), R)
    m.ellipsoid(P(-0.02, 0, 0), (0.32, 0.27, 0.22), "a", R=R)
    m.ellipsoid(P(-0.02, -0.08, 0), (0.28, 0.2, 0.2), "b", R=R)
    op = 0.05 + 0.13 * max(s.atk, 0)
    m.ellipsoid(P(0.25, -0.05, 0), (0.1, op + 0.03, 0.15), "eye", R=R)
    m.capsule(P(0.14, -0.13 - op, -0.12), P(0.36, -0.1 - op, 0), 0.045, 0.055, "a")
    m.capsule(P(0.14, -0.13 - op, 0.12), P(0.36, -0.1 - op, 0), 0.045, 0.055, "a")
    for q in range(6):
        z = -0.125 + 0.05 * q
        fx = 0.35 - 1.6 * z * z * 2
        m.capsule(P(fx, -0.08 - op, z), P(fx + 0.02, 0.02 - op * 0.5, z), 0.018, 0.003, "white")
        m.capsule(P(fx - 0.02, 0.03 + op * 0.2, z), P(fx, -0.045 - op * 0.1, z), 0.016, 0.003, "white")
    for z in (-1, 1):
        m.sphere(P(0.2, 0.13, 0.13 * z), 0.05, "white")
        m.sphere(P(0.24, 0.13, 0.145 * z), 0.028, "eye")
        w = 0.3 * math.sin(TAU * s.t + z)
        for q in range(3):
            m.capsule(P(-0.03, -0.03, 0.2 * z), P(-0.16, -0.12 + 0.1 * q + 0.05 * w, (0.37 + 0.02 * q) * z), 0.02, 0.008, "c")
    p = P(0.1, 0.24, 0)
    for a, b in ((0.18, 0.4), (0.3, 0.46), (0.42, 0.4), (0.47, 0.3 + 0.03 * s.c)):
        n = P(a, b, 0)
        m.capsule(p, n, 0.018, 0.016, "a")
        p = n
    if not s.dead:
        m.sphere(p, 0.065, "glow")
    sw = 0.14 * math.sin(TAU * s.t)
    t = P(-0.42, 0.0, sw * 0.5)
    m.capsule(P(-0.24, 0, 0), t, 0.11, 0.05, "a", k=0.04)
    for q in range(5):
        m.capsule(t, P(-0.62, -0.18 + 0.09 * q, sw), 0.024, 0.012, "c")
    for q in range(4):
        m.capsule(P(-0.02 - 0.08 * q, 0.22 - 0.02 * q, 0), P(-0.12 - 0.09 * q, 0.38 - 0.03 * q, 0), 0.018, 0.008, "c")
    m.hd, m.bk = (P(0.1, 0.14, 0), R, 0.16), (P(-0.1, 0.12, 0), R, 0.2)
    return m


def bottlewraith(s):
    """Somebody put a message in a bottle. The message was: HELP. It has had time to think about its tone."""
    m = KModel()
    x = lunge(s, 0.26)
    y = 0.36 + 0.03 * s.s - 0.18 * s.dead
    R = rot(pitch=-0.15 * s.atk, roll=0.1 * s.s + 1.3 * s.dead)
    P = frame(V(x, y, 0), R)
    m.capsule(P(0, -0.12, 0), P(0, 0.05, 0), 0.19, None, "a")
    m.capsule(P(0, 0.12, 0), P(0, 0.3, 0), 0.1, 0.066, "a", k=0.05)
    m.torus(P(0, 0.31, 0), 0.066, 0.02, "a", axis=R @ Y)
    m.box(P(0.165, -0.05, 0), (0.035, 0.1, 0.1), "white", R=R, r=0.02)
    for q in range(3):
        m.capsule(P(0.2, -0.01 - 0.04 * q, -0.06), P(0.2, -0.01 - 0.04 * q, 0.05 - 0.02 * q), 0.008, None, "eye")
    if s.dead < 0.9:
        p = P(0, 0.3, 0)                                                  # and out of the neck
        for q in range(4):
            n = P(0.02 + 0.03 * q, 0.38 + 0.08 * q, 0.05 * math.sin(TAU * s.t + q))
            m.capsule(p, n, 0.04 + 0.028 * q, 0.06 + 0.03 * q, "b", k=0.05)
            p = n
        H = p + V(0.03, 0.06, 0)
        m.ellipsoid(H, (0.17, 0.18, 0.18), "b", k=0.05)
        for z in (-1, 1):
            m.ellipsoid(H + V(0.14, 0.03, 0.07 * z), (0.03, 0.05, 0.035), "glow")
            hn = H + V(0.2 + 0.18 * max(s.atk, 0), -0.1 + 0.16 * abs(s.atk), (0.3 - 0.1 * max(s.atk, 0)) * z)
            m.capsule(H + V(0, -0.1, 0.14 * z), hn, 0.05, 0.04, "b", k=0.04)
            for q in (-1, 0, 1):
                m.capsule(hn, hn + V(0.09, -0.01, 0.035 * q), 0.018, 0.006, "b")
        m.ellipsoid(H + V(0.155, -0.075, 0), (0.02, 0.02 + 0.05 * max(s.atk, 0), 0.04), "eye")
        m.cyl(H + V(-0.02, 0.17, 0), H + V(-0.025, 0.24, 0), 0.055, "c", r2=0.066)
        m.hd = (H, I3, 0.17)
    else:
        m.hd = (P(0, 0.3, 0), R, 0.12)
    m.bk = (P(-0.1, 0, 0), R, 0.18)
    return m


def figurehead(s):
    """She was on the front of a ship. She has kept going."""
    m = KModel()
    x = lunge(s, 0.4)
    R = rot(pitch=-0.3 - 0.35 * max(s.atk, 0) + 0.25 * max(-s.atk, 0) - 0.9 * s.dead, roll=0.05 * s.s)
    P = frame(V(x - 0.05, 0.2 + 0.03 * s.s * s.walk, 0), R)
    m.capsule(P(-0.05, 0.05, 0), P(0, 0.4, 0), 0.2, 0.14, "a", k=0.03)
    for q in range(8):                                                    # the wave she is carved into
        a = q * 0.8
        m.torus(P(-0.05, 0.02 + 0.035 * q, 0), 0.23 - 0.018 * q, 0.034, "c" if q % 2 else "a", axis=R @ unit(V(0.2 * math.cos(a), 1, 0.2 * math.sin(a))))
    m.ellipsoid(P(0.02, 0.52, 0), (0.12, 0.15, 0.17), "a", R=R)
    m.ellipsoid(P(0.07, 0.54, 0), (0.09, 0.09, 0.13), "gold", R=R)
    H = P(0.09, 0.79, 0)
    m.capsule(P(0.03, 0.62, 0), H, 0.06, None, "b")
    m.ellipsoid(H, (0.115, 0.135, 0.11), "b", R=R)
    for z in (-1, 1):
        m.ellipsoid(H + R @ V(0.1, 0.01, 0.045 * z), (0.018, 0.02, 0.026), "glow", R=R)
        p = H + R @ V(-0.02, 0.09, 0.08 * z)
        for q in range(5):                                                # hair, streaming back
            n = p + R @ V(-0.13, -0.02 - 0.05 * q, 0.025 * z * (1 + s.s))
            m.capsule(p, n, 0.065 - 0.007 * q, 0.06 - 0.007 * q, "c", k=0.02)
            p = n
        el = P(-0.06 + 0.24 * max(s.atk, 0), 0.5 + 0.1 * abs(s.atk), 0.32 * z)
        hn = P(-0.24 + 0.72 * max(s.atk, 0), 0.38 + 0.14 * max(s.atk, 0), 0.26 * z)
        m.capsule(P(0.0, 0.6, 0.16 * z), el, 0.052, 0.045, "b")
        m.capsule(el, hn, 0.045, 0.04, "b")
        m.torus(el, 0.05, 0.016, "gold", axis=unit(hn - el))
    m.ellipsoid(H + R @ V(-0.03, 0.05, 0), (0.12, 0.125, 0.13), "c", R=R)
    m.torus(H + R @ V(0, 0.08, 0), 0.11, 0.022, "gold", axis=R @ V(0.25, 1, 0))
    m.sphere(H + R @ V(0.12, 0.1, 0), 0.034, "glow")
    m.hd, m.bk = (H, R, 0.13), (P(-0.12, 0.5, 0), R, 0.17)
    return m


def undertow(s):
    """The last wave. It was on its way in when everything stopped, and it has been thinking about you ever since."""
    m = KModel()
    x = lunge(s, 0.26)
    dn = 1 - 0.6 * s.dead
    lean = 0.12 * s.s + 0.3 * max(s.atk, 0) - 0.18 * max(-s.atk, 0)
    base_ = V(x - 0.1, 0, 0)
    for q, ca, sa in ring(11, 0.2):
        r = 0.44 + 0.05 * math.sin(q * 2 + TAU * s.t)
        m.ellipsoid(base_ + V(r * ca, 0.06, r * 1.1 * sa), (0.17, 0.1 + 0.04 * (q % 2), 0.17), "a", k=0.06)
        m.sphere(base_ + V(1.16 * r * ca, 0.05, 1.25 * r * sa), 0.05, "white")
    pts = []
    for q in range(9):                                                    # the wave itself: up, and then over
        t = q / 8
        a = 2.6 * t * t
        px = -0.16 + 0.3 * t * (0.2 + math.sin(a) * 1.6) + lean * t
        py = (0.08 + 1.08 * math.sin(min(1.0, t * 1.25) * math.pi / 2) - 0.24 * max(0, t - 0.7) * 3) * dn
        pts.append(base_ + V(px, py, 0))
    for q in range(8):
        r0, r1 = 0.36 - 0.032 * q, 0.36 - 0.032 * (q + 1)
        for z in (-1, 0, 1):
            m.capsule(pts[q] + V(0, 0, z * r0 * 0.72), pts[q + 1] + V(0, 0, z * r1 * 0.72), r0 * 0.6, r1 * 0.6, "a" if z else "b", k=0.07)
    tip = pts[8]
    for q in range(9):                                                    # foam, and it has got fingers in it
        z = -0.24 + 0.06 * q
        m.sphere(tip + V(0.05, 0.02 + 0.03 * math.sin(q * 2.1 + TAU * s.t), z), 0.066, "white")
        if q % 2 == 0:
            m.capsule(tip + V(0.07, 0, z), tip + V(0.16 + 0.1 * max(s.atk, 0), -0.17 - 0.04 * math.sin(q), z * 1.15), 0.045, 0.012, "white")
    F = pts[4] + V(0.27, -0.03, 0)
    if s.dead < 0.9:
        for z in (-1, 1):
            m.ellipsoid(F + V(0.0, 0.04, 0.12 * z), (0.045, 0.075, 0.065), "glow")
            m.sphere(F + V(0.036, 0.03, 0.115 * z), 0.028, "eye")
            up = 0.5 * max(-s.atk, 0)
            hn = base_ + V(0.42 + 0.22 * max(s.atk, 0), (0.34 + up) * dn, (0.58 - 0.22 * max(s.atk, 0)) * z)
            m.capsule(base_ + V(0, 0.4 * dn, 0.3 * z), hn, 0.12, 0.08, "a", k=0.05)
            m.sphere(hn, 0.115, "white", k=0.03)
            for q in (-1, 0, 1):
                m.capsule(hn, hn + V(0.14, -0.05, 0.075 * q), 0.04, 0.012, "white", k=0.02)
        m.ellipsoid(F + V(0.02, -0.13, 0), (0.03, 0.025 + 0.06 * max(s.atk, 0), 0.12), "eye")
        for q in range(3):                                                # things it took, and has not given back
            a = TAU * s.t + q * 2.1
            p = base_ + V(0.38 * math.cos(a), 0.24 + 0.2 * q, 0.42 * math.sin(a))
            if q == 0:
                m.capsule(p, p + V(0.1, 0.26, 0.04), 0.022, None, "c")
            elif q == 1:
                m.torus(p, 0.085, 0.034, "c", axis=V(1, 0.3, 0))
            else:
                m.sphere(p, 0.06, "gold")
    m.hd, m.bk = (F, I3, 0.17), (pts[3] - V(0.2, 0, 0), I3, 0.2)
    return m


# ---------------------------------------------------------------- the Hush
def outline(s):
    """Somebody had started on it. There is a head, and there are arms. They were going to do the rest after lunch."""
    m = KModel()
    x = lunge(s, 0.3)
    y = 0.44 + 0.02 * s.s - 0.36 * s.dead
    R = rot(pitch=-0.15 * s.atk + 1.2 * s.dead)
    P = frame(V(x, y, 0), R)
    H = P(0.02, 0.44, 0)
    w = 0.02
    m.torus(H, 0.15, w, "a", axis=R @ FWD)
    m.torus(H, 0.15, w, "a", axis=R @ ZA)
    m.torus(H, 0.15, w * 0.8, "b", axis=R @ Y)
    face(m, frame(H + R @ V(0.145, 0.0, 0), R), R, 0.055, 0.026, 0.03 * max(s.atk, 0), 0.03, "glow")
    for z in (-1, 1):
        m.capsule(P(0, 0.26, 0.17 * z), P(0, -0.02, 0.1 * z), w, None, "a")
        m.capsule(P(0, 0.27, 0), P(0, 0.26, 0.17 * z), w, None, "a")
        up = s.atk
        el = P(0.1 + 0.08 * max(up, 0), 0.12 + 0.2 * abs(up), 0.28 * z)
        hn = P(0.22 + 0.24 * max(up, 0), 0.06 + 0.36 * max(-up, 0) + 0.16 * max(up, 0), 0.24 * z)
        m.capsule(P(0, 0.25, 0.17 * z), el, w, None, "a")
        m.capsule(el, hn, w, None, "a")
        m.torus(hn, 0.045, w * 0.8, "a", axis=unit(hn - el))
        u = TAU * (s.t + (0.5 if z > 0 else 0))
        st, lf = (0.16 * math.sin(u), 0.09 * max(0, math.cos(u))) if s.walk else (0, 0)
        kn = P(0.05 + 0.5 * st, -0.2, 0.1 * z)
        ft = V(x + st, 0.03 + lf, 0.1 * z) if not s.dead else P(0, -0.44, 0.1 * z)
        m.capsule(P(0, -0.02, 0.1 * z), kn, w, None, "a")
        m.capsule(kn, ft, w, None, "a")
        m.capsule(ft, ft + V(0.1, 0, 0), w, None, "a")
    m.capsule(P(0, -0.02, -0.1), P(0, -0.02, 0.1), w, None, "a")
    for q in range(3):                                                    # the guide lines
        m.torus(P(0, 0.02 + 0.1 * q, 0), 0.115 + 0.02 * q, 0.009, "b", axis=R @ Y)
    m.hd, m.bk = (H, R, 0.15), (P(-0.05, 0.14, 0), R, 0.14)
    return m


def mutebell(s):
    """It rings, and then it is quieter than it was."""
    m = KModel()
    x = lunge(s, 0.24)
    sw = 0.35 * s.s * (0.5 + 0.5 * s.walk) + 0.6 * s.atk
    c = V(x, 0.92 - 0.5 * s.dead + 0.03 * s.c, 0)
    R = rot(pitch=-sw * 0.6, roll=0.25 * s.s * s.walk + 0.9 * s.dead)
    P = frame(c, R)
    for y0, r0, y1, r1 in ((0, 0.1, -0.14, 0.21), (-0.14, 0.21, -0.38, 0.25), (-0.38, 0.25, -0.52, 0.34)):
        m.cyl(P(0, y0, 0), P(0, y1, 0), r0, "a", r2=r1)
    m.torus(P(0, -0.52, 0), 0.33, 0.035, "b", axis=R @ Y)
    m.torus(P(0, -0.2, 0), 0.225, 0.02, "b", axis=R @ Y)
    m.torus(P(0, 0.05, 0), 0.07, 0.022, "b", axis=R @ ZA)
    m.sphere(P(0.07 * s.c, -0.6, 0.05 * s.s), 0.075, "c")
    for z in (-1, 1):                                                     # eyes shut. It is concentrating
        for q in range(4):
            a, b = math.pi * q / 4, math.pi * (q + 1) / 4
            m.capsule(P(0.235, -0.27 - 0.03 * math.sin(a), (0.09 + 0.045 * math.cos(a)) * z), P(0.235, -0.27 - 0.03 * math.sin(b), (0.09 + 0.045 * math.cos(b)) * z), 0.013, None, "eye")
    m.box(P(0.25, -0.37, 0), (0.012, 0.014, 0.06), "eye", R=R)            # and somebody has crossed its mouth out
    for a in (-1, 1):
        m.capsule(P(0.262, -0.37 - 0.035, -0.035 * a), P(0.262, -0.37 + 0.035, 0.035 * a), 0.01, None, "glow")
    if s.atk > 0:
        for q in range(3):
            m.torus(P(0.1, -0.62 - 0.06 * q, 0), 0.24 + 0.1 * q + 0.1 * s.atk, 0.012, "glow", axis=R @ Y)
    m.hd, m.bk = (P(0, -0.1, 0), R, 0.18), (P(-0.1, -0.3, 0), R, 0.24)
    return m


def eraser(s):
    """It is only tidying up. You are in the way, and also you are the mess."""
    m = KModel()
    x = lunge(s, 0.34)
    y = 0.5 + 0.02 * s.s + 0.04 * abs(s.s) * s.walk - 0.3 * s.dead
    R = rot(pitch=-0.3 * s.atk + 0.08, roll=0.07 * s.s * s.walk + 1.1 * s.dead)
    P = frame(V(x, y, 0), R)
    m.box(P(0, -0.16, 0), (0.21, 0.17, 0.28), "a", R=R, r=0.06)
    m.box(P(0, 0.19, 0), (0.225, 0.2, 0.295), "b", R=R, r=0.02)
    m.box(P(0, 0.12, 0), (0.232, 0.028, 0.302), "white", R=R, r=0.005)
    m.box(P(0, 0.31, 0), (0.232, 0.028, 0.302), "white", R=R, r=0.005)
    m.ellipsoid(P(0.03, -0.32, 0), (0.2, 0.05, 0.27), "c", R=R)
    face(m, frame(P(0.235, 0.215, 0), R), R, 0.1, 0.035, 0.03 * max(s.atk, 0), 0.075, "white")
    for z in (-1, 1):
        up = s.atk
        el = P(0.12, 0.05 + 0.3 * max(-up, 0), 0.44 * z)
        hn = P(0.32 + 0.16 * max(up, 0), -0.12 + 0.6 * max(-up, 0) - 0.06 * max(up, 0), 0.38 * z)
        m.capsule(P(0, 0.12, 0.3 * z), el, 0.065, 0.06, "b")
        m.capsule(el, hn, 0.06, 0.07, "b")
        m.box(hn + R @ V(0.03, -0.03, 0), (0.1, 0.075, 0.09), "a", R=R, r=0.03)
    if not s.dead:
        feet(m, s, x, 0.14, y - 0.3, 0.06, "b", "a")
    for q in range(6):                                                    # crumbs of whatever was here before
        a = q * 2.2 + 3 * s.t * s.walk
        m.capsule(V(x + 0.36 * math.cos(a), 0.02, 0.4 * math.sin(a)), V(x + 0.36 * math.cos(a) + 0.05, 0.025, 0.4 * math.sin(a) + 0.03), 0.018, 0.008, "a" if q % 2 else "eye")
    m.hd, m.bk = (P(0, 0.33, 0), R, 0.2), (P(-0.14, 0.05, 0), R, 0.22)
    return m


def shush(s):
    """It is nine feet tall, and it has got its finger on its lips. It has got a great many fingers."""
    m = KModel()
    x = lunge(s, 0.22)
    y = 0.62 + 0.03 * s.s - 0.42 * s.dead
    R = rot(pitch=-0.12 * s.atk + 0.4 * s.dead)
    P = frame(V(x, y, 0), R)
    p = P(0, 0.32, 0)
    for q, ca, sa in ring(12):                                            # a dress of nothing, hanging
        r = 0.32 + 0.03 * math.sin(3 * q + TAU * s.t)
        m.capsule(P(0.1 * ca, 0.22, 0.12 * sa), P(r * ca - 0.05, -0.55 + 0.05 * math.sin(q * 2 + TAU * s.t), r * sa), 0.075, 0.05, "a" if q % 2 else "b", k=0.05)
    m.ellipsoid(P(0, 0.26, 0), (0.13, 0.2, 0.2), "a", k=0.05, R=R)
    H = P(0.05, 0.66, 0)
    m.capsule(p, H, 0.05, None, "a")
    m.ellipsoid(H, (0.15, 0.23, 0.155), "white", R=R)
    for z in (-1, 1):
        m.ellipsoid(H + R @ V(0.125, 0.04, 0.06 * z), (0.03, 0.055, 0.036), "eye", R=R)
        m.capsule(H + R @ V(0.13, 0.13, 0.1 * z), H + R @ V(0.145, 0.15 - 0.05 * max(s.atk, 0), 0.03 * z), 0.01, None, "eye")
    m.ellipsoid(H + R @ V(0.14, -0.1, 0), (0.015, 0.018 + 0.05 * max(s.atk, 0), 0.03), "eye", R=R)
    m.ellipsoid(H + R @ V(-0.06, 0.06, 0), (0.17, 0.25, 0.19), "b", R=R)
    m.sphere(H + R @ V(-0.1, 0.3, 0), 0.1, "b")                           # a bun, very tight
    m.capsule(H + R @ V(-0.1, 0.32, -0.16), H + R @ V(-0.1, 0.28, 0.16), 0.014, None, "gold")
    e, hn = P(0.24, 0.24, 0.26), H + R @ V(0.2 + 0.24 * max(s.atk, 0), -0.2 + 0.12 * s.atk, 0.03)
    m.capsule(P(0, 0.36, 0.17), e, 0.045, 0.04, "a")
    m.capsule(e, hn, 0.04, 0.035, "white")
    m.capsule(hn, hn + R @ V(-0.01 + 0.08 * max(s.atk, 0), 0.17, -0.02), 0.026, 0.018, "white")
    for q in range(3):
        m.sphere(hn + R @ V(0.02, 0.0, 0.035 * (q + 0.5)), 0.03, "white")
    for q in range(6):                                                    # the rest of the hands
        z = -1 if q % 2 else 1
        a = 0.5 + 0.45 * (q // 2) + 0.08 * math.sin(TAU * s.t + q)
        reach = 0.62 + 0.14 * max(s.atk, 0)
        el = P(-0.1, 0.24 + 0.3 * math.sin(a), 0.36 * z)
        h2 = P(-0.02 + 0.2 * max(s.atk, 0), 0.24 + reach * math.sin(a), reach * math.cos(a) * z * 1.05)
        m.capsule(P(-0.08, 0.3, 0.12 * z), el, 0.032, 0.026, "a")
        m.capsule(el, h2, 0.026, 0.022, "white")
        m.sphere(h2, 0.04, "white")
        m.capsule(h2, h2 + R @ V(0.02, 0.15, 0), 0.019, 0.012, "white")
    m.torus(H + R @ V(-0.16, 0.06, 0), 0.36, 0.012, "glow", axis=R @ FWD)
    m.hd, m.bk = (H, R, 0.17), (P(-0.12, 0.2, 0), R, 0.2)
    return m


# ---------------------------------------------------------------- the last minute of all
def doorman(s):
    """A door. It has got a hat, and a list, and you are not on it."""
    m = KModel()
    x = lunge(s, 0.24)
    y = 0.82 + 0.015 * s.s + 0.04 * abs(s.s) * s.walk - 0.3 * s.dead
    R = rot(pitch=-0.12 * s.atk - 0.9 * s.dead, roll=0.06 * s.s * s.walk)
    P = frame(V(x, y, 0), R)
    m.box(P(0, 0, 0), (0.07, 0.66, 0.42), "a", R=R, r=0.02)
    for yy, h in ((0.36, 0.2), (-0.32, 0.26)):
        for z in (-1, 1):
            m.box(P(0.065, yy, 0.2 * z), (0.02, h, 0.14), "b", R=R, r=0.012)
    m.box(P(0.09, 0.4, 0), (0.02, 0.055, 0.32), "eye", R=R, r=0.01)       # a letterbox to look at you through
    for z in (-1, 1):
        m.ellipsoid(P(0.105, 0.4, 0.13 * z), (0.02, 0.035, 0.06), "glow", R=R)
        m.capsule(P(0.11, 0.49, 0.24 * z), P(0.115, 0.46 - 0.04 * max(s.atk, 0), 0.05 * z), 0.018, None, "b")
    m.ellipsoid(P(0.1, 0.03, 0), (0.02, 0.026 + 0.09 * max(s.atk, 0), 0.13), "eye", R=R)
    for z in (-1, 1):                                                     # the moustache is brass, and it is a knocker
        m.capsule(P(0.11, 0.13, 0.03 * z), P(0.12, 0.08, 0.17 * z), 0.04, 0.03, "gold")
        m.capsule(P(0.12, 0.08, 0.17 * z), P(0.12, 0.15, 0.25 * z), 0.03, 0.008, "gold")
    m.sphere(P(0.11, -0.06, -0.33), 0.055, "gold")
    m.cyl(P(-0.0, 0.64, 0), P(-0.02, 1.02, 0), 0.24, "c", r2=0.27)
    m.cyl(P(0.02, 0.64, 0), P(0.02, 0.68, 0), 0.4, "c")
    m.torus(P(0, 0.72, 0), 0.248, 0.028, "gold", axis=R @ Y)
    for z in (-1, 1):
        up = s.atk
        m.ellipsoid(P(0, 0.34, 0.46 * z), (0.13, 0.07, 0.12), "gold", R=R)
        for q in range(4):
            m.capsule(P(0.09 * math.cos(q * 1.5), 0.32, 0.5 * z + 0.08 * math.sin(q * 1.5)), P(0.09 * math.cos(q * 1.5), 0.2, 0.52 * z + 0.08 * math.sin(q * 1.5)), 0.018, None, "gold")
        el = P(0.14, 0.02 + 0.25 * abs(up), 0.64 * z)
        hn = P(0.4 + 0.24 * max(up, 0), 0.0 + 0.6 * max(-up, 0), 0.5 * z)
        m.capsule(P(0, 0.3, 0.46 * z), el, 0.085, 0.08, "c")
        m.capsule(el, hn, 0.08, 0.07, "c")
        m.sphere(hn, 0.1, "white")
        if z > 0:
            m.box(hn + R @ V(0.09, 0.07, 0), (0.015, 0.19, 0.13), "white", R=R @ rot(pitch=0.3), r=0.006)
            for q in range(4):
                m.capsule(hn + R @ V(0.115 - 0.02 * q, 0.17 - 0.06 * q, -0.08), hn + R @ V(0.115 - 0.02 * q, 0.17 - 0.06 * q, 0.07), 0.01, None, "eye")
        else:
            m.capsule(hn + R @ V(0, -0.35, 0), hn + R @ V(0, 0.55, 0), 0.026, None, "metal")
            m.sphere(hn + R @ V(0, 0.6, 0), 0.065, "gold")
    if not s.dead:
        feet(m, s, x, 0.19, y - 0.6, 0.09, "c", "eye")
    m.hd, m.bk = (P(0, 0.9, 0), R, 0.24), (P(-0.12, 0.2, 0), R, 0.3)
    return m


def twelve(s):
    """There are twelve numbers on a clock. This one has got thirteen, and it is not going to tell you which one is extra."""
    m = KModel()
    x = lunge(s, 0.2)
    c = V(x, 0.92 + 0.04 * s.s - 0.5 * s.dead, 0)
    R = rot(pitch=-0.15 * s.atk + 0.7 * s.dead, roll=0.05 * s.c)
    P = frame(c, R)
    m.cyl(P(-0.12, 0, 0), P(0.1, 0, 0), 0.5, "gold")
    m.cyl(P(0.05, 0, 0), P(0.125, 0, 0), 0.43, "white")
    m.torus(P(0.1, 0, 0), 0.47, 0.04, "a", axis=R @ FWD)
    for q in range(13):
        a = q * TAU / 13
        m.box(P(0.13, 0.35 * math.cos(a), 0.35 * math.sin(a)), (0.012, 0.044 if q else 0.06, 0.016 if q else 0.03), "eye" if q else "glow", R=R @ rot(roll=a), r=0.004)
        o = P(0.0, 0.62 * math.cos(a + TAU * s.t / 13), 0.62 * math.sin(a + TAU * s.t / 13))
        m.sphere(o, 0.05 if q else 0.075, "a" if q else "glow")           # the hours, going round outside
    for z in (-1, 1):
        m.ellipsoid(P(0.135, 0.12, 0.13 * z), (0.025, 0.07, 0.055), "eye", R=R)
        m.sphere(P(0.155, 0.13, 0.12 * z), 0.022, "glow")
    m.ellipsoid(P(0.13, -0.16, 0), (0.018, 0.02 + 0.075 * max(s.atk, 0), 0.12), "eye", R=R)
    a1, a2 = TAU * s.t + 3 * s.atk, 0.6 + 0.3 * s.s - 2 * s.atk           # hands. They are hands
    for a, l, r in ((a1, 0.72, 0.034), (a2, 0.52, 0.045)):
        d = R @ V(0, math.cos(a), math.sin(a))
        o = P(0.17, 0, 0)
        m.capsule(o - d * 0.1, o + d * l, r, r * 0.7, "b")
        h = o + d * l
        m.sphere(h, 0.07, "white")
        n = R @ V(0, -math.sin(a), math.cos(a))
        for q in (-1, 0, 1):
            m.capsule(h, h + d * 0.13 + n * 0.055 * q, 0.026, 0.016, "white")
    m.sphere(P(0.18, 0, 0), 0.055, "gold")
    p = P(0, -0.5, 0)
    for q in range(4):                                                    # weights
        z = -0.24 + 0.16 * q
        l = 0.2 + 0.07 * math.sin(TAU * s.t + q)
        m.capsule(P(-0.02, -0.44, z), P(-0.02, -0.5 - l, z), 0.012, None, "metal")
        m.cyl(P(-0.02, -0.5 - l, z), P(-0.02, -0.6 - l, z), 0.045, "a" if q % 2 else "gold")
    m.capsule(P(-0.02, 0.48, 0), P(-0.02, 0.62, 0), 0.05, None, "gold")
    for z in (-1, 1):
        m.capsule(P(-0.02, 0.5, 0.1 * z), P(-0.08, 0.74, 0.34 * z), 0.05, 0.01, "gold")
    m.hd, m.bk = (P(0, 0.3, 0), R, 0.24), (P(-0.14, 0, 0), R, 0.3)
    return m


def nevermind(s):
    """The day that did not want to. It has got the blanket over its head, and the blanket is the sky."""
    m = KModel()
    x = lunge(s, 0.18)
    sq = 1 + 0.03 * s.s - 0.42 * s.dead
    c = V(x, 0, 0)
    for q, ca, sa in ring(14):                                            # the blanket, in heaps
        r = 0.5 + 0.05 * math.sin(q * 2 + TAU * s.t)
        m.ellipsoid(c + V(r * ca, 0.08, r * sa), (0.16, 0.1, 0.16), "a" if q % 2 else "b", k=0.07)
        m.capsule(c + V(0.46 * ca, 0.1, 0.46 * sa), c + V(0.2 * ca - 0.02, 0.86 * sq, 0.24 * sa), 0.17, 0.13, "a" if q % 3 else "b", k=0.09)
    m.ellipsoid(c + V(-0.02, 0.98 * sq, 0), (0.27, 0.25, 0.28), "a", k=0.1)
    g = np.random.default_rng(5)
    for q in range(26):                                                   # stars, in the weave
        a, t = g.uniform(0, TAU), g.uniform(0.05, 0.9)
        r = 0.66 - 0.36 * t
        m.sphere(c + V(r * math.cos(a), (0.1 + 0.8 * t) * sq, r * math.sin(a)), 0.012 + 0.014 * ((q + int(6 * s.t)) % 3 == 0), "white" if q % 4 else "glow")
    F = c + V(0.2, 0.92 * sq, 0)
    m.ellipsoid(F, (0.1, 0.19, 0.19), "eye", k=0.02)                      # and inside, only the eyes
    if s.dead < 0.9:
        for z in (-1, 1):
            lid = 0.3 + 0.7 * abs(s.atk) + 0.12 * s.s * s.idle
            m.ellipsoid(F + V(0.085, 0.03, 0.08 * z), (0.03, 0.055 * lid, 0.05), "glow")
        for q in range(3):
            m.torus(F + V(0.0, 0.01, 0), 0.2 + 0.022 * q, 0.03, "a" if q % 2 else "b", axis=FWD, k=0.03)
        for z in (-1, 1):                                                 # hands come out from under
            up = s.atk
            hn = c + V(0.62 + 0.26 * max(up, 0), 0.24 + 0.7 * max(-up, 0) + 0.2 * max(up, 0), (0.42 - 0.12 * max(up, 0)) * z)
            m.capsule(c + V(0.2, 0.42 * sq, 0.3 * z), hn, 0.12, 0.075, "b", k=0.05)
            m.sphere(hn, 0.09, "c")
            for q in range(4):
                m.capsule(hn, hn + V(0.15, -0.03 + 0.05 * abs(q - 1.5), 0.05 * (q - 1.5)), 0.03, 0.01, "c")
        m.torus(c + V(-0.06, 1.42 * sq, 0), 0.26, 0.028, "glow", axis=unit(V(0.2, 1, 0.1 * s.s)))   # a sun, that it has not switched on
        for q, ca, sa in ring(8, TAU * s.t / 8):
            m.capsule(c + V(-0.06 + 0.32 * ca, 1.42 * sq - 0.06 * ca, 0.32 * sa), c + V(-0.06 + 0.43 * ca, 1.42 * sq - 0.08 * ca, 0.43 * sa), 0.022, 0.004, "glow")
    m.hd, m.bk = (F, I3, 0.22), (c + V(-0.25, 0.6, 0), I3, 0.3)
    return m


def monday(s):
    """Grey. Damp. On time. It has got a briefcase, and there is another Monday in it."""
    m = KModel()
    x = lunge(s, 0.3)
    y = 0.62 + 0.02 * s.s + 0.05 * abs(s.s) * s.walk - 0.3 * s.dead
    R = rot(pitch=-0.18 * s.atk - 0.6 * s.dead, roll=0.05 * s.s * s.walk)
    P = frame(V(x, y, 0), R)
    m.box(P(0, 0.05, 0), (0.24, 0.36, 0.4), "a", R=R, r=0.1)              # a block of flats, more or less, in a suit
    m.box(P(0, 0.46, 0), (0.2, 0.09, 0.32), "a", R=R, r=0.06)
    for r_ in range(3):
        for q in range(4):
            if abs(q - 1.5) > 1 or r_ == 0:
                m.box(P(0.245, 0.28 - 0.17 * r_, -0.24 + 0.16 * q), (0.012, 0.045, 0.04), "glow" if (r_ * 3 + q) % 4 == 0 else "eye", R=R, r=0.004)
    m.box(P(0.245, 0.02, 0), (0.014, 0.26, 0.1), "white", R=R, r=0.004)
    m.capsule(P(0.27, 0.22, 0), P(0.275, -0.14, 0), 0.03, 0.05, "c")
    H = P(0.05, 0.66, 0)
    for a, z, r in ((0, 0, 0.21), (0, -0.19, 0.15), (0, 0.19, 0.15), (0.08, -0.08, 0.15), (0.08, 0.1, 0.14)):
        m.sphere(H + R @ V(-0.02, a, z), r, "b", k=0.07)                  # and the head is weather
    for z in (-1, 1):
        m.ellipsoid(H + R @ V(0.175, 0.0, 0.085 * z), (0.03, 0.032, 0.05), "glow", R=R)
        m.capsule(H + R @ V(0.17, 0.03, 0.15 * z), H + R @ V(0.2, 0.055 - 0.05 * max(s.atk, 0), 0.03 * z), 0.022, None, "eye")
    m.ellipsoid(H + R @ V(0.17, -0.1, 0), (0.02, 0.012 + 0.05 * max(s.atk, 0), 0.075), "eye", R=R)
    for z in (-1, 1):
        up = s.atk
        el = P(0.08, -0.05 + 0.3 * max(-up, 0), 0.58 * z)
        hn = P(0.26 + 0.34 * max(up, 0), -0.24 + 0.85 * max(-up, 0) + 0.12 * max(up, 0), 0.5 * z)
        m.capsule(P(0, 0.3, 0.38 * z), el, 0.1, 0.09, "a")
        m.capsule(el, hn, 0.09, 0.08, "a")
        m.sphere(hn, 0.095, "white")
        if z > 0:
            m.box(hn + R @ V(0.02, -0.2, 0), (0.22, 0.13, 0.05), "c", R=R, r=0.02)
            m.torus(hn + R @ V(0.02, -0.04, 0), 0.05, 0.016, "gold", axis=R @ ZA)
            m.box(hn + R @ V(0.02, -0.13, 0.055), (0.03, 0.02, 0.01), "gold", R=R, r=0.0)
        else:
            m.cyl(hn + R @ V(0.07, -0.02, 0), hn + R @ V(0.07, 0.13, 0), 0.06, "white", r2=0.07)
            m.cyl(hn + R @ V(0.07, 0.12, 0), hn + R @ V(0.07, 0.135, 0), 0.055, "eye")
    if not s.dead:
        feet(m, s, x, 0.19, y - 0.28, 0.1, "a", "eye")
        for q in range(6):
            u = (s.t + q * 0.31) % 1
            a = q * 2.4
            p = H + V(0.05 + 0.2 * math.cos(a), -0.14 - 0.5 * u, 0.36 * math.sin(a))
            m.capsule(p, p + V(0, 0.08, 0), 0.016, 0.005, "glow")
    m.hd, m.bk = (H, R, 0.2), (P(-0.2, 0.2, 0), R, 0.3)
    return m


NEW = {
    # ---- the Leftover Days
    "rsvp": sp(rsvp, (80, (0.62, 0.99), 0.05), (30, (0.3, 0.7), 0.1), (15, (0.4, 0.82), 0.19), glow=20, k=1.12),
    "snapchair": sp(snapchair, (195, (0.44, 0.9), 0.12), (60, (0.34, 0.76), 0.1), glow=60, k=1.15),
    "pinata": sp(pinata, (350, (0.44, 0.88), 0.18), (85, (0.5, 0.95), 0.16), (200, (0.44, 0.9), 0.13), glow=140, k=1.1),
    "candleimp": sp(candleimp, (195, (0.56, 0.97), 0.07), (350, (0.44, 0.86), 0.17), glow=60, k=1.08),
    "raincheck": sp(raincheck, (240, (0.5, 0.95), 0.03), (255, (0.36, 0.74), 0.05), glow=225, k=1.1),
    "birthday": sp(birthday, (75, (0.62, 0.99), 0.06), (350, (0.48, 0.9), 0.15), (200, (0.44, 0.9), 0.14), glow=65, k=2.05),
    # ---- the Nightglass Sea
    "glasscrab": sp(crab, (225, (0.24, 0.8), 0.09), (265, (0.16, 0.5), 0.09), glow=190, k=1.25, gear=("crystals",)),
    "lampfish": sp(lampfish, (265, (0.16, 0.54), 0.1), (240, (0.34, 0.76), 0.08), (190, (0.4, 0.88), 0.12), glow=85, k=1.15),
    "bottlewraith": sp(bottlewraith, (165, (0.34, 0.84), 0.11), (215, (0.5, 0.96), 0.07), (55, (0.36, 0.76), 0.1), glow=95, k=1.14),
    "nightskate": sp(ray, (270, (0.12, 0.46), 0.09), (225, (0.4, 0.9), 0.09), glow=200, k=1.5, gear=("halo",)),
    "figurehead": sp(figurehead, (215, (0.3, 0.76), 0.11), (55, (0.5, 0.92), 0.08), (35, (0.3, 0.72), 0.13), glow=195, k=1.2),
    "undertow": sp(undertow, (255, (0.14, 0.62), 0.11), (225, (0.24, 0.76), 0.11), (30, (0.36, 0.78), 0.13), glow=190, k=1.9),
    # ---- the Hush
    "outline": sp(outline, (270, (0.24, 0.6), 0.02), (265, (0.5, 0.82), 0.02), glow=15, k=1.15),
    "mutebell": sp(mutebell, (270, (0.5, 0.97), 0.015), (280, (0.36, 0.74), 0.05), (285, (0.2, 0.5), 0.07), glow=20, k=1.12),
    "eraser": sp(eraser, (5, (0.5, 0.92), 0.11), (250, (0.3, 0.72), 0.13), (300, (0.3, 0.6), 0.03), glow=15, k=1.25),
    "unmoth": sp(moth, (275, (0.56, 0.99), 0.02), (285, (0.2, 0.5), 0.04), (300, (0.4, 0.8), 0.08), 300, 1.3),
    "statuehush": sp(stoneface, (260, (0.46, 0.97), 0.012), (280, (0.3, 0.66), 0.04), (290, (0.4, 0.78), 0.05), glow=300, k=1.2, metal=270, mlight=(0.4, 0.96)),
    "shush": sp(shush, (275, (0.24, 0.72), 0.05), (285, (0.12, 0.44), 0.06), (300, (0.4, 0.8), 0.08), glow=310, k=1.75),
    # ---- the last minute, and the day after Sunday
    "doorman": sp(doorman, (20, (0.26, 0.66), 0.15), (30, (0.22, 0.54), 0.11), (265, (0.16, 0.48), 0.1), glow=80, k=1.6, metal=80, mlight=(0.4, 0.94)),
    "twelve": sp(twelve, (265, (0.2, 0.6), 0.13), (285, (0.14, 0.44), 0.06), glow=20, k=1.75),
    "nevermind": sp(nevermind, (268, (0.1, 0.46), 0.1), (300, (0.16, 0.54), 0.12), (230, (0.56, 0.97), 0.06), glow=80, k=2.15),
    "monday": sp(monday, (255, (0.26, 0.62), 0.035), (245, (0.44, 0.88), 0.02), (25, (0.3, 0.64), 0.11), glow=85, k=2.2),
}
M.SPECIES.update(NEW)
NEW_HU = {
    "sundaybest": dict(style="dual", outfit="coat", c1=(15, (0.34, 0.76), 0.13), c2=(85, (0.6, 0.99), 0.06), glow=60, hat="plume", trim="gold", weapon="stilettos", mask="c2", skirt="c2", pads="small", back="cape", cape="c1", skinhue=70, sex="f"),
    "ableseaman": dict(style="slash", outfit="coat", c1=(255, (0.16, 0.5), 0.09), c2=(200, (0.44, 0.92), 0.08), glow=190, metal=220, mlight=(0.3, 0.96), hat="bandana", trim="c2", weapon="phase", pads="small", back="ragged", cape="c1", skinhue=205, sex="m"),
    "nobody": dict(style="staff", outfit="robe", c1=(270, (0.5, 0.96), 0.012), c2=(285, (0.26, 0.6), 0.03), glow=310, metal=270, mlight=(0.4, 0.96), hat="hood", mask="c1", sleeve="c1", weapon="staff", back="longcape", cape="c1", skinhue=280),
}
M.HUMANOID.update(NEW_HU)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*NEW, *NEW_HU])
