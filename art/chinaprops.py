"""Willowware: a country that is being saved for best. Teapots to live in, willows with a glaze on, and everything else that must not be touched.
Registers into props.P after golfprops.py. `python chinaprops.py sheet [names]` writes a contact sheet."""
import sys

from golfprops import *
from golfprops import base, KModel, math, np
from kit import Material

base.RAMP.update(navy2=(280, 8, (0.16, 0.56), 0.075))
base.RAMP.update(glaze=(250, 8, (0.56, 0.995), 0.018), delft=(264, 7, (0.28, 0.72), 0.17), blush=(12, 7, (0.52, 0.93), 0.1), tea=(56, 6, (0.34, 0.72), 0.12))
base.MATS.update(navy2=Material("navy2", gain=0.9, bias=0.1, spec=0.7, shine=16)); base.MATS.update({"glaze": Material("glaze", gain=0.95, bias=0.06, spec=0.7, shine=24), "delft": Material("delft", gain=0.95, bias=0.03, spec=0.5, shine=20), "blush": Material("blush", gain=0.95, bias=0.05, spec=0.4), "tea": Material("tea", gain=0.9, bias=0.06, spec=0.9, shine=24)})
T_ = 2 * math.pi
V = lambda *a: np.array(a, float)


def rings(m, c, r, n, mat="delft", s=0.05, h=1.3):
    """Painted leaves, all the way round."""
    for q in range(n):
        t = q * T_ / n + 0.2
        m.ellipsoid(tuple(V(*c) + V(r * math.cos(t), 0, r * math.sin(t))), (s, s * h, s), mat)


def seam(m, pts, w=0.03):
    for a, b in zip(pts, pts[1:]):
        m.capsule(tuple(a), tuple(b), w, w, "gold")


def saucer(m, y, r, mat="glaze", rim="delft"):
    m.cyl((0, y, 0), (0, y + 0.05, 0), r * 0.6, mat); m.cyl((0, y + 0.03, 0), (0, y + 0.12, 0), r * 0.62, mat, r2=r); m.torus((0, y + 0.12, 0), r, 0.03, rim)


def willow(seed=1, h=1.5, leaf="delft"):
    """A willow, once painted on. It has gone on growing."""
    m, g = KModel(), np.random.default_rng(seed)
    b = V(0.12, h, 0.05)
    m.capsule((0, 0, 0), (0.1, h * 0.5, -0.04), 0.17, 0.12, "glaze", k=0.04); m.capsule((0.1, h * 0.5, -0.04), tuple(b), 0.12, 0.09, "glaze", k=0.04)
    for q in range(4):
        t = q * T_ / 4 + 0.5; m.capsule((0, 0.1, 0), (0.32 * math.cos(t), -0.02, 0.32 * math.sin(t)), 0.09, 0.03, "glaze", k=0.05)
    seam(m, [V(0.16, 0.2, 0.05), V(0.2, 0.45, 0.0), V(0.17, 0.65, 0.08), V(0.22, 0.85, 0.0)], 0.022)
    n = 11
    for q in range(n):
        t = q * T_ / n + g.uniform(-0.1, 0.1); r = g.uniform(0.5, 0.78)
        top = b + V(r * 0.6 * math.cos(t), 0.42 + g.uniform(-0.05, 0.08), r * 0.6 * math.sin(t)); m.capsule(tuple(b), tuple(top), 0.05, 0.035, "glaze", k=0.03)
        L = g.uniform(0.7, 1.05); p = top
        for j in range(6):
            f = (j + 1) / 6; e = b + V((r * (0.6 + 0.5 * f)) * math.cos(t), 0.42 - L * f * f, (r * (0.6 + 0.5 * f)) * math.sin(t)); m.capsule(tuple(p), tuple(e), 0.11 - 0.012 * j, 0.1 - 0.013 * j, leaf if (q + j) % 4 else "glaze", k=0.01); p = e
    for q in range(7):
        t = q * T_ / 7; m.ellipsoid(tuple(b + V(0.3 * math.cos(t), 0.46, 0.3 * math.sin(t))), (0.2, 0.13, 0.2), leaf, k=0.04)
    return m


