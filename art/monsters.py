"""Monsters and NPCs, sculpted with PixelForge primitives. Each builder takes the animation
state (anim, phase) and returns a posed model; palettes are per species."""
import sys

import chibi
from chibi import *
from pixelforge.rig import ik

ANIMS = {"idle": 4, "walk": 6, "attack": 4, "hurt": 1, "dead": 2}
TAU = 2 * math.pi


class St:
    def __init__(s, anim, i, n):
        s.anim, s.i, t = anim, i, i / n
        s.t, s.s, s.c = t, math.sin(TAU * t), math.cos(TAU * t)
        s.walk, s.idle = anim == "walk", anim == "idle"
        s.atk = [-0.5, -0.8, 1.0, 0.45][i] if anim == "attack" else 0.0      # wind-up, then strike
        s.dead = [0.5, 1.0][i] if anim == "dead" else 0.0
        s.hurt = 1.0 if anim == "hurt" else 0.0


def eyes(m, c, dx, dz, r, tall=1.5, mat="eye", R=np.eye(3)):
    for z in (-1, 1):
        m.ellipsoid(c + R @ V(dx, 0, dz * z), (r * 0.6, r * tall, r), mat, R=R)
        m.sphere(c + R @ V(dx + r * 0.55, r * 0.6, dz * z - r * 0.3), r * 0.42, "white")


# ---------------------------------------------------------------- small fry
def glimmop(s):
    m = KModel()
    hop = abs(s.s) * 0.22 if s.walk else 0
    sq = 1 + (0.07 * s.s if s.idle else 0) + (0.18 * (hop / 0.22 - 0.5) if s.walk else 0) + 0.15 * s.atk - 0.6 * s.dead - 0.15 * s.hurt
    x = 0.16 * max(s.atk, 0) - 0.1 * s.hurt
    w = 1 / math.sqrt(max(sq, 0.25))
    c = V(x, 0.26 * sq + hop, 0)
    m.ellipsoid(c, (0.34 * w, 0.27 * sq, 0.34 * w), "a")
    m.ellipsoid(c - V(0, 0.12 * sq, 0), (0.38 * w, 0.14 * sq, 0.38 * w), "a", k=0.1)
    m.ellipsoid(c + V(0, 0.27 * sq, 0), (0.1, 0.09 * sq, 0.1), "a", k=0.08)
    e = c + V(-0.05, 0.27 * sq + 0.22 * max(sq, 0.3), 0)
    m.capsule(c + V(0, 0.3 * sq, 0), e, 0.018, None, "metal")
    m.sphere(e, 0.05, "glow")
    if s.dead < 0.9:
        eyes(m, c + V(0, 0.03, 0), 0.32 * w, 0.11, 0.042, 1.6)
        m.ellipsoid(c + V(0.335 * w, -0.06 * sq, 0), (0.02, 0.022, 0.05), "c")
    for a in range(3):
        m.sphere(c + V(-0.12 + 0.3 * math.cos(a * 2.1), 0.1 * math.sin(a * 3) * sq, 0.32 * math.sin(a * 2.1)), 0.035, "glow")
    m.hd, m.bk = (c + V(0, 0.2 * sq, 0), np.eye(3), 0.26), (c + V(-0.12, 0.12 * sq, 0), np.eye(3), 0.3)
    return m


def moonhare(s):
    m = KModel()
    hop = abs(s.s) * 0.2 if s.walk else 0
    x = 0.2 * max(s.atk, 0) - 0.08 * s.hurt + 0.06 * min(s.atk, 0)
    R = rot(pitch=(-0.25 * s.s if s.walk else 0) - 0.3 * s.atk * 0.6, roll=1.4 * s.dead)
    c = V(x, 0.26 + hop - 0.05 * s.dead, 0)
    P = lambda *o: c + R @ V(*o)
    m.ellipsoid(P(-0.08, 0, 0), (0.27, 0.23, 0.23), "a", R=R)
    m.sphere(P(-0.36, 0.05, 0), 0.09, "white")
    h = P(0.17, 0.17, 0)
    m.ellipsoid(h, (0.2, 0.19, 0.19), "a", k=0.05, R=R)
    m.ellipsoid(P(0.31, 0.12, 0), (0.08, 0.065, 0.09), "white", k=0.02, R=R)
    m.sphere(P(0.385, 0.145, 0), 0.022, "c")
    eyes(m, P(0, 0.2, 0), 0.325, 0.1, 0.034, 1.5, R=R)
    tw = 0.1 * s.s
    for z in (-1, 1):
        m.capsule(P(0.12, 0.32, 0.08 * z), P(-0.06 - 0.1 * hop, 0.66 + tw * 0.2, (0.17 + tw * 0.3) * z), 0.055, 0.045, "a", k=0.03)
        m.capsule(P(0.13, 0.4, 0.1 * z), P(-0.02 - 0.1 * hop, 0.62 + tw * 0.2, 0.165 * z), 0.032, 0.022, "c")
        m.ellipsoid(P(-0.14, -0.16 - 0.3 * hop, 0.17 * z), (0.15, 0.065, 0.065), "a", k=0.02, R=R)
        m.ellipsoid(P(0.16, -0.18 + 0.2 * hop, 0.1 * z), (0.07, 0.07, 0.05), "white", k=0.02, R=R)
    m.capsule(P(0.24, 0.32, 0), P(0.34, 0.56, 0), 0.045, 0.006, "glow")
    m.hd, m.bk = (P(0.17, 0.22, 0), R, 0.19), (P(-0.12, 0.08, 0), R, 0.24)
    return m


def buzzbit(s):
    m = KModel()
    hv = 0.42 + 0.05 * s.s - 0.3 * s.dead
    c = V(0.22 * max(s.atk, 0) - 0.08 * s.hurt, hv, 0)
    R = rot(pitch=-0.15 - 0.45 * max(s.atk, 0), roll=1.2 * s.dead)
    P = lambda *o: c + R @ V(*o)
    m.ellipsoid(P(-0.08, 0, 0), (0.26, 0.17, 0.2), "a", R=R)
    m.ellipsoid(P(-0.1, 0.04, 0), (0.24, 0.17, 0.215), "metal", R=R)
    m.capsule(P(0.1, 0.2, 0), P(-0.34, 0.08, 0), 0.02, None, "gold")
    m.sphere(P(0.2, 0.02, 0), 0.13, "b")
    for z in (-1, 1):
        m.sphere(P(0.28, 0.06, 0.085 * z), 0.055, "glow")
        m.capsule(P(0.24, 0.13, 0.05 * z), P(0.42, 0.28, 0.12 * z), 0.016, 0.01, "metal")
        fl = (0.5 if (s.i % 2 == 0) else -0.15) * (1 - s.dead)
        m.ellipsoid(P(-0.12, 0.17 + 0.16 * fl, 0.3 * z), (0.12, 0.015, 0.24), "wing", R=R @ rot(roll=-(0.2 + fl) * z, yaw=0.5 * z))
        for q in (-0.12, 0.02, 0.14):
            m.capsule(P(q, -0.1, 0.1 * z), P(q + 0.05, -0.26, 0.16 * z), 0.02, 0.01, "metal")
    m.capsule(P(-0.32, -0.02, 0), P(-0.5, -0.1 + 0.05 * s.atk, 0), 0.05, 0.008, "glow")
    m.hd, m.bk = (P(0.2, 0.04, 0), R, 0.14), (P(-0.12, 0.08, 0), R, 0.2)
    return m


def sporeling(s):
    m = KModel()
    x = 0.16 * max(s.atk, 0) - 0.08 * s.hurt
    b = 0.03 * abs(s.s) if s.walk else 0.012 * s.s
    R = rot(pitch=-0.4 * s.atk * 0.7 + 0.25 * s.hurt, roll=(0.12 * s.s if s.walk else 0) + 1.35 * s.dead)
    c = V(x, 0.12 + b, 0)
    P = lambda *o: c + R @ V(*o)
    for z, ph in ((-1, 0), (1, math.pi)):
        st = 0.1 * math.sin(TAU * s.t + ph) if s.walk else 0
        lf = 0.06 * max(0, math.cos(TAU * s.t + ph)) if s.walk else 0
        m.ellipsoid(V(x + st + 0.02, 0.05 + lf, 0.1 * z), (0.1, 0.055, 0.07), "b")
        m.capsule(P(0.02, 0.18, 0.17 * z), P(0.12 + 0.1 * max(s.atk, 0), 0.12 + 0.06 * s.s, 0.26 * z), 0.045, 0.035, "b", k=0.02)
    m.cyl(P(0, 0, 0), P(0, 0.4, 0), 0.18, "b", k=0.05, r2=0.15)
    m.ellipsoid(P(-0.03, 0.44, 0), (0.33, 0.06, 0.33), "c", R=R)
    m.ellipsoid(P(-0.04, 0.47, 0), (0.36, 0.21 + 0.02 * s.s, 0.36), "a", R=R)
    for a, y, r in ((0.3, 0.47, 0.075), (1.6, 0.46, 0.06), (2.8, 0.48, 0.08), (4.1, 0.47, 0.065), (5.2, 0.45, 0.06), (0.9, 0.58, 0.05)):
        d = 0.25 if y < 0.5 else 0.06
        m.ellipsoid(P(-0.04 + d * math.cos(a), y + 0.11, d * math.sin(a)), (r, r * 0.6, r), "glow", R=R)
    eyes(m, P(0, 0.2, 0), 0.165, 0.07, 0.032, 1.7, R=R)
    m.hd, m.bk = (P(-0.04, 0.55, 0), R, 0.24), (P(-0.04, 0.5, 0), R, 0.3)
    return m


# ---------------------------------------------------------------- beasts
def quadruped(s, crystal=False):
    m = KModel()
    run = s.walk
    x = 0.2 * max(s.atk, 0) + 0.08 * min(s.atk, 0) - 0.08 * s.hurt
    by = 0.42 + (0.04 * s.c if run else 0.01 * s.s) - 0.06 * max(-s.atk, 0)
    R = rot(pitch=(0.08 * s.s if run else 0) + 0.12 * s.atk, roll=1.45 * s.dead)
    c = V(x, by - 0.22 * s.dead, 0)
    P = lambda *o: c + R @ V(*o)
    m.ellipsoid(P(0.14, 0.03, 0), (0.22, 0.17, 0.15), "a", R=R)
    m.ellipsoid(P(-0.14, 0.0, 0), (0.24, 0.13, 0.12), "a", k=0.08, R=R)
    for q in range(4):                                   # mane / dorsal plates
        m.capsule(P(0.22 - 0.14 * q, 0.15 - 0.02 * q, 0), P(0.12 - 0.15 * q, 0.31 - 0.035 * q, 0), 0.05, 0.008, "glow" if crystal else "b", k=0.0 if crystal else 0.02)
    m.ellipsoid(P(0.13, 0.06, 0), (0.15, 0.155, 0.165), "metal", R=R)
    for z in (-1, 1):
        for fx, ph in ((0.18, 0.0 if z < 0 else 0.5), (-0.26, 0.55 if z < 0 else 0.05)):
            u = TAU * (s.t + ph)
            st, lf = (0.17 * math.sin(u), 0.12 * max(0, math.cos(u))) if run else (0, 0)
            hip = P(fx, -0.04, 0.1 * z)
            foot = V(x + fx + 0.02 + st + 0.12 * max(s.atk, 0) * (fx > 0), 0.045 + lf, 0.11 * z) if not s.dead else P(fx + 0.05, -0.4, 0.12 * z)
            kn, ft = ik(hip, foot, 0.2, 0.2, pole=(-1 if fx < 0 else 0.6, 0.2, 0))
            m.capsule(hip, kn, 0.075, 0.05, "a", k=0.03)
            m.capsule(kn, ft, 0.045, 0.036, "metal" if fx > 0 else "b")
            m.ellipsoid(ft + V(0.03, -0.01, 0), (0.065, 0.035, 0.045), "b")
    H = P(0.42, 0.2 + 0.05 * s.atk, 0)
    m.capsule(P(0.26, 0.09, 0), H, 0.11, 0.1, "a", k=0.05)
    jaw = 0.3 * max(s.atk, 0)
    m.ellipsoid(H, (0.14, 0.12, 0.12), "a", k=0.03, R=R)
    m.capsule(H + R @ V(0.08, -0.02, 0), H + R @ V(0.23, -0.04 + 0.1 * jaw, 0), 0.065, 0.045, "a", k=0.02)
    m.capsule(H + R @ V(0.07, -0.07, 0), H + R @ V(0.19, -0.1 - 0.25 * jaw, 0), 0.04, 0.03, "metal")
    m.sphere(H + R @ V(0.275, -0.025 + 0.1 * jaw, 0), 0.026, "eye")
    for z in (-1, 1):
        m.capsule(H + R @ V(-0.04, 0.08, 0.075 * z), H + R @ V(-0.1, 0.24, 0.1 * z), 0.05, 0.008, "a", k=0.01)
        m.ellipsoid(H + R @ V(0.095, 0.035, 0.075 * z), (0.034, 0.024, 0.026), "glow", R=R)
    w = 0.12 * s.s
    m.capsule(P(-0.36, 0.05, 0), P(-0.56, 0.18, w), 0.06, 0.075, "b", k=0.03)
    m.capsule(P(-0.56, 0.18, w), P(-0.7, 0.32, w * 1.6), 0.07, 0.01, "glow" if crystal else "b", k=0.03)
    m.hd, m.bk = (H, R, 0.13), (P(-0.02, 0.06, 0), R, 0.19)
    return m


