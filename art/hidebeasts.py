"""The five shapes that a Changeling learns by heart. All of them have still got the scarf on.
`python hidebeasts.py [names]` renders, `python hidebeasts.py preview out.png sp:cg_wolf:idle:0:2 ...` shows a few frames."""
import sys

import ebb  # noqa: F401  registers everything before it
import monsters as M
from bestiary import *


def pelt(s, legs=(0.21, 0.21), by=0.44, chest=(0.24, 0.2, 0.17), rump=(0.24, 0.16, 0.14), neck=(0.42, 0.24), head=0.145, snout=0.17, ear=0.17, round_ears=False, tail=1.0, ruff=0, hump=0, horns=0, paw=1.0, claws=False, hoof=False, shaggy=0, eyes=1, rear=0.0):
    m = KModel()
    up = max(s.atk, 0)
    x = 0.22 * up + 0.08 * min(s.atk, 0) - 0.08 * s.hurt
    y = by + (0.04 * s.c if s.walk else 0.01 * s.s) - 0.05 * max(-s.atk, 0) + 0.1 * rear * up - (by - 0.2) * s.dead
    R = rot(pitch=(0.07 * s.s if s.walk else 0) + 0.1 * s.atk - rear * up, roll=1.42 * s.dead)
    c = V(x, y, 0)
    P = frame(c, R)
    m.ellipsoid(P(0.17, 0.03, 0), chest, "a", R=R)
    m.ellipsoid(P(-0.17, 0.01, 0), rump, "a", R=R, k=0.09)
    m.ellipsoid(P(0.24, -0.04, 0), (chest[0] * 0.7, chest[1] * 0.78, chest[2] * 0.86), "c", R=R, k=0.04)
    if hump:
        m.ellipsoid(P(0.1, chest[1] * 0.9, 0), (0.17, 0.12, 0.14), "a", R=R, k=0.08)
    for q in range(shaggy):
        f = q / max(1, shaggy - 1)
        for z in (-1, 1):
            m.capsule(P(0.28 - 0.55 * f, chest[1] * 0.3, chest[2] * 0.75 * z), P(0.2 - 0.6 * f, -chest[1] * 1.15, chest[2] * 1.0 * z), 0.06, 0.012, "b" if q % 2 else "a", k=0.02)
    for z in (-1, 1):
        for fx, ph in ((0.23, 0.0 if z < 0 else 0.5), (-0.29, 0.55 if z < 0 else 0.05)):
            u = TAU * (s.t + ph)
            st, lf = (0.18 * math.sin(u), 0.12 * max(0, math.cos(u))) if s.walk else (0, 0)
            hip = P(fx, -0.06, (chest[2] * 0.68) * z)
            if s.dead:
                ft = P(fx + 0.06, -by + 0.06, 0.12 * z)
            elif fx > 0 and up and rear:
                ft = V(x + fx + 0.3 * up, 0.05 + (0.62 if z > 0 else 0.42) * up, 0.16 * z)
            else:
                ft = V(x + fx + 0.02 + st + (0.13 * up if fx > 0 else 0), 0.045 + lf, 0.12 * z * (chest[2] / 0.17))
            kn, f2 = ik(hip, ft, legs[0], legs[1], pole=(-1 if fx < 0 else 0.6, 0.2, 0))
            m.capsule(hip, kn, 0.085 * paw, 0.056 * paw, "a", k=0.03)
            m.capsule(kn, f2, 0.05 * paw, 0.04 * paw, "b" if hoof else "a", k=0.02)
            if hoof:
                m.cyl(f2 + V(0.01, 0.03, 0), f2 + V(0.02, -0.035, 0), 0.042, "glow", r2=0.052)
            else:
                m.ellipsoid(f2 + V(0.035, -0.008, 0), (0.075 * paw, 0.04 * paw, 0.055 * paw), "b")
                if claws:
                    for q in (-1, 0, 1):
                        m.capsule(f2 + V(0.09 * paw, 0.0, 0.03 * q * paw), f2 + V(0.15 * paw, -0.02, 0.034 * q * paw), 0.016, 0.004, "white")
    H = P(neck[0], neck[1] + 0.05 * s.atk * (1 - rear), 0)
    m.capsule(P(0.27, 0.09, 0), H, 0.13 * head / 0.145, 0.11 * head / 0.145, "a", k=0.05)
    for q in range(ruff):
        t = -1.9 + 3.8 * q / max(1, ruff - 1)
        r = chest[2] * 1.05
        a = P(0.27, 0.12 + r * 0.5 * math.cos(t), r * 0.7 * math.sin(t))
        m.capsule(a, P(0.13, 0.14 + r * 1.55 * math.cos(t), r * 1.45 * math.sin(t)), 0.065, 0.01, "b", k=0.02)
    # the scarf
    n = unit(H - P(0.2, 0.05, 0))
    c0 = P(0.27, 0.09, 0) + n * 0.1
    m.torus(c0, 0.125 * head / 0.145, 0.045, "scarf", axis=n)
    sway = 0.06 * s.s + (0.1 if s.walk else 0)
    a = c0 + R @ V(-0.1, 0.06, 0.08)
    b = a + V(-0.17, -0.03 + sway, 0.06)
    m.capsule(a, b, 0.04, 0.05, "scarf", k=0.01)
    m.capsule(b, b + V(-0.17, -0.05 + sway, 0.04), 0.05, 0.03, "scarf", k=0.01)
    F = frame(H, R)
    m.ellipsoid(H, (head, head * 0.88, head * 0.88), "a", R=R, k=0.03)
    jaw = 0.32 * up
    m.capsule(F(0.07, -0.02, 0), F(0.07 + snout, -0.045 + 0.1 * jaw, 0), head * 0.5, head * 0.34, "c", k=0.02)
    m.capsule(F(0.06, -0.075, 0), F(0.04 + snout, -0.105 - 0.24 * jaw, 0), head * 0.3, head * 0.2, "c", k=0.01)
    m.sphere(F(0.085 + snout + head * 0.26, -0.02 + 0.1 * jaw, 0), 0.032 * head / 0.145, "eye")
    if up > 0.3:
        for z in (-1, 1):
            m.capsule(F(0.05 + snout, -0.07, 0.035 * z), F(0.05 + snout, -0.14, 0.035 * z), 0.015, 0.003, "white")
    for z in (-1, 1):
        if round_ears:
            m.sphere(F(-0.03, head * 0.86, head * 0.72 * z), head * 0.42, "a", k=0.01)
            m.sphere(F(0.012, head * 0.87, head * 0.74 * z), head * 0.25, "c")
        else:
            m.capsule(F(-0.03, head * 0.55, head * 0.52 * z), F(-0.07, head * 0.6 + ear, head * 0.8 * z), 0.058, 0.008, "a", k=0.01)
            m.capsule(F(0.0, head * 0.6, head * 0.53 * z), F(-0.045, head * 0.55 + ear * 0.75, head * 0.76 * z), 0.032, 0.005, "c")
        for q in range(eyes):
            m.ellipsoid(F(head * 0.62 - 0.07 * q, 0.035 + 0.065 * q, head * (0.52 + 0.06 * q) * z), (0.036, 0.034 if not s.dead else 0.008, 0.03), "glow", R=R)
        if horns:
            p0, p1, p2 = F(-0.05, head * 0.8, 0.06 * z), F(-0.16, head * 0.8 + 0.25 * horns, 0.24 * horns * z), F(-0.02, head * 0.8 + 0.52 * horns, 0.34 * horns * z)
            m.capsule(p0, p1, 0.034, 0.028, "white")
            m.capsule(p1, p2, 0.028, 0.008, "white")
            for q in range(4):
                f = 0.2 + 0.26 * q
                p = p0 + (p1 - p0) * min(1, f * 2) + (p2 - p1) * max(0, f * 2 - 1)
                e = p + R @ V(0.15 * horns, 0.12 * horns, (0.02 + 0.03 * q) * z)
                m.capsule(p, e, 0.02, 0.006, "white")
                m.sphere(e, 0.024, "glow")
            m.sphere(p2, 0.03, "glow")
    w = 0.12 * s.s
    n = {0: (), 1: (0,)}.get(int(tail), (-0.09, 0, 0.09)) if tail >= 1 else (0,)
    for z in n:
        k = 1.0 if tail >= 1 else tail
        p0, p1, p2 = P(-0.38, 0.05, z), P(-0.38 - 0.2 * k, 0.17 * k + (0.08 if not z else 0), w + z * 2.4), P(-0.38 - 0.34 * k, 0.36 * k + (0.12 if not z else 0), w * 1.7 + z * 4)
        m.capsule(p0, p1, 0.05 * k, 0.085 * k, "a", k=0.03)
        m.capsule(p1, p2, 0.085 * k, 0.014, "c", k=0.03)
    m.hd, m.bk = (H, R, head), (P(-0.02, 0.06, 0), R, 0.2)
    return m


