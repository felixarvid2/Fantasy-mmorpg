"""Sixth book of monsters: Copperline Canyon, the Amber Comb and the Mirror Flats.
`python frontier.py [names]` renders, `python frontier.py preview out.png sp:tumblebur:idle:0:2 ...` shows a few frames."""
import sys

import monsters as M
from bestiary import *
from gloam import crow, candlegolem

ZA = V(0, 0, 1)


def ring(n, off=0.0):
    return [(q * TAU / n + off, math.cos(q * TAU / n + off), math.sin(q * TAU / n + off)) for q in range(n)]


# ---------------------------------------------------------------- Copperline Canyon
def tumblebur(s):
    """A tumbleweed that has seen the whole county, and did not think much of it."""
    m = KModel()
    x = lunge(s, 0.4)
    hop = 0.12 * abs(s.s) if s.walk else 0
    r = 0.36 * (1 - 0.35 * s.dead)
    c = V(x, r + 0.02 + hop, 0)
    R = rot(pitch=-TAU * s.t if s.walk else 0.12 * s.s - 0.8 * max(s.atk, 0))
    P = frame(c, R)
    g = np.random.default_rng(3)
    for q in range(15):                                                   # hoops of twig
        ax = unit(V(*(g.random(3) - 0.5)))
        m.torus(P(*(0.05 * (g.random(3) - 0.5))), r * (0.72 + 0.3 * g.random()), 0.019 + 0.008 * g.random(), "a" if q % 3 else "b", axis=R @ ax)
    for q in range(16):
        d = unit(V(*(g.random(3) - 0.5)))
        m.capsule(P(*(d * r * 0.9)), P(*(d * r * 1.22 + 0.05 * (g.random(3) - 0.5))), 0.018, 0.004, "b")
        if q % 5 == 0:
            m.sphere(P(*(d * r * 1.05)), 0.034, "c")
    m.sphere(c, r * 0.62, "eye")
    if s.dead < 0.9:                                                      # the eyes stay level, whatever the rest is doing
        for z in (-1, 1):
            m.ellipsoid(c + V(r * 0.72, 0.05, 0.115 * z), (0.05, 0.075 - 0.03 * max(s.atk, 0), 0.06), "glow")
            m.sphere(c + V(r * 0.72 + 0.045, 0.04, 0.105 * z), 0.03, "eye")
    m.hd, m.bk = (c + V(0, 0.16, 0), I3, 0.24), (c - V(0.12, 0, 0), I3, 0.26)
    return m


def prickler(s):
    """A cactus. It has two guns, a hat, and a long memory for people who picked its flowers."""
    m = KModel()
    x = lunge(s, 0.06)
    wob = 0.05 * s.s if s.walk else 0.015 * s.s
    R = rot(roll=(0.16 * s.s if s.walk else 0) + 0.2 * s.dead, pitch=-0.1 * s.atk + 1.35 * s.dead)
    P = frame(V(x, 0.02 + 0.04 * abs(s.s) * s.walk, 0), R)
    m.capsule(P(0, 0.2, 0), P(0, 0.88 + wob, 0), 0.21, 0.19, "a", k=0.02)
    for a, ca, sa in ring(9):                                             # ribs, and what grows on ribs
        m.capsule(P(0.195 * ca, 0.18, 0.195 * sa), P(0.18 * ca, 0.92, 0.18 * sa), 0.026, None, "b", k=0.02)
        for q in range(4):
            y = 0.24 + 0.18 * q + 0.05 * (int(a * 3) % 2)
            m.capsule(P(0.21 * ca, y, 0.21 * sa), P(0.29 * ca, y + 0.015, 0.29 * sa), 0.009, 0.003, "white")
    for z in (-1, 1):                                                     # arms: out, up, and on to the trigger
        up = max(s.atk, 0) * (0.05 if z > 0 else 0.02)
        e, h = P(0.06, 0.5, 0.36 * z), P(0.24, 0.62 + up, 0.36 * z)
        m.capsule(P(0, 0.48, 0.16 * z), e, 0.085, 0.09, "a", k=0.03)
        m.capsule(e, h, 0.088, 0.075, "a", k=0.03)
        for q in range(3):
            m.capsule(e + R @ V(0.02 * q, 0.03 * q, 0.08 * z), e + R @ V(0.02 * q, 0.03 * q, 0.15 * z), 0.009, 0.003, "white")
        d = R @ unit(V(1, 0.08 + 0.4 * up / 0.05 * 0.3, 0))
        m.capsule(h, h + d * 0.03 - V(0, 0.05, 0), 0.026, None, "c")
        m.cyl(h + d * 0.04, h + d * 0.27, 0.032, "metal")
        m.cyl(h + d * 0.02, h + d * 0.1, 0.05, "gold")
        m.sphere(h + d * 0.28, 0.02 + (0.06 if s.atk > 0.9 else 0), "glow" if s.atk > 0.9 else "eye")
    eyes(m, P(0.0, 0.74, 0), 0.2, 0.075, 0.034, 1.5, R=R)
    m.capsule(P(0.205, 0.6, -0.05), P(0.205, 0.6 - 0.02, 0.05), 0.014, None, "eye")
    m.ellipsoid(P(0, 1.03 + wob, 0), (0.33, 0.024, 0.3), "c", R=R)
    for z in (-1, 1):
        m.capsule(P(0.14, 1.05 + wob, 0.24 * z), P(-0.14, 1.05 + wob, 0.24 * z), 0.032, None, "c", k=0.03)
    m.cyl(P(0, 1.03 + wob, 0), P(-0.01, 1.2 + wob, 0), 0.17, "c", r2=0.13, k=0.02)
    m.cyl(P(0, 1.04 + wob, 0), P(0, 1.085 + wob, 0), 0.176, "gold", r2=0.17)
    m.sphere(P(0.03, 1.02 + wob, 0.24), 0.05, "glow")
    m.hd, m.bk = (P(0, 0.85, 0), R, 0.2), (P(-0.1, 0.5, 0), R, 0.2)
    return m


