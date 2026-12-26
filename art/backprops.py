"""Behind the Scenery: trees with nothing behind them, the moon in all its sizes, and the sheet that the thunder is made of. Registers into props.P after giantprops.py.
`python backprops.py sheet out.png [names]` writes a contact sheet."""
import sys

from giantprops import *
from giantprops import base, KModel, math, np, L_, V, TAU
from kit import Material

base.RAMP.update(velvet=(15, 8, (0.24, 0.62), 0.17), velvetd=(5, 7, (0.16, 0.44), 0.13), canvb=(75, 7, (0.52, 0.86), 0.045), batten=(62, 7, (0.4, 0.78), 0.075), skyp=(235, 7, (0.56, 0.9), 0.09), leafp=(140, 7, (0.42, 0.8), 0.15), leafq=(110, 7, (0.5, 0.88), 0.15), sunp=(88, 7, (0.62, 0.99), 0.16), sheetm=(250, 8, (0.4, 0.96), 0.02), bulb=(92, 6, (0.8, 1.0), 0.09), nightp=(275, 7, (0.24, 0.56), 0.11))
base.MATS.update({k: Material(k, gain=0.95, bias=0.05, spec=0.22) for k in ("velvet", "velvetd", "canvb", "batten", "skyp", "leafp", "leafq", "sunp", "nightp")})
base.MATS.update(sheetm=Material("sheetm", gain=0.9, bias=0.06, spec=0.8, shine=18), bulb=Material("bulb", gain=0.3, bias=0.72))
W_, F_ = V(0.7071, 0, -0.7071), V(0.7071, 0, 0.7071)


def at(s, y, d=0.0): return tuple(W_ * s + F_ * d + V(0, y, 0))


def rib(m, pts, r, mat, d=0.0):
    for a, b in zip(pts, pts[1:]): m.capsule(at(a[0], a[1], d), at(b[0], b[1], d), r, r, mat)


def disc(m, s, y, r, mat, d=0.0, ry=None):
    """A flat thing, facing whoever is looking."""
    n = max(1, int(r / 0.12))
    for q in range(-n, n + 1):
        h = (ry or r) * math.sqrt(max(0.0, 1 - (q / (n + 0.4)) ** 2)); m.capsule(at(s + r * q / (n + 0.4), y - h * 0.8, d), at(s + r * q / (n + 0.4), y + h * 0.8, d), 0.085, 0.085, mat)


def frame_(m, w, h, d=-0.1):
    """The back of everything: battens, and a strut to the floor."""
    rib(m, [(-w, 0.05), (-w, h), (w, h), (w, 0.05), (-w, 0.05)], 0.05, "batten", d); rib(m, [(-w, h * 0.5), (w, h * 0.5)], 0.045, "batten", d)
    m.capsule(at(w * 0.6, h * 0.8, d), at(w * 0.6 + 0.1, 0.02, d - 0.75), 0.045, 0.045, "batten"); m.ellipsoid(at(w * 0.6 + 0.1, 0.08, d - 0.7), (0.17, 0.12, 0.17), "canvb")


def flat_tree(k=0):
    """It is a very good tree, from the front."""
    m = KModel(); g = np.random.default_rng(k); c, c2 = ("leafp", "leafq") if not k else ("leafq", "leafp") if k == 1 else ("coralp", "coraly")
    rib(m, [(0, 0.05), (0.03, 0.8), (-0.02, 1.2)], 0.12, "plank3"); rib(m, [(0.03, 0.8), (0.34, 1.25)], 0.06, "plank3"); rib(m, [(0.02, 0.9), (-0.34, 1.3)], 0.06, "plank3")
    for s, y, r in ((0, 1.86, 0.62), (-0.48, 1.5, 0.46), (0.48, 1.52, 0.46), (0, 1.42, 0.5), (0.02, 2.28, 0.4)): disc(m, s, y, r, c)
    for i in range(16): s, y = float(g.uniform(-0.7, 0.7)), float(g.uniform(1.25, 2.4)); (s * s * 1.2 + (y - 1.8) ** 2 < 0.5) and m.capsule(at(s, y, 0.07), at(s + 0.12, y + 0.05, 0.07), 0.05, 0.035, c2)      # brush strokes
    frame_(m, 0.42, 1.7, -0.12); return m


