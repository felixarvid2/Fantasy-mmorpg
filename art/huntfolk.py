"""Twenty-third book: the forty on the list. Each of them is hunted once, in a place of its own, and in a way of its own.
`python huntfolk.py [names]` renders, `python huntfolk.py preview out.png sp:gategoose:idle:0:1 ...` shows a few frames."""
import sys

import wordfolk  # noqa: F401  registers everything before it
import monsters as M
from bestiary import *
from ebb import eyes, legs


def body(s, y, a=0.3, bob=0.03, sink=0.5, tilt=0.18, side=0.06):
    """A model, where its middle is, and a way of putting things round it."""
    m = KModel(); x = lunge(s, a); yy = y + (bob * 2 * abs(s.s) if s.walk else bob * s.s) - y * sink * s.dead
    R = rot(pitch=tilt * s.atk - 0.5 * tilt * s.hurt, roll=side * s.s * s.walk + 0.9 * s.dead)
    return m, x, yy, R, frame(V(x, yy, 0), R)


def walkers(m, P, s, x, hip, z, r=0.06, foot=(0.13, 0.055, 0.09), mat="b", shoe="b", fx=0.0):
    for q in (-1, 1): lf, sw = legs(s, (q + 1) // 2); f = V(x + fx + sw, foot[1] + lf, z * q); m.capsule(P(fx, hip, z * q * 0.9), f, r, r * 0.85, mat); m.ellipsoid(f + V(foot[0] * 0.4, 0, 0), foot, shoe)


def swing(s): return -0.7 * max(-s.atk, 0) + max(s.atk, 0)


def unit(v): return v / np.linalg.norm(v)


def gategoose(s):
    m, x, y, R, P = body(s, 0.52, 0.45); g = max(s.atk, 0)
    m.ellipsoid(P(-0.05, 0, 0), (0.4, 0.28, 0.27), "a", R=R); m.capsule(P(-0.3, 0.06, 0), P(-0.6, 0.24, 0), 0.13, 0.04, "a", k=0.05)
    for z in (-1, 1): m.ellipsoid(P(-0.1 - 0.05 * g, 0.06 + 0.12 * g, (0.25 + 0.16 * g) * z), (0.3, 0.17, 0.07), "c", R=R @ rot(roll=0.5 * g * z))
    n = P(0.26, 0.12, 0); h = P(0.36 + 0.42 * g, 0.74 - 0.5 * g, 0); m.capsule(n, P(0.44 + 0.1 * g, 0.4 - 0.12 * g, 0), 0.13, 0.095, "a", k=0.05); m.capsule(P(0.44 + 0.1 * g, 0.4 - 0.12 * g, 0), h, 0.095, 0.1, "a", k=0.04); Q = frame(h, R)
    m.ellipsoid(Q(0.03, 0.02, 0), (0.16, 0.13, 0.12), "a"); op = 0.09 * g + 0.02; m.capsule(Q(0.14, 0.02 + op * 0.4, 0), Q(0.36, 0.0 + op, 0), 0.06, 0.025, "b"); m.capsule(Q(0.13, -0.04, 0), Q(0.31, -0.06 - op, 0), 0.045, 0.02, "b"); eyes(m, Q, 0.1, 0.06, 0.09, s, 0.04, R)
    m.cyl(Q(0, 0.1, 0), Q(0, 0.26, 0), 0.13, "metal"); m.cyl(Q(0, 0.09, 0), Q(0, 0.12, 0), 0.2, "metal"); m.sphere(Q(0.12, 0.18, 0), 0.035, "gold")
    m.torus(P(0.27, 0.17, 0), 0.14, 0.025, "gold", axis=R @ V(1, 0.7, 0)); m.box(P(0.44, 0.0, 0), (0.02, 0.09, 0.03), "gold", R=R)
    walkers(m, P, s, x, -0.2, 0.13, 0.03, (0.13, 0.03, 0.1)); m.hd, m.bk = (Q(0, 0.2, 0), R, 0.16), (P(-0.2, 0.2, 0), R, 0.25); return m


def unpaid(s):
    m, x, y, R, P = body(s, 0.95, 0.35, 0.015, 0.4, 0.25, 0.12); g = swing(s)
    m.cyl(P(0, -0.9, 0), P(0, 0.4, 0), 0.05, "b"); m.capsule(P(0, 0.25, -0.62), P(0, 0.25 + 0.1 * g, 0.62), 0.045, 0.045, "b")
    m.ellipsoid(P(0, 0.02, 0), (0.24, 0.36, 0.28), "a", R=R); m.cyl(P(0, -0.45, 0), P(0, 0.0, 0), 0.34, "a", r2=0.24); m.box(P(0.24, 0.02, 0.1), (0.03, 0.08, 0.08), "glow", R=R, r=0.01)
    for q in range(8): t = q * TAU / 8; m.capsule(P(0.25 * math.cos(t), -0.42, 0.27 * math.sin(t)), P(0.36 * math.cos(t), -0.66, 0.38 * math.sin(t)), 0.045, 0.012, "gold")
    for z in (-1, 1):
        m.capsule(P(0, 0.25, 0.2 * z), P(0.2 * max(g, 0), 0.24 + 0.1 * g, 0.55 * z), 0.12, 0.09, "a")
        for q in range(4): m.capsule(P(0.2 * max(g, 0), 0.24 + 0.1 * g, 0.55 * z), P(0.2 * max(g, 0) + 0.1 * (q - 1.5), 0.1 + 0.2 * g, 0.78 * z), 0.03, 0.01, "gold")
    H = P(0.05, 0.62, 0); Q = frame(H, R); m.sphere(H, 0.23, "c"); m.torus(P(0.03, 0.4, 0), 0.13, 0.04, "b", axis=R @ V(0, 1, 0)); eyes(m, Q, 0.19, 0.04, 0.09, s, 0.045, R)
    for q in range(5): m.capsule(Q(0.21, -0.09 - 0.02 * (q % 2), -0.1 + 0.05 * q), Q(0.215, -0.07 - 0.02 * ((q + 1) % 2), -0.06 + 0.05 * q), 0.012, 0.012, "eye")
    m.cyl(Q(0, 0.14, 0), Q(0, 0.18, 0), 0.38, "b"); m.cyl(Q(0, 0.16, 0), Q(-0.1, 0.52, 0.03), 0.2, "b", r2=0.05); m.torus(Q(0, 0.2, 0), 0.19, 0.03, "glow", axis=R @ V(0, 1, 0))
    m.hd, m.bk = (Q(0, 0.3, 0), R, 0.2), (P(-0.2, 0.1, 0), R, 0.25); return m


def moleking(s):
    m, x, y, R, P = body(s, 0.46, 0.3); g = swing(s)
    m.ellipsoid(P(0, 0, 0), (0.42, 0.4, 0.4), "a", R=R); m.ellipsoid(P(0.16, -0.08, 0), (0.29, 0.29, 0.3), "c", R=R); m.capsule(P(0.25, 0.14, 0), P(0.52, 0.12, 0), 0.17, 0.08, "a", k=0.05); m.sphere(P(0.58, 0.13, 0), 0.075, "b")
    for q in range(4): m.capsule(P(0.55, 0.08, 0), P(0.6, 0.02 + 0.05 * (q % 2), 0.2 * (q - 1.5) / 1.0), 0.01, 0.006, "eye")
    for z in (-1, 1):
        m.torus(P(0.37, 0.27, 0.13 * z), 0.085, 0.022, "gold", axis=R @ V(1, 0.3, 0)); m.sphere(P(0.35, 0.27, 0.13 * z), 0.075, "white"); m.sphere(P(0.41, 0.28, 0.13 * z), 0.025, "eye")
        e = P(0.32 + 0.2 * max(g, 0), -0.08 + 0.3 * max(-g, 0), 0.42 * z); m.capsule(P(0.1, 0.02, 0.32 * z), e, 0.1, 0.1, "a")
        m.ellipsoid(e + V(0.07, 0, 0), (0.14, 0.05, 0.14), "b")
        for q in range(4): m.capsule(e + V(0.14, 0, 0.09 * (q - 1.5) / 1.2), e + V(0.31, -0.04, 0.12 * (q - 1.5) / 1.2), 0.03, 0.01, "white")
    for q in range(6): t = q * TAU / 6; m.capsule(P(-0.03 + 0.17 * math.cos(t), 0.36, 0.17 * math.sin(t)), P(-0.03 + 0.21 * math.cos(t), 0.54, 0.21 * math.sin(t)), 0.05, 0.015, "gold")
    m.torus(P(-0.03, 0.37, 0), 0.18, 0.04, "gold", axis=R @ V(0, 1, 0)); walkers(m, P, s, x, -0.3, 0.2, 0.09, (0.17, 0.06, 0.11)); m.hd, m.bk = (P(0, 0.5, 0), R, 0.2), (P(-0.4, 0.05, 0), R, 0.3); return m


def kettlehead(s):
    m, x, y, R, P = body(s, 0.6, 0.3, 0.025); g = swing(s)
    m.sphere(P(0, 0, 0), 0.42, "a"); m.cyl(P(0, -0.42, 0), P(0, -0.3, 0), 0.32, "a", r2=0.4); m.torus(P(0, 0.3, 0), 0.27, 0.035, "metal", axis=R @ V(0, 1, 0)); lid = 0.38 + 0.06 * abs(s.s) + 0.14 * max(-s.atk, 0)
    m.ellipsoid(P(0, lid, 0), (0.27, 0.09, 0.27), "a", R=R); m.sphere(P(0, lid + 0.13, 0), 0.06, "b"); m.capsule(P(0.33, 0.0, 0), P(0.56, 0.12, 0), 0.11, 0.08, "a", k=0.04); m.capsule(P(0.56, 0.12, 0), P(0.72, 0.36, 0), 0.075, 0.055, "a", k=0.03); m.torus(P(0.73, 0.38, 0), 0.055, 0.022, "metal", axis=V(0.5, 1, 0))
    for q in range(4): m.sphere(P(0.78 + 0.07 * q, 0.48 + 0.1 * q + 0.03 * s.s, 0.04 * math.sin(q * 2 + TAU * s.t)), 0.05 + 0.02 * q, "white")
    for q in range(8): t = math.pi * q / 8; u = math.pi * (q + 1) / 8; m.capsule(P(-0.05 - 0.1 + 0.36 * -math.cos(t) * 0, 0.36 + 0.4 * math.sin(t), 0.36 * math.cos(t)), P(-0.15, 0.36 + 0.4 * math.sin(u), 0.36 * math.cos(u)), 0.035, 0.035, "b" if 2 < q < 6 else "metal")
    eyes(m, P, 0.37, 0.12, 0.19, s, 0.06, R); m.capsule(P(0.35, 0.27, 0.27), P(0.4, 0.22, 0.12), 0.026, 0.026, "eye"); m.capsule(P(0.35, 0.27, -0.27), P(0.4, 0.22, -0.12), 0.026, 0.026, "eye")
    for z in (-1, 1): e = P(0.25 + 0.3 * max(g, 0), -0.1 + 0.34 * max(-g, 0), 0.5 * z); m.capsule(P(0, -0.02, 0.38 * z), e, 0.05, 0.05, "metal"); m.sphere(e, 0.1, "b")
    for q in range(7): t = q * TAU / 7; m.ellipsoid(P(0.24 * math.cos(t), -0.46, 0.24 * math.sin(t)), (0.06, 0.1 + 0.03 * math.sin(TAU * s.t + q * 2), 0.06), "glow")
    walkers(m, P, s, x, -0.4, 0.2, 0.05, (0.15, 0.06, 0.1), "metal", "b"); m.hd, m.bk = (P(0, 0.52, 0), R, 0.2), (P(-0.4, 0, 0), R, 0.3); return m


def wardrobe(s):
    m, x, y, R, P = body(s, 0.92, 0.3, 0.02, 0.25); g = max(s.atk, 0); op = 0.12 + 1.1 * g
    m.box(P(-0.06, 0, 0), (0.26, 0.66, 0.5), "a", R=R, r=0.03); m.box(P(-0.03, 0.72, 0), (0.33, 0.07, 0.57), "b", R=R, r=0.03); m.box(P(-0.03, -0.7, 0), (0.32, 0.07, 0.55), "b", R=R, r=0.03); m.ellipsoid(P(0.05, 0.84, 0), (0.1, 0.13, 0.26), "b", R=R); m.sphere(P(0.12, 0.86, 0), 0.07, "gold"); m.box(P(0.19, 0, 0), (0.03, 0.58, 0.44), "eye", R=R)
    for z in (-1, 1):
        D_ = R @ rot(yaw=-op * z if z > 0 else op); H = P(0.22, 0, 0.47 * z); Q = lambda *o: H + D_ @ V(*o)  # noqa: B023
        m.box(Q(0.02, 0, -0.23 * z), (0.035, 0.6, 0.23), "a", R=D_, r=0.015); m.box(Q(0.06, 0.24, -0.23 * z), (0.015, 0.24, 0.15), "c", R=D_, r=0.01); m.box(Q(0.06, -0.32, -0.23 * z), (0.015, 0.2, 0.15), "c", R=D_, r=0.01); m.sphere(Q(0.1, 0, -0.41 * z), 0.045, "gold")
        m.sphere(P(0.23, 0.2, 0.1 * z), 0.07, "glow"); m.sphere(P(0.28, 0.2, 0.1 * z), 0.032, "eye")
        e = P(0.34 + 0.36 * g, -0.05, 0.16 * z); m.capsule(P(0.16, 0.0, 0.14 * z), e, 0.07, 0.08, "c"); m.sphere(e, 0.085, "white")
        for xx in (-0.22, 0.16): lf, sw = legs(s, (z + 1) // 2 ^ (xx > 0)); f = V(x + xx + sw, 0.08 + lf, 0.38 * z); m.capsule(P(xx, -0.72, 0.38 * z), f, 0.07, 0.05, "b"); m.sphere(f, 0.085, "gold")
    m.box(P(-0.34, 0.1, 0), (0.02, 0.4, 0.3), "glow", R=R, r=0.01); m.capsule(P(-0.37, 0.4, -0.2), P(-0.37, -0.1, 0.2), 0.03, 0.03, "b"); m.capsule(P(-0.37, 0.4, 0.2), P(-0.37, -0.1, -0.2), 0.03, 0.03, "b"); m.hd, m.bk = (P(0, 0.8, 0), R, 0.24), (P(-0.32, 0.1, 0), R, 0.3); return m


def lampeel(s):
    m = KModel(); x = lunge(s, 0.4); pts = []
    for q in range(12): u = q / 11; pts.append(V(x + 0.42 - 1.25 * u, 0.62 - 0.38 * u + 0.1 * math.sin(TAU * (s.t - u * 1.2)) * (1 - s.dead) - 0.4 * s.dead * (1 - u), 0.26 * math.sin(TAU * (s.t - u) + 0.6) * (0.3 + u)))
    for q in range(11): r = 0.23 * (1 - 0.72 * q / 11); m.capsule(pts[q], pts[q + 1], r, r * 0.93, "a", k=0.05); m.ellipsoid(pts[q] + V(0, r * 0.95, 0), (0.09, 0.11 * (1 - q / 14), 0.025), "c"); (m.sphere(pts[q] + V(0, -0.02, r * 0.9), 0.04, "glow"), m.sphere(pts[q] + V(0, -0.02, -r * 0.9), 0.04, "glow")) if q % 2 == 0 else None
    R = rot(pitch=0.2 * s.atk); Q = frame(pts[0], R); g = max(s.atk, 0); m.ellipsoid(Q(0.12, 0.03, 0), (0.3, 0.22, 0.24), "a", k=0.05); m.ellipsoid(Q(0.24, -0.12 - 0.07 * g, 0), (0.22, 0.09, 0.19), "b"); m.ellipsoid(Q(0.31, -0.04, 0), (0.13, 0.04 + 0.05 * g, 0.15), "eye")
    for q in range(6): m.capsule(Q(0.37, 0.0, -0.13 + 0.052 * q), Q(0.39, -0.08, -0.13 + 0.052 * q), 0.02, 0.005, "white")
    eyes(m, Q, 0.28, 0.13, 0.14, s, 0.055, R); L = Q(0.6, 0.5 + 0.05 * s.s, 0); m.capsule(Q(0.1, 0.22, 0), Q(0.34, 0.62, 0), 0.025, 0.02, "c"); m.capsule(Q(0.34, 0.62, 0), L, 0.02, 0.015, "c"); m.sphere(L + V(0, -0.1, 0), 0.1, "glow"); m.cyl(L + V(0, -0.02, 0), L + V(0, 0.03, 0), 0.09, "metal"); m.cyl(L + V(0, -0.21, 0), L + V(0, -0.18, 0), 0.08, "metal")
    m.hd, m.bk = (Q(0, 0.25, 0), R, 0.2), (pts[4], R, 0.2); return m


def tolltroll(s):
    m, x, y, R, P = body(s, 0.8, 0.3, 0.02); g = swing(s)
    m.ellipsoid(P(0, 0, 0), (0.42, 0.45, 0.48), "a", R=R); m.ellipsoid(P(0.18, -0.1, 0), (0.3, 0.32, 0.36), "c", R=R); m.box(P(0.36, -0.36, 0), (0.05, 0.13, 0.22), "b", R=R, r=0.03); m.box(P(0.41, -0.33, 0), (0.02, 0.02, 0.1), "gold", R=R)
    H = P(0.2, 0.52, 0); Q = frame(H, R); m.ellipsoid(H, (0.27, 0.24, 0.27), "a", k=0.05); m.capsule(Q(0.22, 0.0, 0), Q(0.46, -0.1, 0), 0.09, 0.075, "a", k=0.03); eyes(m, Q, 0.2, 0.08, 0.12, s, 0.05, R); m.ellipsoid(Q(0.2, -0.15, 0), (0.1, 0.05, 0.17), "eye")
    for z in (-1, 1):
        m.capsule(Q(0.27, -0.15, 0.1 * z), Q(0.31, 0.0, 0.12 * z), 0.03, 0.01, "white"); m.capsule(Q(-0.05, 0.02, 0.24 * z), Q(-0.12, 0.1, 0.48 * z), 0.09, 0.02, "a"); m.ellipsoid(Q(0.16, 0.17, 0.12 * z), (0.07, 0.035, 0.08), "b")
        e = P(0.34 + (0.4 * max(g, 0) if z < 0 else 0.1), -0.12 + (0.55 * max(-g, 0) if z < 0 else 0.12), 0.56 * z); m.capsule(P(0, 0.22, 0.42 * z), e, 0.14, 0.11, "a"); m.sphere(e, 0.13, "a")
        if z > 0: m.ellipsoid(e + V(0.12, 0.08, 0), (0.18, 0.03, 0.16), "a"); [m.cyl(e + V(0.1 + 0.03 * q, 0.12 + 0.03 * q, 0.02), e + V(0.1 + 0.03 * q, 0.14 + 0.03 * q, 0.02), 0.07, "gold") for q in range(3)]
        else: D_ = unit(V(0.4 + max(g, 0), 1 - 1.1 * max(g, 0), 0)); m.cyl(e - D_ * 0.3, e + D_ * 0.7, 0.06, "b", r2=0.1); m.box(e + D_ * 0.72, (0.06, 0.18, 0.2), "glow", R=rot(pitch=-0.8 * max(g, 0)), r=0.02)
    m.cyl(Q(-0.02, 0.18, 0), Q(-0.02, 0.33, 0), 0.23, "b", r2=0.25); m.ellipsoid(Q(0.18, 0.18, 0), (0.17, 0.025, 0.18), "eye"); m.sphere(Q(0.22, 0.26, 0), 0.05, "gold"); m.sphere(Q(-0.3, 0.1, 0), 0.1, "glow")
    walkers(m, P, s, x, -0.38, 0.25, 0.13, (0.22, 0.09, 0.15), "a", "a"); m.hd, m.bk = (Q(0, 0.3, 0), R, 0.24), (P(-0.4, 0.1, 0), R, 0.35); return m


def wolfcoat(s):
    m, x, y, R, P = body(s, 0.85, 0.25, 0.03, 0.5, 0.15, 0.12)
    m.cyl(P(0, -0.72, 0), P(0, 0.42, 0), 0.4, "a", r2=0.24); m.box(P(0.3, -0.1, 0), (0.03, 0.5, 0.03), "b", R=R @ rot(pitch=-0.12))
    for q in range(4): m.sphere(P(0.4 - 0.05 * q, -0.45 + 0.24 * q, 0.07), 0.035, "gold")
    for z in (-1, 1): m.box(P(0.2, 0.36, 0.14 * z), (0.1, 0.12, 0.09), "b", R=R @ rot(yaw=0.5 * z), r=0.03); e = P(0.3 + 0.3 * max(s.atk, 0), 0.1 - 0.12 * z, 0.4 * z); m.capsule(P(0, 0.28, 0.22 * z), e, 0.13, 0.1, "a"); m.ellipsoid(e + V(0.09, 0, 0), (0.1, 0.07, 0.07), "c"); m.sphere(e + V(0.18, 0, 0), 0.03, "eye")
    for yy, z in ((-0.12, 0.05), (-0.5, -0.12)): m.capsule(P(0.28, yy, z), P(0.5, yy - 0.02, z), 0.09, 0.05, "c"); m.sphere(P(0.55, yy, z), 0.035, "eye"); [(m.sphere(P(0.36, yy + 0.09, z + 0.06 * q), 0.03, "glow")) for q in (-1, 1)]
    H = P(0.1, 0.62, 0); Q = frame(H, R); m.ellipsoid(H, (0.21, 0.19, 0.2), "c"); m.capsule(Q(0.14, -0.04, 0), Q(0.4, -0.08 - 0.03 * max(s.atk, 0), 0), 0.1, 0.055, "c"); m.sphere(Q(0.45, -0.06, 0), 0.05, "eye"); eyes(m, Q, 0.17, 0.05, 0.1, s, 0.04, R)
    for z in (-1, 1): m.capsule(Q(-0.04, 0.1, 0.13 * z), Q(-0.08, 0.38, 0.22 * z), 0.08, 0.015, "c")
    m.cyl(Q(0, 0.17, 0), Q(0, 0.2, 0), 0.34, "b"); m.cyl(Q(0, 0.19, 0), Q(0, 0.4, 0), 0.19, "b", r2=0.17); m.torus(Q(0, 0.22, 0), 0.19, 0.025, "glow", axis=R @ V(0, 1, 0))
    for q in range(4): lf, sw = legs(s, q % 2); m.ellipsoid(V(x + 0.24 - 0.1 * (q // 2) + sw, 0.05 + lf, -0.27 + 0.18 * q), (0.12, 0.05, 0.07), "c")
    m.capsule(P(-0.32, -0.5, 0.1), P(-0.7, -0.3 + 0.1 * s.s, 0.1), 0.09, 0.03, "c"); m.capsule(P(-0.3, -0.4, -0.15), P(-0.6, -0.1 - 0.1 * s.s, -0.2), 0.08, 0.03, "c"); m.hd, m.bk = (Q(0, 0.35, 0), R, 0.2), (P(-0.3, 0, 0), R, 0.3); return m


def roadslug(s):
    m = KModel(); x = lunge(s, 0.25); w = 0.06 * s.s; dn = 1 - 0.5 * s.dead; g = max(s.atk, 0)
    for q in range(6): u = q / 5; m.ellipsoid(V(x + 0.45 - 1.05 * u, (0.26 + 0.05 * math.sin(TAU * (s.t - u))) * dn, 0), (0.27, (0.34 - 0.2 * abs(u - 0.35)) * dn, 0.36 - 0.18 * abs(u - 0.3)), "a", k=0.08)
    for q in range(5): u = q / 5; m.box(V(x + 0.35 - 0.95 * u, (0.62 - 0.3 * abs(u - 0.35)) * dn, 0), (0.09, 0.025, 0.035), "white", r=0.01)
    m.ellipsoid(V(x, 0.05, 0), (0.85 + w, 0.06, 0.42), "b"); H = V(x + 0.55, 0.42 * dn, 0); Q = frame(H, I3); m.ellipsoid(Q(0.05, -0.04, 0), (0.24, 0.22, 0.27), "a", k=0.06); m.ellipsoid(Q(0.23, -0.12, 0), (0.09, 0.05 + 0.1 * g, 0.18), "eye")
    for z in (-1, 1): e = Q(0.16, 0.42 * dn + 0.03 * s.c * z, 0.18 * z); m.capsule(Q(0.05, 0.12, 0.12 * z), e, 0.045, 0.03, "a"); m.cyl(e - V(0, 0.03, 0), e + V(0, 0.09, 0), 0.075, "c", r2=0.03); m.sphere(e + V(0.06, 0.02, 0), 0.035, "glow"); m.cyl(e - V(0, 0.045, 0), e - V(0, 0.02, 0), 0.1, "c")
    P = frame(V(x - 0.25, 0.6 * dn, 0), rot(roll=0.2)); m.cyl(P(0, -0.1, 0), P(0, 0.42, 0), 0.025, "metal"); m.cyl(P(0.01, 0.45, 0), P(0.05, 0.45, 0), 0.16, "c"); m.box(P(0.06, 0.45, 0), (0.012, 0.025, 0.1), "white")
    for q in range(7): m.sphere(V(x + 0.3 - 0.17 * q, 0.2 + 0.08 * (q % 3), 0.34 - 0.03 * abs(q - 2)), 0.05, "b"); m.sphere(V(x + 0.25 - 0.17 * q, 0.16 + 0.1 * ((q + 1) % 3), -0.34 + 0.03 * abs(q - 2)), 0.05, "b")
    m.hd, m.bk = (Q(0, 0.2, 0), I3, 0.22), (V(x - 0.3, 0.55, 0), I3, 0.25); return m


def clockcrow(s):
    m, x, y, R, P = body(s, 0.62, 0.35, 0.03); g = max(s.atk, 0); fl = 0.3 + 0.5 * abs(s.s) * (s.walk or g > 0)
    m.ellipsoid(P(0, 0, 0), (0.34, 0.33, 0.29), "a", R=R); m.cyl(P(0.24, 0, 0), P(0.35, 0.02, 0), 0.24, "gold"); m.cyl(P(0.34, 0.02, 0), P(0.365, 0.02, 0), 0.2, "white")
    for q in range(12): t = q * TAU / 12; m.sphere(P(0.375, 0.02 + 0.165 * math.cos(t), 0.165 * math.sin(t)), 0.014, "eye")
    for l, sp_, r in ((0.15, 1, 0.014), (0.1, 0.25, 0.02)): t = TAU * s.t * sp_ + 0.8; m.capsule(P(0.385, 0.02, 0), P(0.385, 0.02 + l * math.cos(t), l * math.sin(t)), r, r * 0.6, "glow")
    H = P(0.14, 0.46, 0); Q = frame(H, R); m.sphere(H, 0.2, "a"); op = 0.06 * g + 0.01; m.capsule(Q(0.15, 0.0 + op, 0), Q(0.5, -0.05 + op, 0), 0.07, 0.015, "b"); m.capsule(Q(0.14, -0.05 - op, 0), Q(0.42, -0.09 - op * 2, 0), 0.05, 0.012, "b"); eyes(m, Q, 0.14, 0.06, 0.11, s, 0.045, R)
    m.cyl(Q(-0.02, 0.15, 0), Q(-0.02, 0.18, 0), 0.24, "c"); m.cyl(Q(-0.02, 0.17, 0), Q(-0.06, 0.42, 0), 0.15, "c", r2=0.17); m.torus(Q(-0.02, 0.2, 0), 0.155, 0.02, "gold", axis=R @ V(0, 1, 0))
    for z in (-1, 1):
        for q in range(4): m.capsule(P(-0.02, 0.12, 0.24 * z), P(-0.2 - 0.12 * q, -0.1 + fl * (1 - 0.2 * q), (0.7 - 0.12 * q) * z), 0.08, 0.035, "a" if q % 2 else "c")
    for q in range(3): m.capsule(P(-0.26, -0.05, 0), P(-0.64, -0.1, 0.13 * (q - 1)), 0.07, 0.035, "a")
    walkers(m, P, s, x, -0.26, 0.11, 0.028, (0.13, 0.025, 0.08)); m.hd, m.bk = (Q(0, 0.3, 0), R, 0.18), (P(-0.28, 0.1, 0), R, 0.22); return m


def looker(s):
    m, x, y, R, P = body(s, 0.98, 0.25, 0.025, 0.4); g = max(s.atk, 0)
    m.ellipsoid(P(0, 0, 0), (0.09, 0.66, 0.44), "gold", R=R); m.ellipsoid(P(0.05, 0, 0), (0.07, 0.57, 0.35), "a", R=R); m.ellipsoid(P(-0.05, 0, 0), (0.07, 0.6, 0.38), "b", R=R)
    for q in range(12): t = q * TAU / 12; m.sphere(P(0.02, 0.64 * math.sin(t), 0.43 * math.cos(t)), 0.06 + 0.02 * (q % 3 == 0), "gold")
    m.capsule(P(0.13, 0.25, -0.2), P(0.13, 0.42, -0.02), 0.025, 0.015, "white"); m.capsule(P(0.13, 0.12, -0.22), P(0.13, 0.32, -0.02), 0.014, 0.01, "white"); m.ellipsoid(P(0.1, 0.08, 0), (0.05, 0.2, 0.15), "c"); m.ellipsoid(P(0.1, -0.24, 0), (0.05, 0.2, 0.2), "c"); eyes(m, P, 0.13, 0.12, 0.07, s, 0.04, R); m.ellipsoid(P(0.15, -0.01, 0), (0.02, 0.02 + 0.05 * g, 0.05), "eye")
    for z in (-1, 1): e = P(0.2 + 0.45 * g, 0.05 + 0.3 * max(-s.atk, 0), 0.5 * z); m.capsule(P(0, 0.12, 0.42 * z), e, 0.045, 0.04, "gold"); m.sphere(e, 0.07, "a"); [m.capsule(e, e + V(0.13, 0.05 * (q - 1), 0.03 * z), 0.025, 0.008, "a") for q in range(3)]
    m.ellipsoid(P(0, 0.76, 0), (0.07, 0.14, 0.12), "gold"); m.sphere(P(0.05, 0.78, 0), 0.06, "glow"); walkers(m, P, s, x, -0.6, 0.18, 0.04, (0.13, 0.05, 0.08), "gold", "gold"); m.hd, m.bk = (P(0, 0.85, 0), R, 0.16), (P(-0.1, 0, 0), R, 0.3); return m


def windbull(s):
    m, x, y, R, P = body(s, 0.68, 0.5, 0.02, 0.4); g = max(s.atk, 0)
    m.ellipsoid(P(0.1, 0.08, 0), (0.42, 0.38, 0.36), "a", R=R); m.ellipsoid(P(-0.3, 0, 0), (0.36, 0.3, 0.3), "a", R=R, k=0.05); m.torus(P(-0.12, 0.05, 0), 0.34, 0.03, "metal", axis=R @ V(1, 0, 0))
    for z in (-1, 1): [m.sphere(P(-0.35 + 0.14 * q, -0.08, 0.31 * z), 0.028, "gold") for q in range(5)]
    H = P(0.56, 0.02 - 0.12 * g, 0); Q = frame(H, R); m.ellipsoid(H, (0.24, 0.22, 0.21), "a", k=0.04); m.ellipsoid(Q(0.2, -0.08, 0), (0.13, 0.12, 0.15), "c"); m.torus(Q(0.33, -0.12, 0), 0.07, 0.018, "gold", axis=V(1, 0.4, 0)); eyes(m, Q, 0.15, 0.09, 0.14, s, 0.045, R)
    for z in (-1, 1): m.capsule(Q(0, 0.14, 0.15 * z), Q(0.04, 0.2, 0.42 * z), 0.07, 0.055, "white"); m.capsule(Q(0.04, 0.2, 0.42 * z), Q(0.26, 0.42, 0.46 * z), 0.055, 0.01, "white"); m.sphere(Q(0.28, -0.07, 0.07 * z), 0.03, "eye")
    k = P(-0.12, 0.5, 0); m.cyl(P(-0.12, 0.3, 0), k, 0.035, "gold"); t = TAU * s.t * (1 if s.walk or g else 0.25)
    for q in (-1, 1): m.torus(k + V(0.14 * math.cos(t) * q, 0.12, 0.14 * math.sin(t) * q), 0.11, 0.035, "gold", axis=V(-math.sin(t), 0, math.cos(t)))
    for xx in (0.24, -0.4):
        for z in (-1, 1): lf, sw = legs(s, (z > 0) ^ (xx > 0)); f = V(x + xx + sw, 0.07 + lf, 0.24 * z); m.capsule(P(xx, -0.18, 0.22 * z), f, 0.09, 0.06, "a"); m.cyl(f - V(0, 0.06, 0), f + V(0, 0.04, 0), 0.09, "b")
    m.capsule(P(-0.62, 0.1, 0), P(-0.86, -0.2 + 0.08 * s.s, 0.06), 0.03, 0.025, "a"); m.sphere(P(-0.88, -0.24 + 0.08 * s.s, 0.06), 0.07, "glow"); m.hd, m.bk = (Q(0, 0.2, 0), R, 0.2), (P(-0.2, 0.3, 0), R, 0.3); return m


def ballasttoad(s):
    m, x, y, R, P = body(s, 0.5, 0.3, 0.04); g = max(s.atk, 0); p = 1 + 0.05 * s.s
    m.ellipsoid(P(0, 0.02, 0), (0.46 * p, 0.42 * p, 0.48 * p), "a", R=R); m.ellipsoid(P(0.16, -0.08, 0), (0.36 * p, 0.31 * p, 0.38 * p), "c", R=R)
    for a, b, c in ((-0.2, 0.33, 0.15), (-0.05, 0.39, -0.2), (-0.32, 0.18, -0.2), (-0.38, 0.1, 0.14), (0.02, 0.41, 0.06)): m.sphere(P(a, b, c), 0.07, "glow")
    m.capsule(P(0.41, 0.06, -0.24), P(0.48, 0.02, 0), 0.025, 0.025, "eye"); m.capsule(P(0.41, 0.06, 0.24), P(0.48, 0.02, 0), 0.025, 0.025, "eye")
    if g > 0.3: m.capsule(P(0.44, 0.03, 0), P(0.5 + 0.6 * g, 0.1, 0), 0.06, 0.07, "b")
    for z in (-1, 1):
        e = P(0.2, 0.4, 0.2 * z); m.sphere(e, 0.13, "a"); m.sphere(e + V(0.07, 0.03, 0), 0.09, "white"); m.sphere(e + V(0.14, 0.03, 0), 0.04, "eye"); m.capsule(P(0.28, -0.2, 0.36 * z), V(x + 0.4, 0.05, 0.42 * z), 0.09, 0.05, "a"); m.ellipsoid(V(x + 0.46, 0.035, 0.42 * z), (0.13, 0.035, 0.11), "a"); m.ellipsoid(P(-0.25, -0.24, 0.4 * z), (0.26, 0.17, 0.13), "a")
        lf, sw = legs(s, (z + 1) // 2); m.ellipsoid(V(x - 0.1 + sw, 0.04 + lf, 0.5 * z), (0.2, 0.04, 0.11), "a"); m.box(P(-0.1, -0.05, 0.5 * z), (0.12, 0.13, 0.07), "b", R=R, r=0.05); m.capsule(P(-0.1, 0.1, 0.5 * z), P(-0.1, 0.38, 0.2 * z), 0.018, 0.018, "b")
    m.hd, m.bk = (P(0, 0.42, 0), R, 0.22), (P(-0.4, 0.1, 0), R, 0.3); return m


def underbed(s):
    m, x, y, R, P = body(s, 0.62, 0.2, 0.04, 0.2, 0.1); g = max(s.atk, 0); lift = 0.05 + 0.03 * s.s + 0.12 * g
    m.box(P(0, lift, 0), (0.6, 0.1, 0.4), "b", R=R, r=0.03); m.box(P(-0.02, 0.15 + lift, 0), (0.56, 0.09, 0.37), "white", R=R, r=0.07); m.box(P(0.1, 0.2 + lift, 0), (0.42, 0.08, 0.4), "a", R=R, r=0.06); m.ellipsoid(P(-0.42, 0.28 + lift, 0), (0.14, 0.08, 0.26), "white"); m.box(P(-0.62, 0.22 + lift, 0), (0.04, 0.36, 0.42), "b", R=R, r=0.04); m.box(P(0.62, 0.05 + lift, 0), (0.04, 0.2, 0.42), "b", R=R, r=0.04)
    for q in range(3): m.box(P(-0.1 + 0.2 * q, 0.285 + lift, 0.12 * (q - 1)), (0.06, 0.01, 0.06), "c", R=R)
    m.ellipsoid(V(x + 0.05, 0.27, 0), (0.56, 0.26, 0.37), "eye")
    for a, b, z, r in ((0.58, 0.32, 0.16, 0.07), (0.6, 0.31, -0.12, 0.08), (0.52, 0.2, 0.02, 0.045), (0.2, 0.3, 0.38, 0.06), (0.05, 0.22, 0.39, 0.045), (0.2, 0.3, -0.38, 0.06)): m.sphere(V(x + a, b, z), r, "glow"); m.sphere(V(x + a + (0.05 if abs(z) < 0.3 else 0), b, z + (0 if abs(z) < 0.3 else 0.045 * np.sign(z))), r * 0.45, "eye")
    for q in range(7): m.capsule(V(x + 0.6, 0.16, -0.24 + 0.08 * q), V(x + 0.63, 0.07, -0.24 + 0.08 * q), 0.028, 0.006, "white")
    for z in (-1, 1):
        e = V(x + 0.8 + 0.35 * g, 0.12 + 0.35 * max(-s.atk, 0), 0.42 * z); m.capsule(V(x + 0.4, 0.2, 0.3 * z), e, 0.07, 0.06, "eye"); [m.capsule(e, e + V(0.17, -0.05, 0.08 * (q - 1)), 0.04, 0.012, "c") for q in range(3)]
        for xx in (-0.55, 0.55): lf, _ = legs(s, (z > 0) ^ (xx > 0)); m.cyl(V(x + xx, lf, 0.36 * z), P(xx, lift, 0.36 * z), 0.045, "b")
    m.hd, m.bk = (P(-0.42, 0.35, 0), R, 0.2), (P(-0.6, 0.2, 0), R, 0.3); return m


def choirone(s):
    m, x, y, R, P = body(s, 0.72, 0.25, 0.02, 0.5); m.cyl(P(0, -0.68, 0), P(0, 0.2, 0), 0.5, "a", r2=0.36); m.ellipsoid(P(0, 0.2, 0), (0.36, 0.2, 0.46), "a", R=R); m.box(P(0.36, -0.2, 0), (0.04, 0.42, 0.07), "gold", R=R @ rot(pitch=-0.14)); m.box(P(0.33, -0.02, 0), (0.04, 0.05, 0.2), "gold", R=R @ rot(pitch=-0.14))
    for q in range(9): t = q * TAU / 9; m.capsule(P(0.38 * math.cos(t), 0.0, 0.4 * math.sin(t)), P(0.5 * math.cos(t), -0.66, 0.5 * math.sin(t)), 0.05, 0.06, "a")
    for q, (zz, hh, r) in enumerate(((-0.38, 0.52, 0.17), (0, 0.72, 0.21), (0.38, 0.46, 0.23))):
        op = max(0, math.sin(TAU * s.t + q * 2.1)) * 0.6 + 0.4 * max(s.atk, 0); H = P(0.08, hh + 0.04 * math.sin(TAU * s.t + q * 2.1), zz * 1.05); m.capsule(P(0, 0.2, zz * 0.7), H, 0.1, 0.09, "b"); m.torus(P(0.03, 0.27, zz * 0.75), 0.14, 0.05, "white", axis=R @ V(0, 1, 0)); m.sphere(H, r, "b"); Q = frame(H, R)
        eyes(m, Q, r * 0.85, r * 0.3, r * 0.42, s, 0.035, R); m.ellipsoid(Q(r * 0.92, -r * 0.35, 0), (0.05, 0.03 + 0.07 * op, 0.05 + 0.02 * op), "eye"); (m.ellipsoid(Q(-0.02, r * 0.6, 0), (r, r * 0.7, r * 1.04), "c"), m.sphere(Q(-0.02, r * 1.4, 0), 0.05, "c")) if q != 1 else [m.capsule(Q(-0.02, r * 0.7, 0), Q(0.13 * math.cos(k), r * 1.6, 0.16 * math.sin(k)), 0.04, 0.012, "c") for k in range(7)]
    e = P(0.48, 0.0, 0); m.box(e, (0.05, 0.13, 0.22), "white", R=R @ rot(pitch=0.5), r=0.01)
    for z in (-1, 1): m.capsule(P(0.1, 0.14, 0.42 * z), P(0.42, -0.04, 0.22 * z), 0.09, 0.07, "a"); m.sphere(P(0.45, -0.03, 0.22 * z), 0.06, "b")
    m.hd, m.bk = (P(0.08, 1.0, 0), R, 0.2), (P(-0.35, 0, 0), R, 0.3); return m


def coldcousin(s):
    m, x, y, R, P = body(s, 0.84, 0.35, 0.03); g = swing(s); m.ellipsoid(P(0, 0, 0), (0.44, 0.52, 0.5), "a", R=R); m.ellipsoid(P(0.17, -0.06, 0), (0.32, 0.38, 0.36), "white", R=R)
    for q in range(16): t = q * 2.4; u = -0.4 + 0.055 * q; r = 0.46 * math.sqrt(max(0.05, 1 - u * u * 2.4)); m.capsule(P(r * 0.85 * math.cos(t), u, r * math.sin(t)), P(r * 1.15 * math.cos(t), u - 0.16, r * 1.25 * math.sin(t)), 0.08, 0.02, "a", k=0.03)
    H = P(0.2, 0.52, 0); Q = frame(H, R); m.ellipsoid(H, (0.26, 0.26, 0.28), "a", k=0.05); m.ellipsoid(Q(0.14, -0.02, 0), (0.17, 0.17, 0.2), "b"); eyes(m, Q, 0.27, 0.05, 0.08, s, 0.045, R); m.ellipsoid(Q(0.29, -0.1, 0), (0.04, 0.03 + 0.05 * max(s.atk, 0), 0.1), "eye")
    for z in (-1, 1): m.capsule(Q(0.3, -0.12, 0.06 * z), Q(0.31, -0.02, 0.07 * z), 0.02, 0.006, "white"); m.capsule(Q(-0.02, 0.18, 0.17 * z), Q(-0.05, 0.44, 0.34 * z), 0.07, 0.012, "glow"); e = P(0.35 + 0.4 * max(g, 0), -0.18 + 0.7 * max(-g, 0), 0.6 * z); m.capsule(P(0, 0.26, 0.42 * z), e, 0.17, 0.13, "a"); m.sphere(e, 0.16, "b"); [m.capsule(e + V(0.1, -0.02, 0.07 * (q - 1)), e + V(0.24, -0.08, 0.08 * (q - 1)), 0.035, 0.01, "glow") for q in range(3)]
    m.torus(P(0.1, 0.32, 0), 0.3, 0.075, "c", axis=R @ V(0.2, 1, 0)); m.capsule(P(0.36, 0.26, 0.14), P(0.44, -0.12 + 0.04 * s.s, 0.2), 0.08, 0.07, "c"); [m.sphere(P(0.42 + 0.02 * q, 0.1 - 0.1 * q, 0.2), 0.035, "white") for q in range(2)]
    walkers(m, P, s, x, -0.4, 0.26, 0.16, (0.24, 0.09, 0.16), "a", "b"); m.hd, m.bk = (Q(0, 0.3, 0), R, 0.24), (P(-0.42, 0.1, 0), R, 0.35); return m


def formbeetle(s):
    m, x, y, R, P = body(s, 0.42, 0.3, 0.02); g = max(s.atk, 0); m.ellipsoid(P(-0.1, 0.05, 0), (0.5, 0.33, 0.42), "a", R=R); m.capsule(P(0.25, 0.34, 0), P(-0.58, 0.14, 0), 0.02, 0.02, "eye")
    for q, (a, b, z, t) in enumerate(((0.05, 0.36, 0.17, 0.3), (-0.22, 0.34, -0.14, -0.4), (-0.35, 0.24, 0.2, 0.9), (0.1, 0.33, -0.22, 0.1), (-0.02, 0.22, 0.36, 0.6), (-0.1, 0.24, -0.36, 0.2))): D_ = R @ rot(yaw=t, roll=0.9 * z / 0.36); m.box(P(a, b, z), (0.13, 0.012, 0.1), "white", R=D_); m.box(P(a, b, z) + D_ @ V(0, 0.016, 0), (0.09, 0.006, 0.012), "eye", R=D_); m.sphere(P(a, b, z) + D_ @ V(-0.07, 0.02, 0.05), 0.03, "glow")
    H = P(0.42, 0.04, 0); Q = frame(H, R); m.ellipsoid(H, (0.2, 0.19, 0.24), "b"); eyes(m, Q, 0.15, 0.08, 0.13, s, 0.05, R)
    for z in (-1, 1):
        m.torus(Q(0.2, 0.08, 0.13 * z), 0.075, 0.015, "gold", axis=V(1, 0, 0)); m.capsule(Q(0.1, -0.08, 0.1 * z), Q(0.36, -0.1, (0.2 - 0.1 * g) * z), 0.045, 0.02, "metal"); m.capsule(Q(0.36, -0.1, (0.2 - 0.1 * g) * z), Q(0.46, -0.08, (0.06 - 0.03 * g) * z), 0.03, 0.01, "metal"); m.capsule(Q(0.05, 0.16, 0.08 * z), Q(0.22, 0.42 + 0.03 * s.s * z, 0.2 * z), 0.015, 0.012, "b"); m.sphere(Q(0.22, 0.43 + 0.03 * s.s * z, 0.2 * z), 0.035, "gold")
        for q in range(3): u = TAU * (s.t + q / 3 + (z > 0) * 0.5); st, lf = (0.09 * math.sin(u), 0.09 * max(0, math.cos(u))) if s.walk else (0, 0); hip = P(0.18 - 0.26 * q, -0.1, 0.32 * z); kn = hip + V(0, 0.14 + lf, 0.2 * z); m.capsule(hip, kn, 0.045, 0.035, "b"); m.capsule(kn, V(hip[0] + st, 0.03 + lf, (abs(hip[2]) + 0.32) * z), 0.035, 0.012, "b")
    m.cyl(Q(-0.02, 0.17, 0), Q(-0.02, 0.2, 0), 0.23, "eye"); m.cyl(Q(-0.02, 0.19, 0), Q(-0.02, 0.36, 0), 0.15, "eye"); m.hd, m.bk = (Q(0, 0.3, 0), R, 0.17), (P(-0.3, 0.3, 0), R, 0.3); return m


def ferryeater(s):
    m, x, y, R, P = body(s, 0.42, 0.25, 0.04, 0.4); g = max(s.atk, 0); op = 1 + 0.08 * s.s + 0.25 * g
    m.ellipsoid(P(-0.12, 0, 0), (0.5, 0.36, 0.52), "a", R=R); m.torus(P(0.26, 0.12, 0), 0.32 * op, 0.11, "b", axis=R @ V(1, 0.35, 0)); m.ellipsoid(P(0.24, 0.11, 0), (0.1, 0.3 * op, 0.32 * op), "eye", R=R @ rot(pitch=0.34))
    for q in range(12): t = q * TAU / 12 + TAU * s.t / 12; c = V(-0.34 * 0.32 * math.cos(t), 0.3 * math.cos(t), 0.3 * math.sin(t)) * op; m.capsule(P(0.31 + c[0], 0.13 + c[1], c[2]), P(0.35 + c[0] * 0.6, 0.12 + c[1] * 0.6, c[2] * 0.6), 0.045, 0.01, "white")
    for q in range(8): t = TAU * (s.t + q / 8); r = 0.24 * (1 - q / 9); m.sphere(P(0.33, 0.11 + r * math.cos(t * 1), r * math.sin(t)), 0.03, "glow")
    for z in (-1, 1): e = P(0.0, 0.46 + 0.02 * s.s, 0.28 * z); m.capsule(P(-0.05, 0.25, 0.25 * z), e, 0.09, 0.08, "a"); m.sphere(e, 0.12, "white"); m.sphere(e + V(0.09, 0.01, 0), 0.055, "eye"); m.capsule(e + V(0.04, 0.12, 0.09 * z), e + V(0.1, 0.09, -0.06 * z), 0.025, 0.02, "b"); m.ellipsoid(P(-0.2, -0.08, (0.62 + 0.06 * s.c) * z), (0.22, 0.05, 0.2), "c", R=R @ rot(roll=0.4 * s.s * z))
    for q in range(5): m.capsule(P(-0.35 - 0.04 * q, 0.3 - 0.08 * q, 0), P(-0.5 - 0.06 * q, 0.48 - 0.12 * q, 0), 0.05, 0.015, "c")
    m.capsule(P(-0.55, -0.05, 0), P(-0.92, 0.12, 0.12 * s.s), 0.14, 0.05, "a"); m.ellipsoid(P(-1.0, 0.18, 0.14 * s.s), (0.12, 0.2, 0.05), "c"); m.box(P(-0.18, 0.4, 0), (0.2, 0.05, 0.1), "metal", R=R @ rot(roll=0.2), r=0.03); m.cyl(P(-0.2, 0.43, 0), P(-0.22, 0.64, 0.02), 0.05, "glow"); m.hd, m.bk = (P(-0.1, 0.5, 0), R, 0.2), (P(-0.5, 0.2, 0), R, 0.3); return m


def mitten(s):
    m, x, y, R, P = body(s, 0.6, 0.35, 0.04, 0.5, 0.25); g = max(s.atk, 0); cl = 0.1 + 0.24 * g
    m.ellipsoid(P(0, 0.12, 0), (0.24, 0.42, 0.34), "a", R=R); m.ellipsoid(P(0.05 + cl * 0.5, 0.42, 0), (0.2, 0.22, 0.3), "a", R=R, k=0.05); m.capsule(P(0.05, 0, 0.26), P(0.12 + cl, 0.22, 0.5), 0.13, 0.1, "a", k=0.05); m.cyl(P(0, -0.42, 0), P(0, -0.2, 0), 0.29, "white", r2=0.27)
    for q in range(12): t = q * TAU / 12; m.capsule(P(0.29 * math.cos(t), -0.42, 0.29 * math.sin(t)), P(0.28 * math.cos(t), -0.22, 0.28 * math.sin(t)), 0.035, 0.035, "white")
    for q in range(5): z = -0.2 + 0.1 * q; m.box(P(0.235, 0.0 + 0.05 * (q % 2), z), (0.02, 0.03, 0.035), "c", R=R); m.box(P(0.21, 0.36 + 0.05 * (q % 2), z), (0.05, 0.03, 0.035), "c", R=R)
    eyes(m, P, 0.235, 0.19, 0.11, s, 0.055, R); m.ellipsoid(P(0.24, 0.09, 0), (0.03, 0.02 + 0.05 * g, 0.07), "eye"); m.capsule(P(-0.2, -0.3, -0.2), P(-0.42, -0.52, -0.3 + 0.08 * s.s), 0.025, 0.025, "glow"); m.sphere(P(-0.44, -0.54, -0.3 + 0.08 * s.s), 0.06, "glow")
    walkers(m, P, s, x, -0.4, 0.15, 0.05, (0.13, 0.055, 0.09), "c", "c"); m.hd, m.bk = (P(0, 0.6, 0), R, 0.2), (P(-0.22, 0.1, 0), R, 0.24); return m


def hugcactus(s):
    m, x, y, R, P = body(s, 0.75, 0.25, 0.02, 0.4, 0.2, 0.1); g = max(s.atk, 0); m.capsule(P(0, -0.48, 0), P(0, 0.42, 0), 0.31, 0.27, "a")
    for q in range(8):
        t = q * TAU / 8; m.capsule(P(0.3 * math.cos(t), -0.45, 0.3 * math.sin(t)), P(0.27 * math.cos(t), 0.45, 0.27 * math.sin(t)), 0.055, 0.05, "a")
        for k in range(4): b = P(0.35 * math.cos(t), -0.36 + 0.25 * k, 0.35 * math.sin(t)); m.capsule(b, b + R @ V(0.09 * math.cos(t), 0.02, 0.09 * math.sin(t)), 0.012, 0.004, "white")
    for z in (-1, 1): el = P(0.16 + 0.1 * g, 0.02, (0.6 - 0.12 * g) * z); e = P(0.36 + 0.3 * g, 0.36 - 0.12 * g + 0.03 * s.s, (0.62 - 0.4 * g) * z); m.capsule(P(0, 0.0, 0.26 * z), el, 0.13, 0.13, "a"); m.capsule(el, e, 0.13, 0.12, "a"); [m.capsule(el + (e - el) * 0.3 * k, el + (e - el) * 0.3 * k + V(0.02, 0.04, 0.2 * z), 0.012, 0.004, "white") for k in range(4)]; m.ellipsoid(e + V(0, 0.13, 0), (0.09, 0.06, 0.09), "c")
    eyes(m, P, 0.27, 0.28, 0.12, s, 0.06, R); m.capsule(P(0.3, 0.14, -0.1), P(0.32, 0.09, 0), 0.02, 0.02, "eye"); m.capsule(P(0.32, 0.09, 0), P(0.3, 0.14, 0.1), 0.02, 0.02, "eye"); [m.ellipsoid(P(0.27, 0.17, 0.18 * z), (0.03, 0.03, 0.05), "c") for z in (-1, 1)]
    for q in range(8): t = q * TAU / 8; m.ellipsoid(P(0.13 * math.cos(t), 0.73, 0.13 * math.sin(t)), (0.08, 0.07, 0.08), "c")
    m.sphere(P(0, 0.78, 0), 0.08, "glow"); m.cyl(V(x, 0.02, 0), V(x, 0.24, 0), 0.3, "b", r2=0.4); m.torus(V(x, 0.25, 0), 0.4, 0.045, "b", axis=V(0, 1, 0)); m.hd, m.bk = (P(0, 0.72, 0), R, 0.2), (P(-0.3, 0.1, 0), R, 0.3); return m


def weathercock(s):
    m, x, y, R, P = body(s, 0.98, 0.3, 0.03, 0.5); g = max(s.atk, 0); th = 0.05; m.ellipsoid(P(0, 0, 0), (0.36, 0.28, th + 0.06), "gold", R=R); m.capsule(P(0.18, 0.08, 0), P(0.36, 0.42, 0), 0.16, 0.1, "gold", k=0.04)
    for q in range(5): t = 1.6 + q * 0.32; m.capsule(P(-0.2, 0.05, 0), P(-0.24 + 0.62 * math.cos(t + 0.5), 0.1 + 0.58 * math.sin(t + 0.5) - 0.02 * q, 0), 0.09, 0.03, "a" if q % 2 else "gold")
    H = P(0.38 + 0.12 * g, 0.5, 0); Q = frame(H, R); m.sphere(H, 0.13, "gold"); m.capsule(Q(0.1, 0, 0), Q(0.3, -0.03, 0), 0.055, 0.01, "c"); eyes(m, Q, 0.06, 0.03, 0.1, s, 0.035, R); [m.sphere(Q(-0.08 + 0.08 * q, 0.13 + 0.03 * (q == 1), 0), 0.06, "c") for q in range(3)]; m.ellipsoid(Q(0.1, -0.13, 0), (0.05, 0.08, 0.03), "c")
    for z in (-1, 1): m.ellipsoid(P(-0.05, 0.05, (0.12 + 0.1 * g) * z), (0.24, 0.14, 0.03), "a", R=R @ rot(roll=0.6 * g * z))
    m.cyl(P(0, -0.92, 0), P(0, -0.2, 0), 0.035, "metal"); m.sphere(P(0, -0.42, 0), 0.08, "metal"); k = 0.0
    m.capsule(P(-0.6, -0.42, 0), P(0.6, -0.42, 0), 0.022, 0.022, "metal"); m.cyl(P(0.58, -0.42, 0), P(0.78, -0.42, 0), 0.09, "glow", r2=0.01); [m.box(P(-0.6, -0.42 + 0.06 * q, 0), (0.08, 0.02, 0.02), "glow", R=R @ rot(pitch=0.5 * q)) for q in (-1, 1)]
    m.capsule(P(0, -0.55, -0.4), P(0, -0.55, 0.4), 0.018, 0.018, "metal"); [m.box(P(0, -0.55, 0.42 * z), (0.02, 0.07, 0.05), "b", R=R) for z in (-1, 1)]; m.ellipsoid(V(x, 0.05, 0), (0.2 + k, 0.07, 0.2), "b"); m.hd, m.bk = (Q(0, 0.18, 0), R, 0.14), (P(-0.3, 0.1, 0), R, 0.2); return m


def narrator(s):
    m, x, y, R, P = body(s, 0.75, 0.3, 0.05, 0.5, 0.25); g = swing(s); m.box(P(0, 0, 0), (0.12, 0.44, 0.34), "b", R=R, r=0.04); m.box(P(0.02, 0, 0.03), (0.09, 0.41, 0.34), "white", R=R, r=0.02); m.box(P(0.13, 0, 0), (0.025, 0.46, 0.36), "a", R=R, r=0.02); m.box(P(-0.13, 0, 0), (0.025, 0.46, 0.36), "a", R=R, r=0.02)
    for a in (-1, 1):
        for b in (-1, 1): m.sphere(P(0.15, 0.4 * a, 0.3 * b), 0.05, "gold")
    eyes(m, P, 0.16, 0.12, 0.13, s, 0.065, R); [m.torus(P(0.19, 0.12, 0.13 * z), 0.1, 0.018, "gold", axis=R @ V(1, 0, 0)) for z in (-1, 1)]; m.ellipsoid(P(0.16, -0.14, 0), (0.03, 0.04 + 0.07 * max(s.atk, 0) + 0.02 * s.s, 0.12), "eye"); [m.capsule(P(0.17, -0.06, 0.01 * z), P(0.18, -0.1, 0.19 * z), 0.035, 0.012, "c") for z in (-1, 1)]
    m.box(P(0.02, 0.52, 0.08), (0.01, 0.12, 0.04), "glow", R=R); e = P(0.3 + 0.3 * max(g, 0), 0.05 + 0.3 * max(-g, 0), 0.5); m.capsule(P(0, 0.05, 0.36), e, 0.05, 0.045, "b"); m.sphere(e, 0.08, "white"); D_ = unit(V(-0.35 + 0.9 * max(g, 0) * -1, 1, 0.1)); m.capsule(e - D_ * 0.28, e + D_ * 0.25, 0.02, 0.02, "gold")
    for q in range(6): u = e + D_ * (0.25 + 0.12 * q); m.ellipsoid(u, (0.1 - 0.008 * q, 0.09, 0.025), "c")
    e = P(0.2, 0.0, -0.52); m.capsule(P(0, 0.05, -0.36), e, 0.05, 0.045, "b"); m.sphere(e, 0.08, "white"); m.cyl(e + V(0.08, -0.05, 0), e + V(0.08, 0.1, 0), 0.08, "eye"); walkers(m, P, s, x, -0.42, 0.16, 0.045, (0.15, 0.055, 0.09), "eye", "eye"); m.hd, m.bk = (P(0, 0.48, 0), R, 0.2), (P(-0.14, 0, 0), R, 0.3); return m


def chandelier(s):
    m, x, y, R, P = body(s, 0.78, 0.25, 0.04, 0.6, 0.15); m.sphere(P(0, 0, 0), 0.23, "gold"); m.ellipsoid(P(0, 0.22, 0), (0.12, 0.2, 0.12), "gold"); m.torus(P(0, 0.44, 0), 0.08, 0.03, "gold", axis=V(0, 0, 1)); m.ellipsoid(P(0, -0.3, 0), (0.12, 0.16, 0.12), "a"); m.sphere(P(0, -0.5, 0), 0.06, "a")
    for q in range(8):
        t = q * TAU / 8 + TAU / 16; c, d = math.cos(t), math.sin(t); u = TAU * (s.t + q * 0.37); lf, st = (0.1 * max(0, math.cos(u)), 0.09 * math.sin(u)) if s.walk else (0.0, 0.0); rr = 0.2 * max(-s.atk, 0) * (c > 0)
        kn = P(0.5 * c, 0.22 + lf + rr, 0.5 * d); ft = V(x + 0.82 * c + st + 0.2 * max(s.atk, 0) * (c > 0), 0.03 + lf + rr, 0.82 * d); m.capsule(P(0.18 * c, 0.02, 0.18 * d), kn, 0.045, 0.04, "gold"); m.capsule(kn, ft, 0.035, 0.015, "gold"); m.cyl(kn, kn + V(0, 0.04, 0), 0.08, "gold"); m.cyl(kn + V(0, 0.04, 0), kn + V(0, 0.18, 0), 0.035, "white"); m.ellipsoid(kn + V(0, 0.25 + 0.015 * math.sin(u * 2), 0), (0.032, 0.065, 0.032), "glow"); m.ellipsoid(kn + V(0, -0.12, 0), (0.03, 0.07, 0.03), "a")
        m.capsule(P(0.5 * c, 0.15, 0.5 * d), P(0.42 * math.cos(t + 0.39), 0.02, 0.42 * math.sin(t + 0.39)), 0.014, 0.014, "a")
    for a, z, r in ((0.2, 0.09, 0.055), (0.2, -0.09, 0.055), (0.16, 0.17, 0.035), (0.16, -0.17, 0.035)): m.sphere(P(a, 0.08, z), r, "glow"); m.sphere(P(a + 0.04, 0.08, z), r * 0.5, "eye")
    for z in (-1, 1): m.capsule(P(0.2, -0.08, 0.06 * z), P(0.27, -0.2, 0.04 * z), 0.03, 0.008, "a")
    m.hd, m.bk = (P(0, 0.4, 0), R, 0.15), (P(-0.2, 0.1, 0), R, 0.2); return m


def badpenny(s):
    m, x, y, R, P = body(s, 0.72, 0.4, 0.04, 0.55, 0.3); R = R @ rot(yaw=0.18 * s.s * (1 - s.walk)); P = frame(V(x, y, 0), R); g = max(s.atk, 0); m.cyl(P(-0.08, 0, 0), P(0.08, 0, 0), 0.5, "a"); m.torus(P(0.07, 0, 0), 0.46, 0.05, "b", axis=R @ V(1, 0, 0)); m.torus(P(-0.07, 0, 0), 0.46, 0.05, "b", axis=R @ V(1, 0, 0))
    for q in range(20): t = q * TAU / 20; m.box(P(0, 0.5 * math.cos(t), 0.5 * math.sin(t)), (0.09, 0.03, 0.03), "b", R=R, r=0.01)
    m.ellipsoid(P(0.08, 0.02, 0.02), (0.07, 0.28, 0.2), "c", R=R); m.capsule(P(0.12, 0.0, 0.18), P(0.12, -0.02, 0.29), 0.05, 0.03, "c"); m.ellipsoid(P(0.1, -0.3, 0), (0.05, 0.1, 0.24), "c", R=R); [m.capsule(P(0.13, 0.26, -0.12 + 0.08 * q), P(0.13, 0.38, -0.14 + 0.1 * q), 0.03, 0.01, "gold") for q in range(4)]
    eyes(m, P, 0.15, 0.07, 0.09, s, 0.05, R); m.ellipsoid(P(0.15, -0.12, 0.03), (0.02, 0.02 + 0.05 * g, 0.09), "eye"); m.capsule(P(0.14, 0.17, 0.15), P(0.16, 0.13, 0.04), 0.02, 0.02, "eye"); m.box(P(-0.13, 0, 0), (0.02, 0.2, 0.05), "gold", R=R); [m.box(P(-0.13, 0.12 - 0.12 * q, 0), (0.02, 0.03, 0.14), "gold", R=R) for q in range(3)]
    for z in (-1, 1): e = P(0.2 + 0.35 * g, -0.05 + 0.4 * max(-s.atk, 0), 0.64 * z); m.capsule(P(0, 0, 0.5 * z), e, 0.04, 0.04, "eye"); m.sphere(e, 0.09, "white")
    walkers(m, P, s, x, -0.46, 0.16, 0.04, (0.15, 0.06, 0.09), "eye", "glow"); m.hd, m.bk = (P(0, 0.5, 0), R, 0.2), (P(-0.12, 0, 0), R, 0.3); return m


def sketchdragon(s):
    m, x, y, R, P = body(s, 0.66, 0.35, 0.025, 0.5); g = max(s.atk, 0); m.ellipsoid(P(-0.05, 0, 0), (0.44, 0.32, 0.3), "white", R=R); m.ellipsoid(P(0.08, -0.08, 0), (0.33, 0.24, 0.24), "c", R=R); m.capsule(P(0.28, 0.08, 0), P(0.5, 0.48 - 0.1 * g, 0), 0.17, 0.12, "white", k=0.05)
    H = P(0.6 + 0.15 * g, 0.6 - 0.12 * g, 0); Q = frame(H, R); m.ellipsoid(H, (0.2, 0.16, 0.17), "white", k=0.04); m.capsule(Q(0.12, -0.01, 0), Q(0.36, -0.04, 0), 0.11, 0.08, "white"); m.ellipsoid(Q(0.26, -0.13 - 0.05 * g, 0), (0.15, 0.045, 0.08), "c"); eyes(m, Q, 0.13, 0.09, 0.11, s, 0.05, R); [m.sphere(Q(0.42, 0.02, 0.045 * z), 0.022, "eye") for z in (-1, 1)]
    if g > 0.3: m.capsule(Q(0.42, -0.08, 0), Q(0.8, -0.14, 0), 0.06, 0.14, "glow")
    for z in (-1, 1):
        m.capsule(Q(-0.04, 0.12, 0.09 * z), Q(-0.18, 0.36, 0.14 * z), 0.04, 0.012, "a"); w = P(-0.28, 0.72 + 0.14 * s.s, 0.56 * z); b = P(-0.1, 0.2, 0.18 * z); m.capsule(b, w, 0.025, 0.02, "eye")
        for q in range(3): t = P(-0.55 + 0.2 * q, 0.2 + 0.06 * s.s, (0.95 - 0.16 * q) * z); m.capsule(w, t, 0.018, 0.012, "eye"); m.ellipsoid((w + t + b) / 3, (0.14, 0.02, 0.17), "a" if (z > 0 or q == 0) else "white", R=R @ rot(roll=-0.5 * z))
        for xx in (0.16, -0.28): lf, sw = legs(s, (z > 0) ^ (xx > 0)); f = V(x + xx + sw, 0.06 + lf, 0.24 * z); m.capsule(P(xx, -0.14, 0.2 * z), f, 0.1, 0.06, "white"); m.ellipsoid(f + V(0.05, 0, 0), (0.13, 0.055, 0.09), "white")
    for q in range(7): u = q / 6; b = P(0.25 - 0.7 * u, 0.3 - 0.05 * u, 0); m.capsule(b, b + V(-0.05, 0.14, 0), 0.05, 0.01, "a")
    a = P(-0.45, -0.02, 0)
    for q in range(5): b = P(-0.6 - 0.12 * q, -0.1 + 0.05 * q * q * 0.4, 0.08 * math.sin(q + TAU * s.t)); m.capsule(a, b, 0.14 - 0.025 * q, 0.115 - 0.025 * q, "white" if q < 3 else "eye", k=0.02); a = b
    D_ = unit(V(0.2, 1, 0.3)); e = P(-0.1, 0.3, 0.0); m.cyl(e, e + D_ * 0.5, 0.045, "gold"); m.cyl(e + D_ * 0.5, e + D_ * 0.58, 0.045, "metal"); m.sphere(e + D_ * 0.61, 0.05, "b"); m.hd, m.bk = (Q(0, 0.2, 0), R, 0.17), (P(-0.2, 0.3, 0), R, 0.25); return m


def bigfoot(s):
    m = KModel(); x = lunge(s, 0.12); y = 0.0 + 0.45 * max(-s.atk, 0) + (0.14 * abs(s.s) if s.walk else 0); R = rot(pitch=-0.16 * max(-s.atk, 0)); P = frame(V(x, y, 0), R); m.ellipsoid(P(0.05, 0.26, 0), (0.58, 0.25, 0.36), "a", R=R); m.ellipsoid(P(-0.38, 0.28, 0), (0.28, 0.28, 0.29), "a", R=R, k=0.05); m.capsule(P(-0.32, 0.36, 0), P(-0.34, 1.2, 0), 0.26, 0.31, "a", k=0.08)
    for q in range(5): z = 0.3 - 0.145 * q; r = 0.125 if q == 4 else 0.085; e = P(0.62 - 0.05 * abs(q - 3.4) * 1.2, 0.18 + 0.03 * math.sin(TAU * s.t + q), z); m.sphere(e, r, "a"); m.ellipsoid(e + V(0.05, r * 0.6, 0), (r * 0.65, r * 0.35, r * 0.6), "c")
    m.cyl(P(-0.34, 1.12, 0), P(-0.34, 1.62, 0), 0.36, "b", r2=0.4); m.torus(P(-0.34, 1.12, 0), 0.36, 0.05, "b", axis=V(0, 1, 0)); [m.box(P(-0.0 + 0.04, 1.36, 0.12 * q), (0.03, 0.1, 0.03), "glow", R=R) for q in (-1, 0, 1)]
    for q in range(9): t = q * TAU / 9; b = P(-0.33 + 0.27 * math.cos(t), 0.66 + 0.1 * (q % 4), 0.27 * math.sin(t)); m.capsule(b, b + V(0.07 * math.cos(t), -0.07, 0.07 * math.sin(t)), 0.015, 0.006, "eye")
    m.box(P(0.0, 0.47, 0.12), (0.12, 0.02, 0.04), "white", R=R @ rot(yaw=0.7), r=0.01); m.box(P(0.0, 0.475, 0.12), (0.04, 0.022, 0.12), "white", R=R @ rot(yaw=0.7), r=0.01); m.hd, m.bk = (P(-0.34, 1.7, 0), R, 0.3), (P(-0.6, 0.4, 0), R, 0.3); return m


def shadowman(s):
    m, x, y, R, P = body(s, 0.92, 0.3, 0.02, 0.45, 0.2, 0.1); g = max(s.atk, 0); m.cyl(P(0, -0.8, 0), P(0, 0.62, 0), 0.05, "b"); [m.capsule(P(0, -0.76, 0), V(x + 0.34 * math.cos(t), 0.04, 0.34 * math.sin(t)), 0.045, 0.05, "b") for t in (0.5, 0.5 + TAU / 3, 0.5 + 2 * TAU / 3)]
    for q in range(5): t = q * TAU / 5 + 0.3; a = P(0.26 * math.cos(t), 0.38 + 0.05 * (q % 2), 0.3 * math.sin(t)); m.capsule(P(0, 0.35, 0), a, 0.03, 0.03, "b"); m.sphere(a, 0.045, "gold"); w = 0.05 * math.sin(TAU * s.t + q); m.ellipsoid(a + V(0.02 * math.cos(t), -0.26, 0), (0.12, 0.2, 0.13), "a"); m.capsule(a + V(0, -0.3, 0), a + V(0.08 * math.cos(t) + w, -0.72, 0.08 * math.sin(t)), 0.13, 0.05, "a"); m.sphere(a + V(0.08 * math.cos(t), -0.2, 0.08 * math.sin(t)), 0.02, "glow"); m.sphere(a + V(0.08 * math.cos(t + 0.5), -0.2, 0.09 * math.sin(t + 0.5)), 0.02, "glow")
    H = P(0.02, 0.72, 0); Q = frame(H, R); m.sphere(H, 0.18, "c"); eyes(m, Q, 0.15, 0.03, 0.08, s, 0.05, R); m.capsule(Q(0.17, -0.08, -0.06), Q(0.17, -0.08, 0.06), 0.014, 0.014, "eye"); m.cyl(Q(0, 0.12, 0), Q(0, 0.15, 0), 0.27, "eye"); m.ellipsoid(Q(0, 0.18, 0), (0.18, 0.13, 0.18), "eye"); m.torus(Q(0, 0.16, 0), 0.18, 0.02, "glow", axis=V(0, 1, 0))
    for z in (-1, 1): e = P(0.35 + 0.35 * g, 0.12 + 0.3 * max(-s.atk, 0), 0.4 * z); m.capsule(P(0, 0.42, 0.06 * z), P(0.1, 0.2, 0.42 * z), 0.035, 0.03, "b"); m.capsule(P(0.1, 0.2, 0.42 * z), e, 0.03, 0.03, "b"); [m.capsule(e, e + V(0.14, 0.05 * (q - 1), 0.02 * q), 0.022, 0.006, "c") for q in range(3)]
    m.hd, m.bk = (Q(0, 0.25, 0), R, 0.18), (P(-0.2, 0.1, 0), R, 0.25); return m


def furnacehound(s):
    m, x, y, R, P = body(s, 0.6, 0.45, 0.025, 0.4); g = max(s.atk, 0); m.cyl(P(-0.42, 0, 0), P(0.28, 0.02, 0), 0.32, "a"); m.ellipsoid(P(-0.42, 0, 0), (0.14, 0.32, 0.32), "a", R=R); m.ellipsoid(P(0.28, 0.02, 0), (0.16, 0.34, 0.34), "a", R=R); [m.torus(P(-0.3 + 0.26 * q, 0.01, 0), 0.325, 0.03, "metal", axis=R @ V(1, 0, 0)) for q in range(3)]
    for z in (-1, 1): m.box(P(-0.06, -0.02, 0.31 * z), (0.12, 0.11, 0.03), "glow", R=R, r=0.02); [m.box(P(-0.14 + 0.08 * q, -0.02, 0.34 * z), (0.014, 0.12, 0.014), "metal", R=R) for q in range(3)]
    m.cyl(P(-0.28, 0.28, 0), P(-0.34, 0.66, 0), 0.09, "metal"); m.cyl(P(-0.34, 0.64, 0), P(-0.345, 0.7, 0), 0.13, "metal"); [m.sphere(P(-0.38 - 0.08 * q, 0.8 + 0.11 * q, 0.05 * math.sin(q + TAU * s.t)), 0.07 + 0.025 * q, "b") for q in range(3)]
    H = P(0.52, 0.2 - 0.1 * g, 0); Q = frame(H, R); m.ellipsoid(H, (0.22, 0.2, 0.2), "a", k=0.03); m.box(Q(0.24, 0.0 + 0.03 * g, 0), (0.16, 0.06, 0.11), "a", R=R, r=0.03); m.box(Q(0.22, -0.13 - 0.05 * g, 0), (0.14, 0.035, 0.1), "metal", R=R, r=0.02); m.box(Q(0.2, -0.07, 0), (0.14, 0.03 + 0.03 * g, 0.08), "glow", R=R); m.sphere(Q(0.4, 0.04, 0), 0.045, "eye")
    for q in range(4): m.capsule(Q(0.14 + 0.07 * q, -0.04, 0.1), Q(0.14 + 0.07 * q, -0.1, 0.1), 0.02, 0.006, "white"); m.capsule(Q(0.14 + 0.07 * q, -0.04, -0.1), Q(0.14 + 0.07 * q, -0.1, -0.1), 0.02, 0.006, "white")
    eyes(m, Q, 0.17, 0.11, 0.1, s, 0.045, R); [m.capsule(Q(-0.05, 0.12, 0.13 * z), Q(-0.14, 0.34, 0.17 * z), 0.07, 0.02, "metal") for z in (-1, 1)]; m.torus(P(0.38, 0.1, 0), 0.23, 0.035, "gold", axis=R @ V(1, 0.4, 0))
    for xx in (0.2, -0.36):
        for z in (-1, 1): lf, sw = legs(s, (z > 0) ^ (xx > 0)); f = V(x + xx + sw, 0.06 + lf, 0.22 * z); m.capsule(P(xx, -0.18, 0.2 * z), f, 0.065, 0.05, "metal"); m.ellipsoid(f + V(0.05, 0, 0), (0.12, 0.055, 0.08), "a")
    m.capsule(P(-0.54, 0.1, 0), P(-0.8, 0.32 + 0.05 * s.c, 0.14 * s.s), 0.04, 0.03, "metal"); m.ellipsoid(P(-0.84, 0.4, 0.14 * s.s), (0.06, 0.11, 0.06), "glow"); m.hd, m.bk = (Q(0, 0.2, 0), R, 0.18), (P(-0.1, 0.3, 0), R, 0.3); return m


def magnetcrab(s):
    m, x, y, R, P = body(s, 0.42, 0.25, 0.02, 0.4); g = max(s.atk, 0); m.ellipsoid(P(0, 0, 0), (0.36, 0.23, 0.48), "metal", R=R); m.ellipsoid(P(-0.02, 0.1, 0), (0.28, 0.2, 0.38), "metal", R=R)
    for z, mt in ((1, "a"), (-1, "c")):
        m.ellipsoid(P(-0.02, 0.16, 0.2 * z), (0.22, 0.14, 0.18), mt, R=R); m.sphere(P(0.0, 0.3, 0.2 * z), 0.05, "glow"); e = P(0.34 + 0.2 * g, 0.2 + 0.2 * max(-s.atk, 0), 0.6 * z); m.capsule(P(0.08, 0.04, 0.4 * z), e, 0.09, 0.1, "metal")
        n = 9; pts = [e + V(0.3 - 0.24 * math.sin(math.pi * q / (n - 1)), 0.0, 0) + V(0, 0.2 * math.cos(math.pi * q / (n - 1)), 0) for q in range(n)]
        for q in range(n - 1): m.capsule(pts[q], pts[q + 1], 0.09, 0.09, mt)
        for p in (pts[0], pts[-1]): m.capsule(p, p + V(0.16, 0, 0), 0.09, 0.09, mt); m.capsule(p + V(0.17, 0, 0), p + V(0.27, 0, 0), 0.092, 0.092, "white")
        for q in range(3): u = TAU * (s.t + q / 3 + (z > 0) * 0.5); st, lf = (0.09 * math.sin(u), 0.08 * max(0, math.cos(u))) if s.walk else (0, 0); hip = P(-0.02 - 0.14 * q, -0.05, 0.38 * z); kn = hip + V(-0.04 * q, 0.15 + lf, 0.2 * z); m.capsule(hip, kn, 0.045, 0.035, "metal"); m.capsule(kn, V(hip[0] + st - 0.05 * q, 0.02 + lf, (abs(hip[2]) + 0.36) * z), 0.035, 0.01, mt)
        c = P(0.3, 0.34, 0.12 * z); m.capsule(P(0.24, 0.08, 0.1 * z), c, 0.025, 0.02, "metal"); m.sphere(c, 0.07, "white"); m.sphere(c + V(0.05, 0, 0), 0.035, "eye")
    for q in range(8): t = q * 2.4; m.capsule(P(-0.1 + 0.2 * math.cos(t), 0.26, 0.3 * math.sin(t)), P(-0.12 + 0.26 * math.cos(t), 0.36, 0.38 * math.sin(t)), 0.018, 0.008, "b")
    m.hd, m.bk = (P(0, 0.35, 0), R, 0.2), (P(-0.3, 0.1, 0), R, 0.3); return m


def queueman(s, first=False):
    m, x, y, R, P = body(s, 0.66, 0.25, 0.03, 0.5, 0.14); g = max(s.atk, 0); m.cyl(P(0, -0.42, 0), P(0, 0.2, 0), 0.3, "a", r2=0.2); m.ellipsoid(P(0, 0.2, 0), (0.2, 0.1, 0.24), "a", R=R); m.capsule(P(0.24, -0.35, 0), P(0.19, 0.2, 0), 0.02, 0.02, "eye"); H = P(0.04, 0.44, 0); Q = frame(H, R); m.ellipsoid(H, (0.19, 0.23, 0.18), "c"); eyes(m, Q, 0.16, 0.04, 0.08, s, 0.035, R)
    m.capsule(Q(0.18, -0.09, -0.06), Q(0.18, -0.09 + 0.02 * s.s, 0.06), 0.013, 0.013, "eye"); m.cyl(Q(-0.01, 0.13, 0), Q(-0.01, 0.16, 0), 0.24, "b"); m.ellipsoid(Q(-0.01, 0.17, 0), (0.17, 0.13, 0.17), "b")
    e = P(0.28 + 0.2 * g, 0.12, -0.24); m.capsule(P(0, 0.12, -0.22), e, 0.06, 0.05, "a"); m.box(e + V(0.05, 0.1, 0), (0.02, 0.1, 0.07), "white", R=R, r=0.01); m.box(e + V(0.075, 0.1, 0), (0.008, 0.05, 0.02), "glow", R=R); e = P(0.05, -0.16, 0.36); m.capsule(P(0, 0.12, 0.22), e, 0.06, 0.05, "a"); m.box(e + V(0.02, -0.17, 0), (0.17, 0.12, 0.055), "b", R=R, r=0.02); m.sphere(e + V(0.02, -0.04, 0), 0.03, "gold")
    if first: m.cyl(Q(-0.01, 0.2, 0), Q(-0.01, 0.52, 0), 0.17, "b", r2=0.19); m.torus(Q(-0.01, 0.22, 0), 0.175, 0.025, "glow", axis=V(0, 1, 0)); m.capsule(Q(0.2, -0.05, 0), Q(0.22, -0.03, 0.17), 0.03, 0.012, "b"); m.capsule(Q(0.2, -0.05, 0), Q(0.22, -0.03, -0.17), 0.03, 0.012, "b"); T = P(0.42 + 0.5 * g, -0.1, 0.2); m.capsule(P(0.1, 0.05, 0.25), T, 0.02, 0.02, "metal"); m.ellipsoid(P(0.22, 0.0, 0.05), (0.14, 0.18, 0.16), "a")
    walkers(m, P, s, x, -0.38, 0.12, 0.05, (0.13, 0.05, 0.08), "eye", "b"); m.hd, m.bk = (Q(0, 0.25, 0), R, 0.17), (P(-0.22, 0, 0), R, 0.24); return m


def queuehead(s): return queueman(s, True)


def nestdoll(s):
    m, x, y, R, P = body(s, 0.66, 0.35, 0.02, 0.3, 0.3, 0.16); g = max(s.atk, 0); up = 0.05 * max(-s.atk, 0) + 0.14 * g; m.ellipsoid(P(0, -0.22, 0), (0.42, 0.42, 0.42), "a", R=R); m.cyl(P(0, -0.62, 0), P(0, -0.52, 0), 0.33, "b"); m.torus(P(0, 0.0, 0), 0.385, 0.03, "gold", axis=R @ V(0, 1, 0)); U = lambda a, b, c: P(a, b + up, c)
    m.ellipsoid(U(0, 0.1, 0), (0.38, 0.22, 0.38), "a", R=R); m.sphere(U(0, 0.42, 0), 0.31, "b"); m.ellipsoid(U(0.1, 0.4, 0), (0.24, 0.23, 0.23), "white"); m.sphere(U(0.12, 0.61, 0), 0.05, "gold"); Q = frame(U(0, 0.4, 0), R); eyes(m, Q, 0.29, 0.04, 0.1, s, 0.045, R); [m.ellipsoid(Q(0.29, -0.06, 0.15 * z), (0.03, 0.035, 0.045), "c") for z in (-1, 1)]; m.ellipsoid(Q(0.335, -0.09, 0), (0.02, 0.022, 0.045), "c")
    m.capsule(Q(0.27, 0.17, -0.02), Q(0.2, 0.15, 0.16), 0.045, 0.02, "eye"); m.capsule(Q(0.27, 0.17, 0.02), Q(0.2, 0.15, -0.16), 0.045, 0.02, "eye")
    if up > 0.06: m.ellipsoid(P(0, 0.05, 0), (0.33, 0.12, 0.33), "eye"); [m.sphere(P(0.31, 0.06, 0.1 * z), 0.05, "glow") for z in (-1, 1)]
    for q in range(6): t = q * TAU / 6; m.ellipsoid(P(0.38 + 0.02, -0.25 + 0.1 * math.cos(t), 0.1 * math.sin(t)), (0.03, 0.055, 0.055), "c")
    m.sphere(P(0.42, -0.25, 0), 0.05, "gold"); [m.ellipsoid(P(0.33, -0.33, 0.24 * z), (0.03, 0.09, 0.05), "glow", R=R @ rot(roll=0.7 * z)) for z in (-1, 1)]; m.hd, m.bk = (Q(0, 0.3, 0), R, 0.24), (P(-0.38, 0, 0), R, 0.3); return m


def ashhen(s):
    m, x, y, R, P = body(s, 0.52, 0.4, 0.03); g = max(s.atk, 0); fl = g + 0.4 * max(-s.atk, 0); m.ellipsoid(P(0, 0, 0), (0.4, 0.31, 0.32), "a", R=R); m.ellipsoid(P(0.18, -0.04, 0), (0.25, 0.24, 0.25), "c", R=R); m.capsule(P(0.2, 0.12, 0), P(0.34 + 0.2 * g, 0.46 - 0.15 * g, 0), 0.19, 0.12, "a", k=0.05); H = P(0.38 + 0.22 * g, 0.54 - 0.18 * g, 0); Q = frame(H, R); m.sphere(H, 0.15, "a"); m.capsule(Q(0.1, 0, 0), Q(0.27, -0.04, 0), 0.055, 0.012, "gold"); eyes(m, Q, 0.1, 0.05, 0.09, s, 0.04, R); m.ellipsoid(Q(0.13, -0.13, 0), (0.05, 0.08, 0.04), "b"); [m.ellipsoid(Q(-0.08 + 0.08 * q, 0.17 + 0.03 * s.s, 0), (0.05, 0.12, 0.04), "glow") for q in range(3)]
    for z in (-1, 1):
        for q in range(4): m.capsule(P(-0.02, 0.06, 0.28 * z), P(-0.18 - 0.1 * q, -0.06 + 0.5 * fl - 0.02 * q, (0.38 + 0.4 * fl - 0.05 * q) * z), 0.1, 0.03, ("b", "glow")[q % 2])
    for q in range(5): b = P(-0.7 + 0.02 * abs(q - 2), 0.4 - 0.1 * abs(q - 2) + 0.04 * math.sin(TAU * s.t + q), 0.16 * (q - 2)); m.capsule(P(-0.34, 0.08, 0), b, 0.09, 0.05, "b"); m.sphere(b, 0.06, "glow")
    [m.sphere(P(-0.2 + 0.18 * q, 0.42 + 0.14 * ((q * 0.37 + s.t) % 1), 0.2 * math.sin(q * 2.1)), 0.025, "glow") for q in range(5)]; walkers(m, P, s, x, -0.24, 0.13, 0.03, (0.13, 0.028, 0.1), "gold", "gold"); m.hd, m.bk = (Q(0, 0.18, 0), R, 0.15), (P(-0.2, 0.2, 0), R, 0.25); return m


def chesshorse(s):
    m, x, y, R, P = body(s, 0.66, 0.2, 0.0, 0.2, 0.3, 0.0); y0 = 0.35 * max(-s.atk, 0) + (0.2 * abs(s.s) if s.walk else 0); P = frame(V(x, y + y0, 0), R); m.cyl(P(0, -0.66, 0), P(0, -0.54, 0), 0.44, "a", r2=0.4); m.torus(P(0, -0.52, 0), 0.34, 0.06, "gold", axis=R @ V(0, 1, 0)); m.cyl(P(0, -0.5, 0), P(0, -0.2, 0), 0.32, "a", r2=0.22); m.torus(P(0, -0.2, 0), 0.23, 0.05, "a", axis=R @ V(0, 1, 0)); m.capsule(P(-0.06, -0.15, 0), P(-0.02, 0.4, 0), 0.25, 0.2, "a", k=0.06); m.capsule(P(-0.02, 0.45, 0), P(0.4, 0.3, 0), 0.2, 0.12, "a", k=0.05); m.ellipsoid(P(0.46, 0.27, 0), (0.12, 0.1, 0.11), "a", k=0.03); Q = frame(P(0.1, 0.45, 0), R); eyes(m, Q, 0.12, 0.08, 0.17, s, 0.055, R); [m.sphere(P(0.55, 0.3, 0.05 * z), 0.025, "eye") for z in (-1, 1)]; m.capsule(P(0.52, 0.2, -0.08), P(0.52, 0.2, 0.08), 0.014, 0.014, "eye")
    for z in (-1, 1): m.capsule(P(-0.02, 0.6, 0.1 * z), P(0.0, 0.84, 0.13 * z), 0.06, 0.015, "a")
    for q in range(6): m.ellipsoid(P(-0.14 - 0.1 * math.sin(q * 0.55), 0.64 - 0.15 * q, 0), (0.13, 0.1, 0.07), "b")
    m.torus(P(0.22, 0.38, 0), 0.185, 0.02, "glow", axis=R @ V(1, -0.35, 0)); m.capsule(P(0.24, 0.36, 0.18), P(-0.1, 0.0, 0.24), 0.014, 0.014, "glow"); m.capsule(P(0.24, 0.36, -0.18), P(-0.1, 0.0, -0.24), 0.014, 0.014, "glow"); m.hd, m.bk = (P(0, 0.72, 0), R, 0.18), (P(-0.25, 0.1, 0), R, 0.2); return m


def teacupstorm(s):
    m, x, y, R, P = body(s, 0.5, 0.25, 0.04, 0.3, 0.2, 0.12); g = max(s.atk, 0); m.cyl(P(0, -0.34, 0), P(0, 0.12, 0), 0.2, "white", r2=0.46); m.torus(P(0, 0.13, 0), 0.45, 0.035, "gold", axis=R @ V(0, 1, 0)); m.cyl(P(0, -0.4, 0), P(0, -0.34, 0), 0.24, "white"); m.torus(P(-0.05, -0.08, -0.5), 0.15, 0.045, "white", axis=R @ V(1, 0, 0)); m.cyl(V(x, 0.03, 0), V(x, 0.07, 0), 0.6, "white", r2=0.66); m.torus(V(x, 0.075, 0), 0.64, 0.025, "gold", axis=V(0, 1, 0))
    for q in range(7): t = q * TAU / 7; m.ellipsoid(P(0.36 * math.cos(t), -0.06, 0.36 * math.sin(t)), (0.05, 0.06, 0.05), "c")
    for q in range(9): t = TAU * (s.t + q / 9); r = 0.3 if q % 2 else 0.2; m.sphere(P(r * math.cos(t), 0.36 + 0.1 * (q % 3), r * math.sin(t)), 0.19 - 0.01 * q, "a" if q % 3 else "b")
    m.ellipsoid(P(0, 0.44, 0), (0.36, 0.26, 0.38), "a", R=R); Q = frame(P(0, 0.42, 0), R); eyes(m, Q, 0.36, 0.06, 0.14, s, 0.06, R); m.ellipsoid(Q(0.36, -0.1, 0), (0.04, 0.03 + 0.08 * g, 0.09), "eye"); m.capsule(Q(0.33, 0.2, 0.24), Q(0.38, 0.14, 0.08), 0.03, 0.03, "b"); m.capsule(Q(0.33, 0.2, -0.24), Q(0.38, 0.14, -0.08), 0.03, 0.03, "b")
    for z in (-1, 1): a = P(0.2, 0.24, 0.42 * z); b = a + V(0.1 + 0.2 * g, -0.16, 0.08 * z); c = b + V(-0.05, -0.04, 0.05 * z); d = c + V(0.12 + 0.2 * g, -0.18, 0.04 * z); m.capsule(a, b, 0.04, 0.03, "glow"); m.capsule(b, c, 0.03, 0.03, "glow"); m.capsule(c, d, 0.03, 0.006, "glow")
    m.capsule(P(-0.2, 0.2, 0.2), P(-0.36, 0.86, 0.3), 0.025, 0.025, "metal"); m.ellipsoid(P(-0.38, 0.92, 0.31), (0.05, 0.1, 0.07), "metal"); m.hd, m.bk = (Q(0, 0.32, 0), R, 0.22), (P(-0.3, 0.3, 0), R, 0.3); return m


def hungryhouse(s):
    m, x, y, R, P = body(s, 0.8, 0.25, 0.02, 0.25, 0.14, 0.08); g = max(s.atk, 0); m.box(P(0, 0, 0), (0.4, 0.42, 0.44), "a", R=R, r=0.03)
    for z in (-1, 1): m.box(P(0, 0.6, 0.24 * z), (0.5, 0.045, 0.36), "b", R=R @ rot(roll=0.8 * z), r=0.02); m.box(P(0.41, 0.16, 0.2 * z), (0.03, 0.12, 0.1), "glow", R=R, r=0.01); m.sphere(P(0.43, 0.15 + 0.02 * s.s, 0.2 * z), 0.05, "eye"); m.box(P(0.45, 0.31, 0.2 * z), (0.03, 0.03, 0.14), "b", R=R @ rot(roll=0.35 * z), r=0.01); m.box(P(0.45, 0.02, 0.2 * z), (0.05, 0.02, 0.13), "b", R=R, r=0.01)
    m.box(P(0.36, 0.55, 0), (0.05, 0.16, 0.18), "a", R=R, r=0.02); m.cyl(P(0.4, 0.62, 0), P(0.43, 0.62, 0), 0.07, "glow"); m.box(P(0.41, -0.22, 0), (0.03, 0.14 + 0.05 * g, 0.24), "eye", R=R, r=0.02); [m.capsule(P(0.44, -0.09 + 0.04 * g, -0.2 + 0.08 * q), P(0.45, -0.19, -0.2 + 0.08 * q), 0.035, 0.008, "white") for q in range(6)]; [m.capsule(P(0.44, -0.36 - 0.04 * g, -0.16 + 0.08 * q), P(0.45, -0.27, -0.16 + 0.08 * q), 0.035, 0.008, "white") for q in range(5)]; m.ellipsoid(P(0.52 + 0.3 * g, -0.36, 0), (0.18 + 0.24 * g, 0.03, 0.13), "c", R=R)
    m.box(P(-0.2, 0.86, 0.2), (0.09, 0.2, 0.09), "b", R=R, r=0.02); [m.sphere(P(-0.22 - 0.06 * q, 1.14 + 0.1 * q, 0.2 + 0.04 * math.sin(q + TAU * s.t)), 0.07 + 0.02 * q, "white") for q in range(2)]
    for xx in (0.24, -0.24):
        for z in (-1, 1): lf, sw = legs(s, (z > 0) ^ (xx > 0)); f = V(x + xx + sw, 0.05 + lf, 0.36 * z); kn = P(xx - 0.06, -0.52, 0.42 * z); m.capsule(P(xx, -0.4, 0.34 * z), kn, 0.06, 0.05, "gold"); m.capsule(kn, f, 0.05, 0.04, "gold"); [m.capsule(f, f + V(0.15, -0.02, 0.08 * (q - 1)), 0.035, 0.015, "gold") for q in range(3)]
    m.hd, m.bk = (P(0, 0.9, 0), R, 0.24), (P(-0.4, 0.1, 0), R, 0.3); return m


def ventman(s):
    m, x, y, R, P = body(s, 0.78, 0.25, 0.02); m.cyl(P(0, -0.3, 0), P(0, 0.32, 0), 0.22, "a", r2=0.24); m.ellipsoid(P(0, 0.32, 0), (0.2, 0.1, 0.27), "a", R=R); m.box(P(0.2, 0.12, 0), (0.03, 0.2, 0.08), "white", R=R, r=0.02); [m.capsule(P(0.24, 0.28, 0), P(0.24, 0.28 + 0.05 * q, 0.1), 0.04, 0.02, "c") for q in (-1, 1)]; [m.capsule(P(0.24, 0.28, 0), P(0.24, 0.28 + 0.05 * q, -0.1), 0.04, 0.02, "c") for q in (-1, 1)]; [m.capsule(P(-0.12, -0.2, 0.1 * z), P(-0.24, -0.55 + 0.03 * s.s, 0.13 * z), 0.1, 0.03, "a") for z in (-1, 1)]
    H = P(0.05, 0.58, 0); Q = frame(H, R); m.ellipsoid(H, (0.18, 0.22, 0.17), "b"); eyes(m, Q, 0.15, 0.04, 0.075, s, 0.035, R); m.capsule(Q(0.17, -0.1, -0.05), Q(0.17, -0.1, 0.05), 0.014, 0.014, "eye"); m.ellipsoid(Q(-0.04, 0.12, 0), (0.17, 0.13, 0.18), "eye"); [m.capsule(Q(0.18, -0.05, 0.01 * z), Q(0.17, -0.02, 0.12 * z), 0.022, 0.008, "eye") for z in (-1, 1)]
    e = P(0.3 + 0.3 * max(s.atk, 0), 0.1, -0.42); m.capsule(P(0, 0.26, -0.24), e, 0.08, 0.06, "a"); m.sphere(e, 0.075, "white"); e = P(0.25, 0.16, 0.42); m.capsule(P(0, 0.26, 0.24), e, 0.08, 0.06, "a"); m.sphere(e, 0.075, "white"); m.torus(e + V(0.05, 0.03, 0), 0.07, 0.015, "glow", axis=V(1, 0, 0)); walkers(m, P, s, x, -0.28, 0.12, 0.08, (0.16, 0.055, 0.08), "eye", "eye"); m.hd, m.bk = (Q(0, 0.2, 0), R, 0.17), (P(-0.22, 0.1, 0), R, 0.25); return m


def ventdoll(s):
    m, x, y, R, P = body(s, 0.44, 0.35, 0.04, 0.5, 0.25, 0.2); g = max(s.atk, 0); m.box(P(0, 0, 0), (0.15, 0.2, 0.17), "a", R=R, r=0.05); [m.sphere(P(0.16, 0.1 - 0.1 * q, 0), 0.028, "gold") for q in range(3)]; H = P(0.03, 0.42, 0); Q = frame(H, R); m.sphere(H, 0.25, "b"); jaw = 0.05 * abs(s.s) + 0.1 * g; m.box(Q(0.2, -0.13 - jaw, 0), (0.07, 0.05, 0.09), "b", R=R, r=0.02); m.box(Q(0.2, -0.08 - jaw * 0.4, 0), (0.05, 0.015 + jaw * 0.5, 0.08), "eye", R=R); [m.capsule(Q(0.23, -0.04, 0.1 * z), Q(0.24, -0.19, 0.1 * z), 0.01, 0.01, "eye") for z in (-1, 1)]
    for z in (-1, 1): m.sphere(Q(0.19, 0.06, 0.1 * z), 0.075, "white"); m.sphere(Q(0.255, 0.06, 0.1 * z + 0.02 * s.s), 0.032, "glow"); m.ellipsoid(Q(0.2, -0.04, 0.16 * z), (0.03, 0.035, 0.04), "c"); e = P(0.1 + 0.3 * g, -0.12 + 0.3 * max(-s.atk, 0), 0.32 * z); m.capsule(P(0, 0.12, 0.16 * z), e, 0.05, 0.045, "a"); m.sphere(e, 0.065, "white"); lf, sw = legs(s, (z + 1) // 2); f = V(x + sw, 0.05 + lf, 0.1 * z); m.capsule(P(0, -0.18, 0.09 * z), f, 0.05, 0.045, "eye"); m.ellipsoid(f + V(0.05, 0, 0), (0.11, 0.05, 0.065), "c")
    m.ellipsoid(Q(-0.05, 0.14, 0), (0.23, 0.16, 0.24), "c"); m.capsule(Q(0.0, 0.26, 0), Q(0.12, 0.36, 0.04), 0.05, 0.01, "c"); m.hd, m.bk = (Q(0, 0.22, 0), R, 0.2), (P(-0.15, 0.05, 0), R, 0.2); return m


def heldbreath(s):
    m, x, y, R, P = body(s, 0.82, 0.2, 0.02, 0.4); g = max(s.atk, 0); m.cyl(P(-0.12, 0, 0), P(0.12, 0, 0), 0.5, "gold"); m.torus(P(0.1, 0, 0), 0.47, 0.05, "gold", axis=R @ V(1, 0, 0)); m.cyl(P(0.1, 0, 0), P(0.14, 0, 0), 0.43, "white")
    for q in range(12): t = q * TAU / 12; m.box(P(0.15, 0.37 * math.cos(t), 0.37 * math.sin(t)), (0.01, 0.03 if q % 3 else 0.05, 0.012), "eye", R=R @ rot(roll=t))
    eyes(m, P, 0.15, 0.12, 0.14, s, 0.055, R); [m.sphere(P(0.12, -0.14, (0.17 + 0.02 * s.s) * z), 0.13, "a") for z in (-1, 1)]; m.ellipsoid(P(0.24, -0.15, 0), (0.03, 0.03, 0.04), "eye"); m.capsule(P(0.17, 0, 0), P(0.17, 0.3, 0.02), 0.018, 0.008, "glow"); m.cyl(P(0, 0.5, 0), P(0, 0.64, 0), 0.07, "gold"); m.sphere(P(0, 0.68 - 0.04 * g, 0), 0.1, "gold"); m.torus(P(0, 0.84, 0), 0.1, 0.025, "gold", axis=V(1, 0, 0)); [m.capsule(P(0, 0.42, 0.3 * z), P(0, 0.56, 0.4 * z), 0.05, 0.06, "gold") for z in (-1, 1)]
    for z in (-1, 1): e = P(0.25 + 0.3 * g, -0.3 + 0.6 * max(s.atk, 0), 0.6 * z); m.capsule(P(0, -0.05, 0.5 * z), e, 0.05, 0.045, "b"); m.sphere(e, 0.1, "white")
    for q in range(5): a = q * 1.3 + TAU * s.t * 0.2; m.sphere(P(0.0, 0.1 * q - 0.2, 0) + V(0.72 * math.cos(a), 0, 0.72 * math.sin(a)), 0.035, "glow")
    walkers(m, P, s, x, -0.48, 0.18, 0.05, (0.17, 0.06, 0.1), "b", "b"); m.hd, m.bk = (P(0, 0.62, 0), R, 0.2), (P(-0.15, 0, 0), R, 0.3); return m


def abacus(s):
    m, x, y, R, P = body(s, 0.78, 0.3, 0.02, 0.35); g = max(s.atk, 0); [m.box(P(0, 0, 0.52 * z), (0.09, 0.55, 0.05), "b", R=R, r=0.02) for z in (-1, 1)]; [m.box(P(0, 0.54 * k, 0), (0.09, 0.055, 0.57), "b", R=R, r=0.02) for k in (-1, 1)]
    for q in range(5):
        yy = -0.38 + 0.19 * q; m.capsule(P(0, yy, -0.5), P(0, yy, 0.5), 0.016, 0.016, "metal"); n = 5; sh = 0.13 * math.sin(TAU * s.t + q * 1.7)
        for k in range(n): z = (-0.4 + 0.135 * k) + (0.22 if k > (q * 2 + 1) % 5 else 0) + sh * 0.3; m.ellipsoid(P(0, yy, max(-0.43, min(0.43, z))), (0.095, 0.085, 0.055), ("a", "c", "glow", "a", "gold")[q], R=R)
    H = P(0.02, 0.8, 0); Q = frame(H, R); m.ellipsoid(H, (0.2, 0.18, 0.24), "a"); eyes(m, Q, 0.17, 0.03, 0.1, s, 0.05, R); m.torus(Q(0.21, 0.03, 0.1), 0.08, 0.014, "gold", axis=V(1, 0, 0)); m.torus(Q(0.21, 0.03, -0.1), 0.08, 0.014, "gold", axis=V(1, 0, 0)); m.ellipsoid(Q(0.2, -0.1, 0), (0.03, 0.015 + 0.05 * g, 0.07), "eye"); m.ellipsoid(Q(0.04, 0.14, 0), (0.24, 0.04, 0.24), "glow"); [m.capsule(Q(-0.05, 0.1, 0.18 * z), Q(-0.12, 0.3, 0.3 * z), 0.045, 0.012, "white") for z in (-1, 1)]
    for z in (-1, 1): e = P(0.35 + 0.35 * g, -0.1 + 0.5 * max(-s.atk, 0), 0.66 * z); m.capsule(P(0, 0.2, 0.55 * z), e, 0.06, 0.06, "a"); m.sphere(e, 0.1, "a"); m.capsule(e, e + V(0.2, 0.02, 0), 0.035, 0.02, "a")
    walkers(m, P, s, x, -0.55, 0.34, 0.06, (0.17, 0.06, 0.1), "b", "b"); m.hd, m.bk = (Q(0, 0.18, 0), R, 0.2), (P(-0.12, 0, 0), R, 0.35); return m


def moonwolf(s):
    m, x, y, R, P = body(s, 0.74, 0.5, 0.025, 0.5); g = max(s.atk, 0); m.ellipsoid(P(0.16, 0.05, 0), (0.36, 0.34, 0.3), "a", R=R); m.ellipsoid(P(-0.28, 0, 0), (0.36, 0.25, 0.24), "a", R=R, k=0.06)
    for q in range(14): t = q * 2.4; u = q / 14; m.capsule(P(0.34 - 0.3 * u, 0.12 + 0.2 * math.cos(t), 0.24 * math.sin(t)), P(0.12 - 0.36 * u, 0.2 + 0.36 * math.cos(t), 0.36 * math.sin(t)), 0.1, 0.02, "c" if q % 2 else "a")
    H = P(0.56 + 0.1 * g, 0.34 - 0.16 * g, 0); Q = frame(H, R); m.ellipsoid(H, (0.23, 0.2, 0.2), "a", k=0.05); m.capsule(Q(0.14, -0.03, 0), Q(0.4, -0.06 + 0.02 * g, 0), 0.105, 0.06, "a"); m.capsule(Q(0.12, -0.12, 0), Q(0.32, -0.15 - 0.07 * g, 0), 0.05, 0.035, "c"); m.sphere(Q(0.45, -0.04, 0), 0.045, "eye"); [m.capsule(Q(0.33, -0.08, 0.05 * z), Q(0.34, -0.17, 0.05 * z), 0.02, 0.005, "white") for z in (-1, 1)]
    for z in (-1, 1): m.sphere(Q(0.17, 0.07, 0.1 * z), 0.05, "glow"); m.sphere(Q(0.21, 0.07, 0.1 * z), 0.022, "eye"); m.capsule(Q(-0.06, 0.12, 0.12 * z), Q(-0.14, 0.4, 0.16 * z), 0.08, 0.015, "a")
    m.torus(Q(0.02, 0.24, 0), 0.11, 0.028, "glow", axis=V(1, 0, 0)); [m.sphere(P(-0.1 + 0.1 * math.cos(q), 0.05 + 0.06 * (q % 3), 0.3 * (1 if q % 2 else -1)), 0.03, "white") for q in range(6)]
    for xx in (0.26, -0.42):
        for z in (-1, 1): lf, sw = legs(s, (z > 0) ^ (xx > 0)); f = V(x + xx + sw * 1.3, 0.06 + lf, 0.2 * z); kn = P(xx - 0.06, -0.34, 0.2 * z); m.capsule(P(xx, -0.05, 0.18 * z), kn, 0.12, 0.07, "a"); m.capsule(kn, f, 0.065, 0.05, "a"); m.ellipsoid(f + V(0.06, 0, 0), (0.13, 0.055, 0.085), "c")
    a = P(-0.6, 0.05, 0)
    for q in range(4): b = P(-0.74 - 0.12 * q, 0.06 + 0.1 * q, 0.1 * math.sin(TAU * s.t + q * 0.7)); m.capsule(a, b, 0.12 - 0.015 * q, 0.13 - 0.025 * q, "a" if q < 2 else "white", k=0.03); a = b
    m.hd, m.bk = (Q(0, 0.22, 0), R, 0.18), (P(-0.2, 0.2, 0), R, 0.3); return m


def lastentry(s):
    m, x, y, R, P = body(s, 0.9, 0.3, 0.03, 0.5, 0.18); g = swing(s)
    for q in range(9): u = q / 8; w = 0.1 * math.sin(TAU * (s.t - u * 0.8)); m.box(P(0.06 + w * 0.6, 0.62 - 1.35 * u, 0), (0.035, 0.1, 0.42), "white", R=R @ rot(pitch=0.5 * math.cos(TAU * (s.t - u * 0.8))), r=0.02); m.box(P(0.11 + w * 0.6, 0.62 - 1.35 * u, 0.05), (0.012, 0.018, 0.26 - 0.03 * (q % 3)), "eye", R=R); m.capsule(P(0.12 + w * 0.6, 0.65 - 1.35 * u, 0.36), P(0.12 + w * 0.6, 0.57 - 1.35 * u, 0.31), 0.018, 0.018, "glow") if 2 < q < 8 else None
    m.cyl(P(-0.02, 0.86, -0.5), P(-0.02, 0.86, 0.5), 0.2, "white"); [(m.cyl(P(-0.02, 0.86, 0.5 * z), P(-0.02, 0.86, 0.6 * z), 0.07, "b"), m.sphere(P(-0.02, 0.86, 0.66 * z), 0.1, "gold")) for z in (-1, 1)]; [m.capsule(P(-0.02, 1.0, 0.36 * z), P(-0.08, 1.34, 0.56 * z), 0.09, 0.015, "b") for z in (-1, 1)]
    Q = frame(P(0.1, 0.84, 0), R)
    for z in (-1, 1): m.sphere(Q(0.08, 0.05, 0.17 * z), 0.1, "glow"); m.sphere(Q(0.16, 0.05, 0.17 * z), 0.045, "eye"); m.capsule(Q(0.08, 0.22, 0.3 * z), Q(0.14, 0.14, 0.08 * z), 0.03, 0.03, "eye")
    m.box(P(0.13, 0.58, 0), (0.03, 0.05 + 0.08 * max(s.atk, 0), 0.24), "eye", R=R); [m.capsule(P(0.16, 0.63, -0.2 + 0.08 * q), P(0.17, 0.55, -0.2 + 0.08 * q), 0.03, 0.006, "c") for q in range(6)]
    for z in (-1, 1): e = P(0.42 + 0.35 * max(g, 0), 0.0 + 0.55 * max(-g, 0), 0.7 * z); m.capsule(P(-0.02, 0.36, 0.42 * z), P(0.08, 0.2, 0.74 * z), 0.07, 0.06, "a"); m.capsule(P(0.08, 0.2, 0.74 * z), e, 0.06, 0.06, "a"); m.sphere(e, 0.1, "a"); [m.capsule(e, e + V(0.22, 0.07 * (q - 1), 0), 0.035, 0.008, "a") for q in range(3)]
    D_ = unit(V(0.6, 0.9, -0.2)); e = P(0.44 + 0.35 * max(g, 0), 0.02 + 0.55 * max(-g, 0), -0.7); m.cyl(e - D_ * 0.3, e + D_ * 0.42, 0.045, "gold"); m.cyl(e + D_ * 0.42, e + D_ * 0.52, 0.045, "eye", r2=0.005); m.ellipsoid(V(x - 0.02, 0.06, 0), (0.42, 0.06, 0.46), "white"); m.sphere(P(0.16, -0.62, 0.1), 0.1, "c"); m.hd, m.bk = (P(0, 1.05, 0), R, 0.24), (P(-0.15, 0.5, 0), R, 0.35); return m



def thebill(s):  # paper that has come out of a till, and kept on coming. A coin for each eye, a bow tie, and a dish to put things on
    m, x, y, R, P = body(s, 0.86, 0.3, 0.03, 0.5, 0.16); g = swing(s)
    for q in range(11): u = q / 10; w = 0.13 * math.sin(TAU * (s.t - u * 0.9)); m.box(P(-0.04 + w * 0.7, 0.66 - 1.36 * u, 0), (0.035, 0.09, 0.34 + 0.05 * u), "white", R=R @ rot(pitch=0.6 * math.cos(TAU * (s.t - u * 0.9))), r=0.015); m.box(P(0.02 + w * 0.7, 0.66 - 1.36 * u, 0.1), (0.012, 0.02, 0.15 + 0.03 * (q % 3)), "eye", R=R); m.box(P(0.02 + w * 0.7, 0.66 - 1.36 * u, -0.22), (0.012, 0.02, 0.06), "c", R=R)
    for q in range(9): z = -0.32 + 0.08 * q; m.capsule(P(-0.03, 0.72, z), P(-0.03, 0.82 + 0.05 * (q % 2), z), 0.045, 0.01, "white")
    Q = frame(P(0.0, 0.52, 0), R)
    for z in (-1, 1): m.cyl(Q(0.05, 0.05, 0.16 * z), Q(0.11, 0.05, 0.16 * z), 0.125, "gold"); m.sphere(Q(0.13, 0.05, 0.14 * z), 0.05, "eye"); m.capsule(Q(0.1, 0.23, 0.27 * z), Q(0.13, 0.17, 0.07 * z), 0.028, 0.028, "eye"); m.capsule(P(0.13, 0.2, 0.0), P(0.12, 0.2 + 0.08 * z, 0.17), 0.05, 0.075, "c"); m.capsule(P(0.13, 0.2, 0.0), P(0.12, 0.2 + 0.08 * z, -0.17), 0.05, 0.075, "c")
    m.sphere(P(0.16, 0.2, 0), 0.055, "gold"); m.box(P(0.09, 0.34, 0), (0.03, 0.03 + 0.09 * max(s.atk, 0), 0.17), "eye", R=R)
    e = P(0.5 + 0.2 * g, -0.02 + 0.25 * g, 0.5); m.capsule(P(0, 0.2, 0.34), P(0.12, 0.0, 0.6), 0.06, 0.05, "b"); m.capsule(P(0.12, 0.0, 0.6), e, 0.05, 0.05, "b"); m.sphere(e, 0.085, "white"); m.cyl(e + V(0, 0.08, 0), e + V(0, 0.12, 0), 0.36, "metal"); m.torus(e + V(0, 0.13, 0), 0.34, 0.025, "gold"); [m.cyl(e + V(0.13 * math.cos(q * 2.1), 0.12 + 0.03 * q, 0.13 * math.sin(q * 2.1)), e + V(0.13 * math.cos(q * 2.1), 0.15 + 0.03 * q, 0.13 * math.sin(q * 2.1)), 0.09, "gold") for q in range(3)]
    h = P(0.34 + 0.4 * max(g, 0), 0.05 + 0.5 * max(-g, 0), -0.62); D_ = unit(V(0.5, 0.9, -0.1)); m.capsule(P(0, 0.2, -0.34), P(0.08, 0.02, -0.6), 0.06, 0.05, "b"); m.capsule(P(0.08, 0.02, -0.6), h, 0.05, 0.05, "b"); m.sphere(h, 0.085, "white"); m.cyl(h - D_ * 0.2, h + D_ * 0.34, 0.035, "eye"); m.cyl(h + D_ * 0.34, h + D_ * 0.44, 0.035, "gold", r2=0.005)
    m.ellipsoid(V(x - 0.04, 0.06, 0), (0.4, 0.06, 0.44), "white"); m.cyl(V(x + 0.3, 0.06, 0.16), V(x + 0.3, 0.14, 0.16), 0.13, "white"); m.hd, m.bk = (P(0, 0.86, 0), R, 0.24), (P(-0.15, 0.4, 0), R, 0.35); return m


W = (0.55, 0.98); L = (0.42, 0.9); D = (0.2, 0.55); N = (0.3, 0.76)
NEW = {
    "gategoose": sp(gategoose, (230, W, 0.02), (55, L, 0.16), (225, (0.45, 0.88), 0.04), glow=60), "unpaid": sp(unpaid, (150, N, 0.07), (55, D, 0.06), (75, L, 0.08), glow=30), "moleking": sp(moleking, (300, (0.2, 0.55), 0.05), (10, L, 0.1), (330, N, 0.05), glow=60, k=1.1), "kettlehead": sp(kettlehead, (28, (0.3, 0.78), 0.18), (260, D, 0.03), glow=60),
    "wardrobe": sp(wardrobe, (50, (0.28, 0.68), 0.09), (35, D, 0.07), (75, L, 0.07), glow=145, k=1.05), "lampeel": sp(lampeel, (215, (0.24, 0.62), 0.09), (190, L, 0.05), (280, N, 0.12), glow=95, k=1.2), "tolltroll": sp(tolltroll, (135, (0.32, 0.72), 0.08), (270, D, 0.09), (110, L, 0.07), glow=30), "coatpup": sp(rustwolf, (260, N, 0.02), (40, D, 0.05), (15, N, 0.15), glow=60, k=0.8), "wolfcoat": sp(wolfcoat, (70, (0.35, 0.76), 0.07), (40, D, 0.06), (260, N, 0.02), glow=15),
    "roadslug": sp(roadslug, (270, (0.2, 0.5), 0.02), (120, N, 0.12), (45, L, 0.18), glow=90, k=1.15), "clockcrow": sp(clockcrow, (275, (0.16, 0.46), 0.05), (70, L, 0.12), (300, D, 0.05), glow=25), "looker": sp(looker, (215, (0.5, 0.95), 0.05), (40, D, 0.06), (320, L, 0.09), glow=330), "windbull": sp(windbull, (25, (0.3, 0.72), 0.17), (260, D, 0.04), (40, L, 0.08), glow=200, k=1.1),
    "ballasttoad": sp(ballasttoad, (125, (0.36, 0.8), 0.15), (45, N, 0.09), (95, W, 0.09), glow=55, k=1.05), "underbed": sp(underbed, (260, (0.36, 0.74), 0.12), (45, D, 0.07), (330, N, 0.12), glow=100, k=1.1), "choirone": sp(choirone, (300, (0.24, 0.6), 0.14), (60, W, 0.05), (45, N, 0.1), glow=90), "coldcousin": sp(coldcousin, (225, W, 0.04), (245, N, 0.07), (25, N, 0.18), glow=215, k=1.15),
    "formbeetle": sp(formbeetle, (165, (0.26, 0.62), 0.1), (270, D, 0.04), glow=25, k=1.15), "ferryeater": sp(ferryeater, (195, (0.3, 0.7), 0.1), (15, N, 0.14), (285, N, 0.13), glow=60, k=1.2), "leftmitt": sp(mitten, (25, (0.34, 0.78), 0.18), (0, N, 0.1), (90, W, 0.12), glow=25), "rightmitt": sp(mitten, (255, (0.34, 0.78), 0.14), (0, N, 0.1), (200, W, 0.09), glow=255),
    "hugcactus": sp(hugcactus, (145, (0.32, 0.76), 0.13), (40, N, 0.12), (350, L, 0.15), glow=90), "vanecock": sp(weathercock, (55, (0.36, 0.78), 0.11), (30, D, 0.08), (25, N, 0.18), glow=25), "narrator": sp(narrator, (15, (0.26, 0.6), 0.14), (300, D, 0.06), (270, L, 0.08), glow=20), "lustre": sp(chandelier, (210, W, 0.05), (45, N, 0.08), glow=70, k=1.15),
    "badpenny": sp(badpenny, (45, (0.36, 0.82), 0.12), (35, D, 0.1), (50, L, 0.11), glow=25), "sketchdragon": sp(sketchdragon, (15, N, 0.17), (355, L, 0.12), (85, W, 0.05), glow=40, k=1.15), "bigfoot": sp(bigfoot, (45, (0.45, 0.86), 0.08), (255, D, 0.1), (30, W, 0.05), glow=60, k=1.25), "shadowman": sp(shadowman, (290, (0.12, 0.36), 0.07), (45, D, 0.06), (80, W, 0.03), glow=290),
    "furnacehound": sp(furnacehound, (30, (0.2, 0.5), 0.06), (280, N, 0.02), glow=50, k=1.1), "magnetcrab": sp(magnetcrab, (22, (0.34, 0.74), 0.19), (260, D, 0.02), (255, (0.34, 0.74), 0.16), glow=95, k=1.1), "queueman": sp(queueman, (255, (0.25, 0.58), 0.05), (40, D, 0.05), (65, W, 0.05), glow=25), "queuehead": sp(queuehead, (20, (0.25, 0.58), 0.12), (300, D, 0.04), (65, W, 0.05), glow=60),
    "nestdoll": sp(nestdoll, (22, (0.34, 0.76), 0.19), (150, (0.28, 0.62), 0.11), (355, L, 0.16), glow=95, k=1.1), "ashhen": sp(ashhen, (25, (0.3, 0.72), 0.17), (45, L, 0.17), (80, W, 0.12), glow=55, k=1.05), "chesshorse": sp(chesshorse, (75, W, 0.05), (45, N, 0.08), glow=25, k=1.1), "teacupstorm": sp(teacupstorm, (270, (0.3, 0.66), 0.06), (285, D, 0.07), (350, L, 0.13), glow=100, k=1.05),
    "hungryhouse": sp(hungryhouse, (60, L, 0.08), (20, N, 0.13), (5, L, 0.15), glow=85, k=1.15), "ventman": sp(ventman, (300, D, 0.07), (65, W, 0.05), (20, N, 0.18), glow=20), "ventdoll": sp(ventdoll, (140, N, 0.12), (55, L, 0.09), (30, N, 0.16), glow=250), "heldbreath": sp(heldbreath, (15, L, 0.13), (260, D, 0.08), glow=20, k=1.1),
    "abacus": sp(abacus, (150, N, 0.13), (45, D, 0.08), (15, N, 0.17), glow=250, k=1.1), "moonwolf": sp(moonwolf, (265, (0.26, 0.66), 0.07), (0, N, 0.1), (230, L, 0.05), glow=100, k=1.2), "lastentry": sp(lastentry, (290, (0.16, 0.44), 0.09), (30, D, 0.1), (20, N, 0.18), glow=30, k=1.2),
    "thebill": sp(thebill, (45, W, 0.02), (230, D, 0.05), (355, L, 0.17), glow=45, k=1.1),
}
M.SPECIES.update(NEW)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*NEW])
