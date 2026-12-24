"""What grows, lies and rusts on the ground between everything else, so that no two places have the same weeds.
Registers into props.P after weatherprops.py. `python smallprops.py sheet [names]` writes a contact sheet."""
import sys

from weatherprops import *
from weatherprops import base, L, rng, DIAG

TAU_ = 2 * math.pi


def ring(n, seed, r0=0.05, r1=0.24):
    g = rng(seed)
    return [(q * 2.4 + g.uniform(-0.3, 0.3), r0 + (r1 - r0) * math.sqrt((q + 0.5) / n), g.uniform(0, 1)) for q in range(n)]


def agave():
    m = KModel()
    for q, (n, up, ln) in enumerate(((8, 0.28, 0.36), (6, 0.62, 0.34), (4, 1.0, 0.3))):
        for i in range(n):
            t = i * TAU_ / n + q * 0.5
            d = V(math.cos(t), up, math.sin(t))
            d = d / np.linalg.norm(d)
            m.capsule(V(0, 0.04, 0) + d * 0.05, d * ln, 0.055, 0.008, "leaf2", k=0.01)
            m.sphere(d * ln, 0.014, "rose")
    return m


def bones():
    m = KModel()
    m.ellipsoid((0.14, 0.11, 0.1), (0.13, 0.1, 0.11), "snow")
    m.ellipsoid((0.23, 0.06, 0.17), (0.07, 0.05, 0.06), "snow", k=0.03)
    for s in (-0.055, 0.055):
        m.sphere((0.225 + s * 0.7, 0.12, 0.18 - s * 0.7), 0.03, "dark")
    for q in range(4):
        x = -0.06 - 0.09 * q
        m.capsule((x, 0.0, 0.12), (x - 0.02, 0.2 - 0.02 * q, 0.02), 0.018, 0.014, "snow")
        m.capsule((x - 0.02, 0.2 - 0.02 * q, 0.02), (x, 0.06, -0.12), 0.014, 0.01, "snow")
    m.capsule((-0.36, 0.05, 0.0), (0.05, 0.17, 0.02), 0.022, 0.024, "snow")
    return m


def tumble():
    m, g = KModel(), rng(4)
    for q in range(26):
        u, t = 1 - 2 * (q + 0.5) / 26, q * 2.4
        w = math.sqrt(1 - u * u)
        a = V(math.cos(t) * w, u, math.sin(t) * w) * 0.2 + V(0, 0.2, 0)
        t2, u2 = t + g.uniform(0.7, 1.2), np.clip(u + g.uniform(-0.5, 0.5), -0.95, 0.95)
        w = math.sqrt(1 - u2 * u2)
        m.capsule(a, V(math.cos(t2) * w, u2, math.sin(t2) * w) * 0.2 + V(0, 0.2, 0), 0.013, 0.01, "wood")
    return m


def blooms(petal="rose", core="amber", leaf="leaf", seed=1, n=5, tall=(0.14, 0.34), size=0.05, petals=5):
    m = KModel()
    for t, r, h in ring(n, seed):
        b, e = V(r * math.cos(t), 0, r * math.sin(t)), V(r * 1.25 * math.cos(t), tall[0] + (tall[1] - tall[0]) * h, r * 1.25 * math.sin(t))
        m.capsule(b, e, 0.014, 0.012, leaf)
        m.capsule(b, b + (e - b) * 0.4 + V(0.07 * math.cos(t + 1), 0, 0.07 * math.sin(t + 1)), 0.026, 0.006, leaf)
        for a in range(petals):
            u = a * TAU_ / petals + t
            m.ellipsoid(e + V(size * math.cos(u), 0.012, size * math.sin(u)), (size * 0.72, size * 0.4, size * 0.72), petal)
        m.sphere(e + V(0.012, 0.03, 0.012), size * 0.55, core)
    return m


def shards(mat="cyan", seed=2, n=6, h=0.42):
    m = KModel()
    for t, r, q in ring(n, seed, 0.02, 0.2):
        d = V(0.45 * math.cos(t), 1, 0.45 * math.sin(t))
        b = V(r * math.cos(t), -0.02, r * math.sin(t))
        ln = h * (0.45 + 0.55 * q) * (1.1 - r * 1.8)
        m.cyl(b, b + d * ln * 0.7, 0.05, mat, r2=0.045)
        m.cyl(b + d * ln * 0.7, b + d * ln, 0.045, mat, r2=0.002)
    return m


