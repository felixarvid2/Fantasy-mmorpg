"""The four rings of the Rumpus, seen from the side: a quay, a barn, a velvet hall and a roof at night.

python rumpus.py             client/assets/world/ring_*.png
python rumpus.py see OUT.png all four under one another
"""
import sys

import scenery2  # noqa: F401  registers everything
from scenery import *

W, H = 360, 240
RAMPS = {**RAMP, "arena": (78, 6, (0.60, 0.90), 0.075), "straw_": (82, 6, (0.50, 0.90), 0.115), "plank": (62, 6, (0.34, 0.68), 0.065), "plank2": (52, 6, (0.28, 0.6), 0.07), "sea_": (225, 6, (0.30, 0.72), 0.09), "barnred": (28, 6, (0.24, 0.58), 0.13),
         "marb": (280, 6, (0.46, 0.88), 0.035), "velvet": (350, 6, (0.24, 0.62), 0.16), "carpet": (300, 6, (0.32, 0.66), 0.12), "slate_": (270, 6, (0.16, 0.44), 0.05), "slate2": (285, 6, (0.20, 0.50), 0.06), "ropey": (85, 5, (0.6, 0.97), 0.05), "roped": (22, 5, (0.36, 0.76), 0.18), "goldy": (85, 7, (0.4, 0.97), 0.14), "warm": (80, 5, (0.70, 0.99), 0.12), "leafy": (140, 6, (0.3, 0.75), 0.12), "blue_": (250, 6, (0.3, 0.78), 0.13)}
MAT = {k: Material(k, gain=0.95, bias=0.05) for k in RAMPS}
MAT["arena"] = Material("arena", gain=0.95, bias=0.05, bump=0.10, bump_freq=9)
MAT["straw_"] = Material("straw_", gain=0.95, bias=0.03, bump=0.22, bump_freq=12)
MAT["sea_"] = Material("sea_", gain=0.9, bias=0.08, bump=0.25, bump_freq=5, spec=0.5, shine=16)
MAT["goldy"] = Material("goldy", gain=0.92, bias=0.06, spec=0.9, shine=16)
MAT["warm"] = Material("warm", gain=0.35, bias=0.62)
R0 = 2.62


def ringed(m, floor="arena", post="wood", rope="ropey", knob="goldy", up=0.03):
    """The ring itself: a disc of something soft, eight posts, and a rope that has been pushed over many times."""
    m.cyl((0, 0, 0), (0, up + 0.02, 0), R0 + 0.12, "roped")
    m.cyl((0, 0, 0), (0, up + 0.05, 0), R0, floor)
    m.box((0, up + 0.055, 0), (0.02, 0.012, 0.55), "ropey", r=0.004)
    P = [(math.cos(a) * (R0 + 0.2), math.sin(a) * (R0 + 0.2)) for a in (TAU * (i + 0.5) / 10 for i in range(10))]
    for i, (x, z) in enumerate(P):
        m.capsule((x, 0, z), (x, 0.42, z), 0.055, None, post)
        m.sphere((x, 0.47, z), 0.075, knob)
        u, v = P[(i + 1) % 10]
        if x * u > 0 or abs(z) > 1.2:                                       # open to the left and to the right: somebody has to go in, and out
            q = [(x + (u - x) * t, 0.36 - 0.09 * math.sin(math.pi * t), z + (v - z) * t) for t in (0, 0.25, 0.5, 0.75, 1)]
            for a, b in zip(q, q[1:]):
                m.capsule(a, b, 0.028, None, rope if i % 2 else "roped")


def planks(m, x0, x1, z0, z1, w=0.42, y=0.0, a="plank", b="plank2"):
    m.box(((x0 + x1) / 2, y - 0.2, (z0 + z1) / 2), ((x1 - x0) / 2, 0.1, (z1 - z0) / 2), b, r=0.01)                 # what one sees between the boards
    z, i = z0, 0
    while z < z1:
        off = (i * 1.7) % 2.6
        x = x0 - off
        while x < x1:
            m.box((x + 1.27, y - 0.06, z + w / 2), (1.27, 0.06, w / 2 - 0.012), a if (i * 3 + int(x)) % 3 else b, r=0.01)
            x += 2.6
        z += w
        i += 1


