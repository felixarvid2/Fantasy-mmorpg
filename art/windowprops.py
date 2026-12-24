"""The house with twelve windows, the way a seven-year-old would build it: with crayons, from memory, and with a very big roof.
Registers into props.P after caseprops.py. `python windowprops.py sheet [names]` writes a contact sheet."""
import sys

from caseprops import *
from caseprops import base, L, KModel, rot, V, math, np, F, Q, bx
from monsters import scaled

for k_, v_ in dict(
    wax_y=(92, 6, (0.62, 0.99), 0.13), wax_p=(5, 6, (0.56, 0.95), 0.12), wax_b=(225, 6, (0.52, 0.94), 0.11), wax_g=(145, 6, (0.44, 0.88), 0.15), wax_r=(25, 6, (0.38, 0.8), 0.2), wax_v=(300, 6, (0.4, 0.84), 0.14),
    wax_o=(58, 6, (0.5, 0.92), 0.16), chalk=(95, 5, (0.72, 1.0), 0.02), night2=(265, 4, (0.16, 0.36), 0.06), lit=(84, 6, (0.7, 0.97), 0.16)).items():
    base.RAMP[k_] = v_
    base.MATS[k_] = base.Material(k_, gain=0.72, bias=0.27, spec=0.06)
    base.MATS[k_ + "_d"] = base.Material(k_, gain=0.6, bias=0.1)
base.MATS["lit"] = base.Material("lit", gain=0.45, bias=0.42)
base.MATS["night2"] = base.Material("night2", gain=0.6, bias=0.2, spec=0.5, shine=20)
f32 = np.float32


def face(axis, w):
    """Put things on the wall that looks towards +x or +z: (along, up, out) -> place, and the size the same way round."""
    if axis == "x":
        return (lambda a, y, o=0.0: V(w + o, y, a)), (lambda a, h, d: (d, h, a))
    return (lambda a, y, o=0.0: V(a, y, w + o)), (lambda a, h, d: (a, h, d))


def tilt(axis, t):
    return rot(roll=t) if axis == "z" else np.array([[1, 0, 0], [0, math.cos(t), -math.sin(t)], [0, math.sin(t), math.cos(t)]], dtype=f32)


def pane(m, axis, w, a, y, t, lit, frame="chalk", s=(0.2, 0.26)):
    p, q = face(axis, w)
    R = tilt(axis, t)
    m.box(p(a, y), q(s[0] + 0.07, s[1] + 0.07, 0.05), frame, R=R, r=0.02)
    m.box(p(a, y, 0.03), q(s[0], s[1], 0.04), "lit" if lit else "night2", R=R, r=0.01)
    if lit:
        m.box(p(a, y - s[1] * 0.62, 0.036), q(s[0], s[1] * 0.36, 0.04), "wax_o", R=R, r=0.01)
    m.box(p(a, y, 0.05), q(0.022, s[1], 0.04), frame, R=R, r=0.005)
    m.box(p(a, y, 0.05), q(s[0], 0.022, 0.04), frame, R=R, r=0.005)


def scribble(m, axis, w, y0, y1, half, mat, seed, n=7, free=()):
    """The crayon did not stay between the lines."""
    g = np.random.default_rng(seed)
    p, q = face(axis, w)
    for i in range(n):
        a = -half * 0.8 + 1.6 * half * i / (n - 1) + g.uniform(-0.05, 0.05)
        if any(abs(a - c) < 0.37 for c in free):         # not over the panes. One had been told off for that
            continue
        m.box(p(a, (y0 + y1) / 2 + g.uniform(-0.05, 0.05), 0.004), q(0.03, (y1 - y0) * g.uniform(0.3, 0.46), 0.012), mat, R=tilt(axis, 0.5), r=0.008)


