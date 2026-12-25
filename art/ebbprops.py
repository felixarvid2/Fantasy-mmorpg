"""The Long Ebb: a harbour without any water in it. Registers into props.P after lampart.py.
`python ebbprops.py sheet out.png [names]` writes a contact sheet."""
import sys

from lampart import *
from lampart import base, KModel, math, np, L_
from kit import Material

base.RAMP.update(hullr=(26, 7, (0.3, 0.76), 0.15), hullb=(238, 7, (0.28, 0.74), 0.11), hullg=(165, 7, (0.3, 0.72), 0.08), plank3=(62, 7, (0.3, 0.76), 0.055), sailc=(88, 6, (0.66, 0.99), 0.03), coralp=(12, 7, (0.46, 0.88), 0.14), coraly=(80, 7, (0.5, 0.92), 0.13), weed=(140, 7, (0.26, 0.68), 0.1), weedr=(20, 6, (0.26, 0.6), 0.1), enam=(230, 6, (0.66, 0.99), 0.012), subm=(88, 7, (0.46, 0.92), 0.17), wetst=(230, 7, (0.26, 0.66), 0.025), seaglow=(200, 6, (0.56, 1.0), 0.11))
base.MATS.update({k: Material(k, gain=0.95, bias=0.05, spec=0.25) for k in ("hullr", "hullb", "hullg", "plank3", "sailc", "coralp", "coraly", "weed", "weedr", "wetst")})
base.MATS.update(enam=Material("enam", gain=0.9, bias=0.1, spec=0.7, shine=24), subm=Material("subm", gain=0.92, bias=0.05, spec=0.6, shine=20), seaglow=Material("seaglow", gain=0.4, bias=0.6))
V = lambda *a: np.array(a, float)
D_, U_ = V(0.7071, 0, 0.7071), V(0.7071, 0, -0.7071)          # towards whoever is looking, and to their right
TAU = 2 * math.pi


def hull(m, L, W, H, y, c, c2="sailc", at=(0, 0, 0), lean=0.0, planks=6, deck=True, f=None):
    """A boat along x, its keel at height y."""
    o = V(*at); p = lambda x, h, z: tuple(o + V(x, y + h * math.cos(lean) - z * math.sin(lean), z * math.cos(lean) + h * math.sin(lean)))
    for j in range(planks):
        h = H * j / (planks - 1); w = W * (0.3 + 0.7 * math.sqrt(j / (planks - 1)))
        k = c2 if j == planks - 1 else c
        for z in (-1, 1):
            m.capsule(p(-L * 0.72, h, w * 0.8 * z), p(L * 0.35, h, w * z), H / planks * 0.8, H / planks * 0.8, k); m.capsule(p(L * 0.35, h, w * z), p(L * (0.86 + 0.14 * j / planks), h + 0.05, 0), H / planks * 0.8, H / planks * 0.7, k)
        m.capsule(p(-L * 0.72, h, -w * 0.8), p(-L * 0.72, h, w * 0.8), H / planks * 0.8, H / planks * 0.8, k)
    if deck:
        for q in range(5): m.capsule(p(-L * 0.68, H * 0.86, W * (-0.6 + 0.3 * q)), p(L * 0.42, H * 0.86, W * (-0.6 + 0.3 * q)), W * 0.17, W * 0.17 if q in (1, 2, 3) else W * 0.1, "plank3")
    m.capsule(p(-L * 0.7, -0.06, 0), p(L * 0.8, -0.06, 0), 0.07, 0.07, "plank3")
    return p


def stilts(m, pts, y):
    for x, z in pts: m.capsule((x * 1.15, 0, z * 1.25), (x, y, z), 0.07, 0.06, "plank3")


def window(m, c, r=0.13):
    m.sphere(tuple(c), r + 0.045, "brassy"); m.sphere(tuple(V(*c) + D_ * 0.07), r, "amber")


def door(m, c, h=0.5, w=0.2, k="hullb"):
    c = V(*c); m.capsule(tuple(c), tuple(c + V(0, h, 0)), w + 0.05, w + 0.05, "sailc"); c = c + D_ * 0.07; m.capsule(tuple(c), tuple(c + V(0, h, 0)), w, w, k); m.sphere(tuple(c + D_ * w + V(0, h * 0.4, 0) + U_ * 0.09), 0.036, "brassy")


