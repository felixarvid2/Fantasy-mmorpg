"""Seventh book of monsters: the Inkwood, Verdigris, and the good ship Morrow; also the spirits that answer a Summoner.
`python morrow.py [names]` renders, `python morrow.py preview out.png sp:inkblot:idle:0:2 ...` shows a few frames."""
import sys

import frontier  # noqa: F401  registers everything before it
import monsters as M
from bestiary import *
from bestiary import mask
from frontier import ring, bookworm, ZA
from guests import falcon
from gloam import sheetghost
from depths import feline, lantern


# ---------------------------------------------------------------- the Inkwood
def inkblot(s):
    """Somebody pressed too hard, and there it was."""
    m = KModel()
    x = lunge(s, 0.3)
    hop = 0.14 * abs(s.s) if s.walk else 0
    sq = 1 + 0.1 * s.s * s.idle + 0.2 * s.atk - 0.62 * s.dead
    c = V(x, 0.24 * sq + hop, 0)
    m.ellipsoid(V(x, 0.03, 0), (0.42 + 0.14 * s.dead, 0.035, 0.4 + 0.14 * s.dead), "a", k=0.05)
    for a, ca, sa in ring(7, 0.3):
        r = 0.4 + 0.1 * math.sin(a * 3 + 1)
        m.sphere(V(x + r * ca, 0.035, r * sa), 0.06 + 0.02 * math.sin(a * 2), "a", k=0.05)
    m.ellipsoid(c, (0.25, 0.25 * sq, 0.26), "a", k=0.08)
    for q in range(4):                                                    # drops that have not decided which way is down
        u = (s.t + q / 4) % 1
        t = q * 1.9
        m.capsule(c + V(0.12 * math.cos(t), 0.2 * sq, 0.12 * math.sin(t)), c + V((0.12 + 0.14 * u) * math.cos(t), 0.2 * sq + 0.3 * u, (0.12 + 0.14 * u) * math.sin(t)), 0.05 * (1 - u) + 0.01, 0.05, "a", k=0.05)
    if s.dead < 0.9:
        for z in (-1, 1):
            m.ellipsoid(c + V(0.215, 0.05, 0.1 * z), (0.04, 0.075, 0.062), "white")
            m.sphere(c + V(0.25, 0.04, 0.085 * z), 0.032, "eye")
        op = 0.012 + 0.05 * max(s.atk, 0)
        m.ellipsoid(c + V(0.235, -0.09, 0), (0.03, op, 0.09), "glow")
    m.hd, m.bk = (c + V(0, 0.12 * sq, 0), I3, 0.2), (c - V(0.1, 0, 0), I3, 0.22)
    return m


def fold(m, a, b, w, mat, up, t=0.012, taper=0.3):
    """A long triangle of stiff paper from a to b."""
    d = b - a
    ln = np.linalg.norm(d)
    F = frame_from(d, up)
    for q in range(4):
        f = (q + 0.5) / 4
        m.box(a + d * f, (ln / 8 + 0.004, t, w * (1 - (1 - taper) * f)), mat, R=F, r=0.004)


def papertiger(s):
    """Folded from a very angry letter."""
    m = KModel()
    x = lunge(s, 0.36)
    by = 0.46 + (0.05 * abs(s.s) if s.walk else 0.01 * s.s) - 0.26 * s.dead
    R = rot(pitch=(0.07 * s.s if s.walk else 0) - 0.14 * s.atk, roll=1.2 * s.dead)
    P = frame(V(x, by, 0), R)
    for z in (-1, 1):                                                     # two sheets that lean on one another
        for q in range(6):
            f = q / 5
            m.box(P(-0.34 + 0.6 * f, 0.06 + 0.04 * f, 0.1 * z), (0.062, 0.16 + 0.03 * math.sin(f * 3), 0.013), "b" if q % 2 else "a", R=R @ rot(roll=0.42 * z), r=0.004)
        for fx, ph in ((0.2, 0.0 if z < 0 else 0.5), (-0.28, 0.55 if z < 0 else 0.05)):
            u = TAU * (s.t + ph)
            st, lf = (0.16 * math.sin(u), 0.1 * max(0, math.cos(u))) if s.walk else (0, 0)
            hip = P(fx, 0.02, 0.13 * z)
            ft = V(x + fx + st + 0.18 * max(s.atk, 0) * (fx > 0), 0.02 + lf + 0.2 * max(s.atk, 0) * (fx > 0), 0.15 * z) if not s.dead else P(fx, -0.42, 0.15 * z)
            fold(m, hip, ft, 0.08, "a", V(0, 0, 1), 0.02, 0.5)
            m.box(ft + V(0.04, 0.015, 0), (0.06, 0.018, 0.045), "white", r=0.004)
    H = P(0.42 + 0.08 * max(s.atk, 0), 0.24, 0)
    Q = frame(H, R)
    fold(m, P(0.22, 0.1, 0), H, 0.13, "a", R @ Y, 0.07, 0.8)
    m.box(H, (0.1, 0.11, 0.13), "a", R=R @ rot(roll=0.785), r=0.006)
    fold(m, Q(0.04, -0.01, 0), Q(0.24, -0.06, 0), 0.1, "white", R @ Y, 0.045, 0.4)
    jaw = 0.05 + 0.13 * max(s.atk, 0)
    fold(m, Q(0.04, -0.08, 0), Q(0.2, -0.1 - jaw, 0), 0.075, "c", R @ Y, 0.012, 0.5)
    m.sphere(Q(0.25, -0.05, 0), 0.026, "eye")
    for z in (-1, 1):
        fold(m, Q(-0.03, 0.09, 0.09 * z), Q(-0.07, 0.24, 0.14 * z), 0.05, "a", R @ V(1, 0, 0), 0.014, 0.1)
        m.box(Q(0.09, 0.045, 0.085 * z), (0.018, 0.028, 0.034), "glow", R=R @ rot(roll=0.5 * z), r=0.004)
        m.capsule(Q(0.12, 0.1, 0.12 * z), Q(0.13, 0.075, 0.05 * z), 0.014, None, "b")
        for q in range(2):
            m.capsule(Q(0.17, -0.09, (0.04 + 0.02 * q) * z), Q(0.18, -0.15, (0.04 + 0.02 * q) * z), 0.013, 0.002, "white")
    p = P(-0.38, 0.12, 0)
    for q in range(4):                                                    # tail, pleated
        n = P(-0.5 - 0.06 * q, 0.2 + 0.12 * q, (0.08 if q % 2 else -0.08) * (1 + 0.4 * s.s))
        fold(m, p, n, 0.045, "b" if q % 2 else "a", R @ V(1, 0, 0), 0.012, 0.9)
        p = n
    m.hd, m.bk = (H, R, 0.15), (P(-0.05, 0.14, 0), R, 0.18)
    return m


def quillhog(s):
    """It has written eleven novels, all of them on other people."""
    m = KModel()
    x = lunge(s, 0.26)
    by = 0.24 + 0.015 * s.s + 0.04 * abs(s.s) * s.walk - 0.06 * s.dead
    R = rot(pitch=-0.2 * s.atk, roll=1.0 * s.dead)
    P = frame(V(x, by, 0), R)
    m.ellipsoid(P(-0.04, 0.02, 0), (0.3, 0.2, 0.22), "a", R=R)
    m.capsule(P(0.18, 0, 0), P(0.38, -0.04, 0), 0.12, 0.045, "c", k=0.05)
    m.sphere(P(0.42, -0.035, 0), 0.032, "eye")
    fl = 0.12 * max(s.atk, 0) + 0.1 * max(-s.atk, 0)
    for r_ in range(5):                                                   # quills: white shaft, black nib
        for q in range(7):
            a = -1.25 + q * 0.417
            b = 0.55 - 0.42 * r_
            o = V(-0.06 - 0.055 * r_, 0.06, 0)
            d = R @ unit(V(0.35 * b - 0.62 + 0.3 * fl, math.cos(a) * 0.9 + 0.1, math.sin(a) * 0.95))
            st = P(*(o + V(0.12 - 0.05 * r_, 0.12 * math.cos(a), 0.17 * math.sin(a))))
            ln = 0.26 + 0.05 * ((q + r_) % 2) + fl
            m.capsule(st, st + d * ln, 0.022, 0.014, "white" if (q + r_) % 3 else "b")
            m.capsule(st + d * ln, st + d * (ln + 0.08), 0.016, 0.002, "eye" if (q + r_) % 2 else "glow")
    for z in (-1, 1):
        m.sphere(P(0.27, 0.06, 0.085 * z), 0.032, "eye")
        m.sphere(P(0.295, 0.075, 0.08 * z), 0.013, "white")
        m.sphere(P(0.14, 0.12, 0.13 * z), 0.05, "c")
        for q in (0.12, -0.16):
            ph = TAU * (s.t + (q > 0) * 0.5 + (z > 0) * 0.5)
            f = V(x + q + (0.06 * math.sin(ph) if s.walk else 0), 0.03 + (0.04 * max(0, math.cos(ph)) if s.walk else 0), 0.12 * z)
            m.capsule(P(q, -0.08, 0.11 * z), f, 0.045, 0.035, "c")
    m.hd, m.bk = (P(0.2, 0.06, 0), R, 0.13), (P(-0.1, 0.1, 0), R, 0.2)
    return m