def house12(lit=False):
    m = KModel()
    m.box((0, 0.06, 0), (1.5, 0.07, 1.5), "wax_g", r=0.05)
    # ground floor: a door that is much too big, and a letter box with nothing on it
    m.box((0, 0.62, 0), (1.12, 0.52, 1.12), "wax_o", r=0.03)
    for ax in ("x", "z"):
        scribble(m, ax, 1.12, 0.2, 1.1, 1.0, "wax_y_d" if ax == "x" else "wax_o_d", 3 if ax == "x" else 4, 8)
    p, q = face("x", 1.12)
    m.box(p(0.38, 0.55), q(0.36, 0.46, 0.06), "chalk", R=tilt("x", 0.03), r=0.05)
    m.box(p(0.38, 0.53, 0.03), q(0.3, 0.42, 0.06), "wax_r", R=tilt("x", 0.03), r=0.04)
    m.sphere(p(0.2, 0.5, 0.11), 0.045, "gold")
    m.box(p(0.38, 0.08, 0.2), q(0.46, 0.09, 0.2), "chalk", r=0.02)
    m.torus(p(0.38, 0.72, 0.1), 0.09, 0.03, "wax_g", axis=(1, 0, 0))
    m.box(p(-0.5, 0.5, 0.05), q(0.13, 0.1, 0.05), "wax_b", r=0.02)
    # a flower that is as tall as the door, and its sister
    for ax, a, h, c, o in (("x", -0.98, 1.06, "wax_v", 0.26), ("z", 0.72, 0.86, "wax_r", 0.3), ("z", -0.62, 1.12, "wax_y", 0.28)):
        pp, _ = face(ax, 1.12)
        m.capsule(pp(a, 0.08, o), pp(a + 0.04, h - 0.1, o), 0.03, 0.026, "wax_g")
        m.ellipsoid(pp(a + 0.11, h * 0.45, o), (0.1, 0.035, 0.1), "wax_g")
        for k in range(6):
            t = k * 1.0472
            m.sphere(pp(a + 0.04 + math.cos(t) * 0.12, h + math.sin(t) * 0.12, o + 0.02), 0.075, c)
        m.sphere(pp(a + 0.04, h, o + 0.08), 0.07, "gold")
    # three floors, none of them quite over the one below
    y = 1.14
    for fl, (mat, dark, dx, dz, w, yaw) in enumerate((("wax_y", "wax_o", 0.0, 0.03, 1.16, 0.02), ("wax_p", "wax_r", 0.05, -0.03, 1.12, -0.035), ("wax_b", "wax_v", -0.02, 0.04, 1.18, 0.03))):
        sub = KModel()
        sub.box((0, 0.44, 0), (w, 0.44, w), mat, r=0.03)
        sub.box((0, 0.87, 0), (w + 0.05, 0.045, w + 0.05), "chalk", r=0.02)
        for ax in ("x", "z"):
            scribble(sub, ax, w, 0.1, 0.8, w, dark, 11 + fl * 2 + (ax == "x"), 15, (-0.53, 0.53))
            for i, a in enumerate((-0.53, 0.53)):
                pane(sub, ax, w, a, 0.45 + 0.03 * ((fl + i) % 2), (0.05, -0.06, 0.03)[(fl + i + (ax == "x")) % 3], lit)
        R = rot(yaw=yaw)
        graft(m, sub, R, V(dx, y, dz))
        y += 0.9
    # the roof is a triangle, because roofs are
    for i in range(9):
        k = 1 - i / 9
        m.box((0.0, y + 0.07 + i * 0.145, 0.03), (1.34 * k + 0.05, 0.085, 1.34 * k + 0.05), "wax_r" if i % 2 == 0 else "wax_r_d", R=rot(yaw=0.02 * (i % 3 - 1)), r=0.03)
    m.sphere((0, y + 1.44, 0.03), 0.1, "gold")
    # a chimney that stands at a right angle to the roof, and smoke that goes round
    d = np.array([0.42, 0.9, 0.0])
    c0 = np.array([0.72, y + 0.4, 0.3])
    m.capsule(c0, c0 + d * 0.62, 0.17, None, "wax_v")
    m.box(tuple(c0 + d * 0.68), (0.23, 0.07, 0.23), "chalk", R=rot(roll=-0.43), r=0.02)
    last = c0 + d * 0.8
    for i in range(1, 22):
        t = i * 0.42
        r = 0.05 + 0.02 * i * 0.62
        n = c0 + d * 1.0 + np.array([math.cos(t) * r * 0.75, 0.018 * i + math.sin(t) * r * 0.75, -math.cos(t) * r * 0.75])
        m.capsule(last, n, 0.045, None, "chalk")
        last = n
    return m