def back_tree():
    """The same tree. This is the side that you were not meant to see."""
    m = KModel()
    for s, y, r in ((0, 1.86, 0.62), (-0.48, 1.5, 0.46), (0.48, 1.52, 0.46), (0, 1.42, 0.5), (0.02, 2.28, 0.4)): disc(m, s, y, r, "canvb", -0.05)
    disc(m, 0, 0.6, 0.14, "canvb", -0.05, 0.6); rib(m, [(-0.4, 0.05), (-0.4, 1.9), (0.4, 1.9), (0.4, 0.05), (-0.4, 0.05)], 0.05, "batten", 0.08); rib(m, [(-0.4, 0.95), (0.4, 0.95)], 0.05, "batten", 0.08); rib(m, [(-0.4, 0.95), (0.4, 1.9)], 0.04, "batten", 0.08); rib(m, [(0, 1.9), (0, 2.5)], 0.045, "batten", 0.08)
    m.capsule(at(0, 1.5, 0.1), at(0.1, 0.03, 0.85), 0.05, 0.05, "batten"); m.ellipsoid(at(0.1, 0.1, 0.8), (0.2, 0.14, 0.2), "canvb"); m.box(at(0.1, 1.15, 0.12), (0.1, 0.09, 0.02), "sailc", r=0.01); return m


def flat_house(k=0):
    """Four windows and a door. The door opens. There is no inside."""
    m = KModel(); c, r = (("sailc", "hullr"), ("skyp", "hullb"))[k]
    for q in range(9): s = -0.92 + 0.23 * q; m.capsule(at(s, 0.08), at(s, 1.5), 0.13, 0.13, c)
    for q in range(6): w = 1.08 - 0.19 * q; rib(m, [(-w, 1.62 + 0.15 * q), (w, 1.62 + 0.15 * q)], 0.09, r)
    for s, y in ((-0.6, 1.15), (0.6, 1.15), (-0.6, 0.5)): m.box(at(s, y, 0.13), (0.17, 0.19, 0.17), "sunp", r=0.02); rib(m, [(s, y - 0.18), (s, y + 0.18)], 0.03, "plank3", 0.3); rib(m, [(s - 0.17, y), (s + 0.17, y)], 0.03, "plank3", 0.3)
    m.capsule(at(0.35, 0.18, 0.14), at(0.35, 0.72, 0.14), 0.2, 0.2, r); m.sphere(at(0.46, 0.45, 0.35), 0.045, "brassy")
    rib(m, [(-0.95, 1.5), (-0.95, 2.1)], 0.045, "batten", -0.16); m.capsule(at(0.8, 1.5, -0.12), at(0.95, 0.02, -1.0), 0.05, 0.05, "batten"); m.capsule(at(-0.8, 1.5, -0.12), at(-0.95, 0.02, -1.0), 0.05, 0.05, "batten"); m.ellipsoid(at(0.95, 0.1, -0.95), (0.2, 0.14, 0.2), "canvb"); return m


def cloud(k=0):
    m = KModel(); y = 1.55
    for s, h, r in ((0, 0, 0.42), (-0.45, -0.08, 0.32), (0.45, -0.06, 0.34), (-0.18, 0.2, 0.32), (0.22, 0.22, 0.3), (0.75, -0.14, 0.2), (-0.74, -0.14, 0.2)): disc(m, s, y + h, r, "sailc" if not k else "sheetm")
    rib(m, [(-0.7, y - 0.3), (0.7, y - 0.3)], 0.05, "skyp" if not k else "nightp", 0.06)
    for s in (-0.5, 0.5): m.capsule(at(s, y + 0.2), at(s * 0.86, 2.9), 0.016, 0.016, "sailc")
    if k:
        for q in range(4): rib(m, [(-0.45 + 0.3 * q, y - 0.42), (-0.5 + 0.3 * q, y - 0.8 - 0.1 * (q % 2))], 0.025, "skyp", 0.05)
    return m