def handcart(s):
    """A railway handcar. There is nobody on it. It is still pumping."""
    m = KModel()
    x = lunge(s, 0.4)
    R = rot(roll=0.5 * s.dead, pitch=0.06 * s.atk + 0.03 * s.s * s.walk)
    P = frame(V(x, 0.26 - 0.08 * s.dead, 0), R)
    w = -TAU * s.t if s.walk else 0
    m.box(P(0, 0, 0), (0.38, 0.05, 0.25), "a", R=R, r=0.015)
    for q in range(5):
        m.box(P(-0.3 + 0.15 * q, 0.055, 0), (0.062, 0.014, 0.265), "b", R=R, r=0.006)
    for a in (-0.24, 0.24):
        for z in (-1, 1):
            c = P(a, -0.1, 0.27 * z)
            m.torus(c, 0.125, 0.028, "metal", axis=R @ ZA)
            for q in range(3):
                d = R @ V(math.cos(w + q * TAU / 6), math.sin(w + q * TAU / 6), 0)
                m.capsule(c - d * 0.12, c + d * 0.12, 0.013, None, "gold")
            m.sphere(c + R @ V(0, 0, 0.02 * z), 0.036, "gold")
        m.capsule(P(a, -0.1, -0.27), P(a, -0.1, 0.27), 0.024, None, "metal")
    tilt = 0.45 * (s.s if s.walk or s.idle else s.atk * 1.4)
    for z in (-1, 1):                                                     # the frame, and the beam that never stops
        m.capsule(P(0.1, 0.05, 0.1 * z), P(0, 0.5, 0.05 * z), 0.028, None, "metal")
        m.capsule(P(-0.1, 0.05, 0.1 * z), P(0, 0.5, 0.05 * z), 0.028, None, "metal")
    e = R @ V(math.cos(tilt), math.sin(tilt), 0)
    p = P(0, 0.52, 0)
    m.capsule(p - e * 0.36, p + e * 0.36, 0.032, None, "a")
    for q in (-1, 1):
        t = p + e * 0.36 * q
        m.capsule(t + R @ V(0, 0, -0.16), t + R @ V(0, 0, 0.16), 0.022, None, "gold")
        for z in (-1, 1):                                                 # gloves, and nothing in them
            m.ellipsoid(t + R @ V(0, 0.01, 0.1 * z), (0.045, 0.045, 0.05), "white", R=R)
            m.capsule(t + R @ V(0, 0.01, 0.1 * z), t + R @ V(-0.07 * q, 0.13, 0.11 * z), 0.04, 0.012, "glow", k=0.01)
    L = P(0.43, 0.16, 0)
    m.cyl(L - R @ V(0.07, 0, 0), L + R @ V(0.04, 0, 0), 0.1, "c", r2=0.115)
    m.ellipsoid(L + R @ V(0.045, 0, 0), (0.03, 0.09, 0.09), "glow", R=R)
    m.capsule(L + R @ V(0.06, 0.06, -0.09), L + R @ V(0.075, 0.03, 0.0), 0.016, None, "eye")
    m.capsule(L + R @ V(0.06, 0.06, 0.09), L + R @ V(0.075, 0.03, 0.0), 0.016, None, "eye")
    for q in range(4):
        m.sphere(P(-0.24 + 0.12 * (q % 3), 0.12 + 0.07 * (q > 2), 0.05 * (-1) ** q - 0.08), 0.06, "c")
    m.hd, m.bk = (p + R @ V(0, 0.05, 0), R, 0.16), (P(-0.2, 0.1, 0), R, 0.24)
    return m


def loco(s):
    """Old Ten Past Nine. It left the rails eighty years ago to look for a passenger, and it is not going back without one."""
    m = KModel()
    x = lunge(s, 0.36, 0.08)
    bob = 0.02 * s.s + 0.04 * abs(s.s) * s.walk
    R = rot(pitch=0.05 * s.atk, roll=0.34 * s.dead + 0.03 * s.s * s.walk)
    P = frame(V(x, 0.44 + bob - 0.2 * s.dead, 0), R)
    w = -TAU * s.t if s.walk else -0.3 * s.s
    m.cyl(P(-0.34, 0.1, 0), P(0.42, 0.1, 0), 0.235, "a")                  # boiler
    for q in range(4):
        m.torus(P(-0.22 + 0.2 * q, 0.1, 0), 0.24, 0.02, "gold", axis=R @ V(1, 0, 0))
    m.cyl(P(0.4, 0.1, 0), P(0.5, 0.1, 0), 0.25, "metal")
    m.ellipsoid(P(0.5, 0.1, 0), (0.05, 0.225, 0.225), "b", R=R)
    m.box(P(-0.48, 0.2, 0), (0.17, 0.3, 0.27), "c", R=R, r=0.02)          # cab
    m.box(P(-0.48, 0.52, 0), (0.24, 0.028, 0.33), "b", R=R, r=0.015)
    for z in (-1, 1):
        m.box(P(-0.47, 0.32, 0.262 * z), (0.095, 0.09, 0.02), "glow", R=R, r=0.01)
    m.box(P(0, -0.13, 0), (0.55, 0.055, 0.21), "metal", R=R, r=0.015)
    m.cyl(P(0.3, 0.3, 0), P(0.3, 0.52, 0), 0.075, "metal", r2=0.07)       # funnel, like a flower
    m.cyl(P(0.3, 0.5, 0), P(0.3, 0.64, 0), 0.085, "b", r2=0.17)
    m.torus(P(0.3, 0.64, 0), 0.165, 0.022, "gold", axis=R @ Y)
    m.sphere(P(0.3, 0.63, 0), 0.1, "glow")
    m.sphere(P(0.04, 0.34, 0), 0.11, "gold", k=0.02)
    m.cyl(P(-0.16, 0.3, 0), P(-0.16, 0.44, 0), 0.04, "gold")
    m.sphere(P(-0.16, 0.46, 0), 0.06, "gold")
    if not s.dead:                                                        # smoke, and an opinion
        for q in range(5):
            u = (s.t + q / 5) % 1
            m.sphere(P(0.3 - 0.35 * u - 0.1 * q * u, 0.7 + 0.5 * u, 0.06 * math.sin(q * 2 + 5 * u)), 0.07 + 0.1 * u, "white", k=0.03)
    for z in (-1, 1):
        cs = ((-0.36, 0.17), (0.0, 0.17), (0.3, 0.115))
        for q, (a, r) in enumerate(cs):
            c = P(a, r - 0.4, 0.25 * z)
            m.torus(c, r - 0.025, 0.03, "c", axis=R @ ZA)
            for e in range(4):
                d = R @ V(math.cos(w + e * TAU / 8), math.sin(w + e * TAU / 8), 0)
                m.capsule(c - d * (r - 0.03), c + d * (r - 0.03), 0.014, None, "metal")
            m.sphere(c + R @ V(0, 0, 0.025 * z), 0.045, "gold")
        k = R @ V(0.09 * math.cos(w), 0.09 * math.sin(w), 0.05 * z)       # the rod that couples them
        m.capsule(P(-0.36, -0.23, 0.25 * z) + k, P(0.0, -0.23, 0.25 * z) + k, 0.024, None, "metal")
        m.box(P(0.42, -0.1, 0.23 * z), (0.12, 0.07, 0.06), "metal", R=R, r=0.02)
        e = P(0.545, 0.17, 0.1 * z)                                       # eyes: two lamps, and they have seen you
        m.ellipsoid(e, (0.03, 0.06, 0.052), "glow", R=R)
        m.capsule(e + R @ V(0.02, 0.09, 0.06 * z), e + R @ V(0.035, 0.05, -0.05 * z), 0.018, None, "eye")
    jaw = 0.07 + 0.13 * max(s.atk, 0)
    for q in range(7):                                                    # the cowcatcher, which is a smile
        z = (q - 3) / 3
        m.capsule(P(0.5, -0.1, 0.2 * z), P(0.78 - 0.16 * abs(z), -0.34 - jaw * 0.3, 0.27 * z), 0.028, 0.02, "gold" if q % 2 else "metal")
    m.box(P(0.545, 0.0, 0), (0.016, 0.02 + jaw * 0.35, 0.12), "eye", R=R, r=0.01)
    m.box(P(0.55, 0.36, 0), (0.05, 0.075, 0.075), "gold", R=R, r=0.02)
    m.ellipsoid(P(0.6, 0.36, 0), (0.02, 0.055, 0.055), "glow", R=R)
    m.capsule(P(0.44, -0.24, 0.2), P(0.44, -0.24, -0.2), 0.02, None, "metal")
    m.hd, m.bk = (P(0.3, 0.6, 0), R, 0.2), (P(-0.2, 0.3, 0), R, 0.3)
    return m