def berrybush():
    m, g = KModel(), rng(7)
    for t, r, q in ring(7, 5, 0.04, 0.16):
        e = V(r * 1.7 * math.cos(t), 0.2 + 0.18 * q, r * 1.7 * math.sin(t))
        m.capsule((r * 0.4 * math.cos(t), 0, r * 0.4 * math.sin(t)), e, 0.02, 0.01, "bark")
        for a in range(3):
            m.sphere(e + V(g.uniform(-0.05, 0.05), g.uniform(-0.05, 0.03), g.uniform(-0.05, 0.05)), 0.034, "rose")
        m.ellipsoid(e + V(0, 0.045, 0), (0.055, 0.025, 0.055), "snow")
    m.ellipsoid((0, 0.0, 0), (0.26, 0.05, 0.26), "snow")
    return m


def mound():
    m = KModel()
    m.ellipsoid((0, 0, 0), (0.3, 0.13, 0.26), "snow")
    m.ellipsoid((-0.17, 0, 0.13), (0.17, 0.09, 0.15), "snow", k=0.05)
    for q, h in ((0, 0.3), (1, 0.24), (2, 0.2)):
        m.capsule((0.07 - 0.07 * q, 0.06, -0.02 + 0.03 * q), (0.12 - 0.1 * q, h, -0.02), 0.012, 0.006, "sand")
    return m


def slag():
    m = KModel()
    for t, r, q in ring(7, 9, 0.0, 0.2):
        m.sphere((r * math.cos(t), 0.03 + 0.05 * q, r * math.sin(t)), 0.075 + 0.05 * q, "dark", k=0.02)
    for t, r, q in ring(6, 12, 0.04, 0.17):
        m.sphere((r * math.cos(t), 0.12 + 0.04 * q, r * math.sin(t)), 0.034, "amber")
    return m


def cogs():
    m = KModel()
    for c, r, ax in ((V(-0.08, 0.035, 0.06), 0.17, V(0, 1, 0)), (V(0.14, 0.12, -0.08), 0.13, V(0.55, 0.8, 0.3))):
        ax = ax / np.linalg.norm(ax)
        a = np.cross(ax, V(0, 0, 1))
        a = a / np.linalg.norm(a)
        b = np.cross(ax, a)
        m.cyl(c - ax * 0.025, c + ax * 0.025, r, "rust")
        m.cyl(c - ax * 0.03, c + ax * 0.035, r * 0.42, "dark")
        for q in range(8):
            d = a * math.cos(q * TAU_ / 8) + b * math.sin(q * TAU_ / 8)
            m.capsule(c + d * r * 0.9, c + d * r * 1.22, 0.032, 0.026, "rust")
    m.capsule((0.2, 0.02, 0.14), (0.3, 0.03, 0.06), 0.02, 0.02, "metal")
    return m


def pipe():
    m = KModel()
    m.cyl((-0.1, 0, 0.08), (-0.1, 0.22, 0.08), 0.06, "rust")
    m.sphere((-0.1, 0.24, 0.08), 0.064, "rust")
    m.cyl((-0.1, 0.24, 0.08), (0.2, 0.2, -0.16), 0.055, "rust")
    m.cyl((0.18, 0.2, -0.145), (0.23, 0.195, -0.185), 0.075, "metal")
    m.cyl((-0.1, 0, 0.08), (-0.1, 0.035, 0.08), 0.1, "metal")
    m.ellipsoid((0.2, 0.005, -0.12), (0.13, 0.012, 0.1), "amber")
    return m


def caps(cap="rose", dot="snow", seed=3, n=4, h=0.24, r0=0.1):
    m = KModel()
    for i, (t, r, q) in enumerate(ring(n, seed, 0.02, 0.2)):
        s = 1.15 - 0.2 * i
        b, e = V(r * math.cos(t), 0, r * math.sin(t)), V(r * 1.1 * math.cos(t), h * s, r * 1.1 * math.sin(t))
        m.capsule(b, e, 0.032 * s, 0.026 * s, "snow")
        m.ellipsoid(e, (r0 * s, r0 * 0.62 * s, r0 * s), cap)
        m.ellipsoid(e - V(0, r0 * 0.36 * s, 0), (r0 * 0.9 * s, r0 * 0.3 * s, r0 * 0.9 * s), "snow")
        if dot:
            for a in range(6):
                u = a * TAU_ / 6 + 0.4
                m.sphere(e + V(r0 * 0.6 * s * math.cos(u), r0 * 0.46 * s, r0 * 0.6 * s * math.sin(u)), 0.017 * s, dot)
            m.sphere(e + V(0, r0 * 0.6 * s, 0), 0.02 * s, dot)
    return m