def dog(s): return pelt(s, legs=(0.13, 0.13), by=0.3, chest=(0.19, 0.15, 0.13), rump=(0.18, 0.13, 0.115), neck=(0.33, 0.24), head=0.15, snout=0.12, ear=0.2)
def wolf(s): return pelt(s, legs=(0.23, 0.23), by=0.48, ruff=7, shaggy=3, snout=0.19, head=0.155, neck=(0.45, 0.25), ear=0.18)
def bear(s): return pelt(s, legs=(0.24, 0.22), by=0.5, chest=(0.31, 0.29, 0.27), rump=(0.32, 0.27, 0.26), neck=(0.5, 0.17), head=0.2, snout=0.14, round_ears=True, tail=0.3, hump=1, paw=1.75, claws=True, rear=0.45)
def stag(s): return pelt(s, legs=(0.31, 0.3), by=0.62, chest=(0.23, 0.18, 0.15), rump=(0.23, 0.17, 0.14), neck=(0.46, 0.42), head=0.13, snout=0.16, ear=0.13, tail=0.45, ruff=6, horns=1.0, hoof=True, paw=0.8, rear=0.3)
def old(s): return pelt(s, legs=(0.31, 0.3), by=0.62, chest=(0.32, 0.29, 0.26), rump=(0.3, 0.24, 0.22), neck=(0.52, 0.34), head=0.19, snout=0.2, ear=0.24, tail=3, ruff=9, shaggy=5, horns=1.15, hump=1, paw=1.5, claws=True, eyes=3, rear=0.3)


NEW = {
    "cg_dog": sp(dog, (45, (0.36, 0.84), 0.15), (40, (0.24, 0.6), 0.1), (80, (0.62, 0.99), 0.04), glow=150, k=1.0, scarf=True),
    "cg_wolf": sp(wolf, (262, (0.26, 0.7), 0.04), (268, (0.18, 0.5), 0.05), (250, (0.56, 0.98), 0.02), glow=205, k=1.12, scarf=True),
    "cg_bear": sp(bear, (45, (0.24, 0.62), 0.09), (40, (0.18, 0.46), 0.07), (70, (0.46, 0.84), 0.08), glow=75, k=1.3, scarf=True),
    "cg_stag": sp(stag, (240, (0.3, 0.82), 0.12), (225, (0.5, 0.97), 0.06), (220, (0.64, 1.0), 0.03), glow=95, k=1.18, scarf=True),
    "cg_old": sp(old, (80, (0.5, 0.99), 0.03), (55, (0.32, 0.78), 0.12), (70, (0.58, 0.96), 0.07), glow=165, k=1.45, scarf=True),
}
M.SPECIES.update(NEW)
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*NEW])