# ---------------------------------------------------------------- the Amber Comb
def bee(s, queen=False):
    """A soldier of the Comb. It has a helmet, a spear at the wrong end, and orders."""
    m = KModel()
    x = lunge(s, 0.34)
    y = (0.78 if not queen else 0.86) + 0.05 * s.s - 0.55 * s.dead
    R = rot(pitch=(0.15 if queen else -0.05) - 0.5 * s.atk, roll=0.5 * s.dead + 0.05 * s.c)
    P = frame(V(x, y, 0), R)
    n = 6 if queen else 4
    ln = 0.62 if queen else 0.4
    for q in range(n + 1):                                                # abdomen: stripes
        f = q / n
        r = (0.2 if queen else 0.19) * math.sin(0.55 + 2.35 * f) * (1.1 if queen else 1)
        c = P(-0.1 - ln * f, -0.03 - (0.3 if queen else 0.16) * f * f, 0)
        m.ellipsoid(c, (ln / n * 0.8, r, r * 1.05), "a" if q % 2 == 0 else "b", k=0.02, R=R @ rot(pitch=0.35 * f))
    t = P(-0.1 - ln * 1.05, -0.05 - (0.34 if queen else 0.18), 0)
    st = 0.12 + 0.13 * max(s.atk, 0)
    m.capsule(t, t + R @ V(-0.1 - (0.0 if queen else 0.0) + st * 0.6, -st, 0), 0.035, 0.004, "metal")
    m.sphere(P(0.06, 0.02, 0), 0.165, "a", k=0.02)                        # thorax: fur
    g = np.random.default_rng(5)
    for q in range(12):
        a, b = g.random() * TAU, g.random() * 2 - 1
        w = math.sqrt(1 - b * b)
        m.sphere(P(0.06 + 0.13 * math.cos(a) * w, 0.03 + 0.13 * b, 0.13 * math.sin(a) * w), 0.06, "white" if q % 3 == 0 else "a", k=0.02)
    H = P(0.26, 0.07 + (0.14 if queen else 0), 0)
    m.capsule(P(0.12, 0.05, 0), H, 0.09, 0.09, "b", k=0.03)
    m.ellipsoid(H, (0.12, 0.13, 0.145), "a", R=R)
    for z in (-1, 1):
        m.ellipsoid(H + R @ V(0.06, 0.02, 0.09 * z), (0.065, 0.085, 0.055), "eye", R=R)
        m.sphere(H + R @ V(0.115, 0.055, 0.095 * z), 0.02, "white")
        m.capsule(H + R @ V(0.05, 0.11, 0.05 * z), H + R @ V(0.12, 0.25, 0.09 * z), 0.014, 0.012, "b")
        m.sphere(H + R @ V(0.13, 0.26, 0.095 * z), 0.03, "glow")
        m.capsule(H + R @ V(0.1, -0.07, 0.03 * z), H + R @ V(0.15, -0.13, 0.01 * z), 0.02, 0.006, "metal")
        fl = 0.55 * math.sin(TAU * s.t * 2 + 0.4) if not s.dead else -0.9
        for q, (l, wd, bx) in enumerate(((0.4 if queen else 0.33, 0.12, 0.05), (0.28, 0.09, -0.04))):
            d = R @ unit(V(-0.45 - 0.35 * q, 0.55 + fl * (1 - 0.3 * q), 0.85 * z))
            a = P(bx, 0.15, 0.06 * z)
            m.ellipsoid(a + d * l * 0.62, (l * 0.6, 0.01, wd), "c", R=frame_from(d, R @ V(0.8, 0.5, 0)))
            m.capsule(a, a + d * l * 1.1, 0.012, 0.006, "gold")
        for q in range(3):
            a = P(0.12 - 0.09 * q, -0.1, 0.08 * z)
            k = a + R @ V(0.06, -0.09 - 0.02 * s.c, 0.07 * z)
            m.capsule(a, k, 0.022, 0.018, "b")
            m.capsule(k, k + R @ V(-0.03, -0.1, 0.0), 0.018, 0.012, "b")
    if queen:
        m.torus(H + R @ V(-0.02, 0.12, 0), 0.105, 0.022, "gold", axis=R @ Y)
        for a, ca, sa in ring(6):
            m.capsule(H + R @ V(-0.02 + 0.1 * ca, 0.13, 0.1 * sa), H + R @ V(-0.02 + 0.14 * ca, 0.27, 0.14 * sa), 0.028, 0.006, "gold")
            m.sphere(H + R @ V(-0.02 + 0.142 * ca, 0.28, 0.142 * sa), 0.024, "glow")
        for q in range(16):                                               # a ruff, for state occasions
            a = q * TAU / 16
            m.ellipsoid(P(0.17, 0.05 + 0.2 * math.cos(a), 0.2 * math.sin(a)), (0.03, 0.05, 0.05), "white", k=0.01, R=R)
        prev = P(-0.02, 0.12, 0)
        for q in range(5):
            nx = P(-0.2 - 0.17 * q, 0.1 - 0.16 * q + 0.03 * math.sin(TAU * s.t + q), 0)
            m.capsule(prev, nx, 0.1 - 0.012 * q, 0.095 - 0.016 * q, "c", k=0.04)
            prev = nx
    else:
        m.ellipsoid(H + R @ V(-0.025, 0.05, 0), (0.115, 0.105, 0.15), "metal", R=R)
        m.capsule(H + R @ V(0.06, 0.13, 0), H + R @ V(-0.13, 0.13, 0), 0.026, None, "gold")
        a = P(0.14, -0.18, 0.12)
        d = R @ unit(V(1, 0.02 - 0.3 * s.atk, -0.12))
        m.capsule(a - d * 0.3, a + d * 0.42, 0.016, None, "gold")
        m.capsule(a + d * 0.4, a + d * 0.58, 0.04, 0.003, "metal")
    m.hd, m.bk = (H, R, 0.14), (P(0, 0.05, 0), R, 0.18)
    return m