def typewriter(s):
    """It walks on its type bars. It is halfway through a sentence, and you are in it."""
    m = KModel()
    x = lunge(s, 0.26)
    by = 0.38 + 0.02 * s.s * (1 + s.walk) - 0.24 * s.dead
    R = rot(pitch=-0.14 * s.atk, roll=0.3 * s.dead)
    P = frame(V(x, by, 0), R)
    m.box(P(-0.06, 0.05, 0), (0.24, 0.1, 0.27), "a", R=R, r=0.04)
    m.box(P(0.16, -0.01, 0), (0.15, 0.05, 0.25), "a", R=R @ rot(pitch=0.0), r=0.03)
    for r_ in range(3):                                                   # keys
        for q in range(6):
            dn = 0.025 if (q + r_ * 2 + int(s.t * 8)) % 7 == 0 else 0
            c = P(0.26 - 0.09 * r_, 0.05 + 0.035 * r_ - dn, -0.2 + 0.08 * q + 0.02 * r_)
            m.cyl(c, c + R @ V(0, 0.02, 0), 0.03, "white" if (q + r_) % 5 else "glow")
    cr = 0.09 * (s.s if s.walk or s.idle else s.atk)
    m.cyl(P(-0.16, 0.21, -0.34 + cr), P(-0.16, 0.21, 0.34 + cr), 0.06, "eye")  # carriage
    for z in (-1, 1):
        m.cyl(P(-0.16, 0.21, (0.34 * z) + cr), P(-0.16, 0.21, (0.4 * z) + cr), 0.075, "gold")
    m.box(P(-0.2, 0.4, cr), (0.012, 0.2, 0.2), "white", R=R @ rot(pitch=0.22), r=0.004)
    for q in range(4):
        m.box(P(-0.165 - 0.03 * q, 0.33 + 0.065 * q, cr - 0.02 * (q == 3)), (0.008, 0.01, 0.13 - 0.05 * (q == 3)), "eye", R=R @ rot(pitch=0.22), r=0.002)
    up = max(s.atk, 0)
    for q in range(5):                                                    # type bars, up in a fan
        a = (q - 2) * 0.42
        m.capsule(P(0.0, 0.1, 0.04 * (q - 2)), P(0.0 + 0.18 * up, 0.27 + 0.08 * math.cos(a) + 0.05 * up, 0.22 * math.sin(a)), 0.013, 0.018, "metal")
    for z in (-1, 1):
        m.cyl(P(0.02, 0.15, 0.17 * z), P(0.02, 0.19, 0.17 * z), 0.075, "gold")   # spools: also eyes
        m.sphere(P(0.05, 0.2, 0.17 * z), 0.05, "white")
        m.sphere(P(0.09, 0.21, 0.165 * z), 0.026, "eye")
        for q in range(4):
            ph = TAU * (s.t + (q % 2) * 0.5 + (z > 0) * 0.5)
            st, lf = (0.08 * math.sin(ph), 0.08 * max(0, math.cos(ph))) if s.walk else (0, 0)
            a = P(0.2 - 0.14 * q, -0.03, 0.24 * z)
            f = V(x + 0.32 - 0.21 * q + st, 0.02 + lf, 0.5 * z)
            k = (a + f) / 2 + V(0, 0.2 * (1 - 0.6 * s.dead), 0.05 * z)
            m.capsule(a, k, 0.024, 0.02, "metal")
            m.capsule(k, f, 0.02, 0.016, "metal")
            m.box(f + V(0.0, 0.01, 0), (0.035, 0.025, 0.025), "gold", r=0.006)
    m.capsule(P(-0.16, 0.23, 0.38 + cr), P(-0.02, 0.33, 0.48 + cr), 0.016, 0.02, "metal")
    m.hd, m.bk = (P(-0.05, 0.18, 0), R, 0.2), (P(-0.2, 0.1, 0), R, 0.22)
    return m


def fullstop(s):
    """The Full Stop. It is where sentences go. It has been getting bigger, because nobody ever comes back."""
    m = KModel()
    x = lunge(s, 0.34)
    y = 0.72 + 0.04 * s.s - 0.4 * s.dead
    c = V(x, y, 0)
    r = 0.5 * (1 + 0.03 * s.s + 0.07 * max(s.atk, 0))
    R = rot(pitch=-0.12 * s.atk)
    P = frame(c, R)
    m.sphere(c, r, "a")
    for a, ca, sa in ring(9, s.t * TAU / 9):                              # it drips upwards
        u = (s.t + a) % 1
        b = P(0.42 * ca, 0.26, 0.42 * sa)
        m.capsule(b, b + V(0, 0.18 + 0.2 * u, 0), 0.07, 0.012, "a", k=0.05)
    m.ellipsoid(V(x * 0.5, 0.03, 0), (0.62, 0.03, 0.62), "a", k=0.04)
    op = 0.06 + 0.13 * max(s.atk, 0) + 0.012 * s.c
    m.ellipsoid(P(0.42 * r / 0.5, -0.12, 0), (0.11, op, 0.22), "glow", R=R)    # inside, there is a page with nothing on it
    m.ellipsoid(P(0.46 * r / 0.5, -0.12, 0), (0.09, op * 0.7, 0.18), "white", R=R)
    for q in range(6):
        z = -0.17 + 0.068 * q
        m.capsule(P(0.485 * r / 0.5, -0.12 + op, z), P(0.49 * r / 0.5, -0.12 + op * 0.45, z), 0.022, 0.003, "a")
    for z in (-1, 1):                                                     # inverted commas, for eyes
        e = P(0.42 * r / 0.5, 0.17, 0.17 * z)
        m.sphere(e, 0.085, "white")
        p = e
        for q in range(4):
            n = e + R @ V(0.03, -0.045 * (q + 1), -0.022 * (q + 1) * (q + 1) * 0.4)
            m.capsule(p, n, 0.055 - 0.013 * q, 0.045 - 0.013 * q, "white", k=0.01)
            p = n
        m.sphere(e + R @ V(0.07, 0.01, -0.015 * z), 0.036, "eye")
    lines = 14
    for q in range(lines):                                                # a sentence, going round and round it, looking for the way in
        a = q * TAU / lines + s.t * TAU / lines
        d = V(math.cos(a), 0.22 * math.sin(a), math.sin(a))
        p = c + d * 0.78
        F = rot(yaw=-a) @ rot(roll=0.15)
        k = q % 5
        w = 0.045
        if k == 0:
            m.box(p, (0.02, 0.085, w * 0.45), "gold", R=F, r=0.004)
            m.box(p + F @ V(0, 0.075, 0), (0.02, 0.018, w * 1.5), "gold", R=F, r=0.004)
        elif k == 1:
            for h in (-1, 1):
                m.capsule(p + F @ V(0, 0.09, 0), p + F @ V(0, -0.085, 0.06 * h), 0.02, None, "gold")
            m.capsule(p + F @ V(0, -0.02, -0.04), p + F @ V(0, -0.02, 0.04), 0.016, None, "gold")
        elif k == 2:
            m.torus(p, 0.066, 0.022, "gold", axis=F @ V(1, 0, 0))
        elif k == 3:
            m.box(p, (0.02, 0.09, 0.02), "gold", R=F, r=0.004)
            for h in (-1, 0, 1):
                m.box(p + F @ V(0, 0.07 * h, 0.03), (0.02, 0.016, 0.05), "gold", R=F, r=0.004)
        else:
            m.capsule(p + F @ V(0, 0.08, -0.045), p + F @ V(0, -0.08, 0.045), 0.02, None, "gold")
            m.capsule(p + F @ V(0, 0.08, 0.045), p + F @ V(0, -0.08, -0.045), 0.02, None, "gold")
    m.hd, m.bk = (P(0, 0.36, 0), R, 0.3), (P(-0.2, 0, 0), R, 0.45)
    return m