def boathouse(c="hullr", k=0):
    """She used to go out every morning. Now she has got curtains."""
    m = KModel(); hull(m, 1.7, 0.72, 0.8, 0.62, c, planks=7); stilts(m, [(-0.9, 0.42), (0.5, 0.42), (-0.9, -0.42), (0.5, -0.42)], 0.75)
    for q in range(5):
        for z in (-0.44, 0.44): m.capsule((-0.95, 1.42 + 0.14 * q, z), (0.35, 1.42 + 0.14 * q, z), 0.085, 0.085, "sailc")
        for x in (-0.95, 0.35): m.capsule((x, 1.42 + 0.14 * q, -0.44), (x, 1.42 + 0.14 * q, 0.44), 0.085, 0.085, "sailc")
    for q in range(4):
        w = 0.66 - 0.2 * q
        for z in (-1, 1): m.capsule((-1.1, 2.06 + 0.12 * q, w * z), (0.5, 2.06 + 0.12 * q, w * z), 0.12, 0.12, "hullb" if c != "hullb" else "hullr")
    m.capsule((-1.1, 2.46, 0), (0.5, 2.46, 0), 0.09, 0.09, "plank3"); m.cyl((-0.75, 2.3, -0.2), (-0.75, 2.95, -0.2), 0.1, "iron2"); m.torus((-0.75, 2.95, -0.2), 0.11, 0.035, "iron2")
    window(m, (-0.55, 1.72, 0.5)); window(m, (0.02, 1.72, 0.5)); window(m, (0.42, 1.74, 0.12)); door(m, (0.72, 1.36, 0.36), 0.3, 0.14, "hullg")
    for q in range(6): m.capsule((0.98 - 0.02 * q + 0.1, 0.16 * q + 0.05, 0.86), (0.72, 0.16 * q + 0.05, 1.08), 0.034, 0.034, "plank3")        # a ladder
    if k:
        m.capsule((-1.0, 2.1, 0.5), (-0.2, 2.5, 1.3), 0.02, 0.02, "plank3")
        for q in range(4): m.ellipsoid((-0.9 + 0.2 * q, 1.98 + 0.12 * q, 0.62 + 0.2 * q), (0.09, 0.14, 0.03), ("coralp", "sailc", "coraly", "hullb")[q])
    return m


def upsidedown():
    """There was a storm once. They put a door in, and stayed."""
    m = KModel(); g = 7
    for j in range(g):
        f = j / (g - 1); y = 0.5 + 0.85 * f; w = 0.78 * math.sqrt(1 - f * 0.9)
        for z in (-1, 1): m.capsule((-1.1, y, w * z), (0.5, y, w * z), 0.12, 0.12, "hullg"); m.capsule((0.5, y, w * z), (1.35 - 0.1 * f, y, 0), 0.12, 0.11, "hullg")
        m.capsule((-1.1, y, -w), (-1.1, y, w), 0.12, 0.12, "hullg")
    m.capsule((-1.2, 1.46, 0), (1.3, 1.4, 0), 0.1, 0.09, "plank3")
    for z in (-0.82, 0.82):
        for q in range(3): m.capsule((-1.12, 0.1 + 0.16 * q, z), (0.55, 0.1 + 0.16 * q, z), 0.1, 0.1, "sailc")
    for q in range(3): m.capsule((-1.12, 0.1 + 0.16 * q, -0.8), (-1.12, 0.1 + 0.16 * q, 0.8), 0.1, 0.1, "sailc"); m.capsule((0.55, 0.1 + 0.16 * q, 0.82), (1.3, 0.1 + 0.16 * q, 0), 0.1, 0.1, "sailc")
    door(m, (-0.25, 0.22, 0.92), 0.42, 0.2, "hullr"); window(m, (-0.85, 0.72, 0.82), 0.12); window(m, (0.4, 0.72, 0.84), 0.12); m.capsule((-0.3, 1.5, 0), (-0.3, 1.95, 0), 0.08, 0.08, "iron2"); m.sphere((-0.3, 1.98, 0), 0.11, "iron2"); return m