def crates(m, x, z, y=0.0, s=0.34, c="wood"):
    m.box((x, y + s, z), (s, s, s), c, r=0.02)
    for q in (-1, 1):
        m.box((x, y + s + q * s * 0.86, z + s), (s * 1.02, s * 0.12, 0.03), "plank", r=0.01)
        m.box((x + q * s * 0.86, y + s, z + s), (s * 0.12, s * 1.02, 0.03), "plank", r=0.01)


def bunting(m, x0, x1, y, z, n=14, cols=("roped", "warm", "leafy", "blue_"), sag=0.4):
    f = lambda t: (x0 + (x1 - x0) * t, y - sag * math.sin(math.pi * t), z)
    for i in range(n):
        a, b = f(i / n), f((i + 1) / n)
        m.capsule(a, b, 0.018, None, "ropey")
        c = f((i + 0.5) / n)
        m.box((c[0], c[1] - 0.10, z), (0.085, 0.09, 0.015), cols[i % len(cols)], r=0.01)
        m.box((c[0], c[1] - 0.20, z), (0.045, 0.05, 0.015), cols[i % len(cols)], r=0.01)


def quay():
    m = KModel()
    planks(m, -5, 5, -3.6, 5.2)
    m.box((0, -0.6, -9), (8, 0.1, 5.4), "sea_", r=0.01)
    m.box((0, -0.2, -3.7), (6, 0.2, 0.12), "plank2", r=0.02)
    for x in (-3.4, -1.1, 1.3, 3.5):
        m.cyl((x, -0.6, -3.75), (x, 0.55, -3.75), 0.16, "wood")
        m.cyl((x, 0.55, -3.75), (x, 0.63, -3.75), 0.19, "ropey")
    crates(m, -3.55, -2.6)
    crates(m, -2.8, -2.95, s=0.3)
    crates(m, -3.3, -2.75, y=0.68, s=0.28)
    for x, z in ((3.35, -2.7), (2.75, -3.0)):
        m.cyl((x, 0, z), (x, 0.8, z), 0.3, "wood")
        for y in (0.16, 0.62):
            m.cyl((x, y, z), (x, y + 0.07, z), 0.32, "metal")
        for i in range(4):                                                   # somebody's lunch
            m.ellipsoid((x + 0.13 * math.cos(i * 1.7), 0.84, z + 0.13 * math.sin(i * 1.7)), (0.16, 0.05, 0.07), "blue_", R=rot(yaw=i * 1.3))
    m.ellipsoid((-1.9, -0.45, -6.2), (0.95, 0.32, 0.42), "barnred")
    m.capsule((-1.9, 0, -6.2), (-1.9, 2.3, -6.2), 0.05, None, "wood")
    m.box((-1.45, 1.35, -6.2), (0.42, 0.72, 0.02), "ropey", r=0.01)
    m.ellipsoid((1.5, -0.45, -6.5), (0.85, 0.28, 0.4), "blue_")
    ringed(m)
    return m


