"""Tallow & Nobody, Curiosities: a counter, a wall of things, a window, and a jar with paper round it. Registers into props.P after ebbprops.py.
`python shopprops.py sheet out.png [names]` writes a contact sheet."""
import sys

from ebbprops import *
from ebbprops import base, KModel, math, np, L_, V, TAU

THINGS = ("hullr", "coraly", "weed", "coralp", "hullb", "brassy", "enam", "weedr", "plush2")


def thing(m, g, at, s=1.0):
    """Something. Nobody has asked what."""
    x, y, z = at; c = THINGS[int(g.integers(len(THINGS)))]; k = int(g.integers(6)); s *= 0.13
    if k == 0: m.ellipsoid((x, y + s, z), (s * 0.9, s, s * 0.9), c); m.cyl((x, y + s * 1.8, z), (x, y + s * 2.5, z), s * 0.34, c)
    elif k == 1: m.box((x, y + s * 0.8, z), (s * 0.8, s * 0.8, s * 0.9), c, r=0.02); m.box((x, y + s * 1.7, z), (s * 0.9, s * 0.12, s), "brassy", r=0.01)
    elif k == 2: m.cyl((x, y, z), (x, y + s * 2.4, z), s * 0.7, c, r2=s * 0.3); m.sphere((x, y + s * 2.6, z), s * 0.34, "brassy")
    elif k == 3: m.sphere((x, y + s * 1.1, z), s, c); m.torus((x, y + s * 1.1, z), s * 1.2, s * 0.14, "brassy", axis=(0.4, 1, 0.2))
    elif k == 4:
        for q in range(3): m.box((x, y + s * (0.3 + 0.6 * q), z), (s * 0.9, s * 0.28, s * (1.1 - 0.2 * q)), THINGS[(k + q * 2) % len(THINGS)], r=0.015)
    else: m.capsule((x, y, z), (x, y + s * 1.6, z), s * 0.2, s * 0.2, "brassy"); m.ellipsoid((x, y + s * 2.2, z), (s * 0.7, s * 0.9, s * 0.7), "lamp2")


def counter():
    m = KModel(); g = np.random.default_rng(12)
    m.box((0, 0.4, 0), (1.5, 0.4, 0.3), "walnut", r=0.05); m.box((0, 0.84, 0), (1.62, 0.05, 0.42), "plank3", r=0.03); m.box((0, 0.05, 0), (1.54, 0.05, 0.34), "brassy", r=0.02)
    for q in range(5): m.box((-1.16 + 0.58 * q, 0.43, 0.3), (0.23, 0.27, 0.03), "plank3", r=0.03); m.sphere((-1.16 + 0.58 * q, 0.43, 0.35), 0.035, "brassy")
    m.box((1.05, 1.02, -0.04), (0.27, 0.14, 0.22), "hullr", r=0.03); m.box((1.05, 1.22, -0.14), (0.25, 0.12, 0.08), "brassy", r=0.03)          # the till
    for q in range(3): m.sphere((0.9 + 0.15 * q, 1.12, 0.17), 0.04, "enam")
    m.ellipsoid((-1.1, 0.93, 0.08), (0.12, 0.09, 0.12), "brassy"); m.sphere((-1.1, 1.04, 0.08), 0.03, "brassy"); m.box((-0.5, 0.91, 0), (0.24, 0.02, 0.17), "sailc", r=0.01)
    return m


def shelves(seed=3):
    m = KModel(); g = np.random.default_rng(seed); m.box((0, 1.15, -0.1), (1.1, 1.15, 0.06), "walnut", r=0.03)
    for z in (-1.08, 1.08): m.box((z, 1.15, 0.08), (0.06, 1.18, 0.22), "plank3", r=0.03)
    for q in range(4):
        y = 0.12 + 0.56 * q; m.box((0, y, 0.1), (1.06, 0.04, 0.22), "plank3", r=0.02)
        for i in range(6 if q else 4): thing(m, g, (-0.88 + (0.35 if q else 0.58) * i, y + 0.04, 0.12), float(g.uniform(0.75, 1.15)))
    m.box((0, 2.36, 0.08), (1.18, 0.06, 0.27), "brassy", r=0.03); m.ellipsoid((0.5, 2.6, 0.05), (0.26, 0.18, 0.2), "sailc"); return m


def window():
    m = KModel(); g = np.random.default_rng(21); m.box((0, 0.3, 0), (1.25, 0.3, 0.34), "walnut", r=0.04); m.box((0, 0.62, 0), (1.3, 0.04, 0.4), "plank3", r=0.02)
    for x in (-1.24, 0, 1.24): m.box((x, 1.3, -0.3), (0.05, 0.7, 0.05), "plank3", r=0.02)
    m.box((0, 1.3, -0.33), (1.2, 0.66, 0.01), "lamp2", r=0.01); m.box((0, 2.02, -0.28), (1.34, 0.07, 0.12), "hullr", r=0.03)
    for q in range(8): c = ("hullr", "sailc")[q % 2]; m.box((-1.15 + 0.33 * q, 1.88, -0.14), (0.165, 0.1, 0.14), c, r=0.02)
    for i in range(3): thing(m, g, (-0.8 + 0.8 * i, 0.66, 0.05), 1.35)
    return m


def jar(open_=False):
    m = KModel(); m.cyl((0, 0.02, 0), (0, 0.62, 0), 0.3, "plank3" if not open_ else "enam", r2=0.28)
    if open_:
        for q in range(7): t = q * TAU / 7; m.sphere((0.2 * math.cos(t), 0.75 + 0.12 * (q % 3), 0.2 * math.sin(t)), 0.05, "lamp2")
        m.ellipsoid((0, 0.36, 0), (0.24, 0.26, 0.24), "lamp2")
    else:
        for a in (0, TAU / 4): m.capsule((0.31 * math.cos(a), 0.3, 0.31 * math.sin(a)), (-0.31 * math.cos(a), 0.3, -0.31 * math.sin(a)), 0.03, 0.03, "hullr")
        m.torus((0, 0.3, 0), 0.3, 0.025, "hullr"); m.cyl((0, 0.62, 0), (0, 0.72, 0), 0.22, "brassy"); m.box((0.22, 0.4, 0.2), (0.06, 0.09, 0.02), "sailc", r=0.01)
    return m


C = {"cs_counter": (counter, 210, 130, 52), "cs_shelf": (shelves, 170, 190, 44), "cs_shelf2": (L_(shelves, 8), 170, 190, 44), "cs_window": (window, 180, 170, 46), "cs_jar": (jar, 56, 66, 20), "cs_jar2": (L_(jar, True), 60, 76, 22)}
base.P.update(C)

if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["sheet"]:
        from PIL import Image
        L = a[2:] or [*C]; I = Image.new("RGB", (6 * 230, 230 * -(-len(L) // 6)), (150, 140, 116))
        for i, n in enumerate(L):
            r = base.job(n); im = r[1]; I.paste(im, (i % 6 * 230 + 115 - im.width // 2, i // 6 * 230 + 224 - im.height), im.convert("RGBA"))
        I.save(a[1])
    else: base.main(a)