# ---------------------------------------------------------------- Verdigris
def cymbalmonkey(s):
    """Wound up once, by a king. The king is gone. The spring was a very good spring."""
    m = KModel()
    x = lunge(s, 0.2)
    by = 0.3 + 0.05 * abs(s.s) * s.walk - 0.1 * s.dead
    R = rot(pitch=-0.12 * s.atk + 1.0 * s.dead, roll=0.1 * s.s * s.walk)
    P = frame(V(x, by, 0), R)
    m.ellipsoid(P(0, 0.12, 0), (0.15, 0.19, 0.16), "a", R=R)
    m.ellipsoid(P(0.07, 0.1, 0), (0.1, 0.14, 0.115), "gold", R=R)
    for q in range(3):
        m.sphere(P(0.165, 0.17 - 0.06 * q, 0), 0.016, "metal")
    for z in (-1, 1):
        ph = TAU * (s.t + (z > 0) * 0.5)
        f = V(x + 0.03 + (0.1 * math.sin(ph) if s.walk else 0), 0.035, 0.11 * z) if not s.dead else P(0.12, -0.25, 0.12 * z)
        m.capsule(P(0, -0.02, 0.08 * z), f, 0.06, 0.045, "a", k=0.02)
        m.ellipsoid(f + V(0.04, -0.005, 0), (0.08, 0.03, 0.05), "c")
        cl = 0.5 + 0.5 * math.cos(TAU * s.t * 2) if not s.anim == "attack" else (1.0 if s.atk < 0 else 0.0)
        sh, hn = P(0.02, 0.24, 0.14 * z), P(0.26, 0.2 + 0.04 * cl, (0.045 + 0.19 * cl) * z)
        el = (sh + hn) / 2 + R @ V(-0.04, -0.06, 0.1 * z)
        m.capsule(sh, el, 0.045, 0.04, "a", k=0.02)
        m.capsule(el, hn, 0.04, 0.036, "a", k=0.02)
        m.cyl(hn + R @ V(0, 0, -0.006 * z), hn + R @ V(0, 0, 0.014 * z), 0.135, "gold")
        m.ellipsoid(hn + R @ V(0, 0, 0.012 * z), (0.05, 0.05, 0.035), "gold", R=R)
        if s.atk > 0.9:
            for a, ca, sa in ring(6):
                m.capsule(hn + R @ V(0.15 * ca, 0.15 * sa, 0), hn + R @ V(0.23 * ca, 0.23 * sa, 0), 0.018, 0.003, "glow")
    H = P(0.03, 0.45, 0)
    m.sphere(H, 0.16, "a")
    m.ellipsoid(H + R @ V(0.09, -0.045, 0), (0.09, 0.075, 0.105), "c", R=R)
    for z in (-1, 1):
        m.ellipsoid(H + R @ V(0.12, 0.045, 0.06 * z), (0.04, 0.05, 0.045), "white", R=R)
        m.sphere(H + R @ V(0.155, 0.045, 0.06 * z), 0.022, "glow" if s.atk else "eye")
        m.torus(H + R @ V(0.0, 0.0, 0.175 * z), 0.05, 0.022, "c", axis=R @ ZA)
        m.sphere(H + R @ V(0.0, 0.0, 0.17 * z), 0.045, "gold")
    m.box(H + R @ V(0.165, -0.06, 0), (0.02, 0.02 + 0.03 * max(s.atk, 0), 0.075), "white", R=R, r=0.006)
    m.cyl(H + R @ V(-0.02, 0.13, 0), H + R @ V(-0.03, 0.24, 0), 0.08, "b", r2=0.07)
    m.cyl(H + R @ V(-0.02, 0.13, 0), H + R @ V(-0.02, 0.145, 0), 0.105, "gold")
    m.capsule(H + R @ V(-0.03, 0.25, 0), H + R @ V(-0.12, 0.29 + 0.02 * s.s, 0), 0.014, 0.024, "glow")
    w = TAU * s.t
    k = P(-0.2, 0.14, 0)                                                  # the key
    m.capsule(P(-0.12, 0.14, 0), k, 0.018, None, "metal")
    for q in (-1, 1):
        m.torus(k + R @ V(-0.03, 0.06 * math.cos(w) * q, 0.06 * math.sin(w) * q), 0.045, 0.014, "metal", axis=R @ V(1, 0, 0))
    m.hd, m.bk = (H, R, 0.16), (P(-0.08, 0.14, 0), R, 0.15)
    return m


def bellorchid(s):
    """It rings for insects. It has started ringing for larger things."""
    m = KModel()
    x = lunge(s, 0.04)
    sw = 0.1 * s.s + 0.35 * s.atk
    R0 = rot(pitch=1.0 * s.dead)
    B = V(x, 0.03, 0)
    for a, ca, sa in ring(6, 0.4):                                        # leaves
        r = 0.42 + 0.06 * math.sin(a * 2)
        up = 0.13 + 0.02 * s.c
        d = V(ca, 0, sa)
        m.ellipsoid(B + d * r * 0.55 + V(0, up, 0), (r * 0.55, 0.022, 0.11), "b", R=frame_from(d + V(0, 0.18, 0), Y))
        m.capsule(B, B + d * r + V(0, up + 0.05, 0), 0.02, 0.006, "c")
    pts = [B + R0 @ V(0, 0, 0), B + R0 @ V(-0.1, 0.35, 0), B + R0 @ V(-0.1 + 0.2 * sw, 0.7, 0.03 * s.c), B + R0 @ V(0.06 + 0.4 * sw, 0.98, 0), B + R0 @ V(0.26 + 0.5 * sw, 0.98 - 0.05 * s.atk, 0)]
    for q in range(4):
        m.capsule(pts[q], pts[q + 1], 0.06 - 0.008 * q, 0.052 - 0.008 * q, "b", k=0.03)
    H = pts[-1]
    R = rot(pitch=-0.35 + 1.0 * max(s.atk, 0) + 0.12 * s.s)
    Q = frame(H, R)
    m.sphere(Q(0, 0.02, 0), 0.07, "gold")
    prev = Q(0, 0.0, 0)
    for q, (y, r) in enumerate(((-0.06, 0.13), (-0.16, 0.17), (-0.27, 0.19), (-0.37, 0.26))):
        n = Q(0, y, 0)
        m.cyl(prev, n, (0.07, 0.13, 0.17, 0.19)[q], "a", r2=r, k=0.01)
        prev = n
    m.torus(Q(0, -0.37, 0), 0.255, 0.024, "gold", axis=R @ Y)
    for a, ca, sa in ring(6, 0.2):                                        # petals peel back from the rim
        m.ellipsoid(Q(0.33 * ca, -0.39, 0.33 * sa), (0.12, 0.018, 0.085), "c", R=R @ rot(yaw=-a) @ rot(pitch=0.4))
    m.capsule(Q(0, -0.2, 0), Q(0.07 * s.c, -0.46, 0.05 * s.s), 0.024, 0.02, "gold")
    m.sphere(Q(0.07 * s.c, -0.48, 0.05 * s.s), 0.06, "glow")
    for z in (-1, 1):
        m.ellipsoid(Q(0.15, -0.14, 0.07 * z), (0.03, 0.04, 0.035), "glow", R=R)
    for q in range(3):
        a = pts[1] + V(0, 0.09 * q, 0)
        m.capsule(a, a + V(0.12 * (-1) ** q, 0.1, 0.12), 0.012, 0.004, "b")
        m.sphere(a + V(0.13 * (-1) ** q, 0.08, 0.13), 0.04, "a")
    m.hd, m.bk = (Q(0, -0.08, 0), R, 0.18), (pts[1], I3, 0.16)
    return m