def light(on=True):
    m = KModel(); g = np.random.default_rng(3)
    for q in range(11):
        t = q * TAU / 11; m.ellipsoid((0.75 * math.cos(t), 0.12 + 0.1 * (q % 3), 0.75 * math.sin(t)), (0.34, 0.24 + 0.1 * (q % 2), 0.32), "wetst")
    for q in range(6): m.cyl((0, 0.25 + 0.42 * q, 0), (0, 0.69 + 0.42 * q, 0), 0.56 - 0.045 * q, "sailc" if q % 2 else "hullr", r2=0.515 - 0.045 * q)
    m.cyl((0, 2.78, 0), (0, 2.86, 0), 0.44, "iron2"); m.torus((0, 3.0, 0), 0.42, 0.024, "iron2")
    for q in range(8): t = q * TAU / 8; m.capsule((0.42 * math.cos(t), 2.84, 0.42 * math.sin(t)), (0.42 * math.cos(t), 3.0, 0.42 * math.sin(t)), 0.018, 0.018, "iron2")
    m.cyl((0, 2.84, 0), (0, 3.26, 0), 0.25, "amber" if on else "wetst"); m.ellipsoid((0, 3.3, 0), (0.33, 0.2, 0.33), "hullr"); m.sphere((0, 3.52, 0), 0.06, "brassy"); door(m, (0.36, 0.42, 0.36), 0.36, 0.16, "hullb"); window(m, (0.33, 1.6, 0.33), 0.09); return m


def buoy(c="hullr"):
    m = KModel(); a = V(0.45, 0.9, 0.1); a = a / np.linalg.norm(a); o = V(-0.15, 0.28, 0); q = lambda t: tuple(o + a * t)
    m.sphere(q(0), 0.4, c); m.cyl(q(0.1), q(0.6), 0.36, c, r2=0.2); m.torus(q(0.16), 0.38, 0.05, "sailc", axis=tuple(a)); m.capsule(q(0.55), q(1.0), 0.05, 0.04, "iron2"); m.sphere(q(1.08), 0.12, "amber"); m.torus(q(0.98), 0.12, 0.03, "iron2", axis=tuple(a))
    p = V(-0.3, 0.05, 0.3)
    for i in range(7): e = p + V(-0.02 + 0.13 * (i % 2), 0, 0.12); m.torus(tuple(p), 0.07, 0.024, "iron2", axis=(i % 2, 1 - i % 2, 0.2)); p = e
    return m


def anchor():
    m = KModel(); o = V(0, 0, 0); a = V(-0.22, 1.0, 0.1); a = a / np.linalg.norm(a); s = V(1, 0.2, -0.3); s = s / np.linalg.norm(s); q = lambda t, u=0: tuple(o + a * t + s * u)
    m.capsule(q(-0.1), q(1.5), 0.1, 0.075, "iron2"); m.torus(q(1.66), 0.17, 0.045, "iron2", axis=(0.3, 0, 1)); m.capsule(q(1.3, -0.42), q(1.3, 0.42), 0.06, 0.06, "iron2")
    for z in (-1, 1): m.capsule(q(0.0), q(0.2, 0.55 * z), 0.1, 0.09, "iron2", k=0.03); m.capsule(q(0.2, 0.55 * z), q(0.6, 0.72 * z), 0.09, 0.03, "iron2"); m.ellipsoid(q(0.52, 0.64 * z), (0.16, 0.15, 0.09), "iron2")
    for i in range(5): m.sphere(q(0.2 + 0.24 * i, 0.03), 0.09, ("sailc", "coralp", "weed")[i % 3])
    m.ellipsoid((0, 0.0, 0), (0.5, 0.1, 0.4), "wetst"); return m


def coraltree(seed=1, c="coralp", c2="coraly"):
    m, g = KModel(), np.random.default_rng(seed)
    def grow(p, d, L, r, n):
        e = p + d * L; m.capsule(tuple(p), tuple(e), r, r * 0.78, c, k=0.03)
        if n == 0: m.sphere(tuple(e), r * 1.25, c2); return
        for q in range(2 if n < 3 else 3):
            v = d + V(g.uniform(-0.75, 0.75), g.uniform(-0.05, 0.4), g.uniform(-0.75, 0.75)); grow(e, v / np.linalg.norm(v), L * 0.74, r * 0.74, n - 1)
    grow(V(0, 0, 0), V(0.05, 1, 0), 0.82, 0.19, 3); m.ellipsoid((0, 0.05, 0), (0.36, 0.14, 0.34), "wetst"); return m


