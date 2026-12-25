"""The ones that walk: heads as large as houses, hair to hold on to, and what other people have left sticking in them. Registers into props.P after shopprops.py.
`python giantprops.py sheet out.png [names]` writes a contact sheet."""
import sys

from shopprops import *
from shopprops import base, KModel, math, np, L_, V, TAU


def face(kind="hill", awake=False):
    """The front of somebody very large. It has been taken for a landscape."""
    m = KModel(); g = np.random.default_rng(5); c, hair = {"hill": ("stone", "leaf"), "sea": ("wetst", "weed"), "stair": ("wall", "sailc")}[kind]
    m.ellipsoid((-0.25, 1.25, -0.25), (1.55, 1.35, 1.5), c, k=0.15); m.ellipsoid((0.35, 0.62, 0.35), (1.25, 0.72, 1.2), c, k=0.2)
    u, f = V(0.7071, 0, -0.7071), V(0.7071, 0, 0.7071)
    at = lambda s, y, d: tuple(u * s + f * d + V(0, y, 0))
    m.ellipsoid(at(0, 1.18, 1.32), (0.3, 0.46, 0.3), c, k=0.12); m.sphere(at(0, 0.92, 1.52), 0.27, c, k=0.1)                     # the nose
    for q in (-1, 1):
        m.capsule(at(0.28 * q, 1.86, 1.1), at(1.02 * q, 1.74 if awake else 1.66, 0.84), 0.2, 0.15, c, k=0.06)                     # brows
        if awake: m.sphere(at(0.58 * q, 1.42, 1.02), 0.25, "sailc"); m.sphere(at(0.58 * q, 1.41, 1.2), 0.13, "lamp2"); m.sphere(at(0.58 * q, 1.41, 1.3), 0.06, "iron2")
        else: m.ellipsoid(at(0.58 * q, 1.4, 1.06), (0.25, 0.17, 0.25), c); m.capsule(at(0.38 * q, 1.32, 1.3), at(0.8 * q, 1.31, 1.18), 0.035, 0.035, "iron2")
        m.ellipsoid(at(1.42 * q, 1.25, -0.1), (0.24, 0.44, 0.24), c, k=0.08)
    m.capsule(at(-0.5, 0.56, 1.45), at(0.5, 0.56 + (0.05 if awake else 0), 1.45), 0.05, 0.05, "iron2")
    for i in range(46):
        a, b = g.uniform(0, TAU), g.uniform(0.1, 1.05); p = V(-0.25 + 1.5 * math.sin(b) * math.cos(a), 1.25 + 1.32 * math.cos(b), -0.25 + 1.45 * math.sin(b) * math.sin(a))
        if (p[0] + p[2]) > 1.25 and p[1] < 2.1: continue
        r = float(g.uniform(0.16, 0.32)); m.sphere(tuple(p), r, hair, k=0.05)
    if kind == "hill":
        for q in (-1, 1): m.capsule(at(1.0 * q, 2.1, 0.2), at(1.75 * q, 2.7, 0.5), 0.17, 0.05, "sailc")
        m.capsule((-0.3, 2.5, -0.4), (-0.25, 3.15, -0.4), 0.07, 0.05, "plank3"); m.sphere((-0.25, 3.3, -0.4), 0.34, "leaf")
    elif kind == "sea":
        for i in range(9): s = -0.8 + 0.2 * i; m.capsule(at(s, 0.5, 1.4 - 0.3 * abs(s)), at(s * 1.1, 0.02, 1.5 - 0.3 * abs(s)), 0.1, 0.06, "weed")
        for i in range(8): m.sphere(at(float(g.uniform(-1.1, 1.1)), float(g.uniform(1.9, 2.4)), 0.7), 0.1, "sailc")
    else:
        for i in range(12): s = -0.72 + 0.13 * i; m.capsule(at(s, 0.5, 1.4), at(s * 0.7, 0.02, 1.62), 0.13, 0.05, "sailc")
        for i in range(7): t = i * TAU / 7; m.box((-0.25 + 0.85 * math.cos(t), 2.55, -0.25 + 0.85 * math.sin(t)), (0.14, 0.22, 0.14), "brassy", r=0.03)
    return m


def tuft(c="leaf", k=0):
    """A handful of hair, if one has got both arms free."""
    m = KModel(); g = np.random.default_rng(30 + k)
    for i in range(16):
        a = i * 2.4; r = 0.05 + 0.018 * i; h = 0.95 - 0.028 * i; p = V(r * math.cos(a), 0, r * math.sin(a)); q = V(p[0] * 2.3 + 0.12, h * 0.72, p[2] * 2.3); e = V(p[0] * 3.4 + 0.34, h * 0.86, p[2] * 3.2 + 0.05)
        m.capsule(tuple(p), tuple(q), 0.075, 0.06, c); m.capsule(tuple(q), tuple(e), 0.06, 0.02, c)
    m.torus((0, 0.3, 0), 0.2, 0.05, "hullr"); return m