def sun():
    """On wheels. It goes round the back at night, and somebody oils it."""
    m = KModel(); disc(m, 0, 1.7, 0.5, "sunp")
    for q in range(12): t = q * TAU / 12; l = 0.92 if q % 2 else 0.78; m.capsule(at(0.58 * math.cos(t), 1.7 + 0.58 * math.sin(t)), at(l * math.cos(t), 1.7 + l * math.sin(t)), 0.085, 0.03, "coraly")
    for q in (-1, 1): m.sphere(at(0.17 * q, 1.78, 0.1), 0.05, "iron2")
    rib(m, [(-0.18, 1.58), (-0.08, 1.52), (0.08, 1.52), (0.18, 1.58)], 0.03, "iron2", 0.1)
    m.capsule(at(0, 0.3, -0.06), at(0, 1.3, -0.06), 0.07, 0.07, "batten"); m.box((0, 0.26, 0), (0.5, 0.06, 0.32), "plank3", r=0.03)
    for a in (-0.38, 0.38):
        for z in (-0.28, 0.28): m.torus((a, 0.13, z), 0.1, 0.045, "iron2", axis=(0, 0, 1))
    return m


def moons():
    """One for every night of the month. The full one is a little worn."""
    m = KModel(); rib(m, [(-1.05, 0.05), (-1.05, 1.95), (1.05, 1.95), (1.05, 0.05)], 0.06, "plank3"); rib(m, [(-1.05, 1.0), (1.05, 1.0)], 0.05, "plank3"); rib(m, [(-1.05, 0.2), (1.05, 0.2)], 0.05, "plank3")
    for q in range(8):
        s, y = -0.76 + 0.5 * (q % 4), (1.52 if q < 4 else 0.62); f = (q + 1) / 8; disc(m, s, y, 0.2, "sunp" if q == 7 else "bulb", 0.05); m.capsule(at(s, y + 0.2, 0.05), at(s, y + 0.38, 0.02), 0.016, 0.016, "sailc")
        if q < 7: disc(m, s + 0.42 * f - 0.02, y, 0.19, "nightp", 0.16) if f < 0.9 else None
    return m


def pins():
    """Everything that is up is up because of one of these."""
    m = KModel(); g = np.random.default_rng(2)
    for y in (0.62, 1.7): rib(m, [(-1.0, y), (1.0, y)], 0.075, "plank3")
    for s in (-1.0, 1.0): rib(m, [(s, 0.02), (s, 1.75)], 0.07, "plank3")
    for q in range(7):
        s = -0.78 + 0.26 * q; m.capsule(at(s, 0.42, 0.1), at(s, 0.84, 0.1), 0.035, 0.045, "brassy"); m.capsule(at(s, 0.7, 0.1), at(s + 0.03, 2.75, -0.03), 0.026, 0.024, "canvb"); m.torus(at(s, 0.42 - 0.06 * (q % 2), 0.15), 0.09, 0.03, "canvb", axis=tuple(F_)); m.sphere(at(s, 0.9, 0.1), 0.045, ("hullr", "hullb", "coraly", "hullg")[int(g.integers(4))])
    for s in (-0.52, 0.52): m.ellipsoid(at(s, 2.2, 0.02), (0.15, 0.2, 0.15), "canvb"); m.torus(at(s, 2.38, 0.02), 0.06, 0.03, "plank3")
    return m


def thunder():
    """A sheet of tin, nine feet by four. All of the thunder that there is."""
    m = KModel()
    for s in (-0.78, 0.78): m.capsule(at(s * 1.15, 0.02, 0.2), at(s, 2.3), 0.07, 0.06, "plank3"); m.capsule(at(s * 1.15, 0.02, -0.4), at(s, 2.3), 0.06, 0.05, "plank3")
    rib(m, [(-0.85, 2.3), (0.85, 2.3)], 0.075, "plank3")
    for q in range(11):
        s = -0.55 + 0.11 * q; p = None
        for i in range(7): e = at(s, 2.05 - 0.26 * i, 0.09 * math.sin(i * 1.15 + 0.35 * q)); p and m.capsule(p, e, 0.066, 0.066, "sheetm"); p = e
    for s in (-0.42, 0.42): m.capsule(at(s, 2.05), at(s, 2.3), 0.025, 0.025, "canvb"); m.capsule(at(s, 0.5, 0.1), at(s * 0.8, 0.28, 0.24), 0.05, 0.05, "hullr")
    return m