def kelp(seed=2, h=2.0, c="weed"):
    """It went on standing up. Nobody has told it."""
    m, g = KModel(), np.random.default_rng(seed); m.ellipsoid((0, 0.08, 0), (0.4, 0.17, 0.36), "wetst")
    for q in range(6):
        t = q * TAU / 6 + 0.3; p = V(0.16 * math.cos(t), 0.05, 0.16 * math.sin(t)); L = h * g.uniform(0.66, 1.0); w = g.uniform(0, 6)
        for j in range(9):
            f = (j + 1) / 9; e = V((0.16 + 0.32 * f) * math.cos(t) + 0.14 * math.sin(f * 5 + w), L * f, (0.16 + 0.32 * f) * math.sin(t) + 0.1 * math.cos(f * 4 + w)); m.capsule(tuple(p), tuple(e), 0.055, 0.05, c); m.ellipsoid(tuple(e + V(0.09 * (1 if j % 2 else -1), 0.02, 0.05)), (0.15 * (1 - 0.4 * f), 0.05, 0.07), c)
            if j % 3 == 1: m.sphere(tuple(e + V(0, 0, 0.09)), 0.055, "coraly")
            p = e
    return m


def tub():
    m = KModel(); n = 26
    for q in range(n):
        t = q * TAU / n; c, z = math.cos(t), math.sin(t); b = 0.1 * (c < -0.6); m.capsule((0.4 * c, 0.26, 0.26 * z), (0.64 * c, 0.62 + b, 0.4 * z), 0.09, 0.065, "enam", k=0.02); u = t + TAU / n; m.capsule((0.66 * c, 0.66 + b, 0.42 * z), (0.66 * math.cos(u), 0.66 + 0.1 * (math.cos(u) < -0.6), 0.42 * math.sin(u)), 0.055, 0.055, "brassy")
    m.ellipsoid((0, 0.26, 0), (0.44, 0.1, 0.3), "enam")
    for x in (-0.36, 0.36):
        for z in (-0.24, 0.24): m.capsule((x, 0.24, z), (x * 1.3, 0.05, z * 1.4), 0.07, 0.055, "brassy"); m.sphere((x * 1.36, 0.05, z * 1.46), 0.075, "brassy")
    m.capsule((-0.62, 0.7, 0), (-0.6, 0.94, 0), 0.036, 0.036, "brassy"); m.capsule((-0.6, 0.94, 0), (-0.45, 0.93, 0), 0.036, 0.036, "brassy"); return m


def note():
    """BACK IN FIVE MINUTES. It is in a good clear hand, for a sea."""
    m = KModel(); m.capsule((-0.42, 0, 0.42), (-0.42, 1.5, 0.42), 0.06, 0.05, "plank3"); m.capsule((0.42, 0, -0.42), (0.42, 1.5, -0.42), 0.06, 0.05, "plank3")
    for q in range(6): y = 0.72 + 0.13 * q; m.capsule((-0.46, y, 0.46), (0.46, y, -0.46), 0.075, 0.075, "sailc")
    for q, (y, a, b) in enumerate(((1.26, -0.4, 0.3), (1.08, -0.4, 0.42), (0.9, -0.4, 0.05))): m.capsule(tuple(U_ * a + D_ * 0.08 + V(0, y, 0)), tuple(U_ * b + D_ * 0.08 + V(0, y, 0)), 0.026, 0.026, "hullb")
    m.ellipsoid(tuple(U_ * 0.36 + D_ * 0.1 + V(0, 0.86, 0)), (0.09, 0.09, 0.09), "coralp"); m.capsule((-0.55, 1.56, 0.55), (0.55, 1.56, -0.55), 0.06, 0.06, "plank3"); return m