def graft(m, sub, R, t):
    """Everything in `sub`, turned and moved into `m`."""
    for p in sub.prims:
        p.a = (R @ p.a + t).astype(f32)
        if p.kind in ("cap", "cyl"):
            p.b = (R @ p.b + t).astype(f32)
        p.R = (R @ (np.eye(3, dtype=f32) if p.R is None else p.R)).astype(f32)
        m.prims.append(p)


def crayonwall(mat="wax_y", dark="wax_o", kind=0, h=1.32):
    m = KModel()
    m.box((0, h / 2, 0), (0.5, h / 2, 0.5), mat, r=0.012)
    m.box((0, h - 0.01, 0), (0.53, 0.05, 0.53), "chalk", r=0.02)
    m.box((0, 0.08, 0), (0.52, 0.09, 0.52), dark, r=0.015)
    for ax in ("x", "z"):
        scribble(m, ax, 0.5, 0.24, h - 0.1, 0.5, dark, 5 + kind * 3 + (ax == "x"), 6, (0,) if kind else ())
        p, q = face(ax, 0.5)
        if kind == 1:                                    # a drawing, with four pins
            m.box(p(0, 0.78, 0.02), q(0.27, 0.22, 0.015), "chalk", R=tilt(ax, 0.06), r=0.005)
            m.box(p(0.02, 0.72, 0.035), q(0.1, 0.09, 0.01), "wax_y", r=0.004)
            m.box(p(0.02, 0.85, 0.035), q(0.1, 0.03, 0.01), "wax_r", R=tilt(ax, 0.0), r=0.004)
            m.box(p(0.02, 0.89, 0.035), q(0.05, 0.02, 0.01), "wax_r", r=0.004)
            m.sphere(p(-0.17, 0.9, 0.03), 0.04, "wax_o")
        if kind == 2:                                    # a window that somebody drew. It looks out on nothing at all
            pane(m, ax, 0.5, 0, 0.76, 0.03, False, s=(0.19, 0.24))
    return m


def stove():
    m = KModel()
    m.box((0, 0.36, 0), (0.42, 0.34, 0.42), "wax_r", r=0.04)
    for ax in ("x", "z"):
        p, q = face(ax, 0.42)
        m.box(p(0, 0.32, 0.02), q(0.24, 0.17, 0.03), "night2", r=0.03)
        m.box(p(0, 0.26, 0.04), q(0.17, 0.07, 0.03), "lit", r=0.03)
        for a in (-0.22, 0, 0.22):
            m.sphere(p(a, 0.6, 0.03), 0.035, "gold")
    m.box((0, 0.72, 0), (0.46, 0.03, 0.46), "metal", r=0.01)
    m.cyl((0, 0.74, 0), (0, 1.06, 0), 0.27, "brass", r2=0.29)
    m.torus((0, 1.06, 0), 0.29, 0.03, "gold", axis=(0, 1, 0))
    m.ellipsoid((0, 1.09, 0), (0.26, 0.08, 0.26), "brass")
    m.sphere((0, 1.19, 0), 0.05, "wax_r")
    for s in (-1, 1):
        m.torus((0.24 * s, 0.96, -0.24 * s), 0.07, 0.022, "gold", axis=(1, 0, -1))
    return m