def rustwolf(s):
    return quadruped(s)


def froststalker(s):
    return quadruped(s, True)


def scorpion(s):
    m = KModel()
    x = 0.14 * max(s.atk, 0) - 0.06 * s.hurt
    c = V(x, 0.22 + 0.015 * s.s - 0.1 * s.dead, 0)
    R = rot(roll=2.6 * s.dead * 0.4, pitch=0.05)
    P = lambda *o: c + R @ V(*o)
    m.ellipsoid(P(0.1, 0, 0), (0.24, 0.12, 0.2), "metal", R=R)
    m.ellipsoid(P(-0.12, 0.02, 0), (0.2, 0.12, 0.17), "a", R=R)
    m.torus(P(0.0, 0.0, 0), 0.165, 0.03, "b", axis=R @ V(1, 0, 0))
    prev = P(-0.28, 0.04, 0)
    lash = max(s.atk, 0)
    for q, (tx, ty) in enumerate(((-0.42, 0.16), (-0.48, 0.34), (-0.42, 0.52), (-0.26, 0.63))):
        tx, ty = tx + lash * 0.2 * (q + 1) / 2, ty + 0.03 * s.s - lash * 0.05 * q
        nx = P(tx, ty * (1 - 0.7 * s.dead), 0.04 * s.s)
        m.capsule(prev, nx, 0.055 - 0.004 * q, None, "a" if q % 2 else "metal")
        m.sphere(nx, 0.062 - 0.003 * q, "b")
        prev = nx
    m.sphere(prev + V(0.05, 0.0, 0), 0.07, "metal")
    m.capsule(prev + V(0.08, 0, 0), prev + V(0.2, -0.13, 0), 0.04, 0.006, "glow")
    for z in (-1, 1):
        a, b = P(0.26, 0.02, 0.15 * z), P(0.4, 0.06, (0.32 - 0.1 * lash) * z)
        m.capsule(P(0.18, 0, 0.12 * z), b, 0.045, 0.04, "metal")
        op = 0.05 + 0.05 * (0.5 - 0.5 * s.atk)
        e = b + V(0.1, 0.01, -0.03 * z)
        m.ellipsoid(e, (0.11, 0.06, 0.08), "a")
        m.capsule(e + V(0.06, 0, op * z), e + V(0.21, 0, (op - 0.02) * z), 0.04, 0.01, "metal")
        m.capsule(e + V(0.06, 0, -op * z), e + V(0.2, 0, -(op - 0.03) * z), 0.035, 0.01, "metal")
        m.sphere(P(0.32, 0.07, 0.06 * z), 0.03, "glow")
        for q in range(3):
            u = TAU * (s.t + q / 3 + (0.5 if z > 0 else 0))
            st, lf = (0.08 * math.sin(u), 0.06 * max(0, math.cos(u))) if s.walk else (0, 0)
            hip = P(0.12 - 0.16 * q, 0, 0.14 * z)
            kn = hip + V(0, 0.14 + lf, 0.13 * z)
            m.capsule(hip, kn, 0.03, 0.026, "b")
            m.capsule(kn, V(hip[0] + st, 0.02 + lf, (abs(hip[2]) + 0.27) * z), 0.028, 0.01, "metal")
    m.hd, m.bk = (P(0.2, 0.03, 0), R, 0.14), (P(-0.06, 0.04, 0), R, 0.2)
    return m


def crawler(s):
    m = KModel()
    x = 0.2 * max(s.atk, 0) - 0.06 * s.hurt
    c = V(x, 0.36 + 0.02 * s.s + 0.06 * min(s.atk, 0) - 0.24 * s.dead, 0)
    P = lambda *o: c + V(*o)
    m.ellipsoid(P(-0.16, 0.05, 0), (0.25, 0.2, 0.23), "a")
    m.ellipsoid(P(-0.18, 0.08, 0), (0.2, 0.195, 0.16), "metal")
    for q in range(3):
        m.box(P(-0.06 - 0.12 * q, 0.255 - 0.02 * q * q, 0), (0.03, 0.03, 0.05), "glow", r=0.01)
    m.ellipsoid(P(0.13, 0.0, 0), (0.15, 0.12, 0.14), "b")
    for z in (-1, 1):
        for q, (dx, dy, dz, r) in enumerate(((0.26, 0.05, 0.05, 0.036), (0.23, 0.09, 0.1, 0.025), (0.28, 0.0, 0.025, 0.022))):
            m.sphere(P(dx, dy, dz * z), r, "glow")
        m.capsule(P(0.24, -0.05, 0.05 * z), P(0.33, -0.15 - 0.04 * s.atk, 0.04 * z), 0.03, 0.006, "metal")
        for q in range(4):
            u = TAU * (s.t + (q % 2) * 0.5 + (0.5 if z > 0 else 0))
            st, lf = (0.09 * math.sin(u), 0.09 * max(0, math.cos(u))) if s.walk else (0, 0)
            ang = (0.75 - 0.5 * q) * 1.0
            hip = P(0.08 - 0.07 * q, 0.02, 0.1 * z)
            rch = 0.5
            foot = V(x + 0.05 + rch * math.sin(ang) + st + (0.18 * max(s.atk, 0) if q == 0 else 0), 0.01 + lf + (0.25 * max(-s.atk, 0) if q == 0 else 0), (0.1 + rch * math.cos(ang) * 0.85) * z)
            kn = (hip + foot) / 2 + V(0, 0.27 * (1 - 0.3 * s.dead) + lf * 0.5, 0)
            m.capsule(hip, kn, 0.036, 0.03, "metal")
            m.sphere(kn, 0.045, "a")
            m.capsule(kn, foot, 0.032, 0.008, "b")
    m.hd, m.bk = (P(0.13, 0.03, 0), np.eye(3), 0.13), (P(-0.18, 0.1, 0), np.eye(3), 0.22)
    return m


# ---------------------------------------------------------------- golems and plants
def golem(s, kind="moss"):
    m = KModel()
    big = kind == "bramble"
    x = 0.12 * max(s.atk, 0) - 0.06 * s.hurt
    y = 0.03 * abs(s.s) if s.walk else 0.012 * s.s
    R = rot(yaw=(0.18 * s.s if s.walk else 0), pitch=-0.28 * s.atk * 0.8 + 0.15 * s.hurt, roll=0.05 * s.s if s.walk else 0)
    if s.dead:
        R = rot(pitch=-0.7 * s.dead)
    c = V(x, 0.5 + y - 0.2 * s.dead, 0)
    P = lambda *o: c + R @ V(*o)
    for z, ph in ((-1, 0), (1, 0.5)):
        u = TAU * (s.t + ph)
        st, lf = (0.13 * math.sin(u), 0.1 * max(0, math.cos(u))) if s.walk else (0, 0)
        ft = V(x + st, 0.08 + lf, 0.18 * z)
        m.capsule(P(0, -0.12, 0.15 * z), ft + V(0, 0.1, 0), 0.12, 0.1, "a", k=0.02)
        m.box(ft + V(0.03, 0, 0), (0.15, 0.085, 0.12), "a", r=0.05)
    m.box(P(0, 0.18, 0), (0.22, 0.24, 0.3), "a", R=R, r=0.12)
    m.box(P(0, -0.08, 0), (0.17, 0.12, 0.2), "a", R=R, r=0.07, k=0.03)
    m.sphere(P(0.21, 0.2, 0), 0.08, "glow")
    m.torus(P(0.205, 0.2, 0), 0.105, 0.025, "b", axis=R @ V(1, 0, 0))
    hd = P(0.1, 0.5, 0)
    m.box(hd, (0.13, 0.12, 0.14), "a", R=R, r=0.05)
    m.box(hd + R @ V(0.03, 0.05, 0), (0.12, 0.035, 0.15), "b", R=R, r=0.02)
    for z in (-1, 1):
        m.ellipsoid(hd + R @ V(0.125, -0.0, 0.06 * z), (0.02, 0.024, 0.035), "glow", R=R)
        sh = P(-0.01, 0.32, 0.36 * z)
        m.box(sh, (0.17, 0.15, 0.15), "a", R=R @ rot(roll=0.2 * z), r=0.07)
        lift = max(-s.atk, 0)
        hit = max(s.atk, 0)
        sw = 0.16 * s.s * z if s.walk else 0
        el = P(0.06 + sw * 0.5 + 0.12 * hit, 0.1 + 0.35 * lift, (0.46 - 0.05 * hit) * z)
        hn = P(0.14 + sw + 0.3 * hit - 0.1 * lift, -0.18 + 0.75 * lift + 0.05 * hit, (0.44 - 0.16 * hit) * z)
        m.capsule(sh, el, 0.09, 0.08, "b", k=0.02)
        m.capsule(el, hn, 0.11, 0.13, "a", k=0.02)
        m.box(hn, (0.14, 0.13, 0.13), "a", R=R, r=0.06, k=0.03)
        m.box((el + hn) / 2 + R @ V(0.02, 0, 0.09 * z), (0.05, 0.06, 0.03), "glow", R=R, r=0.012)
        if kind == "crystal":
            for q, (dx, h) in enumerate(((0.05, 0.3), (-0.09, 0.4), (0.0, 0.22))):
                m.cyl(sh + R @ V(dx, 0.08, 0.02 * q * z), sh + R @ V(dx * 1.8 - 0.05, 0.1 + h, (0.08 + 0.05 * q) * z), 0.06, "glow", r2=0.005)
        elif kind == "moss":
            m.ellipsoid(sh + R @ V(0, 0.12, 0), (0.17, 0.07, 0.15), "c", k=0.02, R=R)
            m.capsule(sh + R @ V(0, 0.15, 0), sh + R @ V(-0.03, 0.29, 0.03 * z), 0.014, 0.01, "c")
            m.sphere(sh + R @ V(-0.03, 0.31, 0.03 * z), 0.04, "gold")
        elif kind == "bramble":
            m.ellipsoid(sh + R @ V(0, 0.12, 0), (0.18, 0.08, 0.16), "c", k=0.02, R=R)
            for q, (dx, dz, h) in enumerate(((-0.08, 0.05, 0.42), (0.06, 0.1, 0.3))):
                a = sh + R @ V(dx, 0.1, dz * z)
                b = a + R @ V(-0.05, h, 0.12 * z)
                m.capsule(a, b, 0.04, 0.012, "b")
                m.ellipsoid(b, (0.12, 0.08, 0.12), "c", k=0.03)
                m.capsule((a + b) / 2, (a + b) / 2 + V(0.12, 0.14, 0.04 * z), 0.02, 0.005, "b")
    if kind == "moss":
        m.ellipsoid(hd + R @ V(-0.02, 0.12, 0), (0.14, 0.05, 0.14), "c", k=0.02, R=R)
    if big:
        for z in (-1, 1):
            a = hd + R @ V(0, 0.1, 0.08 * z)
            b = a + R @ V(-0.02, 0.22, 0.18 * z)
            m.capsule(a, b, 0.04, 0.03, "b")
            m.capsule(b, b + R @ V(0.1, 0.16, 0.02 * z), 0.03, 0.005, "b")
            m.capsule(b, b + R @ V(-0.08, 0.14, 0.12 * z), 0.03, 0.005, "b")
        m.ellipsoid(P(-0.16, 0.42, 0), (0.2, 0.14, 0.26), "c", k=0.03, R=R)
        for a in range(5):
            m.sphere(P(-0.2 + 0.12 * math.cos(a * 1.3), 0.54 + 0.02 * a, 0.22 * math.sin(a * 1.3)), 0.045, "glow")
    m.hd, m.bk = (hd, R, 0.16), (P(-0.12, 0.25, 0), R, 0.3)
    return m


def mossgolem(s):
    return golem(s, "moss")


def crystalgolem(s):
    return golem(s, "crystal")


def scaled(m, k):
    for p in m.prims:
        p.a, p.k = p.a * k, p.k * k
        if p.b is not None:
            p.b = p.b * k
        p.r = tuple(q * k for q in p.r)
    return m