def bell():
    """Two people fit in it, if they are fond of each other."""
    m = KModel(); m.cyl((0, 0.16, 0), (0, 0.9, 0), 0.62, "copper2", r2=0.52); m.ellipsoid((0, 0.92, 0), (0.53, 0.4, 0.53), "copper2")
    for y, r in ((0.18, 0.64), (0.86, 0.545)): m.torus((0, y, 0), r, 0.055, "brassy")
    for q in range(10): t = q * TAU / 10; m.sphere((0.66 * math.cos(t), 0.19, 0.66 * math.sin(t)), 0.036, "iron2")
    window(m, tuple(D_ * 0.53 + V(0, 0.62, 0)), 0.18); window(m, tuple(D_ * 0.36 + U_ * 0.42 + V(0, 0.64, 0)), 0.1); window(m, tuple(D_ * 0.36 - U_ * 0.42 + V(0, 0.64, 0)), 0.1); m.torus((0, 1.42, 0), 0.13, 0.04, "iron2", axis=(1, 0, 1)); return m


def sub():
    m = KModel(); m.capsule((-0.75, 0.62, 0), (0.7, 0.62, 0), 0.5, 0.46, "subm"); m.ellipsoid((0.95, 0.62, 0), (0.42, 0.4, 0.4), "subm"); m.cyl((-0.05, 1.0, 0), (-0.05, 1.4, 0), 0.27, "subm", r2=0.24); m.torus((-0.05, 1.4, 0), 0.25, 0.05, "hullr"); m.capsule((0.05, 1.4, 0), (0.05, 1.85, 0), 0.036, 0.036, "iron2"); m.capsule((0.05, 1.85, 0), (0.2, 1.85, 0.06), 0.045, 0.045, "iron2")
    for x in (-0.62, 0.0, 0.6): window(m, (x, 0.74, 0.44), 0.13)
    m.torus((-1.32, 0.6, 0), 0.32, 0.05, "hullr", axis=(1, 0, 0))
    for q in range(4): t = q * TAU / 4 + 0.4; m.ellipsoid((-1.32, 0.6 + 0.18 * math.sin(t), 0.18 * math.cos(t)), (0.04, 0.13, 0.13), "brassy")
    m.ellipsoid((-1.0, 1.05, 0), (0.2, 0.24, 0.05), "hullr"); m.ellipsoid((0, 0.05, 0), (1.2, 0.14, 0.6), "wetst"); return m


def clam(open_=0.5):
    m = KModel()
    for s, y in ((-1, 0.16), (1, 0.3)):
        for q in range(9):
            t = -1.25 + 2.5 * q / 8; d = D_ * math.cos(t) + U_ * math.sin(t); e = d * 0.62 - D_ * 0.2 + V(0, y + (open_ if s > 0 else -0.06), 0); m.capsule(tuple(-D_ * 0.38 + V(0, 0.2, 0)), tuple(e), 0.06, 0.13, "sailc" if q % 2 else "coralp", k=0.03)
    m.ellipsoid(tuple(D_ * 0.02 + V(0, 0.24, 0)), (0.36, 0.09, 0.36), "coralp"); m.sphere(tuple(D_ * 0.14 + V(0, 0.36, 0)), 0.14, "seaglow"); return m


def pier():
    """You used to be able to jump off the end. You still can, once."""
    m = KModel()
    for x in (-0.95, 0.0, 0.95):
        for z in (-0.36, 0.36): m.capsule((x, 0, z), (x, 1.6, z), 0.085, 0.085, "plank3"); m.sphere((x, 0.36, z), 0.12, "sailc"); m.sphere((x + 0.05, 0.62, z), 0.1, "weed")
        m.capsule((x, 0.5, -0.36), (x, 1.3, 0.36), 0.045, 0.045, "plank3")
    for q in range(11): m.capsule((-1.15 + 0.23 * q, 1.65, -0.52), (-1.15 + 0.23 * q, 1.65, 0.52), 0.1, 0.1, "plank3")
    for q in range(8): m.capsule((-0.95, 0.12 + 0.19 * q, 0.52), (-0.6, 0.12 + 0.19 * q, 0.52), 0.032, 0.032, "plank3")
    for x in (-0.98, -0.57): m.capsule((x, 0, 0.52), (x, 1.7, 0.52), 0.04, 0.04, "plank3")
    m.capsule((1.08, 1.7, 0.4), (1.08, 2.4, 0.4), 0.045, 0.045, "iron2"); m.sphere((1.08, 2.46, 0.4), 0.13, "amber"); return m