def bulbs(mat="cyan", seed=4):
    m = KModel()
    for t, r, q in ring(5, seed, 0.03, 0.2):
        b, h = V(r * math.cos(t), 0, r * math.sin(t)), 0.2 + 0.2 * q
        k, e = b + V(0, h, 0), b + V(0.09 * math.cos(t), h - 0.03, 0.09 * math.sin(t))
        m.capsule(b, k, 0.014, 0.012, "leaf")
        m.capsule(k, e, 0.012, 0.01, "leaf")
        m.sphere(e - V(0, 0.045, 0), 0.05, mat)
        m.ellipsoid(e - V(0, 0.005, 0), (0.045, 0.02, 0.045), "leaf")
    return m


def fiddle():
    m = KModel()
    for t, r, q in ring(5, 6, 0.02, 0.14):
        b, h = V(r * math.cos(t), 0, r * math.sin(t)), 0.24 + 0.16 * q
        o, p = V(math.cos(t), 0, math.sin(t)), None
        m.capsule(b, b + V(0, h, 0) + o * 0.03, 0.02, 0.018, "leaf2")
        for a in range(9):
            u, rr = a * 0.75, 0.065 * (1 - a / 11)
            c = b + V(0, h, 0) + o * (0.03 + 0.065) + V(0, rr * math.sin(u), 0) - o * rr * math.cos(u)
            if p is not None:
                m.capsule(p, c, 0.018, 0.017, "leaf2")
            p = c
    return m


def stump():
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.17, 0), 0.17, "bark", r2=0.145)
    m.cyl((0, 0.165, 0), (0, 0.185, 0), 0.128, "sand")
    m.cyl((0, 0.18, 0), (0, 0.19, 0), 0.07, "wood")
    for a in range(5):
        t = a * TAU_ / 5
        m.capsule((0.1 * math.cos(t), 0.05, 0.1 * math.sin(t)), (0.27 * math.cos(t), 0, 0.27 * math.sin(t)), 0.05, 0.02, "bark", k=0.03)
    m.ellipsoid((0.12, 0.1, 0.12), (0.06, 0.02, 0.06), "amber")
    m.ellipsoid((0.15, 0.05, 0.08), (0.045, 0.018, 0.045), "amber")
    return m


def puffs():
    m = KModel()
    for t, r, q in ring(5, 11, 0.04, 0.2):
        b, e = V(r * math.cos(t), 0, r * math.sin(t)), V(r * 1.2 * math.cos(t), 0.2 + 0.22 * q, r * 1.2 * math.sin(t))
        m.capsule(b, e, 0.012, 0.01, "leaf")
        for i in range(14):
            u = 1 - 2 * (i + 0.5) / 14
            w = math.sqrt(1 - u * u)
            m.sphere(e + V(math.cos(i * 2.4) * w, u, math.sin(i * 2.4) * w) * 0.05, 0.018, "snow")
        m.sphere(e, 0.04, "snow")
    for q in range(5):
        t = q * TAU_ / 5
        m.capsule((0, 0.01, 0), (0.24 * math.cos(t), 0.04, 0.24 * math.sin(t)), 0.03, 0.008, "leaf")
    return m


def cobble(mat="stone", seed=8, n=6, top=None):
    m = KModel()
    for t, r, q in ring(n, seed, 0.03, 0.26):
        s = 0.06 + 0.055 * q
        m.ellipsoid((r * math.cos(t), s * 0.35, r * math.sin(t)), (s * 1.15, s * 0.75, s), mat)
        if top and q > 0.4:
            m.ellipsoid((r * math.cos(t), s * 0.86, r * math.sin(t)), (s * 0.8, s * 0.3, s * 0.7), top)
    return m


def pinwheel():
    """Leaves that the wind has swept together."""
    m, g = KModel(), rng(14)
    for t, r, q in ring(22, 14, 0.02, 0.28):
        p = V(r * math.cos(t), 0.09 * (1 - r / 0.3) + 0.02, r * math.sin(t))
        d = V(math.cos(t + q * 6), g.uniform(-0.1, 0.35), math.sin(t + q * 6)) * 0.06
        m.capsule(p - d, p + d, 0.036, 0.008, ("rust", "amber", "wood", "rust")[int(q * 4)])
    return m