def queenbee(s):
    return bee(s, True)


def grub(s, glasses=False):
    """Small, soft, and entirely convinced that it is going to be somebody."""
    m = KModel()
    x = lunge(s, 0.2)
    n = 7
    pts = []
    for q in range(n):
        f = q / (n - 1)
        up = 0.16 + 0.1 * max(0, math.sin(TAU * s.t - f * 5)) * s.walk + (0.4 + 0.1 * s.atk) * max(0, 1 - f * 2.6) * (1 - s.dead) + 0.012 * s.s
        pts.append(V(x + 0.26 - 0.62 * f + (0.05 * s.s * s.walk), up, 0.04 * math.sin(TAU * s.t + q)))
    for q, p in enumerate(pts):
        r = 0.17 - 0.012 * abs(q - 2) - (0.03 if q == n - 1 else 0)
        m.sphere(p, r, "a" if q % 2 == 0 else "b", k=0.04)
        for z in (-1, 1):
            if q > 1:
                m.capsule(p + V(0, -0.08, 0.08 * z), p + V(0.02, -0.15, 0.11 * z), 0.035, 0.025, "c")
        if q > 0:
            m.sphere(p + V(0, r * 0.9, 0), 0.034, "glow")
    H = pts[0] + V(0.06, 0.08, 0)
    R = rot(pitch=-0.3 * s.atk + 0.8 * s.dead)
    m.ellipsoid(H, (0.17, 0.165, 0.18), "c" if glasses else "a", k=0.02, R=R)
    if glasses:
        for z in (-1, 1):
            m.torus(H + R @ V(0.16, 0.03, 0.085 * z), 0.07, 0.014, "gold", axis=R @ V(1, 0, 0.1 * z))
            m.ellipsoid(H + R @ V(0.15, 0.03, 0.085 * z), (0.02, 0.055, 0.055), "white", R=R)
            m.sphere(H + R @ V(0.17, 0.02, 0.08 * z), 0.026, "eye")
        for z in (-1, 1):
            m.capsule(H + R @ V(-0.02, 0.15, 0.08 * z), H + R @ V(0.0, 0.29, 0.13 * z), 0.02, 0.01, "c")
        c = H + R @ V(0.18, -0.17, 0)
        for z in (-1, 1):
            m.box(c + R @ V(0.02, 0, 0.06 * z), (0.05, 0.014, 0.06), "gold", R=R @ rot(roll=-0.3 * z), r=0.005)
            m.box(c + R @ V(0.02, 0.018, 0.056 * z), (0.044, 0.012, 0.052), "white", R=R @ rot(roll=-0.3 * z), r=0.004)
    else:
        eyes(m, H, 0.155, 0.075, 0.034, 1.4, R=R)
        m.ellipsoid(H + R @ V(0.165, -0.065, 0), (0.016, 0.018 + 0.02 * max(s.atk, 0), 0.03), "c", R=R)
        m.torus(H + R @ V(-0.02, 0.14, 0), 0.085, 0.018, "gold", axis=R @ Y)
        for a, ca, sa in ring(5):
            m.capsule(H + R @ V(-0.02 + 0.085 * ca, 0.15, 0.085 * sa), H + R @ V(-0.02 + 0.1 * ca, 0.22, 0.1 * sa), 0.02, 0.005, "gold")
    m.hd, m.bk = (H, R, 0.17), (pts[3], I3, 0.16)
    return m


def bookworm(s):
    return grub(s, True)