def ferry(done=False):
    m = KModel(); hull(m, 1.55, 0.7, 0.72, 0.42, "hullb", "hullr", planks=6)
    for q in range(4):
        for z in (-0.36, 0.36): m.capsule((-0.7, 1.12 + 0.13 * q, z), (0.15, 1.12 + 0.13 * q, z), 0.075, 0.075, "sailc")
        for x in (-0.7, 0.15): m.capsule((x, 1.12 + 0.13 * q, -0.36), (x, 1.12 + 0.13 * q, 0.36), 0.075, 0.075, "sailc")
    m.ellipsoid((-0.28, 1.68, 0), (0.62, 0.1, 0.52), "hullr"); m.cyl((-0.35, 1.7, 0), (-0.35, 2.3, 0), 0.17, "coraly", r2=0.15); m.torus((-0.35, 2.12, 0), 0.165, 0.05, "hullr"); window(m, (-0.46, 1.4, 0.4), 0.11); window(m, (-0.02, 1.4, 0.4), 0.11); m.torus((0.5, 1.2, 0.62), 0.14, 0.05, "hullr", axis=(0, 0, 1)); return m


def roller():
    m = KModel(); m.capsule((0, 0.15, -0.8), (0, 0.15, 0.8), 0.15, 0.15, "plank3")
    for z in (-0.86, 0.86): m.cyl((0, 0.15, z), (0, 0.15, z + (0.06 if z > 0 else -0.06)), 0.14, "coraly")
    return m


def drum():
    m = KModel(); m.cyl((0, 0.05, 0), (0, 0.72, 0), 0.5, "hullr"); m.cyl((0, 0.72, 0), (0, 0.76, 0), 0.5, "sailc")
    for y in (0.08, 0.7): m.torus((0, y, 0), 0.51, 0.05, "plank3")
    for q in range(8): t = q * TAU / 8; m.capsule((0.53 * math.cos(t), 0.1, 0.53 * math.sin(t)), (0.53 * math.cos(t + 0.39), 0.68, 0.53 * math.sin(t + 0.39)), 0.02, 0.02, "sailc")
    m.capsule((0.3, 0.8, 0.5), (-0.2, 0.86, 0.1), 0.03, 0.03, "plank3"); m.sphere((-0.24, 0.87, 0.07), 0.1, "sailc"); return m


def sieve():
    m = KModel()
    for x in (-0.42, 0.42): m.capsule((x, 0, 0.3), (0, 0.6, 0), 0.04, 0.04, "plank3"); m.capsule((x, 0, -0.3), (0, 0.6, 0), 0.04, 0.04, "plank3")
    m.cyl((0, 0.6, 0), (0, 0.78, 0), 0.5, "plank3"); m.cyl((0, 0.74, 0), (0, 0.79, 0), 0.44, "wetst"); g = np.random.default_rng(2)
    for q in range(34): t, r = g.uniform(0, TAU), 0.4 * math.sqrt(g.random()); m.sphere((r * math.cos(t), 0.82, r * math.sin(t)), 0.05, "weed" if q % 4 else "coraly")
    return m


def sheet():
    m = KModel()
    for x in (-0.6, 0.6): m.capsule((x, 0, -x), (x, 1.5, -x), 0.05, 0.05, "plank3")
    m.capsule((-0.66, 1.5, 0.66), (0.66, 1.5, -0.66), 0.045, 0.045, "plank3")
    for q in range(9): u = -0.68 + 0.17 * q; b = 0.05 * math.sin(q * 1.6); m.capsule(tuple(U_ * u + V(0, 1.38, 0)), tuple(U_ * u + D_ * b + V(0, 0.42, 0)), 0.09, 0.09, "wetst" if q % 2 else "enam")
    return m


def shipbell():
    m = KModel(); m.capsule((-0.34, 0, 0.34), (-0.34, 1.15, 0.34), 0.06, 0.05, "plank3"); m.capsule((0.34, 0, -0.34), (0.34, 1.15, -0.34), 0.06, 0.05, "plank3"); m.capsule((-0.42, 1.18, 0.42), (0.42, 1.18, -0.42), 0.06, 0.06, "plank3"); m.cyl((0, 0.62, 0), (0, 0.98, 0), 0.27, "brassy", r2=0.15); m.ellipsoid((0, 0.98, 0), (0.16, 0.12, 0.16), "brassy"); m.torus((0, 0.63, 0), 0.27, 0.04, "brassy"); m.sphere((0, 0.56, 0), 0.07, "iron2"); return m