def pothouse(kind="blue"):
    """Somebody lives in the teapot. They come out when it is poured."""
    a = {"blue": "delft", "rose": "blush"}[kind]; m = KModel(); saucer(m, 0, 1.5, rim="gold")
    m.ellipsoid((0, 1.0, 0), (1.16, 0.96, 1.16), "glaze"); m.cyl((0, 0.08, 0), (0, 0.4, 0), 0.8, "glaze", r2=0.9); m.torus((0, 1.02, 0), 1.17, 0.05, a); m.torus((0, 1.72, 0), 0.72, 0.07, "gold"); rings(m, (0, 0.62, 0), 1.06, 16, a, 0.09, 1.5); rings(m, (0, 1.38, 0), 1.06, 14, a, 0.07, 1.2)
    m.ellipsoid((0, 1.78, 0), (0.7, 0.3, 0.7), a); m.sphere((0, 2.16, 0), 0.16, "gold")
    m.capsule((-0.95, 0.9, 0), (-1.5, 1.2, 0), 0.22, 0.16, "glaze", k=0.05); m.capsule((-1.5, 1.2, 0), (-1.72, 1.72, 0), 0.16, 0.12, "glaze", k=0.03); m.torus((-1.73, 1.74, 0), 0.13, 0.04, a, axis=(-0.3, 1, 0))
    m.torus((0, 1.05, -1.32), 0.42, 0.09, "glaze", axis=(1, 0, 0))
    d = V(0.7071, 0, 0.7071); u = V(0.7071, 0, -0.7071)
    for off, w, h, y in ((0.0, 0.26, 0.44, 0.62),):
        c = d * 1.06 + u * off; m.capsule(tuple(c + V(0, 0.28, 0)), tuple(c + V(0, y + 0.25, 0)), w, w, "gold"); c = c + d * 0.07; m.capsule(tuple(c + V(0, 0.26, 0)), tuple(c + V(0, y + 0.23, 0)), w * 0.8, w * 0.8, a); m.sphere(tuple(c + d * 0.2 + u * 0.1 + V(0, 0.55, 0)), 0.045, "gold")
    for off in (-0.66, 0.66):
        c = (d * 0.88 + u * off); c = c / np.linalg.norm(c) * 1.1; m.sphere(tuple(c + V(0, 1.24, 0)), 0.2, "gold"); m.sphere(tuple(c * 1.06 + V(0, 1.24, 0)), 0.17, "amber")
    return m


def cuphouse():
    """Upside down, because of the rain."""
    m = KModel(); m.cyl((0, 0.05, 0), (0, 1.2, 0), 0.98, "glaze", r2=0.66); m.torus((0, 0.08, 0), 0.98, 0.06, "gold"); m.torus((0, 0.42, 0), 0.93, 0.045, "blush"); m.ellipsoid((0, 1.2, 0), (0.66, 0.16, 0.66), "glaze"); m.cyl((0, 1.3, 0), (0, 1.44, 0), 0.4, "glaze"); m.torus((0, 1.42, 0), 0.4, 0.05, "gold"); rings(m, (0, 0.8, 0), 0.82, 12, "blush", 0.09, 1.0); m.torus((-0.94, 0.62, -0.0), 0.28, 0.08, "glaze", axis=(0, 0, 1))
    d = V(0.7071, 0, 0.7071); u = V(0.7071, 0, -0.7071); c = d * 0.84; m.capsule(tuple(c + V(0, 0.2, 0)), tuple(c + V(0, 0.66, 0)), 0.23, 0.2, "gold"); c = c + d * 0.07; m.capsule(tuple(c + V(0, 0.18, 0)), tuple(c + V(0, 0.64, 0)), 0.18, 0.16, "delft")
    for o in (-0.55, 0.55):
        c = d * 0.62 + u * o; m.sphere(tuple(c + V(0, 0.82, 0)), 0.15, "amber")
    m.cyl((0.1, 1.4, -0.1), (0.1, 1.75, -0.1), 0.09, "delft"); m.torus((0.1, 1.75, -0.1), 0.09, 0.03, "gold"); return m


def vase(kind=0):
    m = KModel(); a = ("delft", "blush", "delft")[kind]; m.cyl((0, 0, 0), (0, 0.12, 0), 0.26, "glaze", r2=0.2); m.cyl((0, 0.1, 0), (0, 0.62, 0), 0.2, "glaze", k=0.05, r2=0.42); m.ellipsoid((0, 0.76, 0), (0.45, 0.32, 0.45), "glaze", k=0.05); m.cyl((0, 1.0, 0), (0, 1.3, 0), 0.22, "glaze", k=0.05, r2=0.15); m.cyl((0, 1.3, 0), (0, 1.42, 0), 0.15, "glaze", r2=0.27); m.torus((0, 1.42, 0), 0.27, 0.03, "gold"); m.torus((0, 1.02, 0), 0.24, 0.03, a); m.torus((0, 0.3, 0), 0.29, 0.03, a); rings(m, (0, 0.76, 0), 0.44, 10, a, 0.07, 1.6)
    if kind == 2:
        f = lambda t, h: V(0.47 * math.cos(t), h, 0.47 * math.sin(t)); seam(m, [f(0.4, 1.0), f(0.7, 0.85), f(0.5, 0.7), f(0.95, 0.55)]); seam(m, [f(0.7, 0.85), f(1.2, 0.9), f(1.5, 0.75)])
    else:
        for q in range(5):
            t = q * T_ / 5; m.capsule((0, 1.35, 0), (0.32 * math.cos(t), 1.8 + 0.1 * (q % 2), 0.32 * math.sin(t)), 0.022, 0.018, "leaf"); m.sphere((0.32 * math.cos(t), 1.84 + 0.1 * (q % 2), 0.32 * math.sin(t)), 0.11, "blush" if kind == 0 else "cyan")
    return m