def stoneface(s):
    """A temple used to have a hundred of these, all frowning. This one has kept it up."""
    m = KModel()
    x = lunge(s, 0.36)
    hop = 0.16 * abs(s.s) if s.walk else 0
    R = rot(pitch=(0.12 * s.c if s.walk else 0) - 0.3 * s.atk, roll=1.2 * s.dead)
    P = frame(V(x, 0.44 + hop - 0.1 * s.dead, 0), R)
    m.box(P(0, 0, 0), (0.28, 0.4, 0.31), "a", R=R, r=0.09)
    m.box(P(0.05, 0.27, 0), (0.29, 0.085, 0.33), "a", R=R, r=0.04)        # brow
    m.box(P(0.31, 0.04, 0), (0.09, 0.17, 0.075), "a", R=R @ rot(pitch=-0.18), r=0.03)
    m.box(P(0.28, -0.31, 0), (0.08, 0.09, 0.2), "a", R=R, r=0.04)
    op = 0.025 + 0.09 * max(s.atk, 0)
    m.box(P(0.285, -0.19 + op * 0.2, 0), (0.05, op, 0.19), "eye", R=R, r=0.01)
    for q in range(5):
        m.box(P(0.31, -0.19 + op * 0.7, -0.14 + 0.07 * q), (0.03, 0.026, 0.026), "gold", R=R, r=0.006)
    for z in (-1, 1):
        m.box(P(0.27, 0.12, 0.17 * z), (0.05, 0.05, 0.085), "eye", R=R, r=0.01)
        m.sphere(P(0.3, 0.12, 0.165 * z), 0.042 + 0.012 * max(s.atk, 0), "glow")
        m.box(P(0.34, 0.225, 0.17 * z), (0.045, 0.026, 0.115), "a", R=R @ rot(roll=0.32 * z), r=0.012)
        m.box(P(-0.02, 0.02, 0.33 * z), (0.09, 0.2, 0.05), "a", R=R, r=0.03)
        m.torus(P(0, -0.2, 0.37 * z), 0.075, 0.022, "gold", axis=R @ ZA)
        for q in range(3):
            m.box(P(0.21, -0.02 - 0.07 * q, 0.25 * z), (0.1, 0.016, 0.075), "c", R=R @ rot(roll=0.35 * z), r=0.005)
    g = np.random.default_rng(8)
    for q in range(26):                                                   # moss, and one flower
        a, b = g.random() * TAU, g.random()
        m.sphere(P(0.24 * math.cos(a) * b - 0.02, 0.37 + 0.03 * g.random(), 0.28 * math.sin(a) * b), 0.05 + 0.03 * g.random(), "b", k=0.03)
    for q in range(4):
        z = -0.26 + 0.17 * q
        p = P(0.22, 0.36, z)
        for e in range(4):
            n = P(0.3 + 0.01 * e, 0.27 - 0.08 * e, z + 0.03 * math.sin(e * 2 + q))
            m.capsule(p, n, 0.02, 0.016, "b")
            p = n
    c = P(-0.05, 0.5, 0.12)
    for a, ca, sa in ring(5):
        m.sphere(c + R @ V(0.045 * ca, 0, 0.045 * sa), 0.034, "white")
    m.sphere(c, 0.03, "gold")
    m.hd, m.bk = (P(0, 0.34, 0), R, 0.26), (P(-0.2, 0.05, 0), R, 0.28)
    return m


def coil(s):
    """Quetzalcoil. A mile of copper, wound by hand, with feathers. It was a god, and before that it was the wiring."""
    m = KModel()
    x = lunge(s, 0.26)
    dn = s.dead
    n = 44
    pts = []
    for q in range(n):                                                    # two turns on the ground, and up
        f = q / (n - 1)
        if f < 0.62:
            u = f / 0.62
            a = u * TAU * 2.1 + 0.3
            r = 0.62 - 0.26 * u
            pts.append((V(-0.12 + r * math.cos(a), 0.1 + 0.3 * u * (1 - 0.6 * dn), r * math.sin(a)), 0.06 + 0.09 * min(1, u * 3)))
        else:
            u = (f - 0.62) / 0.38
            a = TAU * 2.1 + 0.3
            b = V(-0.12 + 0.36 * math.cos(a), 0.4 * (1 - 0.6 * dn), 0.36 * math.sin(a))
            e = V(0.22 + x, (1.22 + 0.04 * s.s) * (1 - 0.75 * dn), 0.04 * s.c)
            mid = V(-0.34 - 0.1 * max(-s.atk, 0), 0.85 * (1 - 0.7 * dn), -0.12)
            pts.append((b * (1 - u) ** 2 + mid * 2 * u * (1 - u) + e * u * u, 0.15 - 0.02 * u))
    for q, (p, r) in enumerate(pts):
        if q:
            m.capsule(pts[q - 1][0], p, pts[q - 1][1], r, "a" if q % 2 else "gold", k=0.01)
        if q % 2 == 0 and q > 4:
            d = unit(pts[min(q + 1, n - 1)][0] - p)
            m.capsule(p + V(0, r * 0.7, 0), p + V(0, r * 0.9 + 0.1, 0) - d * 0.12, 0.04, 0.006, "b" if q % 4 else "c")
    H, R = pts[-1][0] + V(0.08, 0.04, 0), rot(pitch=-0.1 - 0.25 * s.atk + 0.4 * dn)
    Q = frame(H, R)
    jaw = 0.06 + 0.3 * max(s.atk, 0)
    m.ellipsoid(Q(0, 0.03, 0), (0.2, 0.13, 0.16), "a", R=R, k=0.03)
    m.capsule(Q(0.1, 0.02, 0), Q(0.36, 0.0 + 0.08 * jaw, 0), 0.1, 0.055, "gold", k=0.03)
    m.capsule(Q(0.05, -0.08, 0), Q(0.3, -0.1 - 0.3 * jaw, 0), 0.065, 0.04, "gold", k=0.02)
    m.capsule(Q(0.3, -0.05, 0), Q(0.5 + 0.1 * jaw, -0.08 - 0.1 * jaw + 0.02 * s.s, 0), 0.014, 0.008, "glow")
    for z in (-1, 1):
        m.ellipsoid(Q(0.13, 0.09, 0.11 * z), (0.045, 0.045, 0.03), "glow", R=R)
        m.capsule(Q(0.2, 0.15, 0.13 * z), Q(0.06, 0.17, 0.13 * z), 0.024, None, "metal")
        for q in range(2):
            m.capsule(Q(0.24 + 0.07 * q, -0.01, 0.06 * z), Q(0.25 + 0.07 * q, -0.09, 0.06 * z), 0.018, 0.003, "white")
        for q in range(6):                                                # the crown of feathers
            a = -0.35 + q * 0.42
            d = R @ unit(V(-0.55, math.sin(a) * 0.95 + 0.1, math.cos(a) * z))
            b0 = Q(-0.06, 0.03, 0.08 * z)
            ln = 0.42 + 0.05 * (q % 2) + 0.05 * s.s
            m.ellipsoid(b0 + d * ln * 0.6, (ln * 0.5, 0.016, 0.062), ("b", "c", "white")[q % 3], R=frame_from(d, R @ V(1, 0, 0)))
            m.sphere(b0 + d * ln * 1.03, 0.032, "gold")
    m.torus(Q(-0.05, 0.0, 0), 0.16, 0.026, "metal", axis=R @ V(1, -0.2, 0))
    for q in range(4):                                                    # it still carries a current
        a = q * 1.57 + s.t * 6.28
        p = V(0.72 * math.cos(a) - 0.12, 0.3 + 0.12 * math.sin(3 * a), 0.72 * math.sin(a))
        for e in range(3):
            nx = p + V(0.06 * math.cos(a + e * 2), 0.1, 0.06 * math.sin(a + e * 2.4))
            m.capsule(p, nx, 0.016, 0.012, "glow")
            p = nx
    m.hd, m.bk = (H, R, 0.17), (pts[-8][0], I3, 0.18)
    return m