def lounger(c="hullr"):
    m = KModel(); f = lambda t, h, z: tuple(D_ * t + V(0, h, 0) + U_ * z)
    for z in (-0.32, 0.32): m.capsule(f(0.45, 0.05, z), f(-0.5, 0.98, z), 0.035, 0.035, "plank3"); m.capsule(f(-0.42, 0.04, z), f(0.42, 0.4, z), 0.035, 0.035, "plank3")
    for q in range(5): z = -0.24 + 0.12 * q; k = c if q % 2 else "sailc"; m.capsule(f(0.36, 0.36, z), f(0.0, 0.26, z), 0.06, 0.06, k); m.capsule(f(0.0, 0.26, z), f(-0.46, 0.92, z), 0.06, 0.06, k)
    return m


def whale():
    """He has been very patient about it."""
    m = KModel()
    for q in range(11): f = q / 10; r = 0.2 + 0.86 * math.sin(math.pi * (0.16 + 0.74 * f)) ** 0.8; m.sphere((-1.9 + 3.5 * f, r * 0.86 + 0.1 * (1 - f), 0.05 * math.sin(f * 4)), r, "wetst", k=0.12)
    m.ellipsoid((0.75, 0.42, 0.2), (1.15, 0.42, 0.86), "sailc", k=0.08)
    for z in (-1, 1): m.ellipsoid((-2.35, 0.75, 0.42 * z), (0.4, 0.11, 0.5), "wetst", k=0.06); m.ellipsoid((0.2, 0.3, 1.0 * z), (0.42, 0.1, 0.5), "wetst", k=0.05)
    for q in range(6): m.capsule((0.1 + 0.05 * q, 0.2 + 0.09 * q, 0.96 - 0.02 * q), (1.72 - 0.1 * q, 0.26 + 0.1 * q, 0.62), 0.016, 0.016, "wetst")
    m.sphere((1.12, 1.06, 0.84), 0.13, "sailc"); m.sphere((1.17, 1.06, 0.93), 0.075, "iron2"); m.capsule((0.98, 1.24, 0.82), (1.28, 1.2, 0.8), 0.036, 0.036, "wetst"); m.torus((0.5, 1.93, 0), 0.13, 0.04, "iron2")
    for q in range(5): m.sphere((-0.6 + 0.22 * q, 1.6 + 0.05 * math.sin(q * 2), 0.52 - 0.03 * q), 0.055, "sailc")
    return m


def chain():
    m = KModel(); p = V(0, 0.1, 0)
    for i in range(7): m.torus(tuple(p), 0.11, 0.036, "brassy", axis=(i % 2, 0.1, 1 - i % 2)); p = p + V(0.01, 0.17, 0)
    m.cyl((0, 0.0, 0), (0, 0.12, 0), 0.24, "iron2", r2=0.18); return m


def lunch():
    m = KModel()
    for q, c in enumerate(("coraly", "weed", "coralp", "coraly")): m.ellipsoid((0, 0.08 + 0.11 * q, 0), (0.42, 0.075, 0.36), c)
    m.capsule((0, 0.4, 0), (0, 0.8, 0), 0.02, 0.02, "plank3"); m.sphere((0, 0.82, 0), 0.06, "hullr"); return m


def mail():
    m = KModel()
    for q in range(5): m.ellipsoid((0.02 * (q % 2), 0.07 + 0.09 * q, 0), (0.4, 0.05, 0.28), "sailc")
    m.capsule((-0.42, 0.52, 0), (0.42, 0.52, 0), 0.035, 0.035, "hullr"); m.capsule((0, 0.52, -0.3), (0, 0.52, 0.3), 0.035, 0.035, "hullr"); m.sphere((0, 0.56, 0), 0.08, "hullr"); return m