def wind():
    """You turn the handle. Somewhere a hat comes off."""
    m = KModel()
    for z in (-0.42, 0.42): m.capsule((-0.4, 0.02, z), (0, 0.85, z), 0.055, 0.055, "plank3"); m.capsule((0.4, 0.02, z), (0, 0.85, z), 0.055, 0.055, "plank3")
    for q in range(12): t = q * TAU / 12; m.capsule((0.48 * math.cos(t), 0.85 + 0.48 * math.sin(t), -0.36), (0.48 * math.cos(t), 0.85 + 0.48 * math.sin(t), 0.36), 0.07, 0.07, "batten")
    for q in range(8): t = -0.3 + q * 0.42; t2 = t + 0.42; m.capsule((0.56 * math.cos(t), 0.85 + 0.56 * math.sin(t), 0), (0.56 * math.cos(t2), 0.85 + 0.56 * math.sin(t2), 0), 0.2, 0.2, "canvb")
    m.torus((0, 0.85, 0.42), 0.12, 0.05, "brassy", axis=(0, 0, 1)); m.capsule((0, 0.85, 0.42), (0, 0.85, 0.62), 0.05, 0.05, "iron2"); m.capsule((0, 0.85, 0.62), (0.2, 1.1, 0.62), 0.05, 0.05, "iron2"); m.capsule((0.2, 1.1, 0.62), (0.2, 1.1, 0.84), 0.06, 0.06, "hullr"); return m


def rain():
    """Dried peas, in a very long box. It has got nails in it. That is the secret."""
    m = KModel(); m.capsule((0, 0, 0.12), (0, 0.72, 0), 0.07, 0.07, "plank3"); m.capsule((0, 0, -0.12), (0, 0.72, 0), 0.07, 0.07, "plank3"); a, b = V(-0.95, 0.42, 0), V(0.95, 1.2, 0)
    for z in (-0.12, 0, 0.12): m.capsule(tuple(a + V(0, 0, z)), tuple(b + V(0, 0, z)), 0.12, 0.12, "hullb")
    for q in range(6): c = a + (b - a) * (0.08 + 0.17 * q); m.torus(tuple(c), 0.24, 0.03, "brassy", axis=tuple((b - a) / np.linalg.norm(b - a)))
    for q in range(6): m.sphere((-1.02 - 0.06 * (q % 3), 0.3 - 0.06 * q * 0.8 + 0.04, 0.1 * (q % 3 - 1)), 0.045, "leafq")
    return m


def hamper():
    m = KModel(); m.box((0, 0.32, 0), (0.55, 0.3, 0.36), "batten", r=0.06)
    for q in range(4): m.box((0, 0.12 + 0.14 * q, 0), (0.565, 0.02, 0.375), "plank3", r=0.01)
    m.capsule((-0.5, 0.66, -0.42), (0.5, 0.66, -0.42), 0.05, 0.05, "plank3"); m.box((0, 0.96, -0.5), (0.55, 0.3, 0.05), "batten", R=None, r=0.04)
    m.ellipsoid((-0.25, 0.66, 0.05), (0.2, 0.13, 0.17), "velvet"); m.ellipsoid((0.12, 0.66, 0), (0.24, 0.12, 0.2), "skyp"); m.capsule((0.3, 0.6, 0.1), (0.52, 1.12, 0.14), 0.04, 0.02, "sheetm"); m.capsule((0.36, 0.86, 0.02), (0.46, 0.84, 0.24), 0.035, 0.035, "brassy")
    m.torus((-0.26, 0.86, 0.12), 0.13, 0.035, "sunp"); [m.capsule((-0.26 + 0.13 * math.cos(q * TAU / 5), 0.86, 0.12 + 0.13 * math.sin(q * TAU / 5)), (-0.26 + 0.15 * math.cos(q * TAU / 5), 0.99, 0.12 + 0.15 * math.sin(q * TAU / 5)), 0.03, 0.01, "sunp") for q in range(5)]; return m