def bowl():
    """Somebody who has got a great deal to say, and three seconds to say it in."""
    m = KModel()
    for a, b in ((0.2, 0.2), (-0.2, 0.2), (0.2, -0.2), (-0.2, -0.2)):
        m.capsule((a, 0, b), (a * 0.7, 0.5, b * 0.7), 0.04, None, "wood")
    m.cyl((0, 0.5, 0), (0, 0.57, 0), 0.3, "wax_b")
    m.sphere((0, 0.86, 0), 0.33, "ice2")
    m.cyl((0, 1.12, 0), (0, 1.18, 0), 0.2, "ice2", r2=0.23)
    m.ellipsoid(Q(0.02, 0.84, 0.27), (0.1, 0.115, 0.16), "wax_o", R=F)
    m.ellipsoid(Q(-0.19, 0.86, 0.24), (0.03, 0.12, 0.08), "wax_r", R=F)
    m.sphere(Q(0.1, 0.88, 0.36), 0.045, "chalk")
    m.sphere(Q(0.115, 0.88, 0.395), 0.024, "dark")
    for x, y, s in ((0.2, 1.0, 0.025), (0.17, 1.07, 0.02)):
        m.sphere(Q(x, y, 0.24), s, "chalk")
    return m


def yarn(mat="wax_r"):
    m = KModel()
    m.sphere(Q(0, 0.27), 0.26, mat)
    for i in range(6):
        ax = F @ np.array([1.0, math.sin(i * 1.1), math.cos(i * 1.1)])
        m.torus(Q(0, 0.27), 0.255, 0.022, mat + "_d", axis=ax)
    m.capsule(Q(0.2, 0.09), Q(0.5, 0.03, 0.1), 0.025, None, mat)
    return m


def fuse(on=False):
    m = KModel()
    m.box((0, 0.1, 0), (0.4, 0.1, 0.4), "metal", r=0.03)
    m.cyl((0, 0.2, 0), (0, 0.27, 0), 0.26, "brass")
    m.ellipsoid((0, 0.38, 0), (0.2, 0.22, 0.2), "lit" if on else "night2")
    for a in range(4):
        t = a * math.pi / 2
        m.capsule((math.cos(t) * 0.22, 0.27, math.sin(t) * 0.22), (0, 0.63, 0), 0.02, None, "gold" if on else "metal")
    return m


def word(c="wax_b"):
    """A word that does not want to be in the book: a strip of paper, with six legs."""
    m = KModel()
    bx(m, 0, 0.27, 0, 0.36, 0.13, 0.03, "chalk", roll=0.05)
    for i, w in enumerate((0.05, 0.03, 0.045, 0.03)):
        bx(m, -0.21 + 0.14 * i, 0.27, 0.035, w, 0.055 if i % 2 else 0.075, 0.012, "night2", roll=0.05)
    for x in (-0.24, 0.0, 0.24):
        for z in (-0.12, 0.12):
            m.capsule(Q(x, 0.17, z * 0.4), Q(x + 0.05, 0.02, z), 0.022, 0.016, c)
    for s in (-1, 1):
        m.capsule(Q(0.33, 0.36), Q(0.42 + 0.03 * s, 0.52, 0.05 * s), 0.016, 0.01, c)
    return m


def crayon(c="wax_v"):
    m = KModel()
    a, b = Q(-0.42, 0.17), Q(0.3, 0.17)
    m.cyl(a, b, 0.13, c)
    m.cyl(b, Q(0.52, 0.17), 0.12, c + "_d", r2=0.03)
    m.cyl(Q(-0.2, 0.17), Q(0.12, 0.17), 0.137, "chalk")
    return m


def door12(open_=False):
    """The way in, seen from the inside."""
    m = KModel()
    m.box((0, 0.7, 0), (0.09, 0.72, 0.5), "chalk", r=0.03)
    if open_:
        m.box((0.02, 0.67, 0), (0.09, 0.62, 0.4), "lit", r=0.02)
        m.box((0.42, 0.65, -0.46), (0.36, 0.62, 0.04), "wax_r", r=0.02)
        m.sphere((0.68, 0.62, -0.4), 0.05, "gold")
    else:
        m.box((0.03, 0.67, 0), (0.09, 0.62, 0.4), "wax_r", r=0.02)
        m.sphere((0.15, 0.62, 0.26), 0.05, "gold")
    return m