def barn():
    m = KModel()
    m.box((0, -0.1, 0), (6, 0.1, 6), "straw_", r=0.01)
    z = -3.5
    for i in range(26):
        m.box((-5.2 + i * 0.42, 1.7, z), (0.2, 1.75, 0.06), "barnred", r=0.01)
    for y in (0.35, 2.6):
        m.box((0, y, z + 0.08), (6, 0.09, 0.05), "ropey", r=0.01)
    for s in (-1, 1):
        m.box((s * 1.15, 1.3, z + 0.1), (0.08, 1.3, 0.06), "ropey", r=0.01)
    m.box((0, 1.3, z + 0.02), (1.1, 1.28, 0.06), "warm", r=0.01)             # the door is open, and it is a nice evening
    for q in range(5):
        m.box((0, 0.3 + q * 0.18, z + 0.09), (1.05, 0.05, 0.02), "leafy", r=0.01) if q < 2 else None
    for x, y, zz, w in ((-3.4, 0, -2.8, 0.55), (-2.3, 0, -3.0, 0.5), (-2.95, 0.62, -2.95, 0.52), (3.3, 0, -2.85, 0.55), (2.3, 0, -3.0, 0.45)):
        m.box((x, y + 0.31, zz), (w, 0.3, 0.32), "straw_", r=0.06)
        for q in (-0.5, 0.5):
            m.box((x + q * w, y + 0.31, zz), (0.025, 0.31, 0.33), "roped", r=0.01)
    m.cyl((3.3, 0.62, -2.85), (3.3, 0.86, -2.85), 0.3, "velvet")              # cake
    m.cyl((3.3, 0.86, -2.85), (3.3, 0.93, -2.85), 0.31, "ropey")
    m.sphere((3.3, 0.98, -2.85), 0.06, "roped")
    bunting(m, -4.2, 4.2, 2.35, -3.2, n=22, sag=0.55)
    ringed(m, floor="arena")
    return m


def hall():
    m = KModel()
    for i in range(-4, 5):
        for j in range(-4, 6):
            m.box((i * 1.1, -0.06, j * 1.1), (0.54, 0.06, 0.54), "marb" if (i + j) % 2 else "carpet", r=0.01)
    z = -3.7
    m.box((0, 2.0, z - 0.3), (6, 2.0, 0.1), "velvet", r=0.01)
    for i in range(23):                                                      # curtains
        m.capsule((-4.4 + i * 0.4, 0.1, z - 0.15), (-4.4 + i * 0.4, 3.6, z - 0.15), 0.17, None, "velvet")
    for x in (-3.7, -1.9, 1.9, 3.7):
        m.cyl((x, 0, z + 0.2), (x, 0.16, z + 0.2), 0.34, "goldy")
        m.cyl((x, 0.16, z + 0.2), (x, 3.4, z + 0.2), 0.22, "marb")
        m.cyl((x, 2.75, z + 0.2), (x, 2.9, z + 0.2), 0.3, "goldy")
    m.cyl((0, 0, z + 0.25), (0, 0.5, z + 0.25), 0.42, "marb")                 # the cup
    m.cyl((0, 0.5, z + 0.25), (0, 0.6, z + 0.25), 0.2, "goldy")
    m.cyl((0, 0.6, z + 0.25), (0, 0.8, z + 0.25), 0.07, "goldy")
    m.cyl((0, 0.8, z + 0.25), (0, 1.25, z + 0.25), 0.18, "goldy", r2=0.36)
    for s in (-1, 1):
        m.torus((0.38 * s, 1.08, z + 0.25), 0.14, 0.035, "goldy", axis=(0, 0, 1))
        m.box((2.8 * s, 1.75, z + 0.3), (0.34, 0.8, 0.02), "blue_", r=0.01)
        m.sphere((2.8 * s, 1.85, z + 0.33), 0.17, "goldy")
    ringed(m, floor="carpet", post="marb", rope="goldy")
    return m