def ladder():
    m = KModel()
    for z in (-0.26, 0.26): m.capsule((0.5, 0.02, z * 1.2), (0.06, 2.6, z * 0.8), 0.055, 0.05, "batten"); m.capsule((-0.55, 0.02, z * 1.2), (0.0, 2.6, z * 0.8), 0.05, 0.045, "batten")
    for q in range(8): f = (q + 1) / 9; m.capsule((0.5 - 0.44 * f, 2.6 * f, -0.3), (0.5 - 0.44 * f, 2.6 * f, 0.3), 0.045, 0.045, "plank3")
    m.box((0.03, 2.64, 0), (0.18, 0.04, 0.28), "plank3", r=0.02); m.cyl((0.03, 2.68, 0), (0.03, 2.92, 0), 0.13, "skyp", r2=0.15); m.capsule((0.1, 2.85, 0.03), (0.28, 3.14, 0.06), 0.026, 0.026, "batten"); return m


def ghost(on=True):
    """The lamp that is left burning when everybody has gone. Nobody will say what for."""
    m = KModel(); m.ellipsoid((0, 0.06, 0), (0.34, 0.08, 0.34), "iron2"); m.capsule((0, 0.05, 0), (0, 1.62, 0), 0.045, 0.04, "iron2"); m.cyl((0, 1.6, 0), (0, 1.76, 0), 0.07, "brassy"); m.sphere((0, 1.93, 0), 0.165, "bulb" if on else "sheetm")
    for q in range(5): t = q * TAU / 5; m.capsule((0.1 * math.cos(t), 1.74, 0.1 * math.sin(t)), (0.23 * math.cos(t), 1.94, 0.23 * math.sin(t)), 0.016, 0.016, "iron2"); m.capsule((0.23 * math.cos(t), 1.94, 0.23 * math.sin(t)), (0, 2.18, 0), 0.016, 0.016, "iron2")
    return m


def table():
    """Everybody here has been somebody else, at this table."""
    m = KModel(); m.box((0, 0.6, 0), (0.7, 0.05, 0.36), "hullr", r=0.03)
    for a in (-0.6, 0.6):
        for z in (-0.28, 0.28): m.capsule((a, 0.02, z), (a, 0.58, z), 0.045, 0.05, "hullr")
    for q in range(7): m.capsule((-0.42 + 0.14 * q, 0.72, -0.3), (-0.42 + 0.14 * q, 1.52, -0.3), 0.085, 0.085, "sheetm")
    for q in range(5):
        for a in (-0.58, 0.58): m.sphere((a, 0.74 + 0.2 * q, -0.24), 0.075, "bulb")
    for q in range(4): m.sphere((-0.36 + 0.24 * q, 1.68, -0.24), 0.075, "bulb")
    for a, c in ((-0.45, "coralp"), (-0.2, "sunp"), (0.35, "skyp")): m.cyl((a, 0.64, 0.05), (a, 0.76, 0.05), 0.07, c)
    m.ellipsoid((0.1, 0.72, 0.1), (0.13, 0.09, 0.12), "canvb"); return m