def cot():
    """A cradle, on two very round rockers, with a moon to look at."""
    m = KModel()
    for x in (-0.4, 0.4):
        for i in range(7):
            t = math.pi * (0.2 + 0.1 * i)
            u = t + math.pi * 0.1
            if i < 6:
                m.capsule(Q(x, 0.46 - math.sin(t) * 0.42, math.cos(t) * 0.4), Q(x, 0.46 - math.sin(u) * 0.42, math.cos(u) * 0.4), 0.04, None, "wax_y")
        bx(m, x * 1.18, 0.44, 0, 0.04, 0.2 if x > 0 else 0.34, 0.27, "wax_b", r=0.04)
    for z in (-0.26, 0.26):
        bx(m, 0, 0.36, z, 0.46, 0.14, 0.035, "wax_b", r=0.03)
    bx(m, 0, 0.36, 0, 0.44, 0.08, 0.24, "chalk", r=0.05)
    m.ellipsoid(Q(0.12, 0.47, 0), (0.33, 0.1, 0.24), "wax_p", R=F)
    m.ellipsoid(Q(-0.3, 0.5, 0), (0.12, 0.08, 0.17), "chalk", R=F)
    m.sphere(Q(-0.24, 0.55, 0.02), 0.09, "wax_y")
    for i in range(3):
        m.sphere(Q(0.0 + 0.16 * i, 0.55, 0.1 - 0.1 * (i % 2)), 0.035, "wax_y")
    m.capsule(Q(-0.47, 0.7, 0), Q(-0.47, 1.12, 0), 0.025, None, "wax_y")
    m.capsule(Q(-0.47, 1.12, 0), Q(-0.18, 1.18, 0), 0.02, None, "wax_y")
    m.capsule(Q(-0.18, 1.18, 0), Q(-0.18, 1.0, 0), 0.008, None, "chalk")
    m.sphere(Q(-0.18, 0.94, 0), 0.075, "gold")
    return m


def loose(kind=0):
    """A floorboard that has got something to say."""
    m = KModel()
    t = (0.07, -0.05, 0.03)[kind]
    m.box((0, 0.03, 0), (0.42, 0.028, 0.3), "wax_o_d", R=rot(yaw=t), r=0.01)
    for z in (-0.15, 0.15):
        m.box((0.01, 0.06, z), (0.42, 0.026, 0.13), "wax_o" if z < 0 else "wax_y", R=rot(yaw=t, roll=0.05 if z < 0 else -0.04), r=0.012)
        for x in (-0.33, 0.33):
            m.sphere((x, 0.1, z), 0.03, "night2")
    return m