def beetle(s):
    """A beetle the size of a door, because it is what they use for a door."""
    m = KModel()
    x = lunge(s, 0.3)
    by = 0.3 + 0.015 * s.s - 0.12 * s.dead
    R = rot(pitch=-0.18 * s.atk, roll=0.35 * s.dead)
    P = frame(V(x, by, 0), R)
    m.ellipsoid(P(-0.12, 0.04, 0), (0.36, 0.24, 0.29), "a", R=R)
    m.capsule(P(0.18, 0.2, 0), P(-0.46, 0.09, 0), 0.02, None, "gold")
    for z in (-1, 1):
        for q in range(3):
            m.ellipsoid(P(-0.02 - 0.15 * q, 0.2 - 0.03 * q, (0.13 + 0.01 * q) * z), (0.055, 0.03, 0.05), "gold" if q == 1 else "c", R=R)
        for q in range(3):
            ph = TAU * (s.t + (q % 2) * 0.5 + (z > 0) * 0.5)
            st, lf = (0.08 * math.sin(ph), 0.08 * max(0, math.cos(ph))) if s.walk else (0, 0)
            a = P(0.12 - 0.2 * q, -0.05, 0.2 * z)
            f = V(x + 0.2 - 0.27 * q + st, 0.03 + lf, 0.46 * z)
            k = (a + f) / 2 + V(0, 0.14, 0.04 * z)
            m.capsule(a, k, 0.045, 0.035, "b")
            m.capsule(k, f, 0.035, 0.018, "metal")
    m.ellipsoid(P(0.2, 0.06, 0), (0.15, 0.19, 0.24), "b", R=R)
    H = P(0.36, 0.0 + 0.12 * max(s.atk, 0), 0)
    m.ellipsoid(H, (0.13, 0.11, 0.15), "a", R=R)
    for z in (-1, 1):                                                     # antlers, with a hinge
        sp_ = 0.06 - 0.05 * max(s.atk, 0) + 0.03 * max(-s.atk, 0)
        p0, p1, p2 = H + R @ V(0.08, 0.03, 0.09 * z), H + R @ V(0.24, 0.09, (0.2 + sp_) * z), H + R @ V(0.42, 0.13, (0.06 + sp_) * z)
        m.capsule(p0, p1, 0.05, 0.045, "metal", k=0.02)
        m.capsule(p1, p2, 0.045, 0.012, "metal", k=0.02)
        m.capsule(p1, p1 + R @ V(0.1, 0.05, -0.06 * z), 0.03, 0.005, "metal")
        m.sphere(H + R @ V(0.09, 0.04, 0.1 * z), 0.035, "glow")
    m.box(P(-0.1, 0.27, 0), (0.09, 0.02, 0.07), "gold", R=R, r=0.01)      # a knocker
    m.torus(P(-0.1, 0.31, 0), 0.05, 0.014, "metal", axis=R @ V(1, 0.3, 0))
    m.hd, m.bk = (H + R @ V(0, 0.04, 0), R, 0.15), (P(-0.12, 0.12, 0), R, 0.24)
    return m


# ---------------------------------------------------------------- the Mirror Flats
def flamingo(s):
    """It stands on one leg, and the reflection stands on the other. They take turns being the real one."""
    m = KModel()
    x = lunge(s, 0.2)
    up = 0.78 + 0.02 * s.s - 0.5 * s.dead
    R = rot(pitch=0.12 * s.atk + 0.1, roll=0.9 * s.dead)
    P = frame(V(x, up, 0), R)
    m.ellipsoid(P(0, 0, 0), (0.25, 0.165, 0.15), "a", R=R)
    m.capsule(P(-0.18, 0.02, 0), P(-0.36, 0.1, 0), 0.09, 0.02, "b", k=0.03)
    for z in (-1, 1):
        fl = 0.5 * max(s.atk, 0)
        for q in range(4):
            a = P(0.08 - 0.05 * q, 0.08 - 0.03 * q + 0.1 * fl, (0.13 + 0.05 * fl) * z)
            m.capsule(a, a + R @ V(-0.22, -0.03 + 0.03 * q + 0.35 * fl, (0.03 + 0.3 * fl) * z), 0.055, 0.02, "a" if q % 2 else "b", k=0.01)
        ph = TAU * (s.t + (z > 0) * 0.5)
        hip = P(0.02, -0.12, 0.05 * z)
        ft = V(x + 0.03 + (0.16 * math.sin(ph) if s.walk else 0), 0.03 + (0.12 * max(0, math.cos(ph)) if s.walk else 0), 0.06 * z)
        if z > 0 and not s.walk and not s.dead:                           # tucked up
            ft = P(0.02, -0.26, 0.05)
            kn = P(0.22, -0.34, 0.06)
        elif s.dead:
            ft = P(0.2, -0.5, 0.08 * z)
            kn = P(-0.05, -0.32, 0.06 * z)
        else:
            kn = (hip + ft) / 2 + V(-0.05, 0.02, 0)
        m.capsule(hip, kn, 0.03, 0.026, "c")
        m.sphere(kn, 0.034, "c")
        m.capsule(kn, ft, 0.022, 0.02, "c")
        m.ellipsoid(ft + V(0.04, -0.01, 0), (0.06, 0.014, 0.045), "c")
    r = max(s.atk, 0)
    pts = [P(0.2, 0.06, 0), P(0.38, 0.14, 0), P(0.36, 0.34 - 0.1 * r, 0), P(0.26 + 0.1 * r, 0.5 - 0.12 * r, 0), P(0.34 + 0.2 * r, 0.62 - 0.22 * r, 0), P(0.44 + 0.26 * r, 0.6 - 0.34 * r, 0)]
    for a, b in zip(pts, pts[1:]):
        m.capsule(a, b, 0.05, 0.05, "a", k=0.02)
    H = pts[-1]
    m.sphere(H, 0.08, "a", k=0.02)
    m.capsule(H + R @ V(0.05, 0, 0), H + R @ V(0.15, -0.03, 0), 0.045, 0.036, "white")
    m.capsule(H + R @ V(0.15, -0.03, 0), H + R @ V(0.18, -0.14, 0), 0.036, 0.01, "eye")
    for z in (-1, 1):
        m.sphere(H + R @ V(0.03, 0.025, 0.066 * z), 0.024, "glow")
    m.capsule(H + R @ V(-0.03, 0.06, 0), H + R @ V(-0.14, 0.15, 0), 0.03, 0.006, "b")
    m.hd, m.bk = (H, R, 0.09), (P(0, 0.06, 0), R, 0.16)
    return m