def bramble(s):
    return golem(s, "bramble")


def plaingolem(s):
    return golem(s, "plain")


def thornling(s):
    m = KModel()
    sw = 0.08 * s.s + 0.02
    lean = 0.35 * max(s.atk, 0) - 0.2 * max(-s.atk, 0) - 0.15 * s.hurt
    dn = 1 - 0.7 * s.dead
    pts = [V(0, 0.04, 0), V(-0.08, 0.22 * dn, sw), V(-0.02 + lean * 0.5, 0.42 * dn, sw * 0.4), V(0.1 + lean, 0.56 * dn, 0)]
    for q in range(3):
        m.capsule(pts[q], pts[q + 1], 0.07 - 0.01 * q, 0.06 - 0.008 * q, "a", k=0.03)
    for a in range(6):
        t = a * TAU / 6 + (0.3 * s.s if s.walk else 0)
        d = V(math.cos(t), 0, math.sin(t))
        m.ellipsoid(d * 0.2 + V(0, 0.07, 0), (0.18, 0.025, 0.08), "a", R=basis(d + V(0, 0.35 + 0.1 * s.s, 0)), k=0.02)
    H = pts[-1]
    op = 0.35 + 0.35 * max(-s.atk, 0) - 0.2 * max(s.atk, 0) + 0.05 * s.s
    Ru, Rd = rot(pitch=op), rot(pitch=-op * 0.8)
    m.ellipsoid(H + Ru @ V(0.12, 0.06, 0), (0.22, 0.09, 0.2), "c", R=Ru)
    m.ellipsoid(H + Rd @ V(0.12, -0.05, 0), (0.2, 0.08, 0.18), "c", R=Rd)
    m.ellipsoid(H + V(0.1, 0, 0), (0.14, 0.05, 0.13), "glow")
    for a in range(-3, 4):
        t = a * 0.4
        e = V(0.12 + 0.2 * math.cos(t), 0, 0.18 * math.sin(t))
        m.capsule(H + Ru @ (e + V(0, 0.03, 0)), H + Ru @ (e * 1.03 + V(0, -0.06, 0)), 0.02, 0.003, "white")
        m.capsule(H + Rd @ (e * 0.92 - V(0, 0.02, 0)), H + Rd @ (e * 0.95 + V(0, 0.06, 0)), 0.018, 0.003, "white")
    for a in range(5):
        t = a * TAU / 5
        m.ellipsoid(H + V(-0.08, 0.02 + 0.17 * math.sin(t), 0.17 * math.cos(t)), (0.03, 0.09, 0.09), "gold")
    for z in (-1, 1):
        rc = max(s.atk, 0) * 0.25
        a, b, d = V(-0.03, 0.2 * dn, 0.05 * z), V(0.02, 0.36 * dn, 0.27 * z), V(0.2 + rc, (0.3 + 0.08 * s.s * z) * dn, 0.3 * z)
        m.capsule(a, b, 0.03, 0.026, "a", k=0.02)
        m.capsule(b, d, 0.026, 0.02, "a", k=0.02)
        m.ellipsoid(d, (0.09, 0.03, 0.05), "a")
        m.capsule(d, d + V(0.12, 0, 0), 0.02, 0.003, "white")
    m.hd, m.bk = (H + V(0.06, 0.08, 0), np.eye(3), 0.17), (V(-0.03, 0.2 * dn, 0), np.eye(3), 0.14)
    return m


# ---------------------------------------------------------------- floaters
def wisp(s):
    m = KModel()
    c = V(0.18 * max(s.atk, 0) - 0.1 * s.hurt, (0.52 + 0.05 * s.s) * (1 - 0.5 * s.dead), 0)
    k = 1 - 0.45 * s.dead
    m.sphere(c, 0.19 * k, "glow")
    m.ellipsoid(c + V(-0.05, 0.02, 0), (0.2 * k, 0.21 * k, 0.21 * k), "a", k=0.02)
    for a in range(5):
        t = a * TAU / 5 + s.t * TAU / 5
        b = c + V(-0.08 + 0.08 * math.cos(t), 0.14, 0.12 * math.sin(t)) * k
        m.capsule(b, b + V(-0.16 - (0.12 if s.walk else 0), 0.2 + 0.05 * math.sin(t * 2 + TAU * s.t), 0.08 * math.sin(t)) * k, 0.085 * k, 0.008, "a", k=0.05)
    for a in range(4):
        t = a * TAU / 4 + TAU * s.t / 4
        r = 0.38 - 0.1 * max(-s.atk, 0) + 0.1 * s.dead
        q = c + V(r * math.cos(t), -0.04 + 0.05 * math.sin(t * 2), r * math.sin(t))
        m.box(q, (0.05, 0.075, 0.05), "b", R=rot(yaw=t, roll=0.5), r=0.012)
    eyes(m, c + V(0, 0.02, 0), 0.18 * k, 0.075, 0.034, 1.5)
    m.capsule(c + V(0, -0.15, 0), c + V(-0.05, -0.36, 0), 0.09 * k, 0.01, "a", k=0.05)
    m.hd, m.bk = (c, np.eye(3), 0.2), (c - V(0.06, 0, 0), np.eye(3), 0.22)
    return m


def icewraith(s):
    m = KModel()
    c = V(0.2 * max(s.atk, 0) - 0.1 * s.hurt, 0.62 + 0.04 * s.s - 0.4 * s.dead, 0)
    tr = 0.15 if s.walk else 0.03
    m.ellipsoid(c + V(0, 0.28, 0), (0.18, 0.2, 0.18), "a")
    m.torus(c + V(0.09, 0.27, 0), 0.13, 0.04, "a", k=0.03, axis=(1, 0.1, 0))
    m.capsule(c + V(-0.1, 0.4, 0), c + V(-0.28, 0.44, 0), 0.09, 0.015, "a", k=0.05)
    m.sphere(c + V(0.05, 0.27, 0), 0.13, "eye")
    for z in (-1, 1):
        m.ellipsoid(c + V(0.17, 0.29, 0.05 * z), (0.022, 0.028, 0.028), "glow")
    m.capsule(c + V(0, 0.1, 0), c + V(-tr, -0.2, 0), 0.17, 0.2, "a", k=0.06)
    for a in range(5):
        t = a * TAU / 5
        b = c + V(-tr + 0.12 * math.cos(t), -0.2, 0.14 * math.sin(t))
        m.capsule(b, b + V(-tr - 0.04, -0.27 + 0.05 * math.sin(TAU * s.t + t), 0.05 * math.sin(t)), 0.1, 0.008, "a", k=0.04)
    for q in range(3):
        m.torus(c + V(0.0, 0.1 - 0.1 * q, 0), 0.18, 0.02, "b", axis=(0.2, 1, 0))
    for z in (-1, 1):
        lift = max(-s.atk, 0)
        el = c + V(0.05, 0.1 + 0.2 * lift, 0.28 * z)
        hn = c + V(0.24 + 0.2 * max(s.atk, 0), 0.05 + 0.42 * lift + 0.03 * s.s, (0.26 - 0.14 * max(s.atk, 0)) * z)
        m.capsule(c + V(0, 0.16, 0.14 * z), el, 0.075, 0.07, "a", k=0.04)
        m.capsule(el, hn, 0.07, 0.1, "a", k=0.02)
        for q in (-1, 0, 1):
            m.capsule(hn, hn + V(0.16, -0.05 + 0.03 * q, 0.06 * q), 0.028, 0.004, "glow")
    for a, h in ((-0.5, 0.2), (0, 0.28), (0.5, 0.2)):
        m.cyl(c + V(0.0, 0.44, 0.24 * a), c + V(-0.02, 0.46 + h, 0.4 * a), 0.04, "glow", r2=0.004)
    m.hd, m.bk = (c + V(0, 0.29, 0), np.eye(3), 0.19), (c + V(-0.06, 0.05, 0), np.eye(3), 0.2)
    return m


def drone(s):
    m = KModel()
    c = V(0.06 * max(s.atk, 0) - 0.12 * s.hurt - 0.06 * max(-s.atk, 0), (0.6 + 0.04 * s.s) * (1 - 0.65 * s.dead), 0)
    R = rot(pitch=-0.2 if s.walk else 0.0, roll=0.7 * s.dead)
    P = lambda *o: c + R @ V(*o)
    m.sphere(c, 0.23, "metal")
    m.torus(c, 0.235, 0.035, "a", axis=R @ Y)
    m.cyl(P(0.12, 0, 0), P(0.235, 0, 0), 0.145, "b")
    m.sphere(P(0.17, 0, 0), 0.105, "glow")
    m.sphere(P(0.26, 0, 0), 0.035 + 0.03 * max(-s.atk, 0), "white")
    for z in (-1, 1):
        m.box(P(-0.03, 0.02, 0.31 * z), (0.15, 0.035, 0.05), "a", R=R, r=0.02)
        m.box(P(0.08, -0.02, 0.36 * z), (0.12, 0.05, 0.03), "metal", R=R, r=0.012)
        m.sphere(P(0.21, -0.02, 0.36 * z), 0.03, "glow")
        m.capsule(P(-0.08, 0.18, 0.1 * z), P(-0.18, 0.42, 0.16 * z), 0.018, 0.008, "metal")
    m.cyl(P(0, -0.2, 0), P(0, -0.3, 0), 0.1, "b", r2=0.06)
    if not s.dead:
        m.cyl(P(0, -0.3, 0), P(0, -0.4 - 0.03 * s.s, 0), 0.05, "glow", r2=0.01)
    m.box(P(-0.03, 0.24, 0), (0.1, 0.03, 0.03), "a", R=R, r=0.012)
    m.hd, m.bk = (c, R, 0.23), (P(-0.06, 0, 0), R, 0.23)
    return m


def starspawn(s):
    m = KModel()
    c = V(0.12 * max(s.atk, 0) - 0.1 * s.hurt, (0.66 + 0.05 * s.s) * (1 - 0.55 * s.dead), 0)
    m.ellipsoid(c, (0.27, 0.25, 0.27), "a")
    m.ellipsoid(c + V(-0.05, 0.13, 0), (0.25, 0.2, 0.25), "a", k=0.06)
    for a, y in ((0.7, 0.22), (2.3, 0.24), (3.6, 0.2), (5.4, 0.23), (1.5, 0.3)):
        m.sphere(c + V(-0.05 + 0.19 * math.cos(a), y, 0.19 * math.sin(a)), 0.05, "glow")
    m.sphere(c + V(0.2, 0.02, 0), 0.115, "white")
    m.sphere(c + V(0.255, 0.02, 0), 0.075, "glow")
    m.ellipsoid(c + V(0.318, 0.02, 0), (0.02, 0.05, 0.018), "eye")
    for a in range(7):
        t = a * TAU / 7 + 0.2
        u = TAU * s.t + a
        d = V(math.cos(t), 0, math.sin(t))
        rc = max(s.atk, 0) * 0.22 * (d[0] > 0)
        p0 = c + d * 0.16 - V(0, 0.14, 0)
        p1 = c + d * (0.26 + rc) - V(0.04 * s.walk, 0.32 - rc, 0) + V(0, 0, 0.03 * math.sin(u))
        p2 = c + d * (0.24 + 0.06 * math.sin(u) + rc * 1.6) - V(0.1 * s.walk, 0.52 - 0.04 * math.cos(u) - rc * 1.4, 0)
        m.capsule(p0, p1, 0.065, 0.045, "a", k=0.04)
        m.capsule(p1, p2, 0.045, 0.014, "b", k=0.02)
        m.sphere(p2, 0.022, "glow")
    m.hd, m.bk = (c + V(0, 0.08, 0), np.eye(3), 0.26), (c + V(-0.08, 0.05, 0), np.eye(3), 0.28)
    return m