def desk():
    """Forty lamps, all of them with a name. When one goes out, something begins."""
    m = KModel(); m.box((0, 0.45, 0), (0.6, 0.45, 0.32), "plank3", r=0.05); m.box((0, 0.95, -0.02), (0.64, 0.05, 0.36), "batten", r=0.03); m.box((0, 1.3, -0.24), (0.6, 0.32, 0.08), "hullb", r=0.04)
    for q in range(15): m.sphere((-0.46 + 0.23 * (q % 5), 1.13 + 0.17 * (q // 5), -0.13), 0.052, ("bulb", "hullr", "leafp", "sunp")[(q * 7) % 4])
    m.box((-0.1, 1.02, 0.12), (0.24, 0.03, 0.16), "sailc", r=0.01); m.capsule((0.42, 1.0, 0.1), (0.42, 1.2, 0.1), 0.02, 0.02, "iron2"); m.capsule((0.42, 1.2, 0.1), (0.32, 1.26, 0.2), 0.04, 0.05, "iron2"); return m


def box_():
    m = KModel(); m.box((0, 0.18, 0), (0.5, 0.18, 0.44), "plank3", r=0.05)
    for q in range(6): t = q * math.pi / 5; m.capsule((0.42 * math.cos(t), 0.34 + 0.42 * math.sin(t), -0.36), (0.42 * math.cos(t), 0.34 + 0.42 * math.sin(t), 0.3), 0.12, 0.12, "velvet")
    m.ellipsoid((0, 0.42, 0.2), (0.3, 0.26, 0.2), "iron2"); m.sphere((0, 0.42, 0.36), 0.07, "bulb"); m.box((0, 0.36, 0.48), (0.2, 0.02, 0.13), "sailc", r=0.01); return m


def seats():
    m = KModel()
    for q in range(3):
        a = -0.68 + 0.68 * q; m.box((a, 0.36, 0.05), (0.27, 0.08, 0.27), "velvet", r=0.06); m.box((a, 0.78, -0.25), (0.27, 0.36, 0.07), "velvet", r=0.08); m.box((a, 1.14, -0.25), (0.2, 0.05, 0.05), "brassy", r=0.03); m.capsule((a, 0.02, 0), (a, 0.3, 0), 0.06, 0.06, "iron2")
    for q in range(4): m.capsule((-1.02 + 0.68 * q, 0.02, 0), (-1.02 + 0.68 * q, 0.6, 0), 0.05, 0.05, "iron2"); m.capsule((-1.02 + 0.68 * q, 0.6, -0.2), (-1.02 + 0.68 * q, 0.6, 0.22), 0.055, 0.055, "plank3")
    return m


def curtain(k=0):
    m = KModel(); g = np.random.default_rng(4)
    for q in range(15):
        s = -1.12 + 0.16 * q; d = 0.09 * math.sin(q * 1.9); m.capsule(at(s, 0.1, d), at(s, 2.7, d * 0.6), 0.115, 0.1, "velvet" if q % 2 else "velvetd"); m.sphere(at(s, 0.08, d), 0.1, "brassy")
    rib(m, [(-1.25, 2.76), (1.25, 2.76)], 0.08, "brassy")
    if k: rib(m, [(-1.2, 1.1), (-0.6, 0.9), (0, 1.1)], 0.05, "brassy", 0.16)
    void = g; del void; return m


def paint_():
    m = KModel()
    for a, z, c, h in ((-0.3, 0, "skyp", 0.42), (0.22, -0.18, "leafp", 0.36), (0.16, 0.3, "sunp", 0.3)):
        m.cyl((a, 0, z), (a, h, z), 0.2, "sheetm"); m.cyl((a, h - 0.02, z), (a, h + 0.02, z), 0.17, c); m.torus((a, h, z), 0.2, 0.025, c); m.capsule((a + 0.14, h, z + 0.14), (a + 0.15, h * 0.4, z + 0.15), 0.05, 0.035, c)
    m.capsule((-0.32, 0.4, 0), (-0.52, 1.0, -0.05), 0.03, 0.03, "batten"); m.ellipsoid((-0.31, 0.45, 0), (0.07, 0.12, 0.05), "skyp"); return m


def star():
    m = KModel(); y = 1.5
    for q in range(5): t = q * TAU / 5 + math.pi / 2; m.capsule(at(0, y), at(0.36 * math.cos(t), y + 0.36 * math.sin(t)), 0.15, 0.03, "bulb")
    m.capsule(at(0, y + 0.3), at(0.02, 2.75), 0.016, 0.016, "sailc"); return m


def wave():
    """The sea. There are three of them, and somebody at each end."""
    m = KModel()
    for r in range(3):
        c = ("hullb", "skyp", "seaglow")[r]; d = 0.4 - 0.36 * r; h = 0.34 + 0.24 * r
        for q in range(9): s = -1.12 + 0.28 * q; t = h + 0.14 * math.cos(q * 1.57 + r); m.capsule(at(s, 0.04, d), at(s, t, d), 0.15, 0.13, c); q % 4 == r and m.sphere(at(s + 0.05, t + 0.1, d), 0.1, "sailc")
    for s in (-1.3, 1.3): m.capsule(at(s, 0.02, 0.05), at(s, 0.9, 0.05), 0.05, 0.05, "batten")
    return m


def lever(k=0):
    m = KModel(); m.box((0, 0.2, 0), (0.32, 0.2, 0.22), "iron2", r=0.05); m.box((0, 0.42, 0), (0.24, 0.03, 0.06), "brassy", r=0.01); t = 0.5 if k else -0.5; m.capsule((0, 0.36, 0), (0.75 * math.sin(t), 0.36 + 0.75 * math.cos(t), 0), 0.045, 0.04, "sheetm"); m.sphere((0.8 * math.sin(t), 0.36 + 0.8 * math.cos(t), 0), 0.1, "hullr" if not k else "leafp"); return m


def tape():
    m = KModel()
    for a, b in (((-0.4, 0.01, 0), (0.4, 0.01, 0)), ((0, 0.015, 0.4), (0, 0.015, -0.4))): m.capsule(a, b, 0.055, 0.055, "sailc")
    return m


def splat():
    m = KModel(); g = np.random.default_rng(6)
    for q in range(11): r = float(g.uniform(0.05, 0.22)); m.ellipsoid((float(g.uniform(-0.6, 0.6)), 0.0, float(g.uniform(-0.6, 0.6))), (r, 0.025, r * 0.8), ("skyp", "leafp", "sunp", "coralp")[q % 4])
    return m


def coil():
    m = KModel()
    for q in range(3): m.torus((0, 0.04 + 0.05 * q, 0), 0.34 - 0.05 * q, 0.045, "canvb")
    m.capsule((0.3, 0.04, 0), (0.7, 0.03, 0.14), 0.045, 0.04, "canvb"); return m


def confetti():
    m = KModel(); g = np.random.default_rng(9)
    for q in range(26): m.ellipsoid((float(g.uniform(-0.8, 0.8)), 0.01, float(g.uniform(-0.8, 0.8))), (0.05, 0.02, 0.035), ("skyp", "leafp", "sunp", "coralp", "sailc")[q % 5])
    return m


B_ = {
    "bk_tree": (flat_tree, 180, 200, 44), "bk_tree2": (L_(flat_tree, 1), 180, 200, 44), "bk_tree3": (L_(flat_tree, 2), 180, 200, 44), "bk_back": (back_tree, 180, 200, 44), "bk_house": (flat_house, 210, 200, 60), "bk_house2": (L_(flat_house, 1), 210, 200, 60),
    "bk_cloud": (cloud, 170, 210, 40), "bk_cloud2": (L_(cloud, 1), 170, 210, 40), "bk_sun": (sun, 170, 200, 44), "bk_moons": (moons, 190, 170, 50), "bk_pins": (pins, 190, 220, 54), "bk_thunder": (thunder, 170, 190, 50), "bk_wind": (wind, 130, 120, 44), "bk_rain": (rain, 160, 120, 50),
    "bk_hamper": (hamper, 110, 110, 40), "bk_ladder": (ladder, 110, 220, 44), "bk_ghost": (ghost, 70, 160, 28), "bk_ghost2": (L_(ghost, False), 70, 160, 28), "bk_table": (table, 130, 130, 46), "bk_desk": (desk, 120, 140, 44), "bk_box": (box_, 110, 90, 44), "bk_seats": (seats, 170, 140, 56),
    "bk_curtain": (curtain, 200, 220, 54), "bk_curtain2": (L_(curtain, 1), 200, 220, 54), "bk_paint": (paint_, 100, 90, 36), "bk_star": (star, 70, 190, 26), "bk_wave": (wave, 220, 130, 60), "bk_lever": (lever, 80, 90, 32), "bk_lever2": (L_(lever, 1), 80, 90, 32),
}
BFLAT = {"f_tape": (tape, 64, 36, 18), "f_splat": (splat, 110, 60, 30), "f_coil": (coil, 90, 56, 26), "f_confetti": (confetti, 130, 70, 35)}
base.P.update(B_); base.P.update(BFLAT); base.FLATS.update(BFLAT)

if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["sheet"]:
        from PIL import Image
        L = a[2:] or [*B_, *BFLAT]; I = Image.new("RGB", (8 * 220, 226 * -(-len(L) // 8)), (120, 96, 72))
        for i, n in enumerate(L):
            im = base.job(n)[1]; I.paste(im, (i % 8 * 220 + 110 - im.width // 2, i // 8 * 226 + 222 - im.height), im.convert("RGBA"))
        I.save(a[1])
    else: base.main(a)
