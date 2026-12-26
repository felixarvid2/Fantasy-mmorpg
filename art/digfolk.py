"""Twelfth book of monsters: Further Down, and whoever still lives there.
`python digfolk.py [names]` renders, `python digfolk.py preview out.png sp:diggle:idle:0:2 ...` shows a few frames."""
import sys

import backfolk  # noqa: F401  registers everything before it
import monsters as M
from bestiary import *
from ebb import eyes, legs
from folk import one, GREY, STRAW, RUST, INK, PLUM

UP = V(0, 1, 0)


def diggle(s, boss=False):
    """It has got a lamp on its hat. It cannot see a thing. It is for the others."""
    m = KModel()
    x = lunge(s, 0.26); y = 0.42 + (0.05 * abs(s.s) if s.walk else 0.02 * s.s) - 0.2 * s.dead
    R = rot(pitch=0.1 + 0.25 * s.atk, roll=0.08 * s.s * s.walk + 1.1 * s.dead); P = frame(V(x, y, 0), R)
    m.ellipsoid(P(-0.03, 0, 0), (0.36, 0.33, 0.33), "a", R=R); m.ellipsoid(P(0.14, -0.06, 0), (0.24, 0.24, 0.25), "c", R=R, k=0.05)
    m.ellipsoid(P(0.24, 0.2, 0), (0.24, 0.21, 0.22), "a", R=R, k=0.05); m.capsule(P(0.4, 0.16, 0), P(0.6, 0.1 + 0.02 * s.s, 0), 0.085, 0.05, "c", k=0.04); m.sphere(P(0.64, 0.1 + 0.02 * s.s, 0), 0.06, "glow")
    for z in (-1, 1):
        m.capsule(P(0.38, 0.27, 0.09 * z), P(0.42, 0.24, 0.14 * z), 0.018, 0.018, "eye")                        # eyes shut, as always
        for q in range(2): m.capsule(P(0.56, 0.1, 0.05 * z), P(0.52, 0.05 + 0.08 * q, 0.24 * z), 0.01, 0.007, "eye")
        up = max(-s.atk, 0) * 0.5 + 0.14 * s.s * z * s.walk
        e = P(0.26 + 0.18 * max(s.atk, 0), 0.0 + up, 0.36 * z); m.capsule(P(0.08, 0.04, 0.27 * z), e, 0.08, 0.075, "a"); m.ellipsoid(e, (0.13, 0.05, 0.12), "c", R=R)
        for q in range(3): m.capsule(e + R @ V(0.07, 0, (q - 1) * 0.055), e + R @ V(0.22, -0.05, (q - 1) * 0.07), 0.024, 0.008, "metal")
        lf, sw = legs(s, (z + 1) // 2); m.ellipsoid(V(x - 0.02 + sw, 0.06 + lf, 0.17 * z), (0.16, 0.06, 0.09), "c")
    m.ellipsoid(P(0.18, 0.38, 0), (0.25, 0.15, 0.24), "b", R=R); m.cyl(P(0.18, 0.33, 0), P(0.18, 0.36, 0), 0.29, "b"); m.cyl(P(0.36, 0.42, 0), P(0.46, 0.42, 0), 0.075, "metal"); m.sphere(P(0.47, 0.42, 0), 0.066, "glow")
    if boss: m.ellipsoid(P(-0.04, -0.06, 0), (0.37, 0.2, 0.345), "b", R=R); [m.sphere(P(0.32, -0.02 - 0.1 * q, 0), 0.03, "metal") for q in range(2)]
    m.hd, m.bk = (P(0.18, 0.52, 0), R, 0.2), (P(-0.34, 0, 0), R, 0.24)
    return m


def crockworm(s):
    """It moved into the pot when it was small. It has been a very long time."""
    m = KModel(); x = lunge(s, 0.22)
    pts = []
    for q in range(8):
        f = q / 7; pts.append(V(x - 0.62 + 0.88 * f + 0.16 * max(s.atk, 0) * f, 0.13 + (0.12 * abs(math.sin(f * 5 + TAU * s.t)) if s.walk else 0.03 * math.sin(f * 5 + TAU * s.t)) + (0.62 - 0.42 * s.dead) * max(0, f - 0.45) ** 1.1, 0.12 * math.sin(f * 6 + TAU * s.t * 0.5)))
    for a, b, q in zip(pts, pts[1:], range(9)): m.capsule(a, b, 0.09 + 0.012 * q, 0.1 + 0.012 * q, "a", k=0.03); m.torus(b, 0.105 + 0.012 * q, 0.024, "c", axis=b - a)
    c = (pts[1] + pts[2]) / 2 + V(0, 0.17, 0); R = rot(pitch=0.25 + 0.06 * s.s, roll=0.12 * s.s * s.walk); P = frame(c, R)
    m.ellipsoid(P(0, 0, 0), (0.33, 0.31, 0.32), "b", R=R); m.cyl(P(-0.06, 0.24, 0), P(-0.09, 0.42, 0), 0.16, "b", r2=0.19); m.torus(P(-0.09, 0.42, 0), 0.19, 0.04, "b", axis=R @ UP)
    for q in range(8): t = q * TAU / 8; m.capsule(P(0.32 * math.cos(t), 0.03, 0.31 * math.sin(t)), P(0.32 * math.cos(t + 0.39), 0.11 if q % 2 else -0.05, 0.31 * math.sin(t + 0.39)), 0.026, 0.026, "glow")
    m.capsule(P(0.26, -0.1, 0.2), P(0.18, -0.24, 0.24), 0.02, 0.012, "eye")
    h = pts[-1]; Q = frame(h, rot(pitch=-0.1 + 0.4 * s.atk)); m.sphere(h, 0.2, "a", k=0.03)
    for q in range(3): m.torus(Q(0.15 + 0.03 * q, 0, 0), 0.12 - 0.03 * q, 0.026, "c", axis=V(1, 0, 0))
    m.sphere(Q(0.2, 0, 0), 0.07 + 0.04 * max(s.atk, 0), "eye"); eyes(m, Q, 0.1, 0.14, 0.1, s, 0.05)
    m.hd, m.bk = (h + V(0, 0.2, 0), I3, 0.15), (c, R, 0.26)
    return m


def loosebrick(s):
    """It was in a wall for nine hundred years, and nobody asked it."""
    m = KModel(); x = lunge(s, 0.34); hop = 0.24 * abs(s.s) if s.walk else 0.02 * s.s; y = 0.36 + hop + 0.36 * max(-s.atk, 0) - 0.12 * s.dead
    R = rot(roll=0.1 * s.s + 1.3 * s.dead, pitch=0.3 * s.atk); P = frame(V(x, y, 0), R)
    m.box(P(0, 0, 0), (0.24, 0.24, 0.42), "a", R=R, r=0.035); m.box(P(0, 0.26, 0), (0.25, 0.035, 0.43), "c", R=R, r=0.02); m.box(P(-0.02, -0.24, 0.08), (0.2, 0.04, 0.3), "c", R=R, r=0.02)
    for q in range(4): a = P(0.02 - 0.1 * (q % 2), 0.29, -0.3 + q * 0.18); m.ellipsoid(a, (0.1, 0.05, 0.1), "b"); m.capsule(a, a + V(0.02, 0.13, 0.03 * (q - 1)), 0.02, 0.01, "b")
    eyes(m, P, 0.25, 0.07, 0.13, s, 0.06, R)
    for z in (-1, 1): m.capsule(P(0.26, 0.2, 0.22 * z), P(0.28, 0.15, 0.06 * z), 0.03, 0.026, "eye"); lf, sw = legs(s, (z + 1) // 2); f = V(x + 0.02 + sw, 0.05 + lf + hop * 0.7, 0.18 * z); m.capsule(P(0, -0.24, 0.18 * z), f, 0.045, 0.04, "c"); m.ellipsoid(f + V(0.04, 0, 0), (0.11, 0.05, 0.075), "b")
    m.capsule(P(0.255, -0.1, -0.12), P(0.255, -0.08 + 0.03 * s.s, 0.12), 0.02 + 0.04 * max(s.atk, 0), 0.02 + 0.04 * max(s.atk, 0), "eye")
    m.hd, m.bk = (P(0, 0.34, 0), R, 0.2), (P(-0.24, 0, 0), R, 0.24)
    return m


def draught(s):
    """Somebody down there has left a door open. This is what comes in."""
    m = KModel(); x = lunge(s, 0.3); y = 0.86 + 0.06 * s.s - 0.6 * s.dead; R = rot(pitch=0.12 + 0.2 * s.atk); P = frame(V(x, y, 0), R)
    m.ellipsoid(P(0, 0.1, 0), (0.26, 0.3, 0.27), "a", R=R)
    for q in range(3):
        a = P(-0.05, -0.1, (q - 1) * 0.12)
        for k in range(6): b = V(x - 0.12 * (k + 1) - 0.02 * k * k * 0.2, max(0.05, y - 0.16 - 0.11 * k), (q - 1) * 0.15 + 0.12 * math.sin(k * 1.1 + q * 2 + TAU * s.t)); m.capsule(a, b, 0.15 - 0.022 * k, 0.13 - 0.022 * k, "a" if q != 1 else "c", k=0.03); a = b
    for q in range(5): t = q * TAU / 5 + 0.4; m.capsule(P(-0.05 + 0.12 * math.cos(t), 0.34, 0.12 * math.sin(t)), P(-0.28 + 0.1 * math.cos(t), 0.5 + 0.05 * math.sin(TAU * s.t + q), 0.22 * math.sin(t)), 0.06, 0.015, "c", k=0.03)
    eyes(m, P, 0.2, 0.17, 0.11, s, 0.05, R); m.sphere(P(0.26, 0.0, 0), 0.07 + 0.05 * max(s.atk, 0) + 0.01 * s.s, "eye")
    for z in (-1, 1): m.ellipsoid(P(0.2, 0.06, 0.17 * z), (0.07, 0.07, 0.06), "c", R=R)
    e = P(0.34 + 0.22 * max(s.atk, 0), 0.02, 0.36); m.capsule(P(0, 0.05, 0.22), e, 0.06, 0.05, "a"); T = e + V(0.34, 0.32 - 0.4 * max(s.atk, 0), 0.02); m.capsule(e, T, 0.022, 0.022, "metal"); m.cyl(T + V(0, -0.12, 0), T + V(0, 0.06, 0), 0.1, "metal", r2=0.02)     # a candle snuffer
    m.hd, m.bk = (P(0, 0.42, 0), R, 0.2), (P(-0.26, 0.1, 0), R, 0.2)
    return m


def undertenant(s):
    """It is a front door. Whatever is behind it has been told not to open."""
    m = KModel(); x = lunge(s, 0.3); y = 0.86 + (0.05 * abs(s.s) if s.walk else 0.01 * s.s) - 0.1 * s.dead; R = rot(pitch=0.1 * s.s * s.walk + 0.26 * s.atk - 1.2 * s.dead); P = frame(V(x, y, 0), R)
    op = 0.32 * max(s.atk, 0) + 0.05 + 0.03 * s.s
    m.box(P(-0.07, 0, 0), (0.045, 0.6, 0.35), "eye", R=R)
    for z in (-0.4, 0.4): m.box(P(0, 0, z), (0.09, 0.64, 0.055), "c", R=R, r=0.02)
    m.box(P(0, 0.66, 0), (0.1, 0.07, 0.47), "c", R=R, r=0.02)
    D_ = R @ rot(yaw=op * 1.6); H = P(0.03, 0, -0.34); Q = lambda *o: H + D_ @ V(*o)
    m.box(Q(0.02, 0, 0.33), (0.045, 0.58, 0.33), "a", R=D_, r=0.02)
    for yy in (-0.27, 0.2): m.box(Q(0.07, yy, 0.33), (0.02, 0.19, 0.22), "b", R=D_, r=0.02)
    m.sphere(Q(0.11, -0.03, 0.58), 0.05, "metal"); m.box(Q(0.08, -0.05, 0.33), (0.02, 0.035, 0.12), "metal", R=D_, r=0.01); m.torus(Q(0.11, 0.24, 0.33), 0.07, 0.022, "metal", axis=D_ @ V(1, 0, 0))
    for q, (yy, z) in enumerate(((0.32, 0.22), (0.1, 0.27), (-0.14, 0.2))): m.sphere(P(-0.02, yy, z), 0.05, "glow"); m.sphere(P(0.02, yy, z), 0.024, "eye")
    for z in (-1, 1): lf, sw = legs(s, (z + 1) // 2); f = V(x + sw, 0.05 + lf, 0.22 * z); m.capsule(P(0, -0.6, 0.22 * z), f, 0.05, 0.045, "c"); m.ellipsoid(f + V(0.05, 0, 0), (0.14, 0.055, 0.08), "b")
    m.box(V(x + 0.3, 0.02, 0), (0.12, 0.02, 0.3), "b", r=0.01)
    m.hd, m.bk = (P(0, 0.74, 0), R, 0.2), (P(-0.12, 0.1, 0), R, 0.3)
    return m


def landlady(s):
    """There have been complaints about the noise."""
    m = KModel(); x = lunge(s, 0.3); y = 1.02 + (0.05 * abs(s.s) if s.walk else 0.02 * s.s) - 0.5 * s.dead; R = rot(pitch=0.08 + 0.18 * s.atk, roll=0.05 * s.s * s.walk); P = frame(V(x, y, 0), R)
    m.cyl(P(0, -0.82, 0), P(0, 0.1, 0), 0.56, "a", r2=0.36); m.ellipsoid(P(0, 0.12, 0), (0.42, 0.34, 0.46), "a", R=R, k=0.05); m.ellipsoid(P(0.2, -0.24, 0), (0.33, 0.5, 0.36), "c", R=R)
    for q in range(9): t = q * TAU / 9; m.ellipsoid(P(0.54 * math.cos(t), -0.8, 0.54 * math.sin(t)), (0.15, 0.07, 0.15), "c")
    for q in range(3): m.sphere(P(0.4, 0.08 - 0.2 * q, 0.0), 0.04, "metal")
    H = P(0.1, 0.62, 0); Q = frame(H, R); m.sphere(H, 0.3, "b"); m.ellipsoid(Q(0.24, -0.08, 0), (0.14, 0.1, 0.14), "b", k=0.03)
    eyes(m, Q, 0.25, 0.06, 0.12, s, 0.045, R); m.capsule(Q(0.29, 0.16, 0.2), Q(0.33, 0.1, 0.05), 0.028, 0.024, "eye"); m.capsule(Q(0.29, 0.16, -0.2), Q(0.33, 0.1, -0.05), 0.028, 0.024, "eye")
    m.ellipsoid(Q(0.34, -0.14, 0), (0.05, 0.03 + 0.08 * max(s.atk, 0), 0.1), "eye")
    for a, b, z in ((0.14, 0.27, 0.16), (0.14, 0.27, -0.16), (-0.04, 0.32, 0), (-0.1, 0.24, 0.24), (-0.1, 0.24, -0.24), (0.2, 0.31, 0), (-0.26, 0.12, 0.1), (-0.26, 0.12, -0.12)): c = Q(a, b, z); m.cyl(c - V(0, 0, 0.1), c + V(0, 0, 0.1), 0.1, "glow"); m.torus(c, 0.1, 0.02, "metal", axis=V(0, 0, 1))
    sw = -0.7 * max(-s.atk, 0) + 0.9 * max(s.atk, 0); e = P(0.42 + 0.12 * sw, 0.16 - 0.2 * sw, 0.46); m.capsule(P(0, 0.2, 0.42), e, 0.12, 0.1, "a"); m.sphere(e, 0.11, "b"); D_ = unit(V(0.35 + 0.9 * max(sw, 0), 1.0 - 1.1 * max(sw, 0), 0.04)); T = e + D_ * 0.95; m.capsule(e - D_ * 0.7, T, 0.036, 0.036, "metal"); m.ellipsoid(T, (0.14, 0.12, 0.26), "metal")
    for q in range(5): m.capsule(T + V(0, 0, -0.18 + q * 0.09), T + D_ * 0.36 + V(0, 0, -0.26 + q * 0.13), 0.06, 0.035, "c")
    e = P(0.2, -0.02, -0.52); m.capsule(P(0, 0.2, -0.42), e, 0.12, 0.1, "a"); m.sphere(e, 0.11, "b")
    for z in (-1, 1): lf, st = legs(s, (z + 1) // 2); f = V(x + 0.14 + st, 0.07 + lf, 0.22 * z); m.ellipsoid(f, (0.24, 0.09, 0.14), "glow"); m.sphere(f + V(0.18, 0.09, 0), 0.07, "c")
    m.hd, m.bk = (Q(0, 0.4, 0), R, 0.24), (P(-0.4, 0.1, 0), R, 0.3)
    return m


def unit(v): return v / np.linalg.norm(v)


NEW = {
    "diggle": sp(diggle, (45, (0.24, 0.58), 0.05), (85, (0.5, 0.92), 0.15), (30, (0.6, 0.94), 0.07), glow=92, k=0.95, metal=250, mlight=(0.4, 0.95)),
    "loam": sp(lambda s: diggle(s, True), (285, (0.2, 0.5), 0.03), (150, (0.3, 0.68), 0.1), (30, (0.62, 0.95), 0.07), glow=88, k=0.95, metal=85, mlight=(0.45, 0.96)),
    "crockworm": sp(crockworm, (20, (0.5, 0.86), 0.09), (40, (0.42, 0.8), 0.13), (5, (0.42, 0.74), 0.12), glow=230, k=1.0),
    "loosebrick": sp(loosebrick, (28, (0.32, 0.72), 0.12), (135, (0.36, 0.74), 0.11), (75, (0.6, 0.9), 0.03), glow=60, k=0.98),
    "draught": sp(draught, (225, (0.5, 0.94), 0.05), (200, (0.4, 0.8), 0.08), (245, (0.66, 0.99), 0.04), glow=230, k=1.02, metal=85, mlight=(0.36, 0.92)),
    "undertenant": sp(undertenant, (165, (0.28, 0.66), 0.09), (185, (0.22, 0.54), 0.07), (75, (0.62, 0.95), 0.03), glow=95, k=1.05, metal=85, mlight=(0.36, 0.92)),
    "landlady": sp(landlady, (320, (0.34, 0.72), 0.1), (40, (0.54, 0.88), 0.07), (90, (0.66, 0.98), 0.05), glow=350, k=1.24, metal=55, mlight=(0.3, 0.76)),
}
M.SPECIES.update(NEW)
FOLK = {
    "dg_prof": one((75, (0.44, 0.84), 0.09), (25, (0.36, 0.76), 0.16), GREY, hat="goggles", fhair="bun", outfit="coat", back="pack", glow=92),
    "dg_mum": one((35, (0.4, 0.8), 0.12), (85, (0.6, 0.96), 0.05), RUST, hat="bandana", fhair="bun", outfit="tunic", glow=60),
    "dg_wet": one((215, (0.36, 0.76), 0.1), (190, (0.56, 0.94), 0.08), INK, sex="m", hat="cap", outfit="coat", glow=200),
    "dg_door": one((150, (0.3, 0.68), 0.1), (60, (0.5, 0.9), 0.13), STRAW, sex="m", hat="plume", outfit="coat", glow=150),
    "dg_cold": one((240, (0.62, 0.97), 0.04), (15, (0.42, 0.8), 0.16), GREY, hat="hood", fhair="bob", outfit="robe", glow=230),
    "dg_fung": one((305, (0.28, 0.62), 0.1), (185, (0.6, 0.97), 0.1), PLUM, fhair="twin", outfit="robe", glow=185),
    "dg_shh": one((270, (0.2, 0.48), 0.05), (330, (0.5, 0.86), 0.1), GREY, sex="m", outfit="coat", glow=330),
    "dg_first": one((80, (0.46, 0.84), 0.06), (50, (0.3, 0.66), 0.08), GREY, fhair="bob", hat="hood", outfit="robe", glow=80),
}
M.NPCS.update(FOLK)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*NEW, *FOLK])