# ---------------------------------------------------------------- more body plans
def toad(s):
    m = KModel()
    hop = abs(s.s) * 0.26 if s.walk else 0
    x = 0.22 * max(s.atk, 0) - 0.08 * s.hurt
    R = rot(pitch=0.18 - 0.2 * s.atk - (0.25 * s.c if s.walk else 0), roll=1.5 * s.dead)
    c = V(x, 0.25 + hop, 0)
    P = lambda *o: c + R @ V(*o)
    b = 1 + 0.05 * s.s
    m.ellipsoid(P(-0.05, 0, 0), (0.33, 0.2 * b, 0.29 * b), "a", R=R)
    m.ellipsoid(P(0.1, -0.05, 0), (0.24, 0.16 * b, 0.25 * b), "b", k=0.03, R=R)
    op = max(s.atk, 0)
    m.ellipsoid(P(0.2, 0.1, 0), (0.2, 0.09, 0.24), "a", k=0.04, R=R @ rot(pitch=0.35 * op))
    m.ellipsoid(P(0.23, 0.02 - 0.05 * op, 0), (0.17, 0.03 + 0.05 * op, 0.21), "eye", R=R)
    if op > 0.6:
        m.capsule(P(0.25, 0.02, 0), P(0.72, 0.05, 0), 0.05, 0.04, "c")
        m.sphere(P(0.74, 0.05, 0), 0.065, "c")
    for z in (-1, 1):
        m.sphere(P(0.17, 0.22, 0.14 * z), 0.085, "a", k=0.03)
        m.sphere(P(0.22, 0.235, 0.155 * z), 0.062, "glow")
        m.ellipsoid(P(0.275, 0.24, 0.165 * z), (0.02, 0.018, 0.034), "eye", R=R)
        m.capsule(P(-0.18, -0.03, 0.24 * z), P(-0.02 - hop, -0.17, 0.36 * z), 0.1, 0.055, "a", k=0.03)
        m.ellipsoid(P(0.06 - 1.2 * hop, -0.2, 0.36 * z), (0.13, 0.03, 0.08), "b", R=R)
        m.capsule(P(0.18, -0.06, 0.2 * z), P(0.27, -0.21, 0.25 * z), 0.055, 0.045, "a", k=0.02)
    for a, r in ((0.4, 0.05), (1.7, 0.06), (2.9, 0.05), (4.0, 0.055), (5.3, 0.045)):
        m.sphere(P(-0.14 + 0.15 * math.cos(a), 0.17, 0.17 * math.sin(a)), r, "glow")
    m.hd, m.bk = (P(0.14, 0.14, 0), R, 0.2), (P(-0.14, 0.04, 0), R, 0.26)
    return m


def worm(s):
    m = KModel()
    n = 9
    rise = 0.55 - 0.3 * max(s.atk, 0) + 0.14 * max(-s.atk, 0) - 0.42 * s.dead + 0.04 * s.s
    pts = []
    for i in range(n):
        f = i / (n - 1)
        w = 0.1 * math.sin(f * 7 - TAU * s.t * (1 if s.walk else 0.5)) * (1 - f * 0.6)
        x = -0.6 + 0.85 * f + 0.35 * max(s.atk, 0) * f ** 2 - 0.08 * s.hurt * f
        pts.append(V(x, 0.12 + rise * max(0, f - 0.45) ** 1.3 * 2.0, w))
    for i in range(n - 1):
        f = i / (n - 1)
        r = 0.08 + 0.09 * math.sin(math.pi * min(1, f * 0.7 + 0.2))
        m.capsule(pts[i], pts[i + 1], r, r + 0.01, "a" if i % 2 else "b", k=0.02)
        if i % 2 and i > 1:
            m.capsule(pts[i] + V(0, r * 0.7, 0), pts[i] + V(-0.06, r + 0.09, 0), 0.03, 0.005, "glow")
    H, d = pts[-1], unit(pts[-1] - pts[-2] + V(0.25, -0.1, 0))
    F = frame_from(d)
    m.capsule(H - d * 0.05, H + d * 0.1, 0.17, 0.16, "a", k=0.03)
    m.torus(H + d * 0.17, 0.12, 0.05, "c", axis=d)
    m.sphere(H + d * 0.13, 0.115, "eye")
    op = 0.3 + 0.5 * max(-s.atk, 0)
    for a in range(6):
        t = a * TAU / 6
        e = F @ V(0, math.cos(t), math.sin(t))
        m.capsule(H + d * 0.2 + e * 0.12, H + d * (0.32 - 0.04 * op) + e * (0.05 + 0.12 * op), 0.032, 0.004, "white")
    m.hd, m.bk = (H, F, 0.17), (pts[3], np.eye(3), 0.17)
    return m


def bat(s):
    m = KModel()
    c = V(0.24 * max(s.atk, 0) - 0.1 * s.hurt, 0.72 + 0.06 * s.s - 0.55 * s.dead, 0)
    R = rot(pitch=-0.15 - 0.4 * max(s.atk, 0), roll=0.9 * s.dead)
    P = lambda *o: c + R @ V(*o)
    m.ellipsoid(P(-0.04, -0.03, 0), (0.17, 0.2, 0.16), "a", R=R)
    m.ellipsoid(P(0.05, -0.05, 0), (0.12, 0.15, 0.12), "b", k=0.02, R=R)
    m.sphere(P(0.08, 0.17, 0), 0.155, "a", k=0.03)
    m.ellipsoid(P(0.2, 0.12, 0), (0.05, 0.04, 0.06), "b", k=0.01, R=R)
    fl = [0.7, 0.05, -0.55, 0.05, 0.6, 0.0][s.i % 6] if s.walk or s.anim == "attack" else 0.55 * s.c
    if s.dead:
        fl = -0.7
    for z in (-1, 1):
        m.ellipsoid(P(0.2, 0.2, 0.06 * z), (0.026, 0.034, 0.034), "glow", R=R)
        m.capsule(P(0.05, 0.28, 0.09 * z), P(-0.02, 0.47, 0.15 * z), 0.07, 0.01, "a", k=0.02)
        m.capsule(P(0.21, 0.1, 0.025 * z), P(0.215, 0.03, 0.025 * z), 0.014, 0.003, "white")
        sh, el = P(-0.03, 0.05, 0.13 * z), P(0.02, 0.17 + 0.18 * fl, 0.42 * z)
        tip = P(-0.08, 0.14 + 0.5 * fl, 0.8 * z)
        m.capsule(sh, el, 0.03, 0.022, "a")
        m.capsule(el, tip, 0.022, 0.008, "a")
        for a, b, w in ((sh, el, 0.2), (el, tip, 0.17)):
            mid = (a + b) / 2 - V(w * 0.7, 0.05, 0)
            m.ellipsoid(mid, (np.linalg.norm(b - a) * 0.6, 0.014, w), "c", R=basis(b - a, V(0, 1, 0)))
        m.capsule(P(-0.05, -0.2, 0.06 * z), P(-0.1, -0.33, 0.07 * z), 0.022, 0.01, "b")
    m.capsule(P(-0.16, -0.1, 0), P(-0.36, -0.2, 0), 0.035, 0.008, "a")
    m.hd, m.bk = (P(0.07, 0.2, 0), R, 0.155), (P(-0.12, 0.0, 0), R, 0.16)
    return m


def jelly(s):
    m = KModel()
    pu = 0.12 * s.s if not s.dead else -0.3
    c = V(0.16 * max(s.atk, 0) - 0.1 * s.hurt, (0.78 + 0.07 * s.c) * (1 - 0.6 * s.dead), 0)
    m.ellipsoid(c, (0.32 * (1 - pu * 0.6), 0.25 * (1 + pu), 0.32 * (1 - pu * 0.6)), "a")
    m.ellipsoid(c - V(0, 0.12, 0), (0.33 * (1 - pu * 0.8), 0.07, 0.33 * (1 - pu * 0.8)), "c", k=0.03)
    m.sphere(c + V(0.12, 0.09, 0.0), 0.11, "glow", k=0.02)
    for a in range(8):
        t = a * TAU / 8
        d = V(math.cos(t), 0, math.sin(t))
        m.sphere(c + d * 0.31 * (1 - pu * 0.8) - V(0, 0.13, 0), 0.045, "glow")
    eyes(m, c + V(0, -0.02, 0), 0.305, 0.09, 0.034, 1.4)
    for a in range(6):
        t = a * TAU / 6 + 0.3
        u = TAU * s.t + a * 1.1
        d = V(math.cos(t), 0, math.sin(t))
        rc = 0.3 * max(s.atk, 0) * (d[0] > 0)
        p0 = c + d * 0.17 - V(0, 0.14, 0)
        for q in range(3):
            p1 = p0 + V(0.04 * math.sin(u + q) - 0.05 * s.walk + rc * 0.5, -0.17 + rc * 0.3, 0.04 * math.cos(u + q))
            m.capsule(p0, p1, 0.034 - 0.008 * q, 0.028 - 0.008 * q, "b" if q < 2 else "glow", k=0.01)
            p0 = p1
    m.hd, m.bk = (c + V(0, 0.06, 0), np.eye(3), 0.28), (c + V(-0.08, 0.05, 0), np.eye(3), 0.28)
    return m


def mimic(s):
    m = KModel()
    hop = abs(s.s) * 0.14 if s.walk else 0
    x = 0.2 * max(s.atk, 0) - 0.08 * s.hurt
    R = rot(pitch=(0.12 * s.c if s.walk else 0) - 0.12 * s.atk, roll=0.5 * s.dead)
    c = V(x, 0.22 + hop, 0)
    P = lambda *o: c + R @ V(*o)
    op = 0.35 + 0.4 * max(-s.atk, 0) - 0.25 * max(s.atk, 0) + 0.05 * s.s
    if s.dead:
        op = 1.1
    m.box(P(0, 0, 0), (0.26, 0.19, 0.33), "a", R=R, r=0.03)
    m.box(P(0.03, 0.17, 0), (0.22, 0.03, 0.28), "eye", R=R, r=0.01)
    hinge = P(-0.25, 0.19, 0)
    Rl = R @ rot(pitch=op)
    Q = lambda *o: hinge + Rl @ V(*o)
    m.box(Q(0.26, 0.07, 0), (0.27, 0.07, 0.34), "a", R=Rl, r=0.05)
    for z in (-0.24, 0.24):
        m.box(P(0, 0, z), (0.27, 0.2, 0.035), "metal", R=R, r=0.01)
        m.box(Q(0.26, 0.08, z), (0.28, 0.075, 0.035), "metal", R=Rl, r=0.02)
    m.box(P(0.27, 0.07, 0), (0.02, 0.07, 0.06), "gold", R=R, r=0.01)
    for q in range(-3, 4):
        m.capsule(P(0.25, 0.18, 0.085 * q), P(0.245, 0.28, 0.085 * q), 0.028, 0.003, "white")
        m.capsule(Q(0.51, 0.02, 0.085 * q), Q(0.5, -0.08, 0.085 * q), 0.028, 0.003, "white")
    for z in (-1, 1):
        m.sphere(Q(0.2, -0.02, 0.12 * z), 0.05, "glow")
        m.capsule(P(0.12, -0.15, 0.27 * z), V(x + 0.2, 0.03 + hop * 0.5, 0.4 * z), 0.05, 0.035, "b")
        m.capsule(P(-0.15, -0.15, 0.27 * z), V(x - 0.24, 0.03 + hop * 0.5, 0.4 * z), 0.05, 0.035, "b")
    m.capsule(P(0.05, 0.2, 0), P(0.32, 0.24, 0.04), 0.06, 0.05, "c", k=0.02)
    m.capsule(P(0.32, 0.24, 0.04), P(0.46 + 0.2 * max(s.atk, 0), 0.08, 0.06 + 0.05 * s.s), 0.05, 0.03, "c", k=0.02)
    m.hd, m.bk = (Q(0.26, 0.08, 0), Rl, 0.16), (P(-0.1, 0.1, 0), R, 0.27)
    return m


def walker(s):
    """A two-legged gun platform."""
    m = KModel()
    x = 0.08 * max(s.atk, 0) * -1 - 0.06 * s.hurt
    c = V(x, 0.72 + (0.035 * abs(s.s) if s.walk else 0.012 * s.s) - 0.4 * s.dead, 0)
    R = rot(yaw=0.12 * s.s if s.walk else 0, pitch=0.08 - 0.3 * s.dead + 0.1 * max(s.atk, 0))
    P = lambda *o: c + R @ V(*o)
    for z, ph in ((-1, 0), (1, 0.5)):
        u = TAU * (s.t + ph)
        st, lf = (0.18 * math.sin(u), 0.12 * max(0, math.cos(u))) if s.walk else (0.03 * z, 0)
        ft = V(x + st, 0.05 + lf, 0.2 * z)
        kn, an = ik(P(-0.04, -0.1, 0.16 * z), ft + V(-0.02, 0.05, 0), 0.32, 0.36, pole=(-1, 0.2, 0))
        m.capsule(P(-0.04, -0.1, 0.16 * z), kn, 0.06, 0.05, "metal")
        m.sphere(kn, 0.07, "a")
        m.capsule(kn, an, 0.045, 0.04, "b")
        m.box(ft + V(0.04, 0, 0), (0.13, 0.04, 0.08), "a", r=0.02)
        gun = P(0.02, 0.06, 0.32 * z)
        rc = -0.08 * max(s.atk, 0)
        m.box(gun, (0.12, 0.07, 0.06), "a", R=R, r=0.025)
        m.cyl(gun + R @ V(0.1 + rc, 0, 0), gun + R @ V(0.34 + rc, 0, 0), 0.04, "metal")
        m.sphere(gun + R @ V(0.35 + rc, 0, 0), 0.034 + 0.05 * (s.atk > 0.9), "glow")
    m.box(P(0, 0.03, 0), (0.22, 0.17, 0.22), "a", R=R, r=0.08)
    m.box(P(0.05, 0.13, 0), (0.2, 0.08, 0.17), "metal", R=R, r=0.05)
    m.box(P(0.2, 0.05, 0), (0.05, 0.05, 0.15), "glow", R=R, r=0.02)
    m.capsule(P(-0.1, 0.18, 0.12), P(-0.16, 0.42, 0.14), 0.014, 0.008, "metal")
    m.sphere(P(-0.16, 0.42, 0.14), 0.025, "glow")
    m.cyl(P(-0.22, 0.05, 0), P(-0.3, 0.07, 0), 0.1, "b")
    m.hd, m.bk = (P(0.06, 0.16, 0), R, 0.17), (P(-0.12, 0.08, 0), R, 0.2)
    return m