def shards():
    m = KModel(); g = np.random.default_rng(4); m.cyl((0, 0, 0), (0, 0.3, 0), 0.34, "glaze", r2=0.44)
    for q in range(7):
        t = q * T_ / 7; h = 0.3 + g.uniform(0.0, 0.34); m.capsule((0.42 * math.cos(t), 0.25, 0.42 * math.sin(t)), (0.5 * math.cos(t), h, 0.5 * math.sin(t)), 0.08, 0.02, "glaze" if q % 2 else "delft")
    for x, z in ((0.55, 0.42), (-0.5, 0.5), (0.7, -0.1)):
        m.ellipsoid((x, 0.06, z), (0.15, 0.04, 0.1), "glaze"); m.ellipsoid((x, 0.1, z), (0.07, 0.03, 0.05), "delft")
    return m


def stack(kind="plates"):
    m = KModel(); g = np.random.default_rng(7 if kind == "plates" else 3)
    if kind == "plates":
        y, x = 0.0, 0.0
        for q in range(13):
            r = 0.5 - 0.012 * q; x += g.uniform(-0.03, 0.03); m.cyl((x, y, 0), (x, y + 0.045, 0), r * 0.62, "glaze"); m.cyl((x, y + 0.03, 0), (x, y + 0.1, 0), r * 0.62, "glaze", r2=r); m.torus((x, y + 0.1, 0), r, 0.026, ("delft", "gold", "blush")[q % 3]); y += 0.095
        m.cyl((x, y, 0), (x, y + 0.05, 0), 0.16, "glaze"); m.cyl((x, y + 0.04, 0), (x, y + 0.26, 0), 0.13, "glaze", r2=0.21); m.torus((x, y + 0.26, 0), 0.21, 0.022, "gold")
    else:
        y = 0.0
        for q in range(5):
            r = 0.36 - 0.02 * q; x = 0.05 * math.sin(q * 2.1); m.cyl((x, y, 0), (x, y + 0.3, 0), r * 0.66, "glaze", r2=r); m.torus((x, y + 0.3, 0), r, 0.028, ("gold", "delft")[q % 2]); m.torus((x, y + 0.16, 0), r * 0.86, 0.026, ("delft", "blush")[q % 2]); m.torus((x + (0.3 if q % 2 else -0.3), y + 0.16, 0.12), 0.1, 0.032, "glaze", axis=(0, 0, 1)); y += 0.27
    return m


def cloche():
    """Whatever is in there has not been touched since it was put there. That is what it is for."""
    m = KModel(); m.cyl((0, 0, 0), (0, 0.5, 0), 0.4, "marble", r2=0.34); m.cyl((0, 0.5, 0), (0, 0.58, 0), 0.5, "gold"); m.capsule((0, 0.62, 0), (0, 0.8, 0), 0.16, 0.12, "glaze"); m.sphere((0, 0.94, 0), 0.13, "blush"); m.torus((0, 0.62, 0), 0.42, 0.02, "metal")
    for q in range(10):
        t = q * T_ / 10
        for j in range(5):
            a, b = j * 0.3, (j + 1) * 0.3; m.capsule((0.42 * math.cos(a) * math.cos(t), 0.6 + 0.72 * math.sin(a), 0.42 * math.cos(a) * math.sin(t)), (0.42 * math.cos(b) * math.cos(t), 0.6 + 0.72 * math.sin(b), 0.42 * math.cos(b) * math.sin(t)), 0.014, 0.014, "cyan")
    m.sphere((0, 1.36, 0), 0.06, "gold"); return m


def spoon():
    m = KModel(); m.ellipsoid((0, 0.02, 0), (0.3, 0.1, 0.3), "soil"); m.capsule((0, 0, 0), (0.12, 1.5, -0.08), 0.05, 0.035, "metal"); m.ellipsoid((0.17, 1.86, -0.12), (0.24, 0.36, 0.1), "metal", k=0.04); m.ellipsoid((0.2, 1.86, -0.05), (0.15, 0.25, 0.06), "delft"); return m


def fork():
    m = KModel(); m.ellipsoid((0, 0.02, 0), (0.3, 0.1, 0.3), "soil"); m.capsule((0, 0, 0), (-0.06, 1.35, 0), 0.05, 0.045, "metal"); m.capsule((-0.24, 1.42, 0.0), (0.12, 1.42, 0), 0.07, 0.07, "metal", k=0.03)
    for q in range(4):
        m.capsule((-0.24 + 0.12 * q, 1.42, 0), (-0.26 + 0.125 * q, 1.95, 0), 0.036, 0.02, "metal")
    return m


def sugar(seed=2, n=3):
    m, g = KModel(), np.random.default_rng(seed)
    for q in range(n):
        a = g.uniform(0, 1.5); R = np.array(((math.cos(a), 0, math.sin(a)), (0, 1, 0), (-math.sin(a), 0, math.cos(a)))); s = g.uniform(0.24, 0.32); t = q * T_ / 3
        c = (0.36 * math.cos(t), s, 0.36 * math.sin(t)) if q < 3 else (0.02, 0.8, 0.04); m.box(c, (s, s, s), "snow", R=R, r=0.05)
    for q in range(12):
        t = g.uniform(0, T_); m.sphere((0.75 * math.cos(t), 0.03, 0.75 * math.sin(t)), 0.045, "snow")
    return m