def post():
    m = KModel(); m.capsule((0, -0.1, 0), (0.12, 1.5, 0), 0.12, 0.1, "plank3"); m.capsule((0.12, 1.5, 0), (0.13, 1.66, 0), 0.1, 0.02, "plank3")
    m.box((0.1, 1.16, 0.12), (0.42, 0.17, 0.03), "sailc", r=0.02); m.box((0.02, 1.2, 0.16), (0.2, 0.02, 0.01), "iron2"); m.box((0.1, 1.12, 0.16), (0.28, 0.02, 0.01), "iron2")
    for q in range(5): a = q * TAU / 5; m.sphere((0.2 * math.cos(a), 0.05, 0.2 * math.sin(a)), 0.11, "stone")
    return m


def spear():
    m = KModel(); m.capsule((0, -0.1, 0), (0.5, 1.9, 0.1), 0.055, 0.05, "plank3"); m.cyl((0, 0, 0), (0.09, 0.36, 0.02), 0.13, "iron2", r2=0.07); m.torus((0.36, 1.36, 0.07), 0.1, 0.035, "hullr", axis=(0.25, 1, 0))
    m.capsule((0.38, 1.4, 0.07), (0.8, 0.9, 0.2), 0.026, 0.026, "sailc"); m.capsule((0.8, 0.9, 0.2), (0.95, 0.1, 0.3), 0.026, 0.026, "sailc"); return m


def lantern(on=False):
    m = KModel(); m.cyl((0, 0, 0), (0, 0.5, 0), 1.0, "wetst", r2=0.86); m.cyl((0, 0.5, 0), (0, 1.5, 0), 0.72, "sailc", r2=0.62); m.cyl((0, 0.9, 0), (0, 1.16, 0), 0.71, "hullr", r2=0.68)
    m.cyl((0, 1.5, 0), (0, 1.62, 0), 0.92, "iron2"); m.cyl((0, 1.62, 0), (0, 2.32, 0), 0.44, "lamp2" if on else "wetst")
    for q in range(8): a = q * TAU / 8; m.capsule((0.5 * math.cos(a), 1.6, 0.5 * math.sin(a)), (0.5 * math.cos(a), 2.34, 0.5 * math.sin(a)), 0.03, 0.03, "iron2"); m.capsule((0.86 * math.cos(a), 1.62, 0.86 * math.sin(a)), (0.86 * math.cos(a), 1.86, 0.86 * math.sin(a)), 0.022, 0.022, "brassy")
    m.torus((0, 1.87, 0), 0.86, 0.025, "brassy"); m.ellipsoid((0, 2.36, 0), (0.62, 0.42, 0.62), "hullr"); m.sphere((0, 2.82, 0), 0.09, "brassy"); m.box((0.5, 0.86, 0.5), (0.17, 0.32, 0.17), "hullb", r=0.05); return m


def lens(k=0):
    m = KModel(); m.torus((0, 0.45, 0), 0.34, 0.07, "brassy", axis=(0.7, 0.1, 0.7)); m.ellipsoid((0, 0.45, 0), (0.24, 0.32, 0.24), "lamp2"); m.cyl((0, 0, 0), (0, 0.12, 0), 0.24, "brassy"); return m


def stone(on=False):
    m = KModel(); m.box((0, 0.5, 0), (0.42, 0.52, 0.24), "wall", r=0.1); m.box((0, 0.06, 0), (0.56, 0.1, 0.38), "stone", r=0.05); g = "lamp2" if on else "iron2"
    m.torus((0, 0.62, 0.23), 0.17, 0.035, g, axis=(0, 0, 1)); m.capsule((0, 0.24, 0.25), (0, 0.44, 0.25), 0.03, 0.03, g); m.sphere((0, 0.62, 0.25), 0.05, g); return m


def step():
    m = KModel(); m.box((0, 0.16, 0), (0.95, 0.17, 0.62), "wall", r=0.04); m.box((0, 0.35, 0), (0.98, 0.04, 0.65), "sailc", r=0.02); return m


G = {"gi_hill": (face, 236, 240, 54), "gi_hill2": (L_(face, "hill", True), 236, 240, 54), "gi_sea": (L_(face, "sea"), 236, 210, 54), "gi_sea2": (L_(face, "sea", True), 236, 210, 54), "gi_old": (L_(face, "stair"), 236, 210, 54), "gi_old2": (L_(face, "stair", True), 236, 210, 54),
     "gi_tuft": (tuft, 120, 96, 34), "gi_tuft2": (L_(tuft, "weed", 1), 120, 96, 34), "gi_tuft3": (L_(tuft, "sailc", 2), 120, 96, 34), "gi_post": (post, 80, 130, 34), "gi_spear": (spear, 110, 150, 34), "gi_lamp": (lantern, 130, 176, 50), "gi_lamp2": (L_(lantern, True), 130, 176, 50),
     "gi_lens": (lens, 64, 80, 28), "gi_stone": (stone, 80, 100, 32), "gi_stone2": (L_(stone, True), 80, 100, 32), "gi_step": (step, 124, 110, 40)}
base.P.update(G)

if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["sheet"]:
        from PIL import Image
        L = a[2:] or [*G]; I = Image.new("RGB", (6 * 240, 244 * -(-len(L) // 6)), (150, 140, 116))
        for i, n in enumerate(L):
            im = base.job(n)[1]; I.paste(im, (i % 6 * 240 + 120 - im.width // 2, i // 6 * 244 + 240 - im.height), im.convert("RGBA"))
        I.save(a[1])
    else: base.main(a)