def landyacht(s):
    """A small boat on wheels. The sea left. Nobody told the boat."""
    m = KModel()
    x = lunge(s, 0.4)
    R = rot(roll=0.12 * s.s * (1 if s.walk else 0.3) + 0.6 * s.dead, pitch=-0.05 * s.atk)
    P = frame(V(x, 0.3 - 0.06 * s.dead, 0), R)
    w = -TAU * s.t if s.walk else 0
    for q in range(9):                                                    # hull
        f = q / 8
        r = 0.055 + 0.13 * math.sin(0.35 + 2.4 * (1 - f) * 0.95) ** 0.8
        m.ellipsoid(P(-0.38 + 0.84 * f, 0.02 + 0.09 * f * f, 0), (0.085, 0.115, r), "a", k=0.05, R=R)
    m.box(P(0.0, 0.115, 0), (0.33, 0.014, 0.13), "b", R=R, r=0.008)
    for z in (-1, 1):
        m.capsule(P(-0.4, 0.11, 0.1 * z), P(0.12, 0.14, 0.18 * z), 0.018, None, "gold")
        m.capsule(P(0.12, 0.14, 0.18 * z), P(0.48, 0.24, 0.02 * z), 0.018, None, "gold")
        c = P(-0.12, -0.16, 0.38 * z)
        m.capsule(P(-0.12, 0, 0.08 * z), c, 0.026, None, "metal")
        m.torus(c, 0.12, 0.022, "metal", axis=R @ ZA)
        for q in range(4):
            d = R @ V(math.cos(w + q * TAU / 8), math.sin(w + q * TAU / 8), 0)
            m.capsule(c - d * 0.12, c + d * 0.12, 0.009, None, "white")
        m.ellipsoid(P(0.4, 0.1, 0.075 * z), (0.045, 0.05, 0.03), "glow", R=R)
        m.sphere(P(0.43, 0.1, 0.09 * z), 0.022, "eye")
    c = P(0.36, -0.2, 0)
    m.torus(c, 0.08, 0.02, "metal", axis=R @ ZA)
    m.capsule(P(0.32, 0, 0), c, 0.022, None, "metal")
    m.capsule(P(0.04, 0.1, 0), P(0.02, 1.02, 0), 0.026, 0.016, "b")       # mast
    b = 0.32 + 0.12 * s.s * (0.4 if s.idle else 1) - 0.3 * s.atk
    boom = R @ V(-math.cos(b), 0.0, math.sin(b))
    m.capsule(P(0.03, 0.26, 0), P(0.03, 0.26, 0) + boom * 0.44, 0.016, None, "gold")
    for q in range(8):                                                    # sail, patched
        f = q / 8
        a = P(0.03, 0.31 + 0.62 * f, 0)
        w_ = 0.42 * (1 - f) + 0.03
        m.box(a + boom * w_ * 0.5 + R @ V(0, 0, 0.05 * math.sin(f * 3.1)), (w_ * 0.5, 0.045, 0.011), "white" if q % 3 else "c", R=np.stack([boom, R @ Y, np.cross(boom, R @ Y)], 1).astype(f32), r=0.005)
    m.capsule(P(0.02, 1.02, 0), P(-0.14, 1.03 + 0.03 * s.s, 0.05), 0.028, 0.006, "glow")
    m.capsule(P(0.04, 0.96, 0), P(0.47, 0.23, 0), 0.007, None, "metal")
    m.box(P(-0.3, 0.17, 0), (0.05, 0.05, 0.06), "c", R=R, r=0.015)
    m.hd, m.bk = (P(0.02, 0.95, 0), R, 0.12), (P(-0.2, 0.1, 0), R, 0.2)
    return m


def saltpillar(s):
    """Somebody who looked back. It only moves when you are looking at something else."""
    m = KModel()
    x = lunge(s, 0.3)
    R = rot(pitch=0.12 * s.atk + 0.4 * s.dead, roll=0.9 * s.dead)
    P = frame(V(x, 0.0, 0), R)
    g = np.random.default_rng(9)
    m.cyl(P(0, 0.02, 0), P(0, 0.5, 0), 0.27, "a", r2=0.16, k=0.03)
    m.cyl(P(0, 0.48, 0), P(0, 0.78, 0), 0.15, "a", r2=0.19, k=0.04)
    for q in range(10):                                                   # folds of a dress that is now geology
        a = q * TAU / 10 + 0.2
        m.capsule(P(0.15 * math.cos(a), 0.5, 0.15 * math.sin(a)), P(0.28 * math.cos(a), 0.05, 0.28 * math.sin(a)), 0.03, 0.055, "a" if q % 2 else "b", k=0.02)
    for q in range(9):
        a, r = g.random() * TAU, 0.28 + 0.1 * g.random()
        c = P(r * math.cos(a), 0.05 + 0.05 * g.random(), r * math.sin(a))
        m.box(c, (0.05 + 0.04 * g.random(),) * 3, "c", R=rot(yaw=a, pitch=a * 2, roll=a), r=0.004)
    H = P(0.02, 0.98, 0)
    Rh = R @ rot(yaw=1.9 * (1 - max(s.atk, 0)) if s.idle or s.atk < 0 else 0.0)   # looking over its shoulder
    m.sphere(H, 0.145, "a", k=0.02)
    m.capsule(P(0, 0.76, 0), H, 0.07, None, "a", k=0.03)
    m.ellipsoid(H + Rh @ V(-0.05, 0.02, 0), (0.15, 0.17, 0.165), "b", R=Rh, k=0.02)
    m.capsule(H + Rh @ V(-0.1, 0, 0), H + Rh @ V(-0.16, -0.3, 0), 0.12, 0.08, "b", k=0.03)
    for z in (-1, 1):
        m.ellipsoid(H + Rh @ V(0.13, 0.01, 0.052 * z), (0.02, 0.022, 0.03), "glow", R=Rh)
        up = max(s.atk, 0)
        sh = P(0, 0.72, 0.18 * z)
        el = P(0.12 + 0.1 * up, 0.55 + 0.2 * up, 0.24 * z)
        hn = P(0.24 + 0.26 * up, 0.72 + 0.08 * up, (0.08 + 0.05 * up) * z)
        m.capsule(sh, el, 0.055, 0.05, "a", k=0.02)
        m.capsule(el, hn, 0.05, 0.035, "a", k=0.02)
        for q in range(3):
            m.capsule(hn, hn + R @ V(0.08, 0.03, (0.02 * q - 0.02)), 0.014, 0.004, "c")
    for q in range(5):
        a = 0.6 + q * 1.3
        c = P(0.16 * math.cos(a), 0.3 + 0.13 * q, 0.16 * math.sin(a))
        m.capsule(c, c + R @ V(0.1 * math.cos(a), 0.06, 0.1 * math.sin(a)), 0.034, 0.004, "glow" if q % 2 else "c")
    m.hd, m.bk = (H, R, 0.16), (P(-0.05, 0.6, 0), R, 0.16)
    return m