def night():
    m = KModel()
    planks(m, -5, 5, -3.0, 5.2, a="slate_", b="slate2")
    m.box((0, 0.28, -3.1), (6, 0.34, 0.12), "slate2", r=0.02)
    m.box((0, 0.66, -3.1), (6, 0.06, 0.18), "marb", r=0.02)
    m.box((3.2, 0.9, -2.6), (0.42, 0.9, 0.36), "barnred", r=0.02)              # a chimney, and what lives on it
    m.box((3.2, 1.86, -2.6), (0.5, 0.08, 0.44), "marb", r=0.02)
    m.cyl((3.2, 1.9, -2.6), (3.2, 2.2, -2.6), 0.16, "barnred")
    for x in (-3.7, 0.0, 3.9):
        m.capsule((x, 0, -2.95), (x, 2.45, -2.95), 0.045, None, "wood")
    for x0, x1 in ((-3.7, 0.0), (0.0, 3.9)):
        for i in range(7):
            t = (i + 0.5) / 7
            x, y = x0 + (x1 - x0) * t, 2.4 - 0.5 * math.sin(math.pi * t)
            u, v = x0 + (x1 - x0) * (i + 1.5) / 7, 2.4 - 0.5 * math.sin(math.pi * min(1, (i + 1.5) / 7))
            if i < 6:
                m.capsule((x, y, -2.95), (u, v, -2.95), 0.014, None, "wood")
            m.ellipsoid((x, y - 0.17, -2.95), (0.13, 0.15, 0.13), ("warm", "roped", "warm", "leafy")[i % 4])
            m.cyl((x, y - 0.03, -2.95), (x, y, -2.95), 0.07, "goldy")
    for x, z in ((-3.5, -2.4), (-2.9, -2.65)):                                # a cat door, some pots
        m.cyl((x, 0, z), (x, 0.32, z), 0.2, "barnred", r2=0.26)
        for i in range(7):
            m.ellipsoid((x + 0.15 * math.cos(i), 0.45 + 0.05 * (i % 3), z + 0.15 * math.sin(i)), (0.1, 0.16, 0.1), "leafy")
    ringed(m, floor="slate2", rope="goldy", post="wood")
    return m


SKY = {"quay": ((150, 204, 232), (222, 238, 240)), "barn": ((90, 60, 70), (90, 60, 70)), "hall": ((60, 24, 52), (60, 24, 52)), "night": ((16, 16, 46), (58, 40, 92))}


def one(k):
    m = globals()[k]()
    pal = Palette.generated({r: dict(hue=RAMPS[r][0], n=RAMPS[r][1], light=RAMPS[r][2], chroma=RAMPS[r][3], shift_dark=30) for r in {MAT[p.mat].ramp if p.mat in MAT else MATS[p.mat].ramp for p in m.prims}})
    idx = sprite(m, {**MATS, **MAT}, pal, (W, H), 86, yaw=0.0, ss=3, dither=0.1, edge=1)
    im = np.array(to_rgba(idx, pal))
    a, b = (np.array(c, float) for c in SKY[k])
    t = np.clip(np.arange(H) / 70, 0, 1)[:, None]
    t = np.round(t * 7) / 7
    sky = np.repeat((a * (1 - t) + b * t)[:, None, :], W, 1)
    if k == "night":
        r = np.random.default_rng(4)
        for _ in range(70):
            y, x = int(r.integers(0, 62)), int(r.integers(0, W))
            sky[y, x] = (255, 244, 214) if r.random() < 0.4 else (150, 140, 200)
        yy, xx = np.mgrid[0:H, 0:W]
        d = np.hypot(xx - 92, yy - 26)
        sky[d < 17] = (255, 240, 200)
        sky[(d < 17) & (np.hypot(xx - 86, yy - 22) < 14)] = (255, 250, 228)
        for u, v, q in ((98, 30, 4), (88, 34, 2.5), (99, 19, 2)):
            sky[np.hypot(xx - u, yy - v) < q] = (232, 208, 168)
    if k == "quay":
        yy, xx = np.mgrid[0:H, 0:W]
        for u, v, q in ((60, 14, 12), (76, 17, 9), (46, 18, 8), (262, 10, 10), (277, 13, 8)):
            sky[(np.hypot(xx - u, (yy - v) * 1.7) < q)] = (246, 250, 250)
    s = im[..., 3] == 0
    out = np.where(s[..., None], sky, im[..., :3]).astype(np.uint8)
    return k, Image.fromarray(out).quantize(96, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)


if __name__ == "__main__":
    A = sys.argv[1:]
    done = dict(parallel(one, list(SKY)))
    if A and A[0] == "see":
        im = Image.new("RGB", (W * 2, H * 2))
        for i, k in enumerate(SKY):
            im.paste(done[k].convert("RGB"), (W * (i % 2), H * (i // 2)))
        im.resize((W * 4, H * 4), 0).save(A[1])
    else:
        for k, im in done.items():
            im.save(OUT / "world" / f"ring_{k}.png", optimize=True)
            print(k, (OUT / "world" / f"ring_{k}.png").stat().st_size)