def drake(s):
    m = KModel()
    x = 0.16 * max(s.atk, 0) - 0.08 * s.hurt + 0.05 * min(s.atk, 0)
    c = V(x, 0.42 + (0.03 * abs(s.s) if s.walk else 0.012 * s.s) - 0.22 * s.dead, 0)
    R = rot(pitch=0.32 - 0.25 * s.atk, roll=1.2 * s.dead)
    P = lambda *o: c + R @ V(*o)
    m.ellipsoid(P(0, 0, 0), (0.26, 0.2, 0.19), "a", R=R)
    m.ellipsoid(P(0.08, -0.05, 0), (0.2, 0.16, 0.15), "b", k=0.02, R=R)
    H = c + V(0.34 + 0.1 * max(s.atk, 0), 0.44 - 0.08 * s.atk - 0.25 * s.dead, 0)
    m.capsule(P(0.16, 0.08, 0), H, 0.11, 0.08, "a", k=0.05)
    m.ellipsoid(H, (0.14, 0.11, 0.12), "a", k=0.03)
    jaw = 0.12 * max(s.atk, 0)
    m.capsule(H + V(0.08, 0.0, 0), H + V(0.25, 0.0 + jaw * 0.4, 0), 0.07, 0.05, "a", k=0.02)
    m.capsule(H + V(0.06, -0.06, 0), H + V(0.21, -0.07 - jaw, 0), 0.045, 0.03, "b")
    if s.atk > 0.9:
        m.sphere(H + V(0.34, -0.02, 0), 0.08, "glow")
    for z in (-1, 1):
        m.ellipsoid(H + V(0.09, 0.05, 0.085 * z), (0.03, 0.03, 0.02), "glow")
        m.capsule(H + V(-0.04, 0.07, 0.07 * z), H + V(-0.22, 0.2, 0.12 * z), 0.04, 0.006, "gold")
        fl = 0.35 * s.s + (0.4 * max(-s.atk, 0)) - 0.6 * s.dead
        rt, el = P(-0.05, 0.14, 0.13 * z), P(-0.12, 0.42 + 0.12 * fl, 0.42 * z)
        tip = P(-0.32, 0.38 + 0.4 * fl, 0.76 * z)
        m.capsule(rt, el, 0.035, 0.026, "a")
        m.capsule(el, tip, 0.026, 0.006, "a")
        for a, b, w in ((rt, el, 0.2), (el, tip, 0.17)):
            m.ellipsoid((a + b) / 2 - V(w * 0.75, 0.06, 0), (np.linalg.norm(b - a) * 0.6, 0.014, w), "c", R=basis(b - a, V(0, 1, 0)))
        for fx, ph in ((-0.12, 0 if z < 0 else 0.5), (0.14, 0.5 if z < 0 else 0.0)):
            u = TAU * (s.t + ph)
            st, lf = (0.11 * math.sin(u), 0.08 * max(0, math.cos(u))) if s.walk else (0, 0)
            hip = P(fx, -0.08, 0.13 * z)
            ft = V(x + fx + st, 0.04 + lf, 0.16 * z)
            m.capsule(hip, (hip + ft) / 2 + V(-0.03, 0, 0.02 * z), 0.075, 0.05, "a", k=0.02)
            m.capsule((hip + ft) / 2 + V(-0.03, 0, 0.02 * z), ft, 0.05, 0.04, "a")
            m.ellipsoid(ft + V(0.04, -0.01, 0), (0.075, 0.03, 0.05), "b")
    p = P(-0.2, -0.02, 0)
    for q in range(4):
        n_ = p + V(-0.17, -0.06 + 0.06 * q, 0.07 * math.sin(TAU * s.t + q))
        m.capsule(p, n_, 0.09 - 0.02 * q, 0.07 - 0.02 * q, "a", k=0.02)
        m.capsule(n_ + V(0, 0.05, 0), n_ + V(-0.05, 0.13, 0), 0.025, 0.004, "gold")
        p = n_
    m.sphere(p + V(-0.02, 0.02, 0), 0.05, "glow")
    m.hd, m.bk = (H, np.eye(3), 0.13), (P(-0.04, 0.06, 0), R, 0.2)
    return m


def mantis(s):
    m = KModel()
    x = 0.18 * max(s.atk, 0) - 0.08 * s.hurt
    c = V(x, 0.4 + 0.015 * s.s - 0.25 * s.dead, 0)
    P = lambda *o: c + V(*o)
    m.capsule(P(-0.1, 0, 0), P(-0.5, 0.05, 0), 0.12, 0.05, "a")
    m.ellipsoid(P(-0.32, 0.09, 0), (0.3, 0.05, 0.12), "c", R=rot(pitch=-0.12))
    T = P(0.08, 0.36 - 0.05 * s.atk, 0)
    m.capsule(P(-0.08, 0.02, 0), T, 0.09, 0.08, "a", k=0.03)
    m.ellipsoid(T + V(0.05, 0.13, 0), (0.09, 0.075, 0.13), "a", k=0.02)
    for z in (-1, 1):
        m.sphere(T + V(0.07, 0.17, 0.105 * z), 0.055, "glow")
        m.capsule(T + V(0.05, 0.2, 0.04 * z), T + V(0.2, 0.42 + 0.03 * s.s, 0.12 * z), 0.012, 0.006, "b")
        lift, hit = max(-s.atk, 0), max(s.atk, 0)
        el = T + V(0.2 + 0.12 * hit, 0.02 + 0.2 * lift, 0.15 * z)
        wr = T + V(0.18 + 0.3 * hit, 0.26 + 0.2 * lift - 0.2 * hit, (0.17 - 0.06 * hit) * z)
        bl = T + V(0.44 + 0.34 * hit - 0.1 * lift, 0.1 + 0.3 * lift - 0.36 * hit, (0.15 - 0.08 * hit) * z)
        m.capsule(T + V(0.02, 0.0, 0.08 * z), el, 0.04, 0.036, "a")
        m.capsule(el, wr, 0.042, 0.036, "b")
        m.capsule(wr, bl, 0.045, 0.006, "metal")
        m.capsule(wr + V(0, 0.02, 0), (wr + bl) / 2, 0.028, 0.012, "glow")
        for q, fx in enumerate((0.0, -0.18)):
            u = TAU * (s.t + 0.5 * q + (0.5 if z > 0 else 0))
            st, lf = (0.1 * math.sin(u), 0.08 * max(0, math.cos(u))) if s.walk else (0, 0)
            hip = P(fx, 0, 0.07 * z)
            kn = hip + V(-0.03 + 0.1 * (1 - q), 0.13 + lf, 0.2 * z)
            m.capsule(hip, kn, 0.03, 0.024, "b")
            m.capsule(kn, V(x + fx + 0.12 * (1 - 2 * q) + st, 0.01 + lf, 0.4 * z), 0.024, 0.006, "a")
    m.hd, m.bk = (T + V(0.05, 0.14, 0), np.eye(3), 0.11), (P(-0.2, 0.1, 0), np.eye(3), 0.13)
    return m


# ---------------------------------------------------------------- variant gear, attached to the head / back anchors
def gear(m, kinds, s):
    (hp, hR, hr), (bp, bR, br) = m.hd, m.bk
    H = lambda *o: hp + hR @ (V(*o) * hr)
    B = lambda *o: bp + bR @ (V(*o) * br)
    for g in kinds:
        if g == "horns":
            for z in (-1, 1):
                m.capsule(H(0.1, 0.75, 0.55 * z), H(-0.1, 1.35, 1.0 * z), 0.22 * hr, 0.16 * hr, "gold")
                m.capsule(H(-0.1, 1.35, 1.0 * z), H(0.45, 1.95, 0.95 * z), 0.16 * hr, 0.02, "gold")
        elif g == "unicorn":
            m.capsule(H(0.5, 0.8, 0), H(1.0, 2.0, 0), 0.24 * hr, 0.01, "gold")
        elif g == "crown":
            m.torus(H(0, 0.95, 0), 0.62 * hr, 0.1 * hr, "gold", axis=hR @ Y)
            for a in range(6):
                t = a * TAU / 6
                m.capsule(H(0.62 * math.cos(t), 0.95, 0.62 * math.sin(t)), H(0.72 * math.cos(t), 1.5, 0.72 * math.sin(t)), 0.13 * hr, 0.01, "gold")
            m.sphere(H(0.66, 1.05, 0), 0.15 * hr, "glow")
        elif g == "halo":
            m.torus(H(-0.1, 1.75, 0), 0.8 * hr, 0.09 * hr, "glow", axis=hR @ V(-0.25, 1, 0))
        elif g == "spikes":
            for a, z in ((-0.5, 0), (0.1, 0), (-0.9, 0), (-0.3, 0.55), (-0.3, -0.55), (0.2, 0.6), (0.2, -0.6)):
                d = unit(V(a, 1.1, z))
                m.capsule(bp + bR @ (d * br * 0.8), bp + bR @ (d * br * 1.65), 0.2 * br, 0.004, "gold")
        elif g == "crystals":
            for a, z, h in ((-0.5, 0.1, 1.9), (0.1, -0.35, 1.6), (-0.8, 0.5, 1.5), (-0.4, -0.65, 1.55), (0.1, 0.5, 1.45)):
                d = unit(V(a, 1.1, z))
                m.cyl(bp + bR @ (d * br * 0.7), bp + bR @ (d * br * h), 0.2 * br, "glow", r2=0.004)
        elif g == "armor":
            m.ellipsoid(B(-0.05, 0.25, 0), (br * 1.02, br * 0.92, br * 1.06), "metal", R=bR)
            m.torus(B(-0.05, 0.25, 0), br * 0.98, 0.1 * br, "gold", axis=bR @ V(1, 0.15, 0))
        elif g == "helm":
            m.ellipsoid(H(-0.12, 0.3, 0), (hr * 1.08, hr * 0.95, hr * 1.1), "metal", R=hR)
            m.capsule(H(0.7, 0.85, 0), H(-0.9, 0.95, 0), 0.14 * hr, 0.1 * hr, "gold")
        elif g == "wings":
            for z in (-1, 1):
                fl = 0.25 * s.s
                for q in range(3):
                    r0 = B(-0.3, 0.5, 0.4 * z)
                    tip = B(-1.3 - 0.1 * q, 1.7 - 0.75 * q + fl, (1.7 - 0.15 * q) * z)
                    m.ellipsoid((r0 + tip) / 2, (np.linalg.norm(tip - r0) / 2, 0.016, 0.26 * br), "glow" if q == 0 else "c", R=basis(tip - r0, V(0.3, 1, 0)))
        elif g == "leaves":
            for a in range(7):
                t = a * TAU / 7
                d = V(math.cos(t), 0.75, math.sin(t))
                m.ellipsoid(bp + bR @ (d * br * 0.95), (0.5 * br, 0.035, 0.24 * br), "c", R=basis(d))
        elif g == "flower":
            for a in range(6):
                t = a * TAU / 6
                m.ellipsoid(H(0.42 * math.cos(t), 1.12, 0.42 * math.sin(t)), (0.36 * hr, 0.1 * hr, 0.3 * hr), "c", R=hR)
            m.sphere(H(0, 1.2, 0), 0.25 * hr, "gold")
        elif g == "rings":
            m.torus(bp, br * 1.75, 0.05 * br, "gold", axis=V(0.3, 1, 0.2))
            m.torus(bp, br * 2.0, 0.035 * br, "glow", axis=V(-0.35, 1, 0.1))
        elif g == "tank":
            m.cyl(B(-0.75, 0.1, 0.4), B(-0.75, 1.2, 0.4), 0.3 * br, "metal")
            m.cyl(B(-0.75, 0.1, -0.4), B(-0.75, 1.2, -0.4), 0.3 * br, "metal")
            m.sphere(B(-0.75, 1.25, 0.4), 0.2 * br, "glow")
            m.sphere(B(-0.75, 1.25, -0.4), 0.2 * br, "glow")
    return m