def skater(s):
    """It walks on the water that is not there."""
    m = KModel()
    x = lunge(s, 0.34)
    by = 0.42 + 0.03 * s.s - 0.3 * s.dead
    R = rot(pitch=-0.12 * s.atk, roll=0.5 * s.dead)
    P = frame(V(x, by, 0), R)
    m.capsule(P(0.26, 0.02, 0), P(-0.34, -0.02, 0), 0.085, 0.05, "a")
    m.ellipsoid(P(0.05, 0.05, 0), (0.17, 0.07, 0.1), "metal", R=R)
    m.capsule(P(0.12, 0.11, 0), P(-0.28, 0.05, 0), 0.02, None, "glow")
    H = P(0.32, 0.05, 0)
    m.sphere(H, 0.1, "a")
    for z in (-1, 1):
        m.sphere(H + R @ V(0.05, 0.04, 0.075 * z), 0.05, "glow")
        m.capsule(H + R @ V(0.05, 0.05, 0.03 * z), H + R @ V(0.28, 0.2 + 0.03 * s.c, 0.12 * z), 0.012, 0.006, "b")
        for q in range(3):                                                # long legs, each on its own ripple
            ph = TAU * (s.t + (q % 2) * 0.5 + (z > 0) * 0.5)
            st = 0.14 * math.sin(ph) if s.walk else 0.02 * math.sin(ph)
            fx = (0.34, -0.06, -0.42)[q]
            a = P(0.12 - 0.13 * q, 0, 0.07 * z)
            f = V(x + fx + st + (0.2 * max(s.atk, 0) if q == 0 else 0), 0.02, (0.4, 0.62, 0.46)[q] * z)
            k = a * 0.45 + f * 0.55 + V(0, 0.36 * (1 - 0.6 * s.dead), 0)
            m.capsule(a, k, 0.026, 0.02, "b")
            m.capsule(k, f, 0.018, 0.01, "metal")
            m.torus(f, 0.075 + 0.03 * ((s.t + q * 0.3) % 1), 0.011, "white")
    m.capsule(H + R @ V(0.08, -0.03, 0), H + R @ V(0.2, -0.14, 0), 0.026, 0.004, "c")
    m.hd, m.bk = (H, R, 0.1), (P(-0.05, 0.05, 0), R, 0.12)
    return m


def moonface(s):
    """The reflection of the moon. It has been waiting on the Flats for the real one to come down and say sorry."""
    m = KModel()
    x = lunge(s, 0.3)
    y = 0.92 + 0.05 * s.s - 0.6 * s.dead
    R = rot(pitch=-0.14 * s.atk + 0.7 * s.dead, roll=0.08 * s.c)
    P = frame(V(x, y, 0), R)
    m.ellipsoid(P(0, 0, 0), (0.24, 0.52, 0.52), "a", R=R)
    m.torus(P(0, 0, 0), 0.52, 0.04, "metal", axis=R @ V(1, 0, 0))
    for q, (a, b, r) in enumerate(((0.3, 0.12, 0.09), (-0.22, 0.32, 0.07), (0.1, -0.34, 0.08), (0.36, -0.2, 0.05), (-0.36, -0.05, 0.06), (-0.1, 0.42, 0.04))):
        m.ellipsoid(P(0.21 * math.sqrt(max(0.05, 1 - (a * a + b * b) / 0.27)), a, b), (0.02, r, r), "b", R=R)
    sl = 0.018 + 0.05 * max(s.atk, 0) + 0.01 * s.s
    for z in (-1, 1):                                                     # heavy lids, a long nose, and a mouth that has been rehearsing
        m.ellipsoid(P(0.2, 0.12, 0.17 * z), (0.045, 0.075, 0.095), "white", R=R)
        m.sphere(P(0.245, 0.1, 0.165 * z), 0.045, "eye")
        m.ellipsoid(P(0.205, 0.165 + sl * 0.4, 0.17 * z), (0.055, 0.05, 0.105), "b", R=R)
        m.capsule(P(0.225, 0.27, 0.26 * z), P(0.25, 0.23 - 0.06 * max(s.atk, 0), 0.08 * z), 0.026, 0.02, "metal")
    m.capsule(P(0.24, 0.1, 0), P(0.35, -0.06, 0), 0.035, 0.05, "a", k=0.03)
    op = 0.02 + 0.11 * max(s.atk, 0)
    m.ellipsoid(P(0.21, -0.21, 0), (0.05, op + 0.012, 0.15), "eye", R=R)
    m.capsule(P(0.24, -0.21 + op, -0.13), P(0.26, -0.2 + op, 0.13), 0.022, None, "c")
    m.capsule(P(0.24, -0.23 - op, -0.11), P(0.26, -0.24 - op, 0.11), 0.026, None, "c")
    m.capsule(P(0.2, 0.0, 0.3), P(0.2 , -0.16 - 0.03 * s.c, 0.31), 0.012, 0.026, "glow")   # one tear, for show
    for z in (-1, 1):                                                     # arms of water
        sh = P(-0.04, -0.12, 0.5 * z)
        el = P(0.1, -0.42 + 0.3 * max(s.atk, 0), 0.72 * z)
        hn = P(0.42 + 0.2 * max(s.atk, 0), -0.36 + 0.5 * max(-s.atk, 0), 0.6 * z)
        m.capsule(sh, el, 0.08, 0.085, "c", k=0.04)
        m.capsule(el, hn, 0.085, 0.1, "c", k=0.04)
        for q in range(4):
            m.capsule(hn, hn + R @ V(0.13, -0.05 + 0.03 * q, 0.06 * (q - 1.5)), 0.035, 0.014, "c", k=0.02)
        m.torus(el, 0.095, 0.018, "gold", axis=unit(hn - el))
    for q in range(3):                                                    # and the ripples it stands in
        r = 0.4 + 0.24 * ((q / 3 + s.t) % 1 + q * 0.6)
        m.torus(V(x * 0.4, 0.02, 0), r, 0.018, "white" if q % 2 else "glow")
    m.ellipsoid(V(x * 0.4, 0.05, 0), (0.34, 0.06, 0.34), "c", k=0.05)
    m.capsule(V(x * 0.4, 0.08, 0), P(0, -0.44, 0), 0.2, 0.13, "c", k=0.08)
    for a, ca, sa in ring(7, 0.4 + 0.5 * s.t):
        c = P(-0.12, 0.72 * ca, 0.72 * sa)
        for d in (R @ Y, R @ ZA):
            m.capsule(c - d * 0.06, c + d * 0.06, 0.012, None, "glow")
    m.hd, m.bk = (P(0, 0.4, 0), R, 0.24), (P(-0.1, 0, 0), R, 0.4)
    return m