def wires():
    m = KModel()
    for t, r, q in ring(6, 15, 0.02, 0.1):
        p, mat = V(r * math.cos(t), 0, r * math.sin(t)), ("rose", "cyan", "amber")[int(q * 3)]
        for a in range(7):
            u = t + a * 0.35
            e = V((r + 0.035 * a) * math.cos(u), 0.3 * math.sin(a * 0.45) * (0.5 + q), (r + 0.035 * a) * math.sin(u))
            m.capsule(p, e, 0.014, 0.014, "dark")
            p = e
        m.sphere(p, 0.026, mat)
    return m


def clover():
    m = KModel()
    for t, r, q in ring(13, 16, 0.02, 0.27):
        e = V(r * math.cos(t), 0.06 + 0.08 * q, r * math.sin(t))
        m.capsule((r * math.cos(t), 0, r * math.sin(t)), e, 0.01, 0.01, "leaf")
        for a in range(3):
            u = a * TAU_ / 3 + t
            m.ellipsoid(e + V(0.034 * math.cos(u), 0, 0.034 * math.sin(u)), (0.034, 0.012, 0.034), "leaf")
        if q > 0.72:
            m.sphere(e + V(0, 0.07, 0), 0.038, "blossom")
    return m


SMALL = {
    "u_agave": (agave, 60, 50, 18), "u_bones": (bones, 60, 44, 16), "u_tumble": (tumble, 50, 50, 14), "u_cactusbloom": (L(blooms, "rose", "amber", "leaf2", 2, 4, (0.1, 0.2), 0.065, 6), 56, 44, 16),
    "u_ice": (L(shards, "cyan"), 50, 54, 16), "u_berry": (berrybush, 60, 54, 18), "u_mound": (mound, 60, 44, 18), "u_snowdrop": (L(blooms, "snow", "cyan", "leaf2", 6, 5, (0.12, 0.26), 0.04, 4), 50, 46, 16),
    "u_slag": (slag, 54, 44, 18), "u_cogs": (cogs, 60, 46, 18), "u_pipe": (pipe, 60, 50, 18), "u_ember": (L(blooms, "amber", "rose", "dark", 3, 5, (0.14, 0.34), 0.05, 5), 54, 48, 16), "u_magma": (L(shards, "amber", 5, 5, 0.34), 50, 50, 16),
    "u_caps": (caps, 54, 50, 16), "u_capsc": (L(caps, "cyan", "lime", 5, 5, 0.26, 0.085), 54, 52, 16), "u_capsv": (L(caps, "violet", "cyan", 8, 4, 0.3, 0.095), 54, 54, 16), "u_capsb": (L(caps, "wood", None, 9, 5, 0.15, 0.09), 54, 46, 16),
    "u_bulbs": (bulbs, 54, 52, 16), "u_bulbsv": (L(bulbs, "violet", 9), 54, 52, 16), "u_fiddle": (fiddle, 54, 56, 16), "u_stump": (stump, 64, 48, 20), "u_puffs": (puffs, 60, 54, 18), "u_clover": (clover, 60, 40, 18),
    "u_poppy": (L(blooms, "rose", "dark", "leaf", 5, 6, (0.18, 0.38), 0.056, 5), 60, 54, 18), "u_daisy": (L(blooms, "snow", "amber", "leaf", 9, 7, (0.1, 0.26), 0.045, 6), 60, 48, 18), "u_blue": (L(blooms, "cyan", "snow", "leaf", 12, 7, (0.12, 0.32), 0.038, 5), 60, 50, 18), "u_gold": (L(blooms, "amber", "wood", "leaf", 15, 5, (0.16, 0.4), 0.055, 7), 60, 54, 18), "u_thrift": (L(blooms, "blossom", "rose", "leaf2", 18, 8, (0.1, 0.22), 0.036, 5), 60, 46, 18),
    "u_cobble": (cobble, 64, 44, 20), "u_mossy": (L(cobble, "stone", 19, 6, "moss"), 64, 44, 20), "u_pale": (L(cobble, "marble", 21, 7), 64, 44, 20), "u_dark": (L(cobble, "dark", 23, 6), 64, 44, 20), "u_leaves": (pinwheel, 64, 42, 20), "u_wires": (wires, 60, 50, 18), "u_quartz": (L(shards, "violet", 7, 5, 0.36), 50, 50, 16),
}
base.P.update(SMALL)

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main(a[1:] or [*SMALL] if a[:1] == ["sheet"] else a)