# ---------------------------------------------------------------- the Morrow
def polisher(s):
    """It has polished this corridor every night for four hundred years. You are standing on it."""
    m = KModel()
    x = lunge(s, 0.34)
    y = 0.16 + 0.006 * s.s - 0.05 * s.dead
    R = rot(pitch=0.06 * s.atk + 0.02 * s.s, roll=0.5 * s.dead)
    P = frame(V(x, y, 0), R)
    m.cyl(P(0, -0.06, 0), P(0, 0.08, 0), 0.34, "a", r2=0.31)
    m.torus(P(0, -0.02, 0), 0.34, 0.03, "metal", axis=R @ Y)
    m.ellipsoid(P(0, 0.08, 0), (0.3, 0.1, 0.3), "white", R=R)
    w = s.t * TAU
    for a, ca, sa in ring(10, w):
        m.capsule(P(0.3 * ca, -0.09, 0.3 * sa), P(0.43 * ca, -0.13, 0.43 * sa), 0.03, 0.018, "c")
    m.cyl(P(-0.02, 0.15, 0), P(-0.02, 0.23, 0), 0.11, "metal", r2=0.09)
    m.sphere(P(-0.02, 0.25, 0), 0.07, "glow")
    for z in (-1, 1):
        m.ellipsoid(P(0.27, 0.07, 0.095 * z), (0.05, 0.04, 0.055), "eye", R=R)
        m.sphere(P(0.305, 0.075, 0.095 * z), 0.024, "glow")
        m.capsule(P(0.24, 0.15 - 0.03 * max(s.atk, 0), 0.05 * z), P(0.2, 0.17, 0.17 * z), 0.018, None, "b")
        a, b = P(-0.05, 0.16, 0.2 * z), P(0.22 + 0.15 * max(s.atk, 0), 0.3 + 0.12 * s.atk, 0.4 * z)
        k = (a + b) / 2 + R @ V(-0.02, 0.14, 0.08 * z)
        m.capsule(a, k, 0.024, None, "metal")
        m.capsule(k, b, 0.024, None, "metal")
        m.sphere(k, 0.036, "gold")
        if z > 0:
            m.box(b, (0.03, 0.045, 0.1), "b", R=R, r=0.012)               # one arm sponges
            m.sphere(b + R @ V(0.03, -0.05, 0.05), 0.035, "white", k=0.02)
            m.sphere(b + R @ V(0.03, -0.05, -0.02), 0.045, "white", k=0.02)
        else:
            m.capsule(b - R @ V(0, 0.03, 0), b + R @ V(0, 0.09, 0), 0.05, 0.03, "c")   # and one sprays
            m.box(b + R @ V(0.04, 0.13, 0), (0.05, 0.018, 0.018), "metal", R=R, r=0.006)
    m.hd, m.bk = (P(0, 0.2, 0), R, 0.22), (P(-0.18, 0.08, 0), R, 0.2)
    return m


def cryopod(s):
    """A bed with a glass lid. Somebody got up. The bed would like them to come back."""
    m = KModel()
    x = lunge(s, 0.28)
    by = 0.24 + 0.03 * abs(s.s) * s.walk - 0.1 * s.dead
    R = rot(pitch=0.12 * (1 - s.dead) - 0.22 * s.atk + 0.5 * s.dead, roll=0.05 * s.s * s.walk)
    P = frame(V(x, by, 0), R)
    m.capsule(P(-0.08, 0.16, 0), P(-0.08, 0.92, 0), 0.3, 0.27, "a")
    m.capsule(P(-0.02, 0.18, 0), P(-0.02, 0.9, 0), 0.25, 0.22, "eye")     # the hollow
    m.ellipsoid(P(0.06, 0.5, 0), (0.18, 0.42, 0.19), "b", R=R, k=0.02)    # mattress
    m.ellipsoid(P(0.16, 0.83, 0), (0.08, 0.09, 0.15), "white", R=R)       # pillow
    for q in range(4):
        m.box(P(0.235, 0.62 - 0.12 * q, 0), (0.014, 0.012, 0.16), "gold", R=R, r=0.004)
    op = 0.25 + 0.75 * max(s.atk, 0) + 0.06 * s.s + 0.8 * s.dead          # the lid is the mouth, and it swings
    L = P(-0.05, 0.55, -0.27)
    D = R @ rot(yaw=0.5 + op)
    for q in range(5):
        a = -0.8 + 0.4 * q
        m.capsule(L + D @ V(0.09 + 0.1 * math.cos(a), -0.36, 0.26 + 0.22 * math.sin(a)), L + D @ V(0.09 + 0.1 * math.cos(a), 0.36, 0.26 + 0.22 * math.sin(a)), 0.05, None, "c")
    for y in (-0.4, 0.4):
        m.capsule(L + D @ V(0.09, y, 0.04), L + D @ V(0.12, y, 0.48), 0.032, None, "metal")
    m.capsule(L + D @ V(0.1, -0.4, 0.5), L + D @ V(0.1, 0.4, 0.5), 0.026, None, "metal")
    for z in (-1, 1):
        m.ellipsoid(P(0.18, 1.06, 0.1 * z), (0.035, 0.035, 0.05), "glow", R=R)
        ph = TAU * (s.t + (z > 0) * 0.5)
        f = V(x + (0.13 * math.sin(ph) if s.walk else 0.02), 0.04 + (0.08 * max(0, math.cos(ph)) if s.walk else 0), 0.2 * z)
        m.capsule(P(-0.05, 0.03, 0.14 * z), f, 0.05, 0.045, "metal")
        m.box(f + V(0.03, -0.01, 0), (0.1, 0.03, 0.07), "a", r=0.015)
        p = P(0.0, 0.5, 0.28 * z)
        for q in range(4):                                                # straps, reaching
            n = P(0.12 * (q + 1) + 0.12 * max(s.atk, 0) * (q + 1) * 0.5, 0.5 - 0.06 * q + 0.05 * math.sin(TAU * s.t + q + z), (0.33 - 0.05 * q) * z)
            m.capsule(p, n, 0.026, 0.022, "b")
            p = n
        m.box(p, (0.03, 0.035, 0.012), "gold", R=R, r=0.006)
    m.cyl(P(-0.36, 0.3, 0), P(-0.36, 0.75, 0), 0.09, "metal")
    m.torus(P(-0.36, 0.52, 0), 0.095, 0.018, "glow", axis=R @ Y)
    m.hd, m.bk = (P(-0.05, 0.98, 0), R, 0.24), (P(-0.3, 0.55, 0), R, 0.24)
    return m


def alarm(s):
    """It is set for tomorrow."""
    m = KModel()
    x = lunge(s, 0.26)
    rg = 0.05 * math.sin(TAU * s.t * 4 + 0.6) * (2.2 if s.atk > 0 else 1 if s.walk else 0.25)
    by = 0.4 + 0.06 * abs(s.s) * s.walk - 0.12 * s.dead
    R = rot(roll=rg + 1.1 * s.dead, pitch=-0.12 * s.atk)
    P = frame(V(x, by, 0), R)
    ax = R @ V(1, 0, 0)
    m.cyl(P(-0.12, 0, 0), P(0.12, 0, 0), 0.28, "a")
    m.torus(P(0.12, 0, 0), 0.27, 0.035, "gold", axis=ax)
    m.cyl(P(0.12, 0, 0), P(0.135, 0, 0), 0.245, "white")
    for a, ca, sa in ring(12):
        m.sphere(P(0.14, 0.2 * ca, 0.2 * sa), 0.022 if int(round(a / TAU * 12)) % 3 == 0 else 0.013, "eye")
    t = -TAU * s.t
    m.capsule(P(0.15, 0, 0), P(0.15, 0.16 * math.cos(t), 0.16 * math.sin(t)), 0.014, 0.008, "c")
    m.capsule(P(0.15, 0, 0), P(0.15, 0.1, -0.02), 0.018, 0.012, "eye")
    for z in (-1, 1):
        m.ellipsoid(P(0.145, 0.06, 0.1 * z), (0.014, 0.045, 0.032), "eye", R=R)
        m.sphere(P(0.155, 0.078, 0.092 * z), 0.013, "white")
        m.ellipsoid(P(0, 0.32, 0.17 * z), (0.13, 0.1, 0.13), "gold", R=R @ rot(roll=-0.4 * z))    # bells
        m.sphere(P(0, 0.41, 0.21 * z), 0.03, "metal")
        ph = TAU * (s.t + (z > 0) * 0.5)
        f = V(x + (0.12 * math.sin(ph) if s.walk else 0), 0.03 + (0.06 * max(0, math.cos(ph)) if s.walk else 0), 0.16 * z) if not s.dead else P(0, -0.42, 0.2 * z)
        m.capsule(P(0, -0.24, 0.13 * z), f, 0.034, 0.03, "metal")
        m.ellipsoid(f + V(0.04, 0, 0), (0.075, 0.034, 0.048), "a")
    m.capsule(P(0, 0.26, 0), P(0, 0.42, 0.06 * math.sin(TAU * s.t * 4)), 0.016, None, "metal")
    m.sphere(P(0, 0.43, 0.06 * math.sin(TAU * s.t * 4)), 0.042, "glow")
    m.ellipsoid(P(0.15, -0.085, 0), (0.014, 0.02 + 0.05 * max(s.atk, 0), 0.055), "c", R=R)
    if s.atk > 0.9:
        for z in (-1, 1):
            for q in range(3):
                a = 0.4 + q * 0.45
                m.capsule(P(0, 0.34 + 0.2 * math.cos(a), (0.2 + 0.2 * math.sin(a)) * z), P(0, 0.34 + 0.32 * math.cos(a), (0.2 + 0.32 * math.sin(a)) * z), 0.02, 0.004, "glow")
    m.hd, m.bk = (P(0, 0.2, 0), R, 0.22), (P(-0.1, 0, 0), R, 0.24)
    return m