def cake():
    """Three floors, for looking at."""
    m = KModel(); y = 0.0
    for r in (0.72, 0.52, 0.32):
        m.cyl((0, y, 0), (0, y + 0.05, 0), r * 0.7, "glaze"); m.cyl((0, y + 0.04, 0), (0, y + 0.1, 0), r * 0.7, "glaze", r2=r); m.torus((0, y + 0.1, 0), r, 0.03, "gold"); n = int(r * 13)
        for q in range(n):
            t = q * T_ / n; c = (r * 0.72 * math.cos(t), y + 0.19, r * 0.72 * math.sin(t)); m.sphere(c, 0.1, ("blush", "snow", "gold")[q % 3]); m.sphere((c[0], c[1] + 0.09, c[2]), 0.035, "rose")
        m.cyl((0, y + 0.1, 0), (0, y + 0.5, 0), 0.045, "gold"); y += 0.5
    m.torus((0, y + 0.1, 0), 0.1, 0.03, "gold", axis=(1, 0, 1)); return m


def bridge():
    m = KModel(); u, w = V(1, 0, 0), V(0, 0, 1)
    for q in range(17):
        f = q / 16 * 2 - 1; y = 0.52 * (1 - f * f); m.box(tuple(u * f * 1.5 + V(0, y, 0)), (0.13, 0.06, 0.55), "glaze" if q % 2 else "delft", R=np.eye(3), r=0.03)
        for z in (-0.5, 0.5):
            p = u * f * 1.5 + w * z + V(0, y, 0); m.capsule(tuple(p), tuple(p + V(0, 0.4, 0)), 0.03, 0.03, "glaze")
            if q:
                g = (q - 1) / 16 * 2 - 1; o = u * g * 1.5 + w * z + V(0, 0.52 * (1 - g * g) + 0.42, 0); m.capsule(tuple(o), tuple(p + V(0, 0.42, 0)), 0.05, 0.05, "delft")
    return m


def pagoda():
    """The one from the plate. The door is painted on. It opens anyway."""
    m = KModel(); saucer(m, 0, 1.35, rim="gold"); y = 0.1
    for r, h in ((0.86, 0.8), (0.64, 0.62), (0.42, 0.5)):
        m.cyl((0, y, 0), (0, y + h, 0), r, "glaze", r2=r * 0.95)
        for q in range(8):
            t = q * T_ / 8; m.capsule((r * math.cos(t), y, r * math.sin(t)), (r * 0.96 * math.cos(t), y + h, r * 0.96 * math.sin(t)), 0.05, 0.05, "delft")
        y += h; m.cyl((0, y, 0), (0, y + 0.26, 0), r * 1.6, "delft", r2=r * 0.75); m.torus((0, y + 0.02, 0), r * 1.58, 0.045, "gold")
        for q in range(8):
            t = q * T_ / 8 + 0.2; m.capsule((r * 1.45 * math.cos(t), y + 0.04, r * 1.45 * math.sin(t)), (r * 1.78 * math.cos(t), y + 0.18, r * 1.78 * math.sin(t)), 0.06, 0.02, "gold")
        y += 0.24
    m.cyl((0, y, 0), (0, y + 0.45, 0), 0.06, "gold", r2=0.02); m.sphere((0, y + 0.12, 0), 0.11, "gold"); d = V(0.7071, 0, 0.7071); c = d * 0.86; m.capsule(tuple(c + V(0, 0.2, 0)), tuple(c + V(0, 0.6, 0)), 0.23, 0.23, "gold"); c = c + d * 0.08; m.capsule(tuple(c + V(0, 0.18, 0)), tuple(c + V(0, 0.58, 0)), 0.18, 0.18, "delft"); return m


def cabinet():
    m = KModel(); R = np.array(((0.7071, 0, 0.7071), (0, 1, 0), (-0.7071, 0, 0.7071))); u, d = V(0.7071, 0, -0.7071), V(0.7071, 0, 0.7071)
    m.box((0, 0.98, 0), (0.95, 0.98, 0.3), "wood", R=R, r=0.04); m.box((0, 2.02, 0), (1.05, 0.08, 0.38), "wood_l", R=R, r=0.04); m.box((0, 0.1, 0), (1.03, 0.1, 0.37), "wood_d", R=R, r=0.03)
    for y in (0.36, 0.92, 1.48):
        m.box(tuple(d * 0.26 + V(0, y + 0.2, 0)), (0.84, 0.22, 0.08), "dark", R=R, r=0.01); m.box(tuple(d * 0.34 + V(0, y - 0.03, 0)), (0.86, 0.025, 0.06), "gold", R=R, r=0.01)
        for q in range(5):
            c = d * 0.36 + u * (-0.62 + 0.31 * q) + V(0, y + 0.2, 0)
            if (q + int(y * 4)) % 3 == 0:
                m.cyl(tuple(c - V(0, 0.16, 0)), tuple(c + V(0, 0.04, 0)), 0.07, "glaze", r2=0.12); m.torus(tuple(c + V(0, 0.04, 0)), 0.12, 0.02, "gold")
            else:
                m.cyl(tuple(c), tuple(c + d * 0.04), 0.16, "glaze"); m.torus(tuple(c + d * 0.045), 0.145, 0.02, ("delft", "blush")[q % 2], axis=tuple(d)); m.sphere(tuple(c + d * 0.03), 0.05, "delft")
    return m