NEW = {
    # ---- Copperline Canyon
    "tumblebur": sp(tumblebur, (75, (0.34, 0.8), 0.08), (50, (0.22, 0.56), 0.08), (10, (0.4, 0.76), 0.18), glow=85, k=1.0),
    "prickler": sp(prickler, (145, (0.28, 0.72), 0.12), (120, (0.4, 0.84), 0.11), (45, (0.3, 0.7), 0.1), glow=350, k=1.05),
    "wirecoyote": sp(M.rustwolf, (50, (0.36, 0.86), 0.12), (30, (0.24, 0.6), 0.13), glow=195, k=1.05, gear=("spikes",), metal=45, mlight=(0.32, 0.9)),
    "handcart": sp(handcart, (30, (0.28, 0.68), 0.14), (55, (0.3, 0.66), 0.08), (255, (0.18, 0.44), 0.03), glow=90, k=1.05, metal=250, mlight=(0.26, 0.8)),
    "ticketbuzzard": sp(crow, (35, (0.22, 0.58), 0.09), (60, (0.5, 0.92), 0.05), (15, (0.36, 0.76), 0.18), glow=85, k=1.2),
    "tenpastnine": sp(loco, (45, (0.3, 0.8), 0.14), (22, (0.24, 0.62), 0.16), (165, (0.22, 0.56), 0.08), glow=70, k=2.0, metal=255, mlight=(0.2, 0.72)),
    # ---- the Amber Comb
    "combsoldier": sp(bee, (80, (0.42, 0.95), 0.16), (45, (0.16, 0.42), 0.06), (90, (0.7, 0.99), 0.05), glow=55, k=1.05, metal=60, mlight=(0.3, 0.86)),
    "royalgrub": sp(grub, (85, (0.56, 0.98), 0.07), (70, (0.44, 0.88), 0.11), (30, (0.36, 0.76), 0.13), glow=70, k=0.95),
    "waxsentry": sp(candlegolem, (78, (0.44, 0.94), 0.12), (55, (0.32, 0.72), 0.12), (30, (0.3, 0.64), 0.12), glow=75, k=1.05),
    "doorbeetle": sp(beetle, (30, (0.24, 0.66), 0.15), (45, (0.18, 0.46), 0.08), (85, (0.44, 0.9), 0.15), glow=75, k=1.2, metal=40, mlight=(0.22, 0.72)),
    "amberdrip": sp(M.glimmop, (70, (0.4, 0.94), 0.17), (45, (0.3, 0.7), 0.14), glow=95, k=1.2, gear=("crystals",)),
    "queenbee": sp(queenbee, (78, (0.42, 0.96), 0.16), (20, (0.16, 0.44), 0.1), (345, (0.3, 0.74), 0.17), glow=60, k=2.35),
    # ---- the Mirror Flats
    "saltflamingo": sp(flamingo, (5, (0.46, 0.94), 0.12), (350, (0.4, 0.84), 0.17), (25, (0.36, 0.76), 0.16), glow=85, k=1.15),
    "landyacht": sp(landyacht, (215, (0.32, 0.8), 0.1), (60, (0.34, 0.76), 0.08), (20, (0.4, 0.84), 0.17), glow=80, k=1.15),
    "saltpillar": sp(saltpillar, (240, (0.58, 0.99), 0.02), (30, (0.5, 0.94), 0.05), (330, (0.6, 0.98), 0.07), glow=200, k=1.05),
    "glassskater": sp(skater, (200, (0.34, 0.88), 0.09), (270, (0.24, 0.62), 0.07), (330, (0.44, 0.86), 0.15), glow=185, k=1.15, metal=215, mlight=(0.4, 0.99)),
    "quickhare": sp(M.moonhare, (245, (0.4, 0.99), 0.02), (260, (0.3, 0.7), 0.05), (330, (0.5, 0.86), 0.12), 190, 1.25, ("crystals",), metal=245, mlight=(0.4, 0.99)),
    "drownedmoon": sp(moonface, (245, (0.5, 0.99), 0.03), (260, (0.42, 0.86), 0.05), (210, (0.36, 0.88), 0.1), glow=95, k=1.7, metal=85, mlight=(0.44, 0.97)),
}
M.SPECIES.update(NEW)
NEW_HU = {
    "copperbandit": dict(style="guns", outfit="coat", c1=(25, (0.26, 0.64), 0.13), c2=(60, (0.3, 0.68), 0.07), glow=55, metal=45, mlight=(0.28, 0.86), hat="ranchhat", mask="c1", trim="c2", weapon="longirons", extra=("bandolier",), strap="leather", bootcuff="metal", hair=(40, (0.2, 0.5), 0.05), sex="m"),
    "lostkeeper": dict(style="hammer", outfit="tunic", c1=(85, (0.55, 0.97), 0.05), c2=(60, (0.4, 0.8), 0.1), glow=80, hat="veil", weapon="wrench", back="boiler", trim="c2", strap="leather", boot="leather", bootcuff="leather", skinhue=75, sex="m"),
    "reflection": dict(style="slash", outfit="tunic", c1=(235, (0.44, 0.97), 0.04), c2=(210, (0.4, 0.9), 0.07), glow=195, metal=230, mlight=(0.45, 0.99), hat="cowlick", weapon="runesword", off="buckler", back="cape", cape="c2", trim="white", hair=(230, (0.5, 0.98), 0.03), skinhue=225, sex="f"),
}
M.HUMANOID.update(NEW_HU)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*NEW, *NEW_HU])