def chandelier(s):
    """There was going to be a ball on the first evening. It is still waiting for somebody to dance under it."""
    m = KModel()
    x = lunge(s, 0.3)
    y = 0.86 + 0.05 * s.s - 0.6 * s.dead
    R = rot(roll=0.14 * s.c + 0.4 * s.dead, pitch=-0.35 * s.atk)
    P = frame(V(x, y, 0), R)
    m.sphere(P(0, 0.06, 0), 0.13, "a")
    m.cyl(P(0, 0.12, 0), P(0, 0.34, 0), 0.05, "gold", r2=0.03)
    for q in range(3):
        m.torus(P(0, 0.38 + 0.08 * q, 0), 0.04, 0.013, "gold", axis=R @ (V(1, 0, 0) if q % 2 else ZA))
    m.torus(P(0, -0.02, 0), 0.36, 0.022, "gold", axis=R @ Y)
    m.torus(P(0, -0.12, 0), 0.2, 0.018, "gold", axis=R @ Y)
    for a, ca, sa in ring(8, 0.2 + 0.5 * s.t * TAU / 8):
        p = P(0.1 * ca, 0.0, 0.1 * sa)
        for f, yy in ((0.22, -0.1), (0.36, -0.03), (0.42, 0.07)):
            n = P(f * ca, yy, f * sa)
            m.capsule(p, n, 0.02, 0.018, "gold")
            p = n
        m.cyl(p, p + R @ V(0, 0.025, 0), 0.05, "gold", r2=0.058)
        m.cyl(p + R @ V(0, 0.02, 0), p + R @ V(0, 0.12, 0), 0.026, "white")
        m.capsule(p + R @ V(0, 0.14, 0), p + V(0, 0.2 + 0.02 * math.sin(a * 5 + TAU * s.t), 0), 0.03, 0.004, "glow")
        for q in range(3):                                                # crystal drops
            c = P((0.4 - 0.09 * q) * ca, -0.1 - 0.075 * q, (0.4 - 0.09 * q) * sa)
            m.capsule(c, c - V(0, 0.07, 0), 0.026, 0.004, "c" if q % 2 else "white")
    p = P(0, -0.12, 0)
    for q in range(4):
        n = P(0.03 * math.sin(TAU * s.t + q), -0.22 - 0.09 * q, 0.03 * math.cos(TAU * s.t + q))
        m.sphere(n, 0.075 - 0.013 * q, "c" if q % 2 else "white")
        p = n
    for z in (-1, 1):
        m.ellipsoid(P(0.115, 0.07, 0.055 * z), (0.03, 0.034, 0.03), "eye", R=R)
        m.sphere(P(0.135, 0.083, 0.05 * z), 0.011, "white")
    m.ellipsoid(P(0.128, 0.0, 0), (0.014, 0.01 + 0.025 * max(s.atk, 0), 0.03), "eye", R=R)
    m.hd, m.bk = (P(0, 0.12, 0), R, 0.16), (P(-0.1, 0, 0), R, 0.24)
    return m


def autopilot(s):
    """The Autopilot. It was told to bring everybody safely to tomorrow, and not one minute before."""
    m = KModel()
    x = lunge(s, 0.26)
    y = 0.86 + 0.04 * s.s - 0.4 * s.dead
    R = rot(pitch=-0.12 * s.atk + 0.4 * s.dead, roll=0.03 * s.c)
    P = frame(V(x, y, 0), R)
    ax = R @ V(1, 0, 0)
    w = 0.35 * s.s + 1.2 * s.atk
    m.capsule(P(-0.1, -0.12, 0), P(-0.14, 0.24, 0), 0.24, 0.27, "a")      # coat
    m.ellipsoid(P(0.05, 0.05, 0), (0.17, 0.25, 0.2), "white", R=R)
    for q in range(4):
        for z in (-1, 1):
            m.sphere(P(0.2 - 0.012 * q, 0.2 - 0.1 * q, 0.075 * z), 0.02, "gold")
    m.cyl(P(-0.1, -0.16, 0), P(-0.1, -0.52, 0), 0.23, "a", r2=0.34, k=0.05)    # there are no legs: only a skirt of cable
    for a, ca, sa in ring(9, 0.3):
        p = P(-0.1 + 0.3 * ca, -0.48, 0.3 * sa)
        for q in range(3):
            n = V(x - 0.1 + (0.36 + 0.09 * q) * ca + 0.03 * math.sin(TAU * s.t + a), max(0.03, 0.26 - 0.12 * q), (0.36 + 0.09 * q) * sa)
            m.capsule(p, n, 0.035, 0.028, "b" if int(a * 10) % 2 else "metal")
            p = n
    C = P(-0.34, 0.24, 0)                                                 # the wheel stands behind it like a halo
    m.torus(C, 0.56, 0.036, "gold", axis=ax)
    m.torus(C, 0.44, 0.02, "metal", axis=ax)
    for q in range(8):
        a = q * TAU / 8 + w
        d = R @ V(0, math.cos(a), math.sin(a))
        m.capsule(C + d * 0.1, C + d * 0.72, 0.026, 0.02, "c")
        m.sphere(C + d * 0.74, 0.044, "gold")
        m.sphere(C + d * 0.5, 0.034, "glow")
    H = P(-0.02, 0.56, 0)                                                 # a porcelain face, and no back to it
    m.ellipsoid(H, (0.13, 0.19, 0.155), "white", R=R)
    m.capsule(H + R @ V(-0.04, 0.0, 0), H + R @ V(-0.18, -0.02, 0), 0.1, 0.05, "metal")
    for z in (-1, 1):
        m.ellipsoid(H + R @ V(0.1, 0.03, 0.062 * z), (0.03, 0.012 + 0.026 * abs(s.atk), 0.034), "glow", R=R)
        m.capsule(H + R @ V(0.11, 0.085, 0.09 * z), H + R @ V(0.122, 0.09, 0.03 * z), 0.01, None, "b")
        m.sphere(H + R @ V(0.095, -0.035, 0.085 * z), 0.028, "c")
        up = max(s.atk, 0)
        sh, el, hn = P(-0.1, 0.32, 0.26 * z), P(-0.02, 0.06 + 0.2 * up, 0.44 * z), P(0.3 + 0.2 * up, 0.08 + 0.3 * up, 0.34 * z)
        m.capsule(sh, el, 0.085, 0.07, "a", k=0.02)
        m.capsule(el, hn, 0.07, 0.055, "a", k=0.02)
        m.torus(el * 0.25 + hn * 0.75, 0.066, 0.018, "gold", axis=unit(hn - el))
        m.box(sh + R @ V(0, 0.07, 0.03 * z), (0.1, 0.025, 0.09), "gold", R=R, r=0.012)
        m.ellipsoid(hn, (0.06, 0.055, 0.055), "white", R=R)
        for q in range(4):
            m.capsule(hn, hn + R @ V(0.11, 0.02 - 0.02 * q, 0.03 * (q - 1.5)), 0.02, 0.014, "white")
    m.capsule(H + R @ V(0.125, -0.09, -0.035), H + R @ V(0.125, -0.09, 0.035), 0.012 + 0.012 * max(s.atk, 0), None, "c")
    m.cyl(H + R @ V(-0.03, 0.13, 0), H + R @ V(-0.03, 0.24, 0), 0.165, "a", r2=0.2)
    m.ellipsoid(H + R @ V(-0.03, 0.24, 0), (0.205, 0.035, 0.205), "white", R=R)
    m.ellipsoid(H + R @ V(0.1, 0.13, 0), (0.12, 0.016, 0.14), "eye", R=R @ rot(pitch=-0.25))
    m.sphere(H + R @ V(0.155, 0.19, 0), 0.036, "gold")
    m.hd, m.bk = (H + R @ V(0, 0.06, 0), R, 0.18), (P(-0.2, 0.1, 0), R, 0.3)
    return m