def bigplate(mended=False):
    """A plate as high as a house wall, with the whole story on it."""
    m = KModel(); d = V(0.62, 0.26, 0.62); d = d / np.linalg.norm(d); u = V(0.7071, 0, -0.7071); w = np.cross(u, d); w = w if w[1] > 0 else -w; c = V(0, 1.12, 0); P = lambda a, b, e=0.1: tuple(c + u * a + w * b + d * e)
    m.cyl(tuple(c - d * 0.04), tuple(c + d * 0.02), 1.08, "glaze"); m.torus(tuple(c + d * 0.03), 1.08, 0.055, "gold", axis=tuple(d)); m.torus(tuple(c + d * 0.03), 0.8, 0.03, "delft", axis=tuple(d))
    for q in range(18):
        t = q * T_ / 18; m.ellipsoid(P(0.94 * math.cos(t), 0.94 * math.sin(t), 0.05), (0.07, 0.07, 0.07), "delft")
    for x in (-0.34, 0.36):                                       # the willow on one side, the house on the other
        pass
    m.capsule(P(-0.42, -0.36, 0.06), P(-0.36, 0.2, 0.06), 0.045, 0.035, "delft")
    for q in range(6):
        m.capsule(P(-0.36, 0.22, 0.06), P(-0.68 + 0.13 * q, -0.06 + 0.06 * (q % 2), 0.06), 0.045, 0.03, "delft")
    m.box(P(0.4, -0.2, 0.04), (0.16, 0.14, 0.1), "delft", r=0.02); m.capsule(P(0.16, 0.02, 0.06), P(0.64, 0.02, 0.06), 0.05, 0.05, "delft"); m.capsule(P(0.26, 0.12, 0.06), P(0.54, 0.12, 0.06), 0.05, 0.05, "delft")
    for q in range(5):
        a, b = -0.3 + 0.1 * q, -0.3 + 0.1 * (q + 1); m.capsule(P(a, -0.42 + 0.14 * math.sin(q * 0.628), 0.05), P(b, -0.42 + 0.14 * math.sin((q + 1) * 0.628), 0.05), 0.03, 0.03, "delft")
    for x, y in ((-0.05, 0.42), (0.12, 0.5)):
        m.capsule(P(x - 0.1, y + 0.05, 0.05), P(x, y, 0.05), 0.026, 0.026, "delft"); m.capsule(P(x, y, 0.05), P(x + 0.1, y + 0.05, 0.05), 0.026, 0.026, "delft")
    m.capsule((-0.3, 0, 0.3), (-0.34, 0.9, -0.34), 0.05, 0.05, "wood"); m.box((0.1, 0.08, 0.1), (0.5, 0.08, 0.16), "wood", R=np.array(((0.7071, 0, 0.7071), (0, 1, 0), (-0.7071, 0, 0.7071))), r=0.03)
    if mended:
        seam(m, [V(*P(*a, 0.07)) for a in ((-0.1, 1.05), (0.05, 0.7), (-0.08, 0.3), (0.1, 0.0), (-0.05, -0.4), (0.12, -0.75), (0.0, -1.05))], 0.036); seam(m, [V(*P(*a, 0.07)) for a in ((0.1, 0.0), (0.5, 0.25), (1.0, 0.3))], 0.036)
    return m


def halfplate(left=True):
    """One half of it. The other half has got the other one on it."""
    m = KModel(); s = -1 if left else 1; m.cyl((0, 0.0, 0), (0, 0.06, 0), 0.5, "glaze"); m.torus((0, 0.07, 0), 0.5, 0.035, "gold"); m.torus((0, 0.07, 0), 0.34, 0.02, "delft"); m.capsule((-0.2 * s, 0.09, 0), (0.2 * s, 0.09, 0.1), 0.04, 0.03, "delft"); m.sphere((0.12 * s, 0.1, -0.16), 0.06, "delft"); return m