# ---------------------------------------------------------------- bosses
def warden(s):
    """Warden MK-IX: a walking siege engine."""
    m = KModel()
    x = 0.1 * max(s.atk, 0) - 0.06 * s.hurt
    y = 0.05 * abs(s.s) if s.walk else 0.02 * s.s
    c = V(x, 1.05 + y - 0.55 * s.dead, 0)
    R = rot(yaw=0.1 * s.s if s.walk else 0, pitch=-0.15 * s.atk - 0.35 * s.dead)
    P = lambda *o: c + R @ V(*o)
    for z, ph in ((-1, 0), (1, 0.5)):
        u = TAU * (s.t + ph)
        st, lf = (0.24 * math.sin(u), 0.16 * max(0, math.cos(u))) if s.walk else (0.05 * z, 0)
        ft = V(x + st, 0.1 + lf, 0.42 * z)
        kn, an = ik(P(0, -0.25, 0.32 * z), ft + V(0, 0.08, 0), 0.52, 0.52, pole=(-1, 0.1, 0))
        m.capsule(P(0, -0.25, 0.32 * z), kn, 0.13, 0.11, "metal")
        m.sphere(kn, 0.15, "a")
        m.capsule(kn, an, 0.11, 0.09, "b")
        m.box(ft, (0.26, 0.09, 0.19), "a", r=0.04)
        for q in (-1, 1):
            m.box(ft + V(0.28, -0.02, 0.09 * q), (0.09, 0.06, 0.06), "metal", r=0.03)
    m.box(P(0, -0.22, 0), (0.24, 0.14, 0.34), "b", R=R, r=0.06)
    m.box(P(0, 0.12, 0), (0.36, 0.3, 0.48), "a", R=R, r=0.12)
    m.box(P(0.02, 0.36, 0), (0.33, 0.1, 0.4), "metal", R=R, r=0.06)
    m.cyl(P(0.28, 0.12, 0), P(0.4, 0.12, 0), 0.2, "metal")
    m.sphere(P(0.34, 0.12, 0), 0.155, "glow")
    m.torus(P(0.4, 0.12, 0), 0.19, 0.03, "gold", axis=R @ V(1, 0, 0))
    m.box(P(0.16, 0.5, 0), (0.17, 0.12, 0.17), "a", R=R, r=0.05)
    m.box(P(0.31, 0.51, 0), (0.04, 0.035, 0.13), "glow", R=R, r=0.015)
    m.capsule(P(0.1, 0.62, 0.1), P(0.0, 0.9, 0.12), 0.025, 0.01, "metal")
    m.sphere(P(0.0, 0.9, 0.12), 0.035, "glow")
    lift, hit = max(-s.atk, 0), max(s.atk, 0)
    for z in (-1, 1):                                    # left: cannon, right: crusher fist
        sh = P(0, 0.28, 0.66 * z)
        m.box(sh, (0.26, 0.23, 0.18), "a", R=R @ rot(roll=0.15 * z), r=0.09)
        m.torus(sh, 0.2, 0.035, "gold", axis=R @ V(0, 0, 1))
        sw = 0.14 * s.s * z if s.walk else 0
        if z > 0:
            el = P(0.05 + sw + 0.15 * hit, -0.1 + 0.55 * lift, 0.8)
            hn = P(0.25 + sw * 1.5 + 0.5 * hit - 0.1 * lift, -0.35 + 1.05 * lift - 0.1 * hit, 0.74 - 0.2 * hit)
            m.capsule(sh, el, 0.12, 0.11, "metal")
            m.capsule(el, hn, 0.14, 0.16, "b")
            m.box(hn, (0.2, 0.19, 0.19), "a", R=R, r=0.06)
            for q in (-1, 0, 1):
                m.box(hn + R @ V(0.2, 0.0, 0.12 * q), (0.09, 0.14, 0.05), "metal", R=R, r=0.025)
            m.sphere(hn + R @ V(0, 0.18, 0), 0.06, "glow")
        else:
            el = P(0.02 + sw, -0.02, -0.82)
            tip = P(0.62, 0.0 + 0.1 * lift, -0.8)
            m.capsule(sh, el, 0.12, 0.13, "metal")
            m.cyl(el - (tip - el) * 0.3, tip, 0.15, "b", r2=0.12)
            m.cyl(tip - (tip - el) * 0.25, tip + (tip - el) * 0.08, 0.15, "metal")
            m.cyl(tip, tip + (tip - el) * 0.1, 0.095, "glow")
            for f in (0.15, 0.45):
                m.torus(el + (tip - el) * f, 0.15, 0.03, "gold", axis=tip - el)
    for z in (-1, 1):
        m.cyl(P(-0.3, 0.3, 0.24 * z), P(-0.38, 0.75, 0.28 * z), 0.075, "b", r2=0.09)
        m.sphere(P(-0.38, 0.76, 0.28 * z), 0.06, "glow")
    return m


def nhalzur(s):
    """Nhal'Zur, the Hollow Star: an eye inside a broken ring gate."""
    m = KModel()
    c = V(0.1 * max(s.atk, 0) - 0.08 * s.hurt, (1.35 + 0.07 * s.s) * (1 - 0.45 * s.dead), 0)
    op = 0.2 + 0.25 * max(-s.atk, 0) + 0.1 * max(s.atk, 0)
    m.sphere(c, 0.42, "a")
    m.sphere(c + V(0.1, 0, 0), 0.36, "white")
    m.sphere(c + V(0.27, 0, 0), 0.215, "glow")
    m.ellipsoid(c + V(0.46, 0, 0), (0.045, 0.15, 0.05), "eye")
    for a in range(8):
        t = a * TAU / 8
        d = V(-0.15, math.sin(t), math.cos(t))
        m.capsule(c + d * 0.36, c + d * (0.6 + op * 0.3) + V(0.16, 0, 0), 0.11, 0.01, "b", k=0.04)
    a0 = s.t * TAU / 12
    for q in range(10):                                  # the broken gate ring
        t = q * TAU / 12 + a0 + 0.5
        d = V(0, math.sin(t), math.cos(t))
        m.box(c + d * (0.95 + 0.04 * math.sin(q * 2 + TAU * s.t)) - V(0.1, 0, 0), (0.09, 0.22, 0.09), "metal", R=basis(V(1, 0, 0), np.cross(V(1, 0, 0), d)), r=0.02)
        m.box(c + d * (0.93 + 0.04 * math.sin(q * 2 + TAU * s.t)) - V(0.02, 0, 0), (0.05, 0.13, 0.03), "glow", R=basis(V(1, 0, 0), np.cross(V(1, 0, 0), d)), r=0.01)
    for z in (-1, 1):                                    # great crystal wings
        for q in range(4):
            r0 = c + V(-0.2, 0.15 - 0.15 * q, 0.4 * z)
            tip = r0 + V(-0.25, 0.75 - 0.42 * q + 0.08 * s.s, (0.75 - 0.06 * q) * z)
            m.capsule(r0, tip, 0.085, 0.012, "a", k=0.02)
            m.sphere(tip, 0.05, "glow")
    for a in range(9):
        t = a * TAU / 9
        u = TAU * s.t + a * 1.3
        rc = max(s.atk, 0) * 0.35 * (math.cos(t) > 0)
        d = V(math.cos(t), 0, math.sin(t))
        p0 = c + d * 0.22 - V(0.05, 0.3, 0)
        p1 = c + d * (0.42 + rc) - V(0.05, 0.68 - rc * 0.5, 0) + V(0.05 * math.sin(u), 0, 0.05 * math.cos(u))
        p2 = c + d * (0.36 + 0.1 * math.sin(u) + rc * 1.9) - V(0.05, 1.04 - 0.06 * math.cos(u) - rc, 0)
        m.capsule(p0, p1, 0.12, 0.08, "a", k=0.06)
        m.capsule(p1, p2, 0.08, 0.018, "b", k=0.03)
        m.sphere(p2, 0.032, "glow")
    return m


# ---------------------------------------------------------------- humanoids on the chibi rig
HUMANOID = {
    "raider": dict(style="dual", outfit="tunic", c1=(50, (0.3, 0.72), 0.12), c2=(25, (0.25, 0.5), 0.09), glow=30, hat="goggles", mask="c2", weapon="daggers", strap="leather",
                   pads="small", back="pack", skirt="c1", skinhue=130),
    "trooper": dict(style="slash", outfit="plate", c1=(230, (0.3, 0.7), 0.06), c2=(240, (0.22, 0.5), 0.03), glow=140, hat="fullhelm", weapon="wrench", pads="plate", core=True,
                    back="boiler", boot="metal", glove="metal", mlight=(0.3, 0.86)),
    "voidacolyte": dict(style="staff", outfit="robe", c1=(300, (0.16, 0.46), 0.1), c2=(350, (0.3, 0.64), 0.17), glow=340, hat="reaper", mask="c1", sleeve="c1", weapon="voidstaff",
                        pads="mantle", metal=310, mlight=(0.25, 0.8), skinhue=290),
    "sporeacolyte": dict(style="staff", outfit="robe", c1=(125, (0.22, 0.56), 0.1), c2=(90, (0.35, 0.75), 0.12), glow=125, hat="witch", mask="c2", sleeve="c1", weapon="staff", pads="mantle", skinhue=140),
    "dunechief": dict(style="hammer", outfit="tunic", c1=(25, (0.3, 0.68), 0.16), c2=(60, (0.3, 0.6), 0.08), glow=60, hat="crownhelm", mask="c2", weapon="hammer", pads="grand", back="ragged", core=True,
                      skirt="c1", metal=60, mlight=(0.3, 0.88), skinhue=120),
    "frostknight": dict(style="slash", outfit="plate", c1=(245, (0.3, 0.76), 0.12), c2=(255, (0.24, 0.5), 0.06), glow=205, metal=230, mlight=(0.36, 0.97), hat="fullhelm", pads="grand", weapon="starblade", off="kite",
                        back="ragged", tabard="c1", boot="metal", glove="metal"),
    "pyromancer": dict(style="staff", outfit="robe", c1=(28, (0.22, 0.58), 0.15), c2=(60, (0.36, 0.82), 0.16), glow=50, metal=30, mlight=(0.2, 0.66), hat="hornhat", mask="c1", sleeve="c1", weapon="voidstaff", pads="mantle",
                       core=True, back="cape", cape="c2", skinhue=20),
    "starknight": dict(style="slash", outfit="plate", c1=(310, (0.28, 0.72), 0.16), c2=(280, (0.18, 0.42), 0.09), glow=180, metal=285, mlight=(0.24, 0.84), hat="fullhelm", pads="grand", weapon="starblade", off="tower",
                       back="longcape", tabard="c1", boot="metal", glove="metal", core=True),
}
NPCS = {
    "oracle": dict(style="staff", outfit="robe", c1=(200, (0.4, 0.95), 0.06), c2=(290, (0.25, 0.6), 0.14), glow=190, hat="halocrown", sleeve="c1", weapon="singularity", pads="mantle",
                   back="longcape", core=True, bare=True, fhair="long", sex="f", hair=(255, (0.42, 0.96), 0.02)),
    "smith": dict(style="hammer", outfit="tunic", c1=(40, (0.28, 0.62), 0.1), c2=(20, (0.25, 0.5), 0.05), glow=50, hat="goggles", weapon="hammer", strap="leather", sex="m",
                  hair=(30, (0.27, 0.66), 0.14)),
    "armorer": dict(style="none", outfit="plate", c1=(150, (0.28, 0.62), 0.1), c2=(140, (0.25, 0.5), 0.05), glow=150, hat=None, pads="plate", tabard="c1", sex="f", fhair="tail",
                    hair=(85, (0.42, 0.9), 0.12)),
    "alchemist": dict(style="none", outfit="robe", c1=(330, (0.35, 0.8), 0.13), c2=(330, (0.7, 0.97), 0.03), glow=330, hat="cap", off="relic", sex="f", fhair="twin", bare=True,
                      hair=(165, (0.36, 0.86), 0.12)),
    "operator": dict(style="none", outfit="coat", c1=(245, (0.4, 0.92), 0.05), c2=(200, (0.3, 0.75), 0.12), glow=200, hat="visor", trim="c2", skirt="c2", sex="f", fhair="bob", bare=True,
                     hair=(245, (0.3, 0.78), 0.14)),
    "captain": dict(style="slash", outfit="plate", c1=(20, (0.26, 0.62), 0.15), c2=(20, (0.2, 0.45), 0.06), glow=205, hat=None, pads="grand", back="longcape", tabard="c1", weapon="runesword",
                    sex="m", hair=(255, (0.35, 0.86), 0.02)),
    "scholar": dict(style="none", outfit="robe", c1=(60, (0.35, 0.78), 0.08), c2=(200, (0.3, 0.7), 0.1), glow=190, hat="hornhat", off="tome", sleeve="c1", sex="m", bare=True,
                    hair=(60, (0.5, 0.95), 0.03)),
    "ranger": dict(style="bow", outfit="tunic", c1=(130, (0.26, 0.6), 0.09), c2=(60, (0.3, 0.6), 0.05), glow=130, hat="hood", weapon="bow", back="quiver", strap="leather", sex="f", fhair="long",
                   hair=(22, (0.27, 0.68), 0.18)),
    "nomad": dict(style="none", outfit="robe", c1=(75, (0.4, 0.88), 0.08), c2=(30, (0.3, 0.65), 0.14), glow=60, hat="bandana", mask="c1", pads="mantle", sex="m", hair=(50, (0.2, 0.5), 0.06)),
    "robot": dict(style="none", outfit="exo", c1=(200, (0.35, 0.82), 0.09), c2=(240, (0.25, 0.5), 0.03), glow=190, hat="fullhelm", pads="exo", core=True, boot="metal", glove="metal", arm="metal",
                  top="metal", leg="metal", sex="m"),
}