def rack(kind="q"):
    """What one puts on to be somebody else: on a stand, with a crooked hook."""
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.06, 0), 0.26, "wax_b")
    m.capsule((0, 0.05, 0), (0, 1.0, 0), 0.035, None, "wax_y")
    m.capsule(Q(-0.24, 0.86), Q(0.24, 0.86), 0.03, None, "wax_y")
    if kind == "q":                                        # a queen, of paper
        m.cyl(Q(0, 0.2), Q(0, 0.84), 0.3, "wax_r", r2=0.14)
        for i in range(8):
            a = i * math.pi / 4
            m.sphere(Q(math.cos(a) * 0.29, 0.22, math.sin(a) * 0.29), 0.055, "chalk")
        m.cyl(Q(0, 1.02), Q(0, 1.14), 0.16, "gold")
        for i in range(6):
            a = i * math.pi / 3
            m.capsule(Q(math.cos(a) * 0.15, 1.13, math.sin(a) * 0.15), Q(math.cos(a) * 0.17, 1.28, math.sin(a) * 0.17), 0.045, 0.012, "gold")
            m.sphere(Q(math.cos(a) * 0.17, 1.3, math.sin(a) * 0.17), 0.028, "wax_r")
    elif kind == "s":                                      # a sheep, mostly wool
        g = np.random.default_rng(3)
        for i in range(17):
            a = i * 2.4
            m.sphere(Q(math.cos(a) * 0.2, 0.36 + 0.5 * i / 17, math.sin(a) * 0.2), 0.14 + g.uniform(-0.02, 0.03), "chalk")
        m.ellipsoid(Q(0, 1.02, 0.1), (0.12, 0.16, 0.12), "night2", R=F)
        for s in (-1, 1):
            m.ellipsoid(Q(0.17 * s, 1.08, 0.05), (0.1, 0.045, 0.05), "night2", R=F)
            m.sphere(Q(0.05 * s, 1.06, 0.21), 0.03, "chalk")
        m.sphere(Q(0, 1.18, 0.04), 0.12, "chalk")
    elif kind == "c":                                      # a cloud, with rain on strings
        for x, y, r in ((-0.26, 0.92, 0.17), (0, 1.02, 0.24), (0.27, 0.93, 0.17), (0.1, 0.86, 0.17), (-0.12, 0.85, 0.15)):
            m.sphere(Q(x, y), r, "chalk")
        for i, x in enumerate((-0.28, -0.12, 0.05, 0.2, 0.33)):
            h = 0.4 + 0.12 * (i % 2)
            m.capsule(Q(x, 0.75, 0.05), Q(x, h, 0.05), 0.01, None, "wax_b")
            m.ellipsoid(Q(x, h - 0.05, 0.05), (0.04, 0.07, 0.04), "wax_b", R=F)
    else:                                                  # a hen. It takes a certain courage
        m.ellipsoid(Q(0, 0.52), (0.27, 0.3, 0.24), "wax_o", R=F)
        for s in (-1, 1):
            for i in range(3):
                m.ellipsoid(Q(0.27 * s, 0.62 - 0.12 * i, 0.02), (0.07, 0.13, 0.13), "wax_y", R=F)
        m.sphere(Q(0, 1.0), 0.17, "wax_o")
        m.capsule(Q(0, 0.98, 0.14), Q(0, 0.95, 0.31), 0.06, 0.01, "gold")
        for i in range(3):
            m.sphere(Q(0, 1.2 - 0.02 * i, 0.09 - 0.1 * i), 0.065, "wax_r")
        for s in (-1, 1):
            m.sphere(Q(0.08 * s, 1.05, 0.14), 0.035, "chalk")
            m.sphere(Q(0.08 * s, 1.05, 0.17), 0.018, "night2")
        m.sphere(Q(0.24, 0.1, 0.2), 0.08, "chalk")
    return m


def curtain():
    """The theatre: two poles, one sheet, and a sun that hangs on a nail."""
    m = KModel()
    for x in (-1.25, 1.25):
        m.capsule(V(x, 0, 0), V(x, 1.75, 0), 0.06, None, "wax_y")
        m.sphere(V(x, 1.82, 0), 0.1, "gold")
    m.capsule(V(-1.25, 1.66, 0), V(1.25, 1.66, 0), 0.045, None, "wax_y")
    for i in range(17):
        x = -1.16 + i * 0.145
        gap = abs(i - 8)
        lo = 0.06 if gap > 3 else 0.7 + 0.1 * (3 - gap)
        m.capsule(V(x, 1.6, 0.04 * (i % 2)), V(x + (0.05 if gap < 4 else 0), lo, 0.05 * (i % 2)), 0.085, 0.095, "wax_r" if i % 2 else "wax_r_d")
    m.box((0, 0.6, -0.12), (1.0, 0.56, 0.02), "wax_b", r=0.01)
    m.cyl(V(0.45, 0.82, -0.09), V(0.45, 0.82, -0.05), 0.16, "gold")
    for x, y in ((-0.5, 0.86), (-0.3, 0.9), (-0.4, 0.8)):
        m.sphere(V(x, y, -0.08), 0.09, "chalk")
    m.box((0, 0.18, -0.08), (1.0, 0.16, 0.02), "wax_g", r=0.01)
    for i in range(9):
        m.sphere(V(-1.12 + 0.28 * i, 1.66, 0.1), 0.055, "gold" if i % 2 else "wax_b")
    return m


def table12():
    m = KModel()
    for a, b in ((0.4, 0.4), (-0.4, 0.4), (0.4, -0.4), (-0.4, -0.4)):
        m.capsule((a, 0, b), (a * 0.94, 0.5, b * 0.94), 0.055, None, "wax_v")
    m.box((0, 0.53, 0), (0.5, 0.04, 0.5), "wax_v", R=rot(yaw=0.03), r=0.03)
    m.box((0, 0.572, 0), (0.42, 0.012, 0.42), "chalk", R=rot(yaw=0.09), r=0.01)
    return m