# ---------------------------------------------------------------- and those who come when a Summoner reads aloud
def fiend(s):
    """The first name in the book. It is not very big, but it has read the small print."""
    m = KModel()
    x = lunge(s, 0.3)
    y = 0.5 + 0.05 * s.s - 0.3 * s.dead
    R = rot(pitch=-0.25 * s.atk + 0.9 * s.dead)
    P = frame(V(x, y, 0), R)
    m.ellipsoid(P(0, 0, 0), (0.14, 0.17, 0.15), "a", R=R)
    m.ellipsoid(P(0.05, -0.03, 0), (0.11, 0.12, 0.11), "b", R=R)
    H = P(0.05, 0.27, 0)
    m.ellipsoid(H, (0.17, 0.155, 0.185), "a", k=0.02, R=R)
    for z in (-1, 1):
        for q in range(4):
            a, b = 0.3 + 0.38 * q, 0.3 + 0.38 * (q + 1)
            m.capsule(H + R @ V(-0.03 + 0.06 * math.sin(a * 2), 0.1 + 0.2 * math.sin(a), (0.1 + 0.08 * (1 - math.cos(a))) * z), H + R @ V(-0.03 + 0.06 * math.sin(b * 2), 0.1 + 0.2 * math.sin(b), (0.1 + 0.08 * (1 - math.cos(b))) * z), 0.042 - 0.008 * q, 0.034 - 0.008 * q, "gold")
        m.ellipsoid(H + R @ V(0.14, 0.02, 0.07 * z), (0.03, 0.045, 0.036), "glow", R=R)
        m.capsule(H + R @ V(0.15, 0.09, 0.12 * z), H + R @ V(0.17, 0.065, 0.03 * z), 0.018, None, "a")
        m.capsule(H + R @ V(-0.02, 0.02, 0.17 * z), H + R @ V(-0.06, 0.07, 0.3 * z), 0.04, 0.006, "a", k=0.01)
        fl = 0.35 * math.sin(TAU * s.t * 2)
        el, tip = P(-0.16, 0.26 + 0.12 * fl, 0.22 * z), P(-0.2, 0.2 + 0.36 * fl, 0.46 * z)
        m.capsule(P(-0.08, 0.08, 0.06 * z), el, 0.022, None, "gold")
        m.capsule(el, tip, 0.02, 0.006, "gold")
        for q in range(3):
            f = q / 2
            s0 = el * (1 - f) + tip * f
            m.ellipsoid(s0 - R @ V(0.03, 0.1 - 0.02 * q, 0.03 * z), (0.012, 0.11 - 0.02 * q, 0.06), "c", R=R, k=0.02)
        sh, hn = P(0.02, 0.08, 0.13 * z), P(0.2 + 0.18 * max(s.atk, 0), 0.02 + 0.14 * abs(s.atk), 0.16 * z)
        m.capsule(sh, hn, 0.04, 0.032, "a", k=0.02)
        for q in range(3):
            m.capsule(hn, hn + R @ V(0.06, 0.01, 0.022 * (q - 1)), 0.012, 0.003, "white")
        m.capsule(P(0, -0.12, 0.07 * z), P(0.03, -0.27 + 0.02 * s.c, 0.08 * z), 0.05, 0.03, "a", k=0.02)
    m.capsule(H + R @ V(0.16, -0.075, -0.06), H + R @ V(0.16, -0.075, 0.06), 0.014 + 0.014 * max(s.atk, 0), None, "eye")
    for z in (-1, 1):
        m.capsule(H + R @ V(0.165, -0.065, 0.04 * z), H + R @ V(0.17, -0.11, 0.04 * z), 0.012, 0.002, "white")
    p = P(-0.12, -0.08, 0)
    for q in range(5):
        n = P(-0.2 - 0.08 * q, -0.1 + 0.05 * q * math.sin(TAU * s.t * 0.5 + 1), 0.08 * math.sin(TAU * s.t + q))
        m.capsule(p, n, 0.024, 0.02, "a")
        p = n
    m.capsule(p, p + R @ V(-0.1, 0.05, 0), 0.05, 0.004, "glow")
    m.hd, m.bk = (H, R, 0.17), (P(-0.06, 0, 0), R, 0.16)
    return m


def eidolon(s):
    """A suit of light with somebody else's name in the collar."""
    m = KModel()
    x = lunge(s, 0.3)
    y = 0.62 + 0.04 * s.s - 0.34 * s.dead
    R = rot(pitch=-0.16 * s.atk + 0.5 * s.dead)
    P = frame(V(x, y, 0), R)
    m.ellipsoid(P(0, 0.14, 0), (0.15, 0.19, 0.2), "a", R=R)
    m.ellipsoid(P(0.05, 0.19, 0), (0.13, 0.13, 0.17), "gold", R=R)
    m.sphere(P(0.16, 0.19, 0), 0.05, "glow")
    prev = P(0, 0, 0)
    for q in range(5):                                                    # it ends in light
        n = P(-0.04 - 0.04 * q, -0.1 - 0.1 * q, 0.05 * math.sin(TAU * s.t + q))
        m.capsule(prev, n, 0.14 - 0.025 * q, 0.115 - 0.025 * q, "b" if q % 2 else "a", k=0.04)
        prev = n
    H = P(0.03, 0.5, 0)
    m.ellipsoid(H, (0.1, 0.145, 0.12), "white", R=R)
    m.ellipsoid(H + R @ V(-0.05, 0.04, 0), (0.12, 0.15, 0.14), "a", R=R)
    for z in (-1, 1):
        m.ellipsoid(H + R @ V(0.085, 0.015, 0.048 * z), (0.022, 0.018, 0.026), "glow", R=R)
        m.capsule(H + R @ V(-0.02, 0.11, 0.09 * z), H + R @ V(-0.1, 0.3, 0.22 * z), 0.036, 0.005, "gold")
        m.ellipsoid(P(-0.01, 0.31, 0.24 * z), (0.12, 0.07, 0.11), "gold", R=R @ rot(roll=-0.35 * z))
        up = s.atk if z > 0 else 0.3 * s.atk
        el, hn = P(0.08, 0.1 + 0.2 * abs(up), 0.34 * z), P(0.3 + 0.2 * max(up, 0), 0.16 + 0.24 * max(-up, 0) + 0.06 * max(up, 0), 0.26 * z)
        m.capsule(P(0, 0.28, 0.22 * z), el, 0.055, 0.05, "a", k=0.02)
        m.capsule(el, hn, 0.055, 0.045, "gold")
        m.sphere(hn, 0.055, "white")
        for q in range(4):                                                # wings: four plates that do not touch
            a = 0.2 + 0.42 * q
            c = P(-0.2 - 0.02 * q, 0.2 + 0.32 * math.sin(a) + 0.02 * s.s, (0.28 + 0.26 * math.cos(a)) * z)
            d = R @ V(-0.1, math.sin(a), math.cos(a) * z)
            m.ellipsoid(c, (0.17, 0.018, 0.05), "c" if q % 2 else "white", R=frame_from(d, R @ V(1, 0, 0)))
    d = R @ unit(V(0.9, 0.55 - 0.75 * max(s.atk, 0) + 0.4 * max(-s.atk, 0), -0.1))
    hn = P(0.3 + 0.2 * max(s.atk, 0), 0.16 + 0.24 * max(-s.atk, 0) + 0.06 * max(s.atk, 0), 0.26)
    m.capsule(hn - d * 0.1, hn + d * 0.08, 0.02, None, "metal")
    m.capsule(hn + d * 0.08, hn + d * 0.62, 0.045, 0.006, "glow")
    m.torus(P(-0.1, 0.56, 0), 0.24, 0.016, "glow", axis=R @ V(1, 0.15, 0))
    m.hd, m.bk = (H, R, 0.14), (P(-0.12, 0.2, 0), R, 0.2)
    return m