MATS2 = {
    "a": Material("a", gain=1.0, bias=0.05, spec=0.3, shine=14),
    "b": Material("b", gain=1.0, bias=0.05, spec=0.12),
    "c": Material("c", gain=1.0, bias=0.06, spec=0.12),
    "wing": Material("glow", gain=0.7, bias=0.3),
    **{k: chibi.MATS[k] for k in ("metal", "gold", "glow", "eye", "white", "scarf")},
}

DK, LT = (0.2, 0.52), (0.46, 0.95)
def turret(s, big=False):
    """The Tinker's deployable gun: tripod, armoured dome, one or two barrels along +x."""
    m = KModel()
    bob, rc = 0.01 * s.s, -0.1 * max(s.atk, 0)
    for i in range(3):
        a = TAU * (i / 3 + 1 / 6)
        ft = V(0.3 * math.cos(a), 0.04, 0.3 * math.sin(a))
        m.capsule(V(0, 0.3, 0), ft, 0.05, 0.035, "metal")
        m.box(ft, (0.08, 0.03, 0.08), "a", r=0.02)
    m.cyl((0, 0.24, 0), (0, 0.36, 0), 0.13, "b")
    y = 0.5 + bob - 0.12 * s.dead
    m.ellipsoid((0, y, 0), (0.24, 0.19, 0.22), "a")
    m.torus((0, y - 0.06, 0), 0.23, 0.035, "gold")
    m.box((0.19, y + 0.03, 0), (0.06, 0.05, 0.12), "glow", r=0.02)
    for z in ((-0.15, 0.15) if big else (0,)):
        m.box((0.08 + rc, y + 0.17, z), (0.16, 0.07, 0.08), "a", r=0.03)
        m.cyl((0.2 + rc, y + 0.17, z), (0.52 + rc, y + 0.19, z), 0.065 if big else 0.05, "metal")
        m.torus((0.5 + rc, y + 0.19, z), 0.065, 0.02, "gold", axis=(1, 0, 0))
        m.sphere((0.54 + rc, y + 0.19, z), 0.03 + 0.06 * (s.atk > 0.9), "glow")
    m.capsule((-0.12, y + 0.12, 0.1), (-0.18, y + 0.42, 0.12), 0.014, 0.008, "metal")
    m.sphere((-0.18, y + 0.42, 0.12), 0.03, "glow")
    m.hd, m.bk = (V(0, y + 0.2, 0), np.eye(3), 0.17), (V(-0.2, y, 0), np.eye(3), 0.2)
    return m


def siegeturret(s):
    return turret(s, True)


NC = (20, (0.3, 0.7), 0.1)


def sp(fn, a, b, c=NC, glow=200, k=1.0, gear=(), **x):
    """One species: sculpt, ramps a/b/c as (hue, light range, chroma), glow hue, scale, variant gear, metal overrides."""
    return dict(fn=fn, a=a, b=b, c=c, glow=glow, k=k, gear=gear, x=x)


SPECIES = {
    # ---- player-built machines (not monsters)
    "turret": sp(turret, (40, (0.3, 0.8), 0.12), (260, DK, 0.03), glow=200),
    "siegeturret": sp(siegeturret, (22, (0.28, 0.74), 0.14), (260, DK, 0.03), glow=60, k=1.35),
    # ---- Glimmer Meadows
    "glimmop": sp(glimmop, (160, (0.36, 0.92), 0.13), (160, (0.3, 0.7), 0.1), glow=330),
    "honeymop": sp(glimmop, (80, (0.44, 0.94), 0.15), (60, (0.3, 0.7), 0.1), glow=40, k=1.15, gear=("crown",)),
    "moonhare": sp(moonhare, (290, LT, 0.06), (290, (0.3, 0.7), 0.1), (0, (0.45, 0.82), 0.12), 210),
    "buzzbit": sp(buzzbit, (75, (0.34, 0.84), 0.14), (260, DK, 0.04), glow=100),
    "sporeling": sp(sporeling, (15, (0.32, 0.74), 0.17), (80, (0.5, 0.95), 0.05), (350, (0.4, 0.8), 0.08), 180),
    "puffcap": sp(sporeling, (265, (0.36, 0.82), 0.12), (80, (0.5, 0.95), 0.04), (285, (0.4, 0.8), 0.08), 95, 1.3, ("flower",)),
    "dewtoad": sp(toad, (150, (0.32, 0.76), 0.13), (100, (0.5, 0.92), 0.08), (355, (0.4, 0.75), 0.15), 205, 0.9),
    "petalwing": sp(bat, (340, (0.42, 0.88), 0.11), (60, (0.55, 0.96), 0.04), (350, (0.5, 0.86), 0.15), 90, 0.85, ("flower",)),
    # ---- Rustwood
    "rustwolf": sp(rustwolf, (45, (0.26, 0.68), 0.1), (30, DK, 0.09), glow=25, mlight=(0.25, 0.8)),
    "mossgolem": sp(mossgolem, (110, (0.3, 0.74), 0.03), (70, (0.25, 0.55), 0.05), (130, (0.28, 0.68), 0.13), 165),
    "thornling": sp(thornling, (140, (0.26, 0.68), 0.14), (100, (0.3, 0.6), 0.1), (350, (0.3, 0.72), 0.18), 90),
    "gloombat": sp(bat, (290, (0.22, 0.56), 0.07), (30, (0.3, 0.6), 0.06), (330, (0.24, 0.56), 0.12), 60),
    "cogbeetle": sp(buzzbit, (40, (0.28, 0.72), 0.12), (30, DK, 0.05), glow=55, k=1.3, gear=("armor", "horns"), metal=60, mlight=(0.28, 0.82)),
    "hollowhare": sp(moonhare, (280, (0.2, 0.56), 0.06), (290, (0.3, 0.7), 0.1), (10, (0.3, 0.66), 0.16), 25, 1.2, ("horns", "spikes")),
    "timbermimic": sp(mimic, (55, (0.26, 0.64), 0.09), (40, DK, 0.07), (355, (0.36, 0.7), 0.16), 85),
    "bramble": sp(bramble, (95, (0.26, 0.66), 0.04), (55, (0.22, 0.54), 0.08), (135, (0.26, 0.66), 0.14), 110, 1.75),
    # ---- Luminous Mire
    "mirejelly": sp(jelly, (185, (0.36, 0.86), 0.12), (200, (0.3, 0.66), 0.1), (165, (0.45, 0.88), 0.12), 150),
    "bogtoad": sp(toad, (110, (0.24, 0.6), 0.09), (75, (0.4, 0.78), 0.07), (10, (0.36, 0.68), 0.15), 125, 1.25, ("spikes",)),
    "venomcap": sp(sporeling, (125, (0.28, 0.72), 0.16), (100, (0.36, 0.76), 0.06), (300, (0.3, 0.6), 0.12), 320, 1.15, ("spikes",)),
    "leechworm": sp(worm, (345, (0.26, 0.6), 0.11), (330, (0.2, 0.48), 0.09), (10, (0.36, 0.72), 0.16), 150, 0.85),
    "gulper": sp(thornling, (175, (0.24, 0.6), 0.1), (160, (0.3, 0.6), 0.1), (285, (0.28, 0.66), 0.16), 140, 1.35, ("leaves",)),
    "fenwisp": sp(wisp, (155, (0.42, 0.92), 0.15), (170, (0.26, 0.58), 0.06), glow=140),
    "mirestalker": sp(rustwolf, (170, (0.24, 0.6), 0.07), (140, DK, 0.09), glow=130, k=1.1, gear=("spikes",), metal=150, mlight=(0.24, 0.66)),
    "mothergulp": sp(toad, (300, (0.24, 0.62), 0.12), (90, (0.42, 0.84), 0.09), (10, (0.38, 0.72), 0.17), 125, 2.5, ("crown", "spikes")),
    # ---- Chrome Dunes
    "scorpion": sp(scorpion, (60, (0.32, 0.8), 0.12), (270, DK, 0.04), glow=200),
    "sandworm": sp(worm, (70, (0.36, 0.82), 0.09), (50, (0.3, 0.66), 0.1), (20, (0.36, 0.72), 0.15), 65, 1.25),
    "wisp": sp(wisp, (70, LT, 0.13), (50, (0.3, 0.7), 0.06), glow=85),
    "sunmantis": sp(mantis, (95, (0.36, 0.84), 0.14), (70, (0.3, 0.64), 0.12), (50, (0.4, 0.84), 0.14), 60, 1.1),
    "saltgolem": sp(plaingolem, (75, (0.42, 0.93), 0.04), (40, (0.3, 0.62), 0.07), (70, (0.5, 0.9), 0.06), 55, 1.05, ("spikes",)),
    "vulturebot": sp(bat, (35, (0.28, 0.66), 0.09), (250, (0.3, 0.7), 0.03), (55, (0.32, 0.76), 0.1), 200, 1.15, ("helm",)),
    "miragejelly": sp(jelly, (40, (0.44, 0.9), 0.12), (20, (0.36, 0.72), 0.12), (75, (0.5, 0.94), 0.12), 350, 1.1, ("rings",)),
    "sandmaw": sp(worm, (45, (0.26, 0.7), 0.11), (30, DK, 0.09), (15, (0.36, 0.72), 0.18), 75, 2.7, ("spikes",)),
    # ---- The Underhull
    "drone": sp(drone, (25, (0.3, 0.68), 0.17), (260, DK, 0.03), glow=20),
    "crawler": sp(crawler, (300, (0.24, 0.6), 0.1), (280, (0.18, 0.44), 0.05), glow=135, mlight=(0.24, 0.78)),
    "gunwalker": sp(walker, (140, (0.26, 0.62), 0.07), (260, DK, 0.03), glow=95),
    "cratemimic": sp(mimic, (245, (0.28, 0.72), 0.05), (260, DK, 0.03), (150, (0.4, 0.8), 0.15), 25, 1.1, ("tank",)),
    "coolantmop": sp(glimmop, (195, (0.38, 0.95), 0.13), (200, (0.3, 0.7), 0.1), glow=60, k=1.2, gear=("tank",)),
    "cableworm": sp(worm, (265, (0.2, 0.52), 0.03), (50, (0.32, 0.74), 0.15), (30, (0.4, 0.76), 0.16), 200, 0.95, ("helm",)),
    "sparkwisp": sp(wisp, (230, (0.42, 0.95), 0.13), (255, (0.26, 0.6), 0.03), glow=100, k=1.05, gear=("rings",)),
    "weldbug": sp(buzzbit, (95, (0.36, 0.84), 0.15), (260, DK, 0.03), glow=200, k=1.2, gear=("tank", "helm")),
    "warden": sp(warden, (255, (0.26, 0.68), 0.09), (260, DK, 0.03), glow=25),
    # ---- Frostglass Reach
    "froststalker": sp(froststalker, (240, LT, 0.06), (255, (0.26, 0.66), 0.11), glow=210),
    "crystalgolem": sp(crystalgolem, (250, (0.32, 0.8), 0.05), (265, (0.24, 0.56), 0.07), glow=200),
    "icewraith": sp(icewraith, (265, (0.28, 0.74), 0.1), (220, (0.5, 0.9), 0.08), glow=200),
    "glacierhare": sp(moonhare, (225, (0.55, 0.98), 0.04), (240, (0.3, 0.7), 0.1), (250, (0.45, 0.82), 0.1), 200, 1.3, ("crystals",)),
    "frostdrake": sp(drake, (235, (0.36, 0.86), 0.1), (220, (0.6, 0.97), 0.04), (255, (0.34, 0.76), 0.12), 205, 1.1),
    "icebat": sp(bat, (240, (0.4, 0.88), 0.07), (220, (0.6, 0.96), 0.03), (215, (0.44, 0.88), 0.1), 340, 1.05, ("crystals",)),
    "rimejelly": sp(jelly, (225, LT, 0.07), (240, (0.36, 0.76), 0.1), (205, (0.6, 0.96), 0.08), 300, 1.2, ("crystals",)),
    "aurorawyrm": sp(drake, (190, (0.32, 0.84), 0.12), (300, (0.5, 0.92), 0.08), (165, (0.4, 0.86), 0.14), 320, 2.3, ("crystals", "crown")),
    # ---- Ember Foundry
    "magmop": sp(glimmop, (35, (0.32, 0.86), 0.19), (20, (0.3, 0.7), 0.1), glow=80, k=1.25, gear=("spikes",)),
    "cinderhound": sp(rustwolf, (20, (0.18, 0.48), 0.06), (35, (0.36, 0.78), 0.19), glow=55, k=1.15, gear=("horns",), metal=20, mlight=(0.2, 0.6)),
    "emberdrake": sp(drake, (22, (0.26, 0.68), 0.17), (60, (0.44, 0.86), 0.12), (35, (0.32, 0.76), 0.19), 65, 1.15, ("horns",)),
    "slaggolem": sp(plaingolem, (25, (0.18, 0.48), 0.03), (30, DK, 0.05), glow=48, k=1.15, gear=("crystals", "helm")),
    "forgewalker": sp(walker, (28, (0.28, 0.66), 0.15), (30, DK, 0.03), glow=60, k=1.25, gear=("tank",)),
    "ashwraith": sp(icewraith, (30, (0.18, 0.48), 0.03), (40, (0.4, 0.8), 0.17), glow=48, k=1.1, gear=("horns",)),
    "firemantis": sp(mantis, (28, (0.28, 0.7), 0.18), (20, DK, 0.08), (50, (0.4, 0.84), 0.17), 70, 1.25, ("spikes",)),
    "vulkar": sp(plaingolem, (20, (0.17, 0.46), 0.05), (40, (0.34, 0.8), 0.18), (30, (0.3, 0.7), 0.18), 52, 1.95, ("crown", "crystals")),
    # ---- Shattered Orbit
    "starspawn": sp(starspawn, (315, (0.24, 0.64), 0.14), (345, (0.3, 0.7), 0.15), glow=180),
    "nebulajelly": sp(jelly, (300, (0.32, 0.82), 0.16), (270, (0.28, 0.64), 0.14), (335, (0.44, 0.86), 0.15), 190, 1.3, ("halo",)),
    "prismite": sp(crystalgolem, (320, (0.34, 0.84), 0.08), (290, (0.24, 0.58), 0.1), glow=170, k=1.1, gear=("halo",)),
    "starwing": sp(bat, (270, (0.24, 0.64), 0.12), (190, (0.5, 0.92), 0.08), (300, (0.34, 0.8), 0.16), 90, 1.25, ("halo",)),
    "sentinel": sp(drone, (85, (0.4, 0.88), 0.13), (280, DK, 0.05), glow=190, k=1.3, gear=("wings",), metal=285, mlight=(0.3, 0.92)),
    "voidworm": sp(worm, (280, (0.2, 0.54), 0.12), (310, (0.26, 0.6), 0.14), (340, (0.36, 0.72), 0.16), 185, 1.3, ("crystals",)),
    "lunarmantis": sp(mantis, (250, (0.38, 0.9), 0.06), (280, (0.3, 0.66), 0.12), (210, (0.45, 0.9), 0.1), 320, 1.3, ("halo",)),
    "comethare": sp(moonhare, (260, (0.26, 0.7), 0.13), (290, (0.3, 0.7), 0.1), (190, (0.5, 0.9), 0.1), 90, 1.4, ("wings",)),
    # ---- Core Sanctum
    "voidwraith": sp(icewraith, (300, (0.14, 0.44), 0.12), (340, (0.34, 0.7), 0.17), glow=335, k=1.2, gear=("crown",)),
    "eclipsehound": sp(froststalker, (290, (0.14, 0.42), 0.09), (20, (0.3, 0.66), 0.18), glow=20, k=1.3, gear=("horns", "spikes"), metal=300, mlight=(0.18, 0.6)),
    "abyssdrake": sp(drake, (285, (0.16, 0.48), 0.12), (330, (0.3, 0.66), 0.15), (310, (0.24, 0.62), 0.18), 330, 1.4, ("crystals", "horns")),
    "watcher": sp(starspawn, (270, (0.18, 0.5), 0.12), (190, (0.3, 0.7), 0.11), glow=95, k=1.4, gear=("rings", "horns")),
    "doomwalker": sp(walker, (300, (0.2, 0.52), 0.1), (280, (0.14, 0.36), 0.05), glow=340, k=1.5, gear=("horns", "tank"), metal=300, mlight=(0.22, 0.7)),
    "nhalzur": sp(nhalzur, (295, (0.18, 0.56), 0.13), (335, (0.26, 0.64), 0.17), glow=185, metal=80, mlight=(0.3, 0.9)),
}