def chair12(c="wax_g", sg=1):
    m = KModel()
    for a, b in ((0.18, 0.18), (-0.18, 0.18), (0.18, -0.18), (-0.18, -0.18)):
        m.capsule(Q(a, 0, b), Q(a * 0.9, 0.34, b * 0.9), 0.035, None, c)
    bx(m, 0, 0.37, 0, 0.23, 0.035, 0.23, c, r=0.02)
    for x in (-0.18, 0.18):
        m.capsule(Q(x, 0.36, -0.2), Q(x + 0.02, 0.88, -0.24), 0.035, None, c)
    for y in (0.6, 0.78):
        bx(m, 0.01, y, -0.23, 0.2, 0.045, 0.02, c, roll=0.06 * sg, r=0.015)
    return m


def model12():
    m = scaled(house12(True), 0.24)
    m.box((0, 0.0, 0), (0.44, 0.03, 0.44), "wood", r=0.01)
    return m


HOUSE = {
    "tw_house0": (house12, 270, 420, 84), "tw_house1": (L(house12, True), 270, 420, 84), "fu_twelve": (model12, 84, 116, 26),
    "tw_wall": (crayonwall, 84, 104, 26), "tw_wall1": (L(crayonwall, "wax_y", "wax_o", 1), 84, 104, 26), "tw_wall2": (L(crayonwall, "wax_y", "wax_o", 2), 84, 104, 26),
    "tw_wallb": (L(crayonwall, "wax_b", "wax_v"), 84, 104, 26), "tw_wallb1": (L(crayonwall, "wax_b", "wax_v", 1), 84, 104, 26), "tw_wallb2": (L(crayonwall, "wax_b", "wax_v", 2), 84, 104, 26),
    "tw_wallp": (L(crayonwall, "wax_p", "wax_r"), 84, 104, 26), "tw_wallp1": (L(crayonwall, "wax_p", "wax_r", 1), 84, 104, 26), "tw_wallp2": (L(crayonwall, "wax_p", "wax_r", 2), 84, 104, 26),
    "tw_stove": (stove, 80, 100, 28), "tw_bowl": (bowl, 64, 90, 22), "tw_yarn": (yarn, 74, 60, 24), "tw_yarnb": (L(yarn, "wax_b"), 74, 60, 24), "tw_fuse0": (fuse, 64, 56, 24), "tw_fuse1": (L(fuse, True), 64, 56, 24),
    "tw_word": (word, 64, 54, 20), "tw_wordr": (L(word, "wax_r"), 64, 54, 20), "tw_crayon": (crayon, 74, 44, 22), "tw_crayony": (L(crayon, "wax_y"), 74, 44, 22), "tw_crayonb": (L(crayon, "wax_b"), 74, 44, 22), "tw_crayonr": (L(crayon, "wax_r"), 74, 44, 22),
    "tw_cot": (cot, 84, 100, 26), "tw_loose0": (loose, 74, 48, 24), "tw_loose1": (L(loose, 1), 74, 48, 24), "tw_loose2": (L(loose, 2), 74, 48, 24), "tw_rackq": (rack, 70, 104, 22), "tw_racks": (L(rack, "s"), 70, 104, 22), "tw_rackc": (L(rack, "c"), 74, 104, 22), "tw_rackh": (L(rack, "h"), 70, 104, 22),
    "tw_curtain": (curtain, 200, 190, 60), "tw_table": (table12, 84, 72, 26), "tw_chair": (chair12, 56, 72, 18), "tw_chairr": (L(chair12, "wax_r", -1), 56, 72, 18), "tw_chairx": (L(chair12, "wax_v", 1), 56, 72, 18),
    "tw_door": (door12, 80, 110, 28), "tw_door1": (L(door12, True), 100, 120, 34),
}
base.P.update(HOUSE)

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main(a[1:] or [*HOUSE] if a[:1] == ["sheet"] else a)