def pool():
    m = KModel(); g = np.random.default_rng(4)
    for q in range(8): t = q * TAU / 8; m.ellipsoid((0.5 * math.cos(t), 0, 0.5 * math.sin(t)), (0.42, 0.03, 0.4), "hullb")
    m.ellipsoid((0, 0.01, 0), (0.6, 0.04, 0.6), "hullb")
    for q in range(3): m.capsule((-0.4 + 0.3 * q, 0.05, -0.1 + 0.14 * q), (-0.1 + 0.3 * q, 0.05, -0.1 + 0.1 * q), 0.025, 0.025, "seaglow")
    for q in range(9): t = g.uniform(0, TAU); m.ellipsoid((0.94 * math.cos(t), 0.03, 0.94 * math.sin(t)), (0.1, 0.05, 0.08), "wetst")
    return m


def pebbles():
    m = KModel(); g = np.random.default_rng(8)
    for q in range(12): r = g.uniform(0.05, 0.13); m.ellipsoid((g.uniform(-0.6, 0.6), 0.02, g.uniform(-0.6, 0.6)), (r, r * 0.4, r * 0.8), ("wetst", "sailc", "coralp")[q % 3])
    return m


def starfish():
    m = KModel()
    for q in range(5): t = q * TAU / 5; m.capsule((0, 0.03, 0), (0.3 * math.cos(t), 0.02, 0.3 * math.sin(t)), 0.09, 0.03, "coralp", k=0.03); m.sphere((0.14 * math.cos(t), 0.09, 0.14 * math.sin(t)), 0.025, "coraly")
    return m


def ripples():
    m = KModel()
    for q in range(5):
        p = None
        for j in range(8): e = (-0.8 + 0.22 * j, 0.0, -0.6 + 0.3 * q + 0.07 * math.sin(j * 1.2 + q)); p and m.capsule(p, e, 0.026, 0.026, "wetst"); p = e
    return m


E = {
    "eb_house": (boathouse, 260, 230, 90), "eb_house2": (L_(boathouse, "hullb", 1), 260, 230, 90), "eb_house3": (upsidedown, 220, 170, 50), "eb_light": (light, 170, 270, 60), "eb_buoy": (buoy, 110, 120, 34), "eb_buoy2": (L_(buoy, "hullg"), 110, 120, 34), "eb_anchor": (anchor, 130, 140, 36),
    "eb_tree": (coraltree, 160, 180, 40), "eb_tree2": (L_(coraltree, 5, "coraly", "coralp"), 160, 180, 40), "eb_kelp": (kelp, 130, 180, 36), "eb_kelp2": (L_(kelp, 7, 1.5, "weedr"), 130, 150, 36), "eb_tub": (tub, 110, 96, 38), "eb_note": (note, 120, 130, 36), "eb_bell": (bell, 120, 120, 44),
    "eb_sub": (sub, 210, 170, 70), "eb_clam": (clam, 120, 90, 40), "eb_pier": (pier, 190, 200, 60), "eb_ferry": (ferry, 240, 200, 84), "eb_roller": (roller, 120, 80, 40), "eb_drum": (drum, 90, 84, 34), "eb_sieve": (sieve, 90, 90, 32), "eb_sheet": (sheet, 120, 130, 36), "eb_shipbell": (shipbell, 90, 110, 28), "eb_whale": (whale, 300, 236, 100), "eb_chain": (chain, 60, 100, 16), "eb_lunch": (lunch, 70, 76, 24), "eb_mail": (mail, 70, 60, 24), "eb_chair": (lounger, 90, 90, 32), "eb_chair2": (L_(lounger, "hullb"), 90, 90, 32),
}
EFLAT = {"f_pebbles": (pebbles, 100, 56, 28), "f_pool": (pool, 140, 76, 38), "f_starfish": (starfish, 56, 36, 18), "f_ripples": (ripples, 120, 64, 32)}
base.P.update(E)
base.P.update(EFLAT)
base.FLATS.update(EFLAT)

if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["sheet"]:
        from PIL import Image
        L = a[2:] or [*E, *EFLAT]; I = Image.new("RGB", (7 * 250, 260 * -(-len(L) // 7)), (150, 140, 116))
        for i, n in enumerate(L):
            r = base.job(n); im = r[1]; I.paste(im, (i % 7 * 250 + 125 - im.width // 2, i // 7 * 260 + 254 - im.height), im.convert("RGBA"))
        I.save(a[1])
    else: base.main(a)