def make_model(name, st):
    d = SPECIES[name]
    m = d["fn"](st)
    if d["gear"]:
        gear(m, d["gear"], st)
    return scaled(m, d["k"]) if d["k"] != 1.0 else m


def cell_for(name):
    """Smallest cell that holds every frame in every direction, from the primitives' bounds."""
    rad = top = 0.0
    low = 0.0
    for a, c in ANIMS.items():
        for i in range(c):
            _, _, _, _, _, _, bc, br = pack(make_model(name, St(a, i, c)))
            rad = max(rad, float((np.hypot(bc[:, 0], bc[:, 2]) + br).max()))
            top = max(top, float((bc[:, 1] + br).max()))
            low = min(low, float((bc[:, 1] - br).min()))
    foot = int(rad * PPU * 0.5 - low * 39) + 4
    w = int(rad * PPU * 2) + 6
    h = foot + int(top * 39.2 + rad * PPU * 0.5) + 4
    return (w + w % 2, h + h % 2), foot


def pal_species(d):
    a, b, c, glow, x = (d[q] for q in ("a", "b", "c", "glow", "x"))
    g = lambda q, n: dict(hue=q[0], n=n, light=q[1], chroma=q[2], shift_dark=28)
    return Palette.generated({
        "a": g(a, 7), "b": g(b, 6), "c": g(c, 6), "eye": dict(hue=280, n=2, light=(0.16, 0.26), chroma=0.05),
        "white": dict(hue=250, n=4, light=(0.62, 0.98), chroma=0.02),
        "metal": dict(hue=x.get("metal", 245), n=6, light=x.get("mlight", (0.3, 0.95)), chroma=0.03 if "metal" not in x else 0.09),
        "gold": dict(hue=80, n=5, light=(0.42, 0.93), chroma=0.125, shift_dark=30),
        "glow": dict(hue=glow, n=4, light=(0.55, 0.96), chroma=0.17, shift_dark=10, shift_light=0), **({"scarf": chibi.SCARF} if x.get("scarf") else {})})


# Skin, from pale to very dark. The first one is what the palette of every body starts from.
TONES = [dict(hue=50, light=(0.52, 0.93), chroma=0.075), dict(hue=52, light=(0.47, 0.87), chroma=0.088), dict(hue=54, light=(0.4, 0.78), chroma=0.095), dict(hue=50, light=(0.32, 0.67), chroma=0.09), dict(hue=46, light=(0.24, 0.55), chroma=0.075)]
PALE = {"ghostlady", "ghostlord", "gravekeeper", "robot", "operator", "oracle", "sleeper", "kzero", "hollow", "vesper", "vesper2", "qc_ilse"}
tone_ramp = lambda t: Palette.generated({"x": dict(TONES[t], n=6, shift_dark=30)}).ramps["x"]  # noqa: E731


def npc(name):
    """Somebody who lives here. Whose skin has got which colour is settled by the name, so that it never changes."""
    L = NPCS[name]
    if "tone" in L or "skinhue" in L or name in PALE:
        return L
    return {**L, "tone": [0, 3, 1, 0, 2, 4, 1, 2, 0, 3, 1][sum(ord(c) * (i + 1) for i, c in enumerate(name)) % 11]}


def pal_look(L):
    if "hair" not in L and "skinhue" not in L and "tone" not in L:
        return palette(L)
    pal = palette(L)
    if "hair" in L:
        h, l, c = L["hair"]
        pal.ramps["hair"] = Palette.generated({"x": dict(hue=h, n=6, light=l, chroma=c, shift_dark=20)}).ramps["x"]
    if L.get("tone"):
        pal.ramps["skin"] = tone_ramp(L["tone"])
    if "skinhue" in L:
        pal.ramps["skin"] = Palette.generated({"x": dict(hue=L["skinhue"], n=6, light=(0.36, 0.78), chroma=0.09, shift_dark=20)}).ramps["x"]
    pal._rebuild()
    return pal


HA = {"idle": ("idle", 4, [0, 1, 2, 3]), "walk": ("walk", 6, range(6)), "attack": ("attack", 6, [0, 1, 3, 5]), "hurt": ("hurt", 1, [0]), "dead": ("dead", 1, [0, 0])}

NA = {"idle": 4, "walk": 6, "talk": 4, "cheer": 2, "sit": 1}                # people who do not fight
HA.update(talk=("talk", 4, range(4)), cheer=("cheer", 2, range(2)), sit=("sit", 1, [0]))


_cells = {}


def cached_cell(name):
    if name not in _cells:
        _cells[name] = cell_for(name)
    return _cells[name]


def frame_job(job):
    kind, name, anim, i, d, yaw = job
    if kind == "sp":
        cell, foot = cached_cell(name)
        return job, sprite(make_model(name, St(anim, i, ANIMS[anim])), MATS2, pal_species(SPECIES[name]), cell, foot, yaw=yaw, ss=3)
    L = HUMANOID[name] if kind == "hu" else npc(name)
    a, n, idx = HA[anim]
    return job, sprite(build(L, L.get("sex", "m"), pose_for(L["style"], a, list(idx)[i], n)), chibi.MATS, pal_look(L), (124, 124), 34, yaw=yaw, ss=3)


def main(only=None):
    ys = yaws()
    jobs, need = [], {}
    for kind, tab in (("sp", SPECIES), ("hu", HUMANOID), ("npc", NPCS)):
        for n in tab:
            if only and n not in only:
                continue
            js = [(kind, n, a, i, d, ys[d]) for a, c in ANIMS.items() for d in range(8) for i in range(c)] if kind != "npc" else \
                [(kind, n, a, i, d, ys[d]) for a, c in NA.items() for d in range(8) for i in range(c)]
            jobs += js
            need[n] = len(js)
    acc = {}
    with ProcessPoolExecutor(os.cpu_count()) as ex:
        for (kind, n, a, i, d, _), im in ex.map(frame_job, jobs, chunksize=6):
            fr = acc.setdefault(n, {})
            fr[f"{a}{d}{i}"] = im
            if len(fr) == need[n]:
                pal = pal_species(SPECIES[n]) if kind == "sp" else pal_look(HUMANOID[n] if kind == "hu" else npc(n))
                (w, h), foot = cached_cell(n) if kind == "sp" else ((124, 124), 34)
                folder = "npcs" if kind == "npc" else "monsters"
                rects = pack_atlas(fr, pal, OUT / folder / f"{n}.png", w // 2, h - foot)
                write_json(OUT / folder / f"{n}.json", dict(anims=ANIMS if kind != "npc" else NA, frames=rects))
                print(folder, n, flush=True)
                del acc[n]


def preview(out, specs):
    ys = yaws()
    jobs = []
    for s in specs:
        kind, n, a, i, d = s.split(":")
        jobs.append((kind, n, a, int(i), int(d), ys[int(d)]))
    ims = []
    for j, im in parallel(frame_job, jobs):
        pal = pal_species(SPECIES[j[1]]) if j[0] == "sp" else pal_look(HUMANOID[j[1]] if j[0] == "hu" else npc(j[1]))
        ims.append(to_rgba(im, pal))
    x = y = sh = 0
    out_im = Image.new("RGBA", (744, 4000), (88, 116, 84, 255))
    for im in ims:
        if x + im.width > 744:
            x, y, sh = 0, y + sh, 0
        out_im.alpha_composite(im, (x, y))
        x, sh = x + im.width, max(sh, im.height)
    out_im = out_im.crop((0, 0, 744, y + sh))
    out_im.resize((out_im.width * 2, out_im.height * 2), Image.NEAREST).save(out)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        preview(sys.argv[2], sys.argv[3:])
    else:
        main(sys.argv[1:])