def kettle():
    m = KModel()
    for q in range(3):
        t = q * T_ / 3 + 0.4; m.capsule((0.3 * math.cos(t), 0.4, 0.3 * math.sin(t)), (0.44 * math.cos(t), 0, 0.44 * math.sin(t)), 0.05, 0.04, "dark")
    m.torus((0, 0.4, 0), 0.34, 0.04, "dark"); m.sphere((0, 0.16, 0), 0.14, "amber"); m.sphere((0.08, 0.24, 0.04), 0.09, "rose"); m.ellipsoid((0, 0.76, 0), (0.46, 0.36, 0.46), "copper"); m.torus((0, 0.8, 0), 0.46, 0.03, "gold"); m.ellipsoid((0, 1.08, 0), (0.24, 0.08, 0.24), "copper"); m.sphere((0, 1.2, 0), 0.06, "gold"); m.capsule((0.36, 0.76, 0), (0.7, 1.06, 0), 0.1, 0.05, "copper"); m.torus((0, 1.1, 0), 0.4, 0.035, "wood", axis=(0, 0, 1)); return m


def longtable():
    m = KModel(); R = np.array(((0.7071, 0, 0.7071), (0, 1, 0), (-0.7071, 0, 0.7071))); u, d = V(0.7071, 0, -0.7071), V(0.7071, 0, 0.7071)
    for a in (-1.0, 1.0):
        for b in (-0.32, 0.32):
            m.capsule(tuple(u * a + d * b), tuple(u * a + d * b + V(0, 0.6, 0)), 0.06, 0.06, "wood")
    m.box((0, 0.64, 0), (1.25, 0.05, 0.52), "snow", R=R, r=0.03); m.box((0, 0.6, 0), (1.28, 0.1, 0.55), "blush", R=R, r=0.04)
    for a in (-0.85, -0.28, 0.28, 0.85):
        for b in (-0.28, 0.28):
            c = u * a + d * b + V(0, 0.71, 0); m.cyl(tuple(c), tuple(c + V(0, 0.03, 0)), 0.17, "glaze"); m.torus(tuple(c + V(0, 0.035, 0)), 0.16, 0.018, "gold"); m.sphere(tuple(c + V(0, 0.02, 0)), 0.06, "delft")
    m.cyl((0, 0.7, 0), (0, 0.9, 0), 0.05, "gold"); m.sphere((0, 1.0, 0), 0.12, "blush"); m.sphere((0.1, 0.94, 0.05), 0.09, "leaf"); return m


def chair():
    m = KModel(); R = np.array(((0.7071, 0, 0.7071), (0, 1, 0), (-0.7071, 0, 0.7071))); u, d = V(0.7071, 0, -0.7071), V(0.7071, 0, 0.7071)
    for a in (-0.2, 0.2):
        for b in (-0.2, 0.2):
            m.capsule(tuple(u * a + d * b), tuple(u * a + d * b + V(0, 0.38, 0)), 0.035, 0.035, "gold")
        m.capsule(tuple(u * a - d * 0.2 + V(0, 0.38, 0)), tuple(u * a - d * 0.26 + V(0, 0.98, 0)), 0.035, 0.035, "gold")
    m.box((0, 0.42, 0), (0.26, 0.05, 0.25), "blush", R=R, r=0.04); m.ellipsoid(tuple(-d * 0.24 + V(0, 0.76, 0)), (0.17, 0.2, 0.17), "blush"); m.capsule(tuple(u * 0.2 - d * 0.26 + V(0, 0.98, 0)), tuple(-u * 0.2 - d * 0.26 + V(0, 0.98, 0)), 0.05, 0.05, "gold"); return m


def tuesday():
    """Old Tuesday (shared/tales/willow.js), as far as anybody has ever seen: the head, out of the water, with fifty years of hooks in the lip and a ribbon on every one."""
    m = KModel(); u, d = V(0.7071, 0, -0.7071), V(0.7071, 0, 0.7071)  # along the pier, and towards whoever is looking
    m.ellipsoid((0, 0.55, 0), (1.05, 0.95, 1.05), "navy2"); m.ellipsoid(tuple(-d * 0.7 + V(0, 0.1, 0)), (1.3, 0.6, 1.3), "navy2", k=0.3); m.ellipsoid(tuple(d * 0.3 + V(0, 0.2, 0)), (0.92, 0.55, 0.92), "wall", k=0.08)
    m.capsule(tuple(d * 0.98 + u * 0.7 + V(0, 0.5, 0)), tuple(d * 1.16 + V(0, 0.42, 0)), 0.05, 0.05, "dark"); m.capsule(tuple(d * 1.16 + V(0, 0.42, 0)), tuple(d * 0.98 - u * 0.7 + V(0, 0.5, 0)), 0.05, 0.05, "dark")
    for q in (-1, 1): c = d * 0.72 + u * 0.62 * q + V(0, 0.98, 0); m.sphere(tuple(c), 0.17, "wall"); m.sphere(tuple(c + d * 0.1 + V(0, 0.03, 0)), 0.115, "dark"); m.sphere(tuple(c + d * 0.17 + V(0, 0.09, 0) + u * 0.03), 0.035, "wall"); m.capsule(tuple(c + u * 0.16 + V(0, 0.18, 0)), tuple(c - u * 0.16 + V(0, 0.2, 0)), 0.05, 0.05, "navy2")
    for i in range(9): a = (i - 4) / 4; c = d * (1.13 - 0.16 * a * a) + u * 0.68 * a + V(0, 0.36 + 0.08 * a * a, 0); m.capsule(tuple(c), tuple(c + d * 0.05 - V(0, 0.13, 0)), 0.018, 0.018, "metal"); m.capsule(tuple(c + d * 0.05 - V(0, 0.13, 0)), tuple(c + d * 0.1 - V(0, 0.07, 0)), 0.018, 0.01, "metal"); k = ("rose", "amber", "cyan", "lime", "violet")[i % 5]; m.sphere(tuple(c + d * 0.04), 0.04, k); m.capsule(tuple(c + d * 0.04), tuple(c + d * 0.05 + u * 0.05 - V(0, 0.16, 0)), 0.025, 0.012, k)
    for i in range(7): a = i * 2.4; m.sphere(tuple(V(0, 1.38, 0) + u * 0.42 * math.cos(a) * (i % 3) * 0.5 + d * (0.1 + 0.25 * math.sin(a)) - V(0, 0.05 * (i % 3), 0)), 0.045, "cyan")
    for i in range(14): a = i * math.tau / 14; m.sphere((1.32 * math.cos(a), 0.0, 1.32 * math.sin(a)), 0.13 + 0.05 * (i % 3), "snow")
    return m