NEW = {
    # ---- the Inkwood
    "inkblot": sp(inkblot, (285, (0.1, 0.44), 0.06), (290, (0.2, 0.5), 0.05), glow=330, k=0.98),
    "papertiger": sp(papertiger, (85, (0.6, 0.99), 0.05), (280, (0.12, 0.36), 0.04), (15, (0.4, 0.74), 0.17), glow=140, k=1.12),
    "quillhog": sp(quillhog, (285, (0.2, 0.52), 0.06), (270, (0.24, 0.62), 0.1), (60, (0.5, 0.9), 0.07), glow=200, k=1.08),
    "bookworm": sp(bookworm, (135, (0.42, 0.86), 0.14), (110, (0.54, 0.95), 0.12), (45, (0.4, 0.8), 0.13), glow=25, k=1.1),
    "typowriter": sp(typewriter, (165, (0.24, 0.66), 0.08), (150, (0.3, 0.7), 0.06), (20, (0.4, 0.8), 0.17), glow=15, k=1.12, metal=255, mlight=(0.3, 0.86)),
    "fullstop": sp(fullstop, (285, (0.08, 0.4), 0.05), (290, (0.2, 0.5), 0.05), glow=320, k=1.75, metal=80, mlight=(0.4, 0.96)),
    # ---- Verdigris
    "cymbalmonkey": sp(cymbalmonkey, (35, (0.28, 0.7), 0.12), (15, (0.32, 0.72), 0.18), (60, (0.56, 0.94), 0.07), glow=60, k=1.15, metal=170, mlight=(0.34, 0.86)),
    "bellorchid": sp(bellorchid, (45, (0.3, 0.82), 0.12), (155, (0.26, 0.68), 0.11), (345, (0.44, 0.9), 0.15), glow=85, k=1.15, metal=50, mlight=(0.3, 0.86)),
    "patinapanther": sp(feline, (175, (0.24, 0.66), 0.08), (45, (0.32, 0.8), 0.12), (180, (0.44, 0.86), 0.1), glow=65, k=1.28, metal=45, mlight=(0.28, 0.86)),
    "stonefrown": sp(stoneface, (110, (0.32, 0.8), 0.03), (140, (0.26, 0.68), 0.13), (180, (0.4, 0.78), 0.09), glow=170, k=1.1, metal=60, mlight=(0.3, 0.86)),
    "brassmacaw": sp(falcon, (20, (0.34, 0.8), 0.19), (85, (0.5, 0.95), 0.15), (240, (0.32, 0.8), 0.15), glow=185, k=1.15, metal=50, mlight=(0.3, 0.9)),
    "quetzalcoil": sp(coil, (45, (0.28, 0.8), 0.12), (170, (0.32, 0.82), 0.12), (345, (0.36, 0.82), 0.18), glow=190, k=1.9, metal=170, mlight=(0.32, 0.88)),
    # ---- the Morrow
    "polisher": sp(polisher, (225, (0.36, 0.88), 0.07), (20, (0.4, 0.8), 0.15), (195, (0.44, 0.92), 0.11), glow=195, k=1.12, metal=245, mlight=(0.34, 0.97)),
    "emptycot": sp(cryopod, (230, (0.46, 0.97), 0.03), (265, (0.34, 0.78), 0.12), (200, (0.55, 0.98), 0.08), glow=190, k=1.12, metal=245, mlight=(0.32, 0.94)),
    "tomorrowclock": sp(alarm, (15, (0.36, 0.82), 0.18), (260, (0.3, 0.6), 0.05), (15, (0.4, 0.78), 0.18), glow=75, k=1.15, metal=250, mlight=(0.3, 0.94)),
    "chandelier": sp(chandelier, (75, (0.44, 0.94), 0.12), (60, (0.3, 0.7), 0.1), (205, (0.5, 0.98), 0.09), glow=80, k=1.2),
    "autopilot": sp(autopilot, (265, (0.18, 0.56), 0.1), (280, (0.2, 0.5), 0.05), (20, (0.4, 0.8), 0.16), glow=195, k=1.7, metal=245, mlight=(0.32, 0.95)),
    # ---- spirits that answer a Summoner (not monsters)
    "spiritfiend": sp(fiend, (290, (0.3, 0.76), 0.15), (330, (0.5, 0.92), 0.1), (345, (0.36, 0.78), 0.18), glow=85, k=1.0),
    "spiritgolem": sp(M.plaingolem, (265, (0.3, 0.8), 0.09), (285, (0.24, 0.58), 0.1), (250, (0.5, 0.94), 0.06), 300, 0.92, ("crystals",)),
    "spiritdrake": sp(M.drake, (180, (0.34, 0.86), 0.11), (60, (0.5, 0.94), 0.13), (30, (0.4, 0.84), 0.17), 65, 1.0, ("horns",)),
    "spiriteidolon": sp(eidolon, (265, (0.4, 0.92), 0.11), (285, (0.36, 0.84), 0.13), (200, (0.55, 0.98), 0.08), glow=280, k=1.15),
    "spiritguest": sp(mask, (300, (0.2, 0.62), 0.13), (85, (0.6, 0.99), 0.08), (20, (0.44, 0.86), 0.17), glow=88, k=1.3, gear=("halo",)),
    "spiritinkling": sp(inkblot, (270, (0.14, 0.52), 0.12), (290, (0.2, 0.5), 0.05), glow=320, k=0.72),
    "spiritpaper": sp(papertiger, (240, (0.66, 1.0), 0.02), (265, (0.3, 0.7), 0.13), (200, (0.44, 0.84), 0.12), glow=290, k=0.94),
    "spiritquill": sp(quillhog, (265, (0.26, 0.66), 0.13), (290, (0.36, 0.8), 0.13), (75, (0.6, 0.97), 0.07), glow=85, k=0.95),
    "spiritwyrm": sp(serpent, (250, (0.6, 0.99), 0.02), (270, (0.14, 0.44), 0.07), (285, (0.3, 0.76), 0.13), glow=290, k=1.05),
}
M.SPECIES.update(NEW)
NEW_HU = {
    "commaknight": dict(style="slash", outfit="plate", c1=(85, (0.62, 0.99), 0.03), c2=(285, (0.14, 0.42), 0.04), glow=320, metal=250, mlight=(0.6, 0.99), hat="paperhat", pads="grand", weapon="boltsword", off="kite", tabard="c2", back="cape", cape="c2", boot="metal", skinhue=280, sex="m"),
    "patinaguard": dict(style="slash", outfit="plate", c1=(170, (0.28, 0.74), 0.09), c2=(20, (0.34, 0.74), 0.17), glow=65, metal=172, mlight=(0.3, 0.84), hat="beakhelm", pads="talon", weapon="sunblade", off="tower", tabard="c2", back="feathercape", cape="c1", boot="metal", glove="metal", skinhue=170, sex="m"),
    "nightsteward": dict(style="slash", outfit="coat", c1=(265, (0.22, 0.6), 0.09), c2=(240, (0.6, 0.98), 0.02), glow=195, metal=245, mlight=(0.4, 0.98), hat="visor", trim="gold", weapon="phase", pads="small", arm="c1", boot="metal", glove="white", skinhue=230, sex="f"),
    "sleepwalker": dict(style="none", outfit="gown", c1=(215, (0.52, 0.96), 0.06), c2=(330, (0.5, 0.92), 0.1), glow=230, hat="nightcap", trim="white", bare=True, hair=(50, (0.3, 0.7), 0.08), sex="f", skinhue=250),
}
M.HUMANOID.update(NEW_HU)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*NEW, *NEW_HU])