def bossdoor():
    """The way in (shared/tales/stint.js): two very large leaves, a pair of lamps, and a doormat."""
    m = KModel(); u, d = V(0, 0, 1), V(1, 0, 0)
    for q in (-1, 1): m.box(tuple(u * 1.22 * q + V(0, 1.15, 0)), (0.24, 1.15, 0.24), "stone", r=0.05); m.box(tuple(u * 1.22 * q + V(0, 0.12, 0)), (0.32, 0.12, 0.32), "stone", r=0.04); m.box(tuple(u * 1.22 * q + V(0, 2.36, 0)), (0.31, 0.1, 0.31), "gold", r=0.03); m.sphere(tuple(u * 1.22 * q + V(0, 2.62, 0)), 0.17, "amber")
    m.box((0, 2.42, 0), (0.2, 0.2, 1.3), "stone", r=0.05); m.sphere((0.16, 2.44, 0), 0.24, "wall"); m.box((0.24, 2.28, 0), (0.1, 0.1, 0.12), "wall", r=0.03)
    for q in (-1, 1): m.sphere(tuple(u * 0.09 * q + V(0.37, 2.46, 0)), 0.065, "dark"); m.capsule(tuple(u * 0.2 * q + V(0.12, 2.6, 0)), tuple(u * 0.42 * q + V(0.12, 2.86, 0)), 0.07, 0.02, "wall")
    for q in (-1, 1):
        m.box(tuple(u * 0.49 * q + V(0, 1.06, 0)), (0.09, 1.04, 0.46), "wood", r=0.03)
        for y in (0.35, 1.05, 1.75): m.box(tuple(u * 0.49 * q + V(0.1, y, 0)), (0.03, 0.06, 0.45), "dark", r=0.01)
        m.sphere(tuple(u * 0.14 * q + V(0.15, 1.05, 0)), 0.08, "gold")
    m.box((0.72, 0.03, 0), (0.34, 0.03, 0.62), "roof2", r=0.02); return m


def ropes():
    m = KModel(); u = V(0.7071, 0, -0.7071)
    for a in (-0.62, 0.62):
        c = u * a; m.cyl(tuple(c), tuple(c + V(0, 0.05, 0)), 0.15, "gold"); m.capsule(tuple(c), tuple(c + V(0, 0.8, 0)), 0.035, 0.035, "gold"); m.sphere(tuple(c + V(0, 0.86, 0)), 0.075, "gold")
    p = -u * 0.62 + V(0, 0.76, 0)
    for q in range(1, 11):
        f = q / 10 * 2 - 1; e = u * 0.62 * f + V(0, 0.48 + 0.28 * f * f, 0); m.capsule(tuple(p), tuple(e), 0.05, 0.05, "rose"); p = e
    return m


def notouch():
    m = KModel(); m.capsule((0, 0, 0), (0, 0.9, 0), 0.045, 0.04, "gold"); d = V(0.7071, 0, 0.7071); R = np.array(((0.7071, 0, 0.7071), (0, 1, 0), (-0.7071, 0, 0.7071))); m.box((0, 1.12, 0), (0.42, 0.26, 0.05), "gold", R=R, r=0.03); m.box(tuple(d * 0.03 + V(0, 1.12, 0)), (0.36, 0.2, 0.05), "glaze", R=R, r=0.02); c = d * 0.1 + V(0, 1.1, 0); u = V(0.7071, 0, -0.7071)
    m.sphere(tuple(c), 0.08, "delft")
    for q in range(4):
        m.capsule(tuple(c + u * (-0.06 + 0.04 * q)), tuple(c + u * (-0.07 + 0.048 * q) + V(0, 0.14, 0)), 0.02, 0.018, "delft")
    m.capsule(tuple(c + u * 0.17 + V(0, 0.16, 0) + d * 0.03), tuple(c - u * 0.17 - V(0, 0.12, 0) + d * 0.03), 0.024, 0.024, "rose"); return m


def bush():
    m = KModel(); g = np.random.default_rng(12); m.ellipsoid((0, 0.28, 0), (0.42, 0.3, 0.42), "delft")
    for q in range(16):
        t = g.uniform(0, T_); y = g.uniform(0.15, 0.55); r = 0.44 * math.sqrt(max(0.05, 1 - ((y - 0.28) / 0.36) ** 2)); m.ellipsoid((r * math.cos(t), y, r * math.sin(t)), (0.12, 0.09, 0.12), "delft" if q % 3 else "glaze")
    for q in range(6):
        t = q * T_ / 6; m.sphere((0.34 * math.cos(t), 0.46, 0.34 * math.sin(t)), 0.06, "blush"); m.sphere((0.36 * math.cos(t), 0.5, 0.36 * math.sin(t)), 0.03, "gold")
    return m


def flower(c="blush"):
    m = KModel(); m.capsule((0, 0, 0), (0.02, 0.34, 0), 0.022, 0.018, "delft"); m.ellipsoid((0.1, 0.13, 0.04), (0.09, 0.03, 0.05), "delft"); h = V(0.02, 0.4, 0)
    for q in range(6):
        t = q * T_ / 6; m.ellipsoid(tuple(h + V(0.1 * math.cos(t), 0, 0.1 * math.sin(t))), (0.07, 0.035, 0.07), c)
    m.sphere(tuple(h + V(0, 0.03, 0)), 0.05, "gold"); return m


def f_shards():
    m = KModel(); g = np.random.default_rng(5)
    for q in range(8):
        x, z, a = g.uniform(-0.6, 0.6), g.uniform(-0.6, 0.6), g.uniform(0, 3); R = np.array(((math.cos(a), 0, math.sin(a)), (0, 1, 0), (-math.sin(a), 0, math.cos(a)))); m.ellipsoid((x, 0.01, z), (g.uniform(0.06, 0.13), 0.02, g.uniform(0.04, 0.08)), "glaze" if q % 3 else "delft", R=R)
    return m


def f_saucer():
    m = KModel(); m.cyl((0, 0, 0), (0, 0.02, 0), 0.4, "glaze"); m.torus((0, 0.02, 0), 0.4, 0.025, "gold"); m.torus((0, 0.02, 0), 0.24, 0.02, "delft"); m.ellipsoid((0.02, 0.02, 0.02), (0.16, 0.012, 0.16), "tea"); return m


L_ = lambda f, *a: (lambda: f(*a))
C = {
    "wl_tree": (L_(willow, 1), 170, 190, 40), "wl_tree2": (L_(willow, 5, 1.2, "blush"), 160, 170, 38), "wl_tree3": (L_(willow, 9, 0.95), 150, 150, 36), "wl_house": (pothouse, 230, 200, 74), "wl_house2": (L_(pothouse, "rose"), 230, 200, 74), "wl_house3": (cuphouse, 170, 150, 60),
    "wl_vase": (L_(vase, 0), 80, 130, 28), "wl_vase2": (L_(vase, 1), 80, 130, 28), "wl_vase3": (L_(vase, 2), 80, 110, 28), "wl_shard": (shards, 100, 70, 32), "wl_stack": (stack, 90, 120, 32), "wl_stack2": (L_(stack, "cups"), 80, 120, 28), "wl_cloche": (cloche, 80, 100, 28), "wl_spoon": (spoon, 70, 140, 18), "wl_fork": (fork, 60, 130, 18),
    "wl_sugar": (sugar, 110, 80, 36), "wl_sugar2": (L_(sugar, 6, 4), 110, 100, 36), "wl_cake": (cake, 110, 120, 38), "wl_bridge": (bridge, 200, 140, 50), "wl_pagoda": (pagoda, 210, 220, 70), "wl_cabinet": (cabinet, 170, 170, 50), "wl_plate": (bigplate, 160, 160, 44), "wl_plate2": (L_(bigplate, True), 160, 160, 44), "wl_half0": (halfplate, 80, 60, 28), "wl_half1": (L_(halfplate, False), 80, 60, 28),
    "bs_door": (bossdoor, 160, 216, 60), "an_tuesday": (tuesday, 230, 210, 84), "wl_kettle": (kettle, 90, 100, 30), "wl_table": (longtable, 170, 120, 56), "wl_chair": (chair, 60, 80, 20), "wl_rope": (ropes, 110, 80, 36), "wl_sign": (notouch, 80, 100, 18), "wl_bush": (bush, 80, 64, 28), "wl_flower": (flower, 40, 44, 12), "wl_flower2": (L_(flower, "delft"), 40, 44, 12),
}
CFLAT = {"f_wlshard": (f_shards, 100, 60, 30), "f_saucer": (f_saucer, 70, 44, 24)}
base.P.update(C)
base.P.update(CFLAT)
base.FLATS.update(CFLAT)

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main(a[1:] or [*C, *CFLAT] if a[:1] == ["sheet"] else a)
