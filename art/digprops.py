"""Further Down: seven kinds of earth, what is under them, and nine animals that nobody has met. Registers into props.P after backprops.py.
`python digprops.py sheet out.png [names]` writes a contact sheet."""
import sys

from backprops import *
from backprops import base, KModel, math, np, L_, V, TAU, at, disc
from kit import Material, rot

SOIL = dict(so1=(55, 7, (0.2, 0.52), 0.055), so2=(35, 7, (0.28, 0.6), 0.1), so3=(200, 7, (0.24, 0.56), 0.05), so4=(95, 7, (0.46, 0.84), 0.035), so5=(235, 7, (0.56, 0.96), 0.05), so6=(305, 7, (0.2, 0.5), 0.07), so7=(82, 7, (0.34, 0.72), 0.085))
base.RAMP.update(**SOIL, bonec=(88, 8, (0.5, 0.97), 0.04), oldb=(28, 7, (0.28, 0.64), 0.1), dstone=(265, 7, (0.24, 0.62), 0.02), crackc=(270, 3, (0.06, 0.16), 0.02), dropc=(228, 6, (0.5, 0.94), 0.11), gasc=(112, 6, (0.55, 0.95), 0.16), fung=(190, 6, (0.62, 0.98), 0.12), btn1=(20, 6, (0.44, 0.86), 0.17), btn2=(85, 6, (0.52, 0.94), 0.14), btn3=(200, 6, (0.44, 0.86), 0.11), tentc=(68, 7, (0.46, 0.9), 0.07), ropec=(75, 6, (0.4, 0.8), 0.07), skyh=(238, 5, (0.72, 0.97), 0.07))
base.MATS.update({k: Material(k, gain=0.95, bias=0.05, spec=0.1) for k in SOIL})
base.MATS.update({k: Material(k, gain=0.95, bias=0.06, spec=0.25) for k in ("oldb", "dstone", "btn1", "btn2", "btn3", "tentc", "ropec", "crackc")})
base.MATS.update(bonec=Material("bonec", gain=0.85, bias=0.14, spec=0.3), dropc=Material("dropc", gain=0.5, bias=0.5, spec=0.8, shine=14), gasc=Material("gasc", gain=0.3, bias=0.7), fung=Material("fung", gain=0.35, bias=0.65), skyh=Material("skyh", gain=0.05, bias=0.9))
H_ = 0.92


def block(mat, seed=0, kind=0):
    """One step's worth of ground. Nobody has looked at this side of it before."""
    m, g = KModel(), np.random.default_rng(seed + 40)
    m.box((0, H_ * 0.48, 0), (0.5, H_ * 0.48, 0.5), mat, r=0.035)
    for i in range(7):                                                  # lumps on the two sides that one sees
        x, z = (0.46, g.uniform(-0.36, 0.36)) if i % 2 else (g.uniform(-0.36, 0.36), 0.46); y = g.uniform(0.14, H_ - 0.16)
        m.ellipsoid((x, y, z), (g.uniform(0.07, 0.13), g.uniform(0.06, 0.14), g.uniform(0.07, 0.13)), mat, k=0.03)
    for i in range(5): m.ellipsoid((g.uniform(-0.34, 0.34), H_ * 0.95, g.uniform(-0.34, 0.34)), (0.2, 0.05, 0.2), mat, k=0.04)
    if kind == 1:                                                       # stones in it
        for i in range(5):
            x, z = (0.5, g.uniform(-0.36, 0.36)) if i % 2 else (g.uniform(-0.36, 0.36), 0.5); m.ellipsoid((x, g.uniform(0.15, 0.75), z), (0.075, 0.055, 0.075), "dstone")
    if kind == 2:                                                       # roots
        for i in range(3):
            z = -0.3 + 0.3 * i; a = V(0.5, H_ * 0.96, z)
            for q in range(4): b = a + V(0.015, -0.16, float(g.uniform(-0.09, 0.09))); m.capsule(tuple(a), tuple(b), 0.024 - q * 0.004, 0.02 - q * 0.004, "wood"); a = b
    if kind == 3:                                                       # buttons
        for i in range(7):
            s = i % 2; u, y = g.uniform(-0.34, 0.34), g.uniform(0.16, 0.76); p = (0.5, y, u) if s else (u, y, 0.5); n = (0.545, y, u) if s else (u, y, 0.545); m.cyl(p, n, 0.066, ("btn1", "btn2", "btn3")[i % 3])
    if kind == 4:                                                       # something white sticking out
        m.capsule((0.5, 0.3, -0.2), (0.53, 0.62, 0.16), 0.05, 0.045, "bonec"); m.sphere((0.54, 0.66, 0.13), 0.07, "bonec"); m.sphere((0.54, 0.64, 0.23), 0.065, "bonec"); m.capsule((-0.1, 0.5, 0.5), (0.2, 0.4, 0.52), 0.036, 0.03, "bonec")
    return m


def ice(seed=0):
    m, g = KModel(), np.random.default_rng(seed + 9); m.box((0, H_ * 0.48, 0), (0.5, H_ * 0.48, 0.5), "so5", r=0.02)
    for i in range(5):
        u, y = g.uniform(-0.3, 0.3), g.uniform(0.2, 0.7); m.capsule((0.505, y, u), (0.505, y + 0.2, u + 0.14), 0.014, 0.01, "canvb"); m.capsule((u, y, 0.505), (u + 0.14, y + 0.2, 0.505), 0.014, 0.01, "canvb")
    for i in range(4): m.ellipsoid((g.uniform(-0.3, 0.3), H_ * 0.96, g.uniform(-0.3, 0.3)), (0.22, 0.05, 0.2), "canvb", k=0.02)
    return m


def bricks(seed=0, mat="oldb"):
    """Somebody's cellar wall. They were very pleased with it."""
    m, g = KModel(), np.random.default_rng(seed + 3); m.box((0, H_ * 0.48, 0), (0.46, H_ * 0.48, 0.46), "dstone")
    for j in range(4):
        y = 0.12 + j * 0.225; o = 0.17 if j % 2 else 0.0
        for q in range(-2, 3):
            u = q * 0.34 + o
            a, b = max(u - 0.155, -0.5), min(u + 0.155, 0.5)
            if b - a < 0.08 or (g.random() < 0.05): continue
            c, h = (a + b) / 2, (b - a) / 2; m.box((0.475, y, c), (0.03, 0.095, h), mat, r=0.015); m.box((c, y, 0.475), (h, 0.095, 0.03), mat, r=0.015)
    for q in range(3): m.box((-0.34 + q * 0.34, H_ * 0.96, 0), (0.15, 0.03, 0.49), mat, r=0.015)
    return m


def stone(seed=0):
    m, g = KModel(), np.random.default_rng(seed + 21); m.box((0, H_ * 0.47, 0), (0.47, H_ * 0.47, 0.47), "dstone", r=0.05)
    for i in range(8):
        x, z = (0.42, g.uniform(-0.3, 0.3)) if i % 2 else (g.uniform(-0.3, 0.3), 0.42); m.box((x, g.uniform(0.15, 0.75), z), (0.12, g.uniform(0.1, 0.2), 0.12), "dstone", R=rot(yaw=g.uniform(0, 1), pitch=g.uniform(-0.3, 0.3)), r=0.03)
    return m


def cracks(n):
    """Only the cracks. What is cracked is standing behind them."""
    m, g = KModel(), np.random.default_rng(5)
    for s in (0, 1):
        for i in range(3 + n * 3):
            a = np.array([g.uniform(-0.12, 0.12), 0.46 + g.uniform(-0.1, 0.1)]); t = i * 2.4 + s
            for q in range(2 + n):
                b = a + np.array([math.cos(t), math.sin(t)]) * 0.12; t += g.uniform(-0.7, 0.7); b = np.clip(b, (-0.46, 0.06), (0.46, 0.88))
                f = lambda v: (0.56, v[1], v[0]) if s else (v[0], v[1], 0.56)
                m.capsule(f(a), f(b), 0.02 + 0.006 * n, 0.012, "crackc"); a = b
    return m


def drops(n, gas=False):
    m = KModel()
    for i in range(n):
        x, z = ((0, 0),) [0] if n == 1 else ((-0.2, 0.2), (0.2, -0.2), (0.24, 0.24))[i]
        if gas:
            a = V(x - 0.14, 0.02, z)
            for q in range(7): b = V(x - 0.14 + q * 0.045, 0.02, z + 0.09 * math.sin(q * 1.3)); m.capsule(tuple(a), tuple(b), 0.03, 0.03, "gasc"); a = b
        else: m.ellipsoid((x, 0.015, z), (0.13, 0.03, 0.13), "dropc"); m.ellipsoid((x - 0.1, 0.015, z - 0.1), (0.055, 0.025, 0.055), "dropc", k=0.05)
    return m


def flood():
    m = KModel()
    for x, z, r in ((0, 0, 0.5), (0.3, 0.3, 0.3), (-0.3, 0.25, 0.28), (0.25, -0.32, 0.26)): m.ellipsoid((x, 0.0, z), (r, 0.025, r), "dropc", k=0.06)
    return m


def shaft():
    """The rope goes up. There is a bell on it, and at the other end of the bell there is a mole."""
    m = KModel()
    for a, b in ((-0.62, -0.62), (0.62, -0.62), (-0.62, 0.62)): m.cyl((a, 0, b), (a * 0.55, 2.3, b * 0.55), 0.06, "wood")
    m.torus((-0.05, 2.3, -0.05), 0.42, 0.055, "wood", axis=(0, 1, 0)); m.cyl((-0.34, 2.12, -0.05), (0.24, 2.12, -0.05), 0.09, "wood")
    m.capsule((-0.05, 2.1, -0.05), (-0.05, 0.62, -0.05), 0.036, 0.036, "ropec")
    m.cyl((-0.05, 0.1, -0.05), (-0.05, 0.5, -0.05), 0.27, "ropec", r2=0.34); m.torus((-0.05, 0.5, -0.05), 0.34, 0.04, "wood", axis=(0, 1, 0)); m.torus((-0.05, 0.3, -0.05), 0.31, 0.025, "wood", axis=(0, 1, 0))
    for t in range(4): c, s = math.cos(t * TAU / 4), math.sin(t * TAU / 4); m.capsule((-0.05 + 0.33 * c, 0.5, -0.05 + 0.33 * s), (-0.05, 0.86, -0.05), 0.022, 0.022, "ropec")
    m.capsule((0.42, 1.92, 0.34), (0.42, 1.62, 0.34), 0.02, 0.02, "ropec"); m.cyl((0.42, 1.5, 0.34), (0.42, 1.66, 0.34), 0.12, "gold", r2=0.05); m.sphere((0.42, 1.48, 0.34), 0.035, "gold")
    m.sphere((-0.46, 1.5, 0.52), 0.1, "bulb"); m.cyl((-0.46, 1.58, 0.52), (-0.46, 1.64, 0.52), 0.09, "gold")
    return m


def stair():
    m = KModel()
    for q in range(12):
        t = q * TAU / 12; m.box((0.62 * math.cos(t), 0.09, 0.62 * math.sin(t)), (0.16, 0.09, 0.13), "oldb" if q % 3 else "dstone", R=rot(yaw=-t), r=0.03)
    m.cyl((0, 0.0, 0), (0, 0.05, 0), 0.54, "crackc")
    for z in (-0.17, 0.17): m.capsule((-0.22, 0.0, z), (-0.36, 0.95, z), 0.04, 0.04, "wood")
    for q in range(4): m.capsule((-0.24 - 0.034 * q, 0.16 + 0.22 * q, -0.2), (-0.24 - 0.034 * q, 0.16 + 0.22 * q, 0.2), 0.03, 0.03, "wood")
    return m


def bone_(n=0):
    m = KModel(); m.ellipsoid((0, 0.03, 0), (0.44, 0.09, 0.44), "so7", k=0.03)
    if n == 0: m.capsule((-0.2, 0.12, 0.14), (0.22, 0.26, -0.12), 0.055, 0.055, "bonec"); [m.sphere(p, 0.085, "bonec") for p in ((0.24, 0.31, -0.18), (0.3, 0.23, -0.08), (-0.24, 0.14, 0.09), (-0.2, 0.08, 0.2))]
    else:
        for q in range(4): m.capsule((-0.24 + q * 0.14, 0.05, -0.1), (-0.2 + q * 0.14, 0.38 - 0.03 * q, 0.06), 0.04, 0.03, "bonec"); m.capsule((-0.2 + q * 0.14, 0.38 - 0.03 * q, 0.06), (-0.2 + q * 0.14, 0.26, 0.22), 0.03, 0.02, "bonec")
    return m


def heap():
    m, g = KModel(), np.random.default_rng(2)
    for i in range(16):
        r = 0.32 * math.sqrt(g.random()); t = g.uniform(0, TAU); y = 0.04 + 0.16 * (1 - r / 0.34); p = V(r * math.cos(t), y, r * math.sin(t)); n = V(float(g.uniform(-0.3, 0.3)), 1, float(g.uniform(-0.3, 0.3))); m.cyl(tuple(p), tuple(p + n * 0.045), 0.1, ("btn1", "btn2", "btn3")[i % 3])
    return m


def oilcan():
    m = KModel(); m.cyl((0, 0, 0), (0, 0.4, 0), 0.23, "btn1", r2=0.2); m.cyl((0, 0.4, 0), (0, 0.56, 0), 0.2, "btn1", r2=0.07); m.capsule((0, 0.54, 0), (0.24, 0.78, 0.1), 0.05, 0.028, "gold"); m.torus((-0.14, 0.42, -0.1), 0.16, 0.028, "gold", axis=(0.6, 0, -0.8)); m.torus((0, 0.2, 0), 0.225, 0.022, "gold", axis=(0, 1, 0)); return m


def bundle():
    m = KModel(); m.ellipsoid((0, 0.24, 0), (0.33, 0.25, 0.3), "tentc", k=0.05); m.capsule((0, 0.45, 0), (0.1, 0.62, 0.06), 0.06, 0.09, "tentc", k=0.05); m.capsule((0, 0.45, 0), (-0.12, 0.6, -0.02), 0.06, 0.08, "tentc", k=0.05); m.torus((0, 0.46, 0), 0.09, 0.03, "btn1", axis=(0, 1, 0))
    for q in range(4): m.box((0.29, 0.2 + 0.0 * q, -0.16 + q * 0.1), (0.03, 0.03, 0.03), "btn3")
    return m


def tent():
    """There is a camp bed in it, a stove, and four hundred labels."""
    m = KModel()
    for q in range(-9, 10):
        z = q * 0.105
        m.capsule((0.0, 1.62, z), (0.82, 0.06, z * 1.05), 0.075, 0.075, "tentc" if (q + 9) % 6 < 3 else "btn1", k=0.02); m.capsule((0.0, 1.62, z), (-0.82, 0.06, z * 1.05), 0.075, 0.075, "tentc" if (q + 9) % 6 < 3 else "btn1", k=0.02)
    m.capsule((0, 1.66, -1.1), (0, 1.66, 1.1), 0.05, 0.05, "wood"); m.cyl((0, 0, 1.04), (0, 1.7, 1.04), 0.05, "wood")
    for q in range(-4, 5): h = 1.45 * (1 - abs(q) / 5); m.capsule((q * 0.15, 0.06, 0.98), (q * 0.15, max(0.1, h), 0.98), 0.07, 0.07, "crackc" if abs(q) < 2 else "tentc")
    for a, b in ((1.05, 0.5), (1.05, -0.6)): m.capsule((0.5, 0.7, b), (a + 0.12, 0.02, b), 0.018, 0.018, "ropec"); m.capsule((a + 0.1, 0, b), (a + 0.16, 0.18, b), 0.03, 0.03, "wood")
    return m


def winch():
    m = shaft_low(); return m


def shaft_low():
    m = KModel()
    for q in range(14): t = q * TAU / 14; m.box((0.78 * math.cos(t), 0.2, 0.78 * math.sin(t)), (0.14, 0.2, 0.19), "dstone" if q % 4 else "oldb", R=rot(yaw=-t), r=0.04)
    m.cyl((0, 0.0, 0), (0, 0.06, 0), 0.68, "crackc")
    for z in (-0.86, 0.86): m.capsule((-0.1, 0, z), (0, 1.62, z), 0.07, 0.06, "wood"); m.capsule((0.42, 0, z), (0, 1.5, z), 0.05, 0.05, "wood")
    m.cyl((0, 1.46, -0.92), (0, 1.46, 0.92), 0.05, "wood"); m.cyl((0, 1.46, -0.36), (0, 1.46, 0.36), 0.17, "ropec")
    for q in range(6): m.torus((0, 1.46, -0.3 + q * 0.12), 0.175, 0.025, "ropec", axis=(0, 0, 1))
    m.capsule((0.16, 1.44, 0.0), (0.16, 0.2, 0.0), 0.03, 0.03, "ropec"); m.capsule((0, 1.46, 0.95), (0.0, 1.16, 1.0), 0.03, 0.03, "metal" if "metal" in base.MATS else "gold"); m.capsule((0, 1.16, 1.0), (0, 1.16, 1.2), 0.035, 0.035, "btn1")
    return m


def shelf(seed=0):
    m, g = KModel(), np.random.default_rng(seed)
    for z in (-0.7, 0.7): m.box((0, 0.7, z), (0.2, 0.7, 0.045), "wood", r=0.02)
    for y in (0.1, 0.55, 1.0, 1.38):
        m.box((0, y, 0), (0.22, 0.035, 0.72), "wood", r=0.015)
        if y < 1.3:
            for q in range(4): z = -0.5 + q * 0.33 + g.uniform(-0.03, 0.03); [lambda: m.ellipsoid((0.04, y + 0.15, z), (0.1, 0.11, 0.1), "bonec"), lambda: m.capsule((0.04, y + 0.09, z - 0.09), (0.04, y + 0.16, z + 0.09), 0.04, 0.05, "bonec"), lambda: m.box((0.04, y + 0.12, z), (0.09, 0.09, 0.1), "tentc", r=0.02), lambda: m.cyl((0.04, y + 0.04, z), (0.04, y + 0.24, z), 0.08, "dropc")][int(g.integers(0, 4))]()
    return m


def funglamp():
    m = KModel()
    for x, z, h, r in ((0, 0, 0.7, 0.3), (0.26, 0.2, 0.42, 0.2), (-0.24, 0.24, 0.34, 0.17), (0.2, -0.26, 0.28, 0.14)):
        m.capsule((x, 0, z), (x * 0.9, h, z * 0.9), 0.06, 0.05, "bonec"); m.ellipsoid((x * 0.9, h, z * 0.9), (r, r * 0.55, r), "fung"); m.ellipsoid((x * 0.9, h - r * 0.3, z * 0.9), (r * 0.8, r * 0.2, r * 0.8), "bonec")
    return m


def door_(c="btn3"):
    """It is leaning on nothing. If you knock, somebody says: occupied."""
    m = KModel(); m.box((0, 0.9, 0), (0.05, 0.9, 0.42), c, r=0.02)
    for y in (0.5, 1.28): m.box((0.05, y, 0), (0.02, 0.28, 0.28), c, r=0.02)
    for z in (-0.47, 0.47): m.box((0, 0.94, z), (0.09, 0.96, 0.06), "bonec", r=0.02)
    m.box((0, 1.88, 0), (0.1, 0.07, 0.56), "bonec", r=0.02); m.sphere((0.09, 0.86, 0.3), 0.05, "gold"); return m


def house_(roof="btn1", wall="tentc"):
    """A front door, a window with a light in it, and four metres of earth on the roof."""
    m = KModel(); m.box((0, 0.6, 0), (0.62, 0.6, 0.7), wall, r=0.02)
    for q in range(5): y = 1.16 + q * 0.13; m.box((0, y, 0), (0.74 - q * 0.145, 0.075, 0.82), roof, r=0.03)
    m.box((0.62, 0.42, 0.25), (0.03, 0.42, 0.2), "wood", r=0.02); m.sphere((0.67, 0.42, 0.12), 0.03, "gold"); m.box((0.63, 0.66, -0.32), (0.02, 0.17, 0.17), "bulb"); m.box((0.65, 0.66, -0.32), (0.015, 0.18, 0.018), "wood"); m.box((0.65, 0.66, -0.32), (0.015, 0.018, 0.18), "wood")
    m.box((0.1, 0.66, 0.71), (0.17, 0.17, 0.02), "bulb"); m.box((0.1, 0.66, 0.725), (0.018, 0.18, 0.015), "wood"); m.box((-0.3, 1.74, -0.3), (0.11, 0.26, 0.11), "oldb", r=0.02); return m


def chair():
    m = KModel(); m.box((0, 0.46, 0), (0.25, 0.04, 0.25), "wood", r=0.02)
    for a in (-0.2, 0.2):
        for b in (-0.2, 0.2): m.capsule((a, 0, b), (a, 0.46, b), 0.032, 0.032, "wood")
        m.capsule((-0.21, 0.46, a), (-0.27, 1.1, a), 0.034, 0.03, "wood")
    for q in range(3): m.capsule((-0.235 - 0.012 * q, 0.66 + 0.18 * q, -0.2), (-0.235 - 0.012 * q, 0.66 + 0.18 * q, 0.2), 0.034, 0.034, "wood")
    m.ellipsoid((0.02, 0.52, 0), (0.22, 0.05, 0.22), "btn1"); return m


def shoe(pl=True):
    """The left one. It has got a hole in the heel, just where it would hurt."""
    m = KModel(); y = 0.72 if pl else 0.0
    if pl: m.box((0, 0.32, 0), (0.28, 0.32, 0.3), "dstone", r=0.03); m.box((0, 0.67, 0), (0.33, 0.045, 0.35), "bonec", r=0.02)
    m.ellipsoid((0.03, y + 0.09, 0.12), (0.12, 0.09, 0.2), "wood", k=0.03); m.ellipsoid((0.03, y + 0.13, -0.1), (0.1, 0.12, 0.13), "wood", k=0.04); m.torus((0.03, y + 0.24, -0.1), 0.09, 0.03, "wood", axis=(0, 1, 0.1)); m.box((0.03, y + 0.02, 0.04), (0.12, 0.025, 0.27), "crackc", r=0.02)
    for q in range(3): m.capsule((-0.04, y + 0.2 - q * 0.025, 0.02 + q * 0.05), (0.1, y + 0.2 - q * 0.025, 0.03 + q * 0.05), 0.014, 0.014, "bonec")
    return m


def hole():
    """There is sky in it. The roofs are the wrong way up."""
    m = KModel(); m.cyl((0, 0.0, 0), (0, 0.03, 0), 0.72, "skyh")
    for x, z, r in ((0.2, 0.1, 0.2), (-0.1, 0.26, 0.15), (-0.3, -0.2, 0.18)): m.ellipsoid((x, 0.035, z), (r, 0.015, r * 0.6), "canvb")
    for q in range(15): t = q * TAU / 15; m.ellipsoid((0.78 * math.cos(t), 0.07, 0.78 * math.sin(t)), (0.17, 0.1, 0.15), "so7", k=0.03)
    return m


# ---- nine animals. The spine comes first, and then one sees what it was for
def sk(spine, ribs, legs_, skull, extra=None, r=0.05):
    m = KModel(); P = [V(*p) for p in spine]
    for a, b in zip(P, P[1:]): m.capsule(tuple(a), tuple(b), r, r * 0.9, "bonec")
    for a in P: m.sphere(tuple(a), r * 1.5, "bonec")
    for i, d in ribs:                                                   # (where, how deep)
        c = P[i]
        for z in (-1, 1): m.capsule(tuple(c), tuple(c + V(0.05, -d * 0.45, 0.2 * z)), 0.03, 0.026, "bonec"); m.capsule(tuple(c + V(0.05, -d * 0.45, 0.2 * z)), tuple(c + V(0.1, -d, 0.07 * z)), 0.026, 0.016, "bonec")
    for i, x, z in legs_:
        c = P[i]; k = V(c[0] + x, c[1] * 0.5, 0.2 * z); f = V(c[0] + x * 0.4, 0.05, 0.22 * z); m.capsule(tuple(c + V(0, -0.04, 0.1 * z)), tuple(k), 0.045, 0.034, "bonec"); m.capsule(tuple(k), tuple(f), 0.034, 0.03, "bonec"); m.ellipsoid(tuple(f + V(0.07, 0, 0)), (0.11, 0.04, 0.07), "bonec"); m.sphere(tuple(k), 0.055, "bonec")
    skull(m, P[-1])
    if extra: extra(m, P)
    m.box((0.1, 0.012, 0), (1.02, 0.02, 0.36), "wood", r=0.01); m.box((0.5, 0.06, 0.38), (0.16, 0.06, 0.02), "gold", r=0.01); return m


def head(m, p, s=1.0, snout=0.3, eye=0.06):
    m.ellipsoid(tuple(p + V(0.06, 0.03, 0) * s), (0.17 * s, 0.14 * s, 0.13 * s), "bonec"); m.ellipsoid(tuple(p + V(0.12 + snout * 0.5, -0.03, 0) * s), (snout * 0.6 * s, 0.07 * s, 0.085 * s), "bonec", k=0.03); m.capsule(tuple(p + V(0.02, -0.12, 0) * s), tuple(p + V(0.1 + snout, -0.14, 0) * s), 0.034 * s, 0.026 * s, "bonec")
    for z in (-1, 1): m.sphere(tuple(p + V(0.13, 0.05, 0.1 * z) * s), eye * s, "crackc")
    for q in range(3): m.capsule(tuple(p + V(0.14 + snout * 0.3 * q, -0.07, 0.05) * s), tuple(p + V(0.14 + snout * 0.3 * q, -0.12, 0.05) * s), 0.016 * s, 0.006 * s, "canvb")


def sk1():  # the lamp-necked ambler
    return sk([(-0.95, 0.5, 0), (-0.7, 0.72, 0), (-0.42, 0.86, 0), (-0.14, 0.88, 0), (0.1, 0.96, 0), (0.24, 1.24, 0), (0.3, 1.55, 0), (0.36, 1.86, 0), (0.5, 2.06, 0)], [(2, 0.42), (3, 0.42)], [(2, -0.12, -1), (2, -0.02, 1), (4, 0.14, -1), (4, 0.04, 1)], lambda m, p: head(m, p, 0.85, 0.2), lambda m, P: (m.capsule((0.56, 2.14, 0), (0.8, 2.34, 0), 0.022, 0.018, "bonec"), m.capsule((0.8, 2.34, 0), (0.94, 2.2, 0), 0.018, 0.016, "bonec"), m.sphere((0.95, 2.1, 0), 0.1, "bulb")))
def sk2():  # the common stairback
    def st(m, P):
        for q in range(6): x = -0.72 + q * 0.2; y = 0.72 + q * 0.1; m.box((x, y + 0.16, 0), (0.1, 0.045, 0.24), "bonec", r=0.015); m.box((x + 0.09, y + 0.21, 0), (0.02, 0.08, 0.22), "bonec", r=0.01)
    return sk([(-1.0, 0.44, 0), (-0.75, 0.62, 0), (-0.5, 0.72, 0), (-0.25, 0.84, 0), (0.0, 0.94, 0), (0.25, 1.06, 0), (0.45, 1.12, 0), (0.62, 1.02, 0)], [(2, 0.36), (3, 0.42), (4, 0.42)], [(2, -0.1, -1), (2, 0.0, 1), (5, 0.12, -1), (5, 0.04, 1)], lambda m, p: head(m, p, 1.0, 0.3), st)
def sk3():  # the umbrella bat
    def w(m, P):
        for z in (-1, 1):
            for q in range(4): t = 0.3 + q * 0.42; m.capsule((-0.05, 1.5, 0.06 * z), (-0.05 - 0.75 * math.cos(t) * (1 if z > 0 else -1) * 0.8, 1.5 - 0.1 + 0.5 * math.sin(t) - 0.2 * q, 0.75 * z * math.sin(t + 0.2)), 0.028, 0.014, "bonec")
        m.capsule((-0.1, 0.7, 0), (-0.12, 0.2, 0), 0.034, 0.034, "bonec"); m.capsule((-0.12, 0.2, 0), (0.0, 0.1, 0), 0.034, 0.03, "bonec"); m.capsule((0, 0.1, 0), (0.1, 0.2, 0), 0.03, 0.028, "bonec"); m.cyl((0, 1.5, 0), (0, 2.1, 0), 0.03, "bonec", r2=0.012)
    return sk([(-0.1, 0.7, 0), (-0.08, 0.92, 0), (-0.06, 1.14, 0), (-0.02, 1.36, 0), (0.08, 1.56, 0)], [(1, 0.26), (2, 0.3), (3, 0.3)], [], lambda m, p: (head(m, p, 0.75, 0.12), [m.capsule(tuple(p + V(0, 0.08, 0.07 * z)), tuple(p + V(-0.04, 0.34, 0.16 * z)), 0.05, 0.012, "bonec") for z in (-1, 1)]), w)
def sk4():  # the two-ended worm, which never agreed
    return sk([(-0.86, 0.95, 0), (-0.8, 0.62, 0), (-0.6, 0.36, 0), (-0.36, 0.3, 0), (-0.14, 0.42, 0), (0.06, 0.54, 0), (0.28, 0.44, 0), (0.46, 0.34, 0), (0.64, 0.5, 0), (0.7, 0.8, 0), (0.66, 1.1, 0)], [(3, 0.2), (4, 0.24), (5, 0.26), (6, 0.24), (7, 0.2)], [], lambda m, p: head(m, p, 0.9, 0.24), lambda m, P: head(m, P[0], 0.9, 0.24), 0.055)
def sk5():  # the sitting hen, four metres tall when it got up
    def f(m, P):
        for q in range(4): m.capsule(tuple(P[0]), (-0.95 + q * 0.05, 1.0 + q * 0.2, -0.24 + q * 0.16), 0.03, 0.014, "bonec")
        m.ellipsoid((-0.1, 0.2, 0), (0.2, 0.26, 0.2), "bonec")
    return sk([(-0.62, 0.86, 0), (-0.36, 0.9, 0), (-0.08, 0.98, 0), (0.18, 1.12, 0), (0.28, 1.4, 0), (0.3, 1.7, 0)], [(1, 0.4), (2, 0.5), (3, 0.42)], [(2, 0.24, -1), (2, 0.2, 1)], lambda m, p: (m.ellipsoid(tuple(p + V(0.04, 0.05, 0)), (0.14, 0.13, 0.11), "bonec"), m.capsule(tuple(p + V(0.12, 0.03, 0)), tuple(p + V(0.38, -0.04, 0)), 0.06, 0.012, "btn2"), [m.sphere(tuple(p + V(0.1, 0.08, 0.09 * z)), 0.045, "crackc") for z in (-1, 1)], [m.capsule(tuple(p + V(-0.08 + 0.07 * q, 0.14, 0)), tuple(p + V(-0.1 + 0.08 * q, 0.3, 0)), 0.03, 0.02, "bonec") for q in range(3)]), f)
def sk6():  # the wheel
    def w(m, P):
        for q in range(16): t = q * TAU / 16; u = (q + 1) * TAU / 16; a, b = V(0.72 * math.cos(t), 0.86 + 0.72 * math.sin(t), 0), V(0.72 * math.cos(u), 0.86 + 0.72 * math.sin(u), 0); m.capsule(tuple(a), tuple(b), 0.05, 0.05, "bonec"); m.sphere(tuple(a), 0.075, "bonec"); m.capsule(tuple(a), tuple(V(0.3 * math.cos(t), 0.86 + 0.3 * math.sin(t), 0)), 0.026, 0.016, "bonec")
        for q in range(8): t = q * TAU / 8 + 0.2; m.capsule((0.76 * math.cos(t), 0.86 + 0.76 * math.sin(t), 0), (0.92 * math.cos(t + 0.1), max(0.06, 0.86 + 0.9 * math.sin(t + 0.1)), 0.05), 0.034, 0.024, "bonec")
    return sk([(0.2, 0.84, 0), (0.24, 0.86, 0)], [], [], lambda m, p: head(m, V(0.02, 0.9, 0.0), 1.0, 0.14), w)
def sk7():  # the lady with the long arms, or whatever it was: a cupboard ape
    def d(m, P):
        for z in (-1, 1): m.box((0.12, 0.98, 0.33 * z), (0.03, 0.34, 0.18), "bonec", R=rot(yaw=0.7 * z), r=0.02); m.sphere((0.2, 0.98, 0.24 * z), 0.035, "gold"); m.capsule((-0.05, 1.3, 0.18 * z), (0.2, 0.8, 0.62 * z), 0.045, 0.034, "bonec"); m.capsule((0.2, 0.8, 0.62 * z), (0.46, 0.1, 0.5 * z), 0.034, 0.03, "bonec"); m.ellipsoid((0.5, 0.06, 0.5 * z), (0.1, 0.05, 0.08), "bonec")
        for y in (0.78, 1.0, 1.2): m.box((-0.02, y, 0), (0.13, 0.02, 0.22), "bonec", r=0.01)
    return sk([(-0.16, 0.56, 0), (-0.16, 0.8, 0), (-0.14, 1.04, 0), (-0.1, 1.28, 0), (0.0, 1.5, 0)], [], [(0, 0.1, -1), (0, 0.06, 1)], lambda m, p: head(m, p, 0.95, 0.12), d)
def sk8():  # the harp fish
    def h(m, P):
        for q in range(9): x = -0.5 + q * 0.11; m.capsule((x, 1.0 + 0.4 * math.sin(q / 8 * 3.0), 0), (x, 0.62 - 0.16 * math.sin(q / 8 * 3.1), 0), 0.018, 0.018, "gold")
        for y in (0.42, -0.1): m.capsule((-0.7, 0.96, 0), (-1.02, 0.96 + y, 0), 0.05, 0.02, "bonec")
        m.capsule((-0.55, 0.62, 0), (0.45, 0.62, 0), 0.04, 0.05, "bonec"); m.cyl((0, 0.03, 0), (0, 0.5, 0), 0.04, "wood")
    return sk([(-0.7, 0.96, 0), (-0.48, 1.12, 0), (-0.24, 1.32, 0), (0.0, 1.4, 0), (0.24, 1.32, 0), (0.44, 1.1, 0), (0.54, 0.92, 0)], [], [], lambda m, p: head(m, p, 1.05, 0.26), h)
def sk9():  # it is only a dog. It is a very good one
    return sk([(-0.62, 1.06, 0), (-0.5, 0.86, 0), (-0.36, 0.68, 0), (-0.12, 0.7, 0), (0.12, 0.7, 0), (0.28, 0.82, 0), (0.42, 1.0, 0)], [(3, 0.26), (4, 0.3)], [(2, -0.1, -1), (2, 0.0, 1), (4, 0.1, -1), (4, 0.02, 1)], lambda m, p: (head(m, p, 1.0, 0.24), [m.capsule(tuple(p + V(0, 0.1, 0.09 * z)), tuple(p + V(-0.05, 0.28, 0.14 * z)), 0.05, 0.02, "bonec") for z in (-1, 1)]), lambda m, P: m.torus((0.32, 0.84, 0), 0.12, 0.03, "btn1", axis=(0.6, 0.8, 0)))


# ---- what people left behind. Small enough for a pocket
def C_(*f):
    def g():
        m = KModel(); [q(m) for q in f]; return m
    return g


def bx(c, h_, mat, **k): return lambda m: m.box(c, h_, mat, **k)
def cy(a, b, r, mat, r2=None): return lambda m: m.cyl(a, b, r, mat, r2=r2)
def cp(a, b, r, mat, r2=None): return lambda m: m.capsule(a, b, r, r2 or r, mat)
def el(c, r, mat): return lambda m: m.ellipsoid(c, r, mat)
def to(c, R, r, mat, ax=(0, 1, 0)): return lambda m: m.torus(c, R, r, mat, axis=ax)
FC = (0.7071, 0, 0.7071)


def fl(s, y, d=0.0): return at(s, y, d)                                 # facing whoever is looking
def note(mat="bonec", lines=4, col="crackc"): return [bx((0, 0.42, 0), (0.03, 0.38, 0.3), mat, R=rot(yaw=-math.pi / 4), r=0.01)] + [cp(fl(-0.2, 0.62 - q * 0.13, 0.05), fl(0.2 - 0.12 * (q == lines - 1), 0.62 - q * 0.13, 0.05), 0.014, col) for q in range(lines)]
def glass(r=0.13):
    return [to(fl(-0.19, 0.4), r, 0.035, "crackc", FC), to(fl(0.19, 0.4), r, 0.035, "crackc", FC), cp(fl(-0.06, 0.42), fl(0.06, 0.42), 0.025, "crackc")] + [lambda m, q=q: disc(m, 0.19 * q, 0.4, r * 0.8, "velvetd") for q in (-1, 1)]


I_ = {
    "key": C_(to(fl(-0.2, 0.6), 0.14, 0.05, "gold", FC), cp(fl(-0.1, 0.5), fl(0.26, 0.14), 0.045, "gold"), cp(fl(0.2, 0.2), fl(0.32, 0.3), 0.036, "gold"), cp(fl(0.1, 0.3), fl(0.2, 0.4), 0.036, "gold")),
    "jam": C_(cy((0, 0, 0), (0, 0.42, 0), 0.25, "btn1"), cy((0, 0.42, 0), (0, 0.54, 0), 0.27, "tentc"), to((0, 0.43, 0), 0.26, 0.024, "ropec"), bx((0.19, 0.22, 0.19), (0.02, 0.12, 0.14), "bonec", R=rot(yaw=-math.pi / 4))),
    "list": C_(*note()), "mouse": C_(*[cp(fl(q, 0.02), fl(q * 0.8, 0.84), 0.034, "wood") for q in (-0.15, 0.15)], *[cp(fl(-0.14, 0.12 + q * 0.13), fl(0.14, 0.12 + q * 0.13), 0.026, "wood") for q in range(6)]),
    "buoy": C_(cy((0, 0.18, 0), (0, 0.58, 0), 0.3, "gold", 0.13), el((0, 0.58, 0), (0.13, 0.1, 0.13), "gold"), to((0, 0.2, 0), 0.29, 0.035, "gold"), el((0, 0.12, 0), (0.07, 0.07, 0.07), "crackc"), to((0, 0.72, 0), 0.07, 0.024, "ropec", FC)),
    "sock": C_(cp(fl(-0.06, 0.74), fl(-0.06, 0.3), 0.13, "btn3"), cp(fl(-0.06, 0.26), fl(0.2, 0.16), 0.12, "btn3"), cp(fl(-0.14, 0.76), fl(0.02, 0.76), 0.075, "bonec"), el((0.2, 0.02, 0.0), (0.26, 0.02, 0.2), "dropc")), "chart": C_(*note("tentc", 3, "btn3"), cp(fl(0.08, 0.2, 0.06), fl(0.2, 0.32, 0.06), 0.02, "btn1"), cp(fl(0.08, 0.32, 0.06), fl(0.2, 0.2, 0.06), 0.02, "btn1")), "duckpin": C_(cy((0, 0, 0), (0, 0.52, 0), 0.2, "ropec", 0.27), cy((0, 0.52, 0), (0, 0.6, 0), 0.32, "tentc")),
    "knob": C_(cp((0, 0.3, 0), (0.2, 0.3, 0.2), 0.08, "gold"), el((0.24, 0.32, 0.24), (0.2, 0.2, 0.2), "gold"), cy((-0.04, 0.3, -0.04), (0.02, 0.3, 0.02), 0.25, "wood")), "mat": C_(bx((0, 0.04, 0), (0.32, 0.04, 0.46), "ropec", r=0.02), *[cp((0.1 - 0.17 * i, 0.09, -0.3), (0.1 - 0.17 * i, 0.09, 0.3 - 0.2 * i), 0.022, "crackc") for i in range(2)]), "bell3": C_(cy((0, 0, 0), (0, 0.08, 0), 0.32, "wood"), el((0, 0.12, 0), (0.27, 0.22, 0.27), "gold"), cy((0, 0.3, 0), (0, 0.42, 0), 0.05, "btn1")), "hinge": C_(lambda m: disc(m, -0.05, 0.4, 0.24, "dstone", ry=0.32), cp(fl(0.2, 0.1), fl(0.2, 0.7), 0.05, "gold"), *[lambda m, y=y: m.sphere(at(-0.1, y, 0.1), 0.04, "crackc") for y in (0.24, 0.42, 0.58)]),
    "mitt": C_(el(fl(0, 0.34), (0.2, 0.27, 0.2), "btn1"), cp(fl(0.12, 0.28), fl(0.28, 0.44), 0.07, "btn1"), cp(fl(-0.14, 0.1), fl(0.14, 0.1), 0.08, "bonec"), cp(fl(0, 0.06), fl(-0.34, 0.02), 0.02, "ropec"), cp(fl(-0.34, 0.02), fl(-0.3, 0.8), 0.02, "ropec")), "letter": C_(bx((0, 0.32, 0), (0.03, 0.24, 0.36), "bonec", R=rot(yaw=-math.pi / 4), r=0.01), cp(fl(-0.32, 0.52, 0.05), fl(0, 0.28, 0.05), 0.016, "crackc"), cp(fl(0.32, 0.52, 0.05), fl(0, 0.28, 0.05), 0.016, "crackc"), lambda m: m.sphere(at(0, 0.28, 0.07), 0.06, "btn1")), "skate": C_(bx((0, 0.3, 0), (0.18, 0.14, 0.24), "wood", r=0.05), to((0, 0.46, 0), 0.19, 0.04, "crackc"), cp((0, 0.05, -0.36), (0, 0.05, 0.4), 0.035, "dstone"), cp((0, 0.05, -0.2), (0, 0.2, -0.2), 0.03, "dstone"), cp((0, 0.05, 0.2), (0, 0.2, 0.2), 0.03, "dstone")), "snowman": C_(cp(fl(-0.26, 0.14), fl(0.3, 0.42), 0.12, "sunp", 0.02), *[cp(fl(-0.26, 0.14), fl(-0.42, 0.14 + q), 0.034, "leafp", 0.015) for q in (-0.06, 0.08, 0.2)]),
    "jar": C_(cy((0, 0, 0), (0, 0.5, 0), 0.23, "fung"), cy((0, 0.5, 0), (0, 0.6, 0), 0.18, "wood"), lambda m: m.sphere((0.16, 0.26, 0.16), 0.11, "bulb")), "shade": C_(*glass()), "seed": C_(bx((0, 0.36, 0), (0.05, 0.34, 0.26), "tentc", R=rot(yaw=-math.pi / 4), r=0.02), lambda m: disc(m, 0, 0.46, 0.14, "leafp", 0.08), cp(fl(0, 0.16, 0.08), fl(0, 0.34, 0.08), 0.03, "wood")), "moth": C_(cp(fl(0, 0.2), fl(0, 0.56), 0.06, "wood"), *[lambda m, z=z: disc(m, 0.2 * z, 0.46, 0.17, "tentc") for z in (-1, 1)], *[lambda m, z=z: disc(m, 0.15 * z, 0.22, 0.11, "ropec") for z in (-1, 1)], *[lambda m, z=z: m.sphere(at(0.2 * z, 0.48, 0.1), 0.05, "btn1") for z in (-1, 1)]),
    "slip": C_(*[lambda m, z=z: (m.ellipsoid((0.06, 0.09, z), (0.22, 0.09, 0.1), "velvet"), m.ellipsoid((-0.08, 0.13, z), (0.1, 0.05, 0.08), "bonec")) for z in (-0.28, 0, 0.28)]), "hammer": C_(cp(fl(0.22, 0.06), fl(-0.08, 0.56), 0.045, "wood"), cp(fl(-0.28, 0.46), fl(0.1, 0.7), 0.13, "btn3")), "shh": C_(bx((0, 0.12, 0), (0.26, 0.12, 0.26), "wood", r=0.02), *[el((x, 0.27, z), (0.13, 0.09, 0.13), "canvb") for x in (-0.11, 0.11) for z in (-0.11, 0.11)], bx((-0.26, 0.44, 0), (0.03, 0.22, 0.26), "wood", r=0.01)), "cough": C_(cy((0, 0, 0), (0, 0.46, 0), 0.2, "dropc"), cy((0, 0.46, 0), (0, 0.58, 0), 0.09, "ropec"), el((0.1, 0.2, 0.1), (0.13, 0.1, 0.13), "btn2")),
    "spoon1": C_(cp(fl(0.26, 0.08), fl(-0.12, 0.56), 0.036, "wood"), el(fl(-0.2, 0.66), (0.13, 0.13, 0.13), "wood")), "nail": C_(cp(fl(0, 0.04), fl(0, 0.62), 0.03, "dstone", 0.05), cy((0, 0.62, 0), (0, 0.68, 0), 0.15, "dstone")), "cup1": C_(*[lambda m, z=z, c=c: (m.cyl((0, 0, z), (0, 0.32, z), 0.15, c, r2=0.19), m.cyl((0, 0.31, z), (0, 0.33, z), 0.15, "crackc"), m.torus((0.13, 0.17, z + 0.17), 0.08, 0.025, c, axis=FC)) for z, c in ((-0.24, "bonec"), (0.24, "so7"))]), "stone1": C_(el((0, 0.38, 0), (0.24, 0.4, 0.24), "dstone"), cp(fl(-0.18, 0.62, 0.22), fl(0.18, 0.62, 0.22), 0.026, "bonec"), cp(fl(-0.16, 0.24, 0.23), fl(0.08, 0.24, 0.23), 0.026, "bonec")),
    "tick": C_(bx((0, 0.3, 0), (0.02, 0.2, 0.36), "sunp", R=rot(yaw=-math.pi / 4), r=0.01), *[cp(fl(-0.18, 0.4 - q * 0.12, 0.04), fl(0.2, 0.4 - q * 0.12, 0.04), 0.018, "btn1") for q in range(2)]), "paint": C_(cy((0, 0, 0), (0, 0.42, 0), 0.26, "dstone"), cy((0, 0.42, 0), (0, 0.45, 0), 0.23, "gasc"), cp((0.2, 0.42, 0.14), (0.22, 0.12, 0.17), 0.05, "gasc"), to((0, 0.46, 0), 0.26, 0.02, "dstone", FC)), "photo": C_(bx((0, 0.36, 0), (0.03, 0.3, 0.36), "bonec", R=rot(yaw=-math.pi / 4), r=0.01), bx(fl(0, 0.4, 0.04), (0.012, 0.2, 0.29), "skyp", R=rot(yaw=-math.pi / 4), r=0.005), *[cp(fl(-0.2 + q * 0.13, 0.24, 0.07), fl(-0.2 + q * 0.13, 0.34 + 0.04 * (q % 2), 0.07), 0.04, ("btn1", "leafp", "btn2", "velvet")[q]) for q in range(4)]), "plaque": C_(bx((0, 0.3, 0), (0.035, 0.22, 0.42), "gold", R=rot(yaw=-math.pi / 4), r=0.015), *[cp(fl(-0.26, 0.38 - q * 0.13, 0.06), fl(0.26 - 0.1 * q, 0.38 - q * 0.13, 0.06), 0.022, "crackc") for q in range(2)]),
}


SZ = (76, 84, 22)
B2 = {**{f"dg_e{i + 1}{'abc'[k]}": (L_(block, f"so{i + 1}", i * 7 + k, k), *SZ) for i in range(7) if i != 4 for k in range(3)}, "dg_e5a": (ice, *SZ), "dg_e5b": (L_(ice, 1), *SZ), "dg_e5c": (L_(ice, 2), *SZ),
      **{f"dg_o{i + 1}": (L_(block, f"so{i + 1}", i, 3), *SZ) for i in range(7)}, **{f"dg_h{i + 1}": (L_(block, f"so{i + 1}", i, 4), *SZ) for i in range(7)},
      "dg_b1": (bricks, *SZ), "dg_b2": (L_(bricks, 1), *SZ), "dg_b3": (L_(bricks, 2, "bonec"), *SZ), "dg_s1": (stone, *SZ), "dg_s2": (L_(stone, 1), *SZ), "dg_c1": (L_(cracks, 0), *SZ), "dg_c2": (L_(cracks, 1), *SZ), "dg_c3": (L_(cracks, 2), *SZ),
      "dg_rope": (shaft, 110, 170, 36), "dg_stair": (stair, 100, 90, 36), "dg_bone": (bone_, 60, 50, 22), "dg_bone2": (L_(bone_, 1), 60, 50, 22), "dg_heap": (heap, 56, 44, 20), "dg_oil": (oilcan, 50, 60, 20), "dg_find": (bundle, 56, 60, 20), "dg_tent": (tent, 150, 150, 56), "dg_winch": (shaft_low, 130, 130, 44), "dg_shelf": (shelf, 110, 120, 40), "dg_shelf2": (L_(shelf, 4), 110, 120, 40),
      "dg_fung": (funglamp, 70, 70, 24), "dg_door": (door_, 80, 120, 28), "dg_door2": (L_(door_, "btn1"), 80, 120, 28), "dg_door3": (L_(door_, "btn2"), 80, 120, 28), "dg_house": (house_, 120, 146, 42), "dg_house2": (L_(house_, "btn3", "bonec"), 120, 146, 42), "dg_house3": (L_(house_, "so6", "oldb"), 120, 146, 42), "dg_chair": (chair, 54, 84, 20), "dg_shoe": (shoe, 56, 74, 22), "dg_shoe0": (L_(shoe, False), 44, 40, 18), "dg_hole": (hole, 110, 60, 32),
      **{f"dg_sk{i + 1}": (f, 150, 170, 34) for i, f in enumerate((sk1, sk2, sk3, sk4, sk5, sk6, sk7, sk8, sk9))}, **{f"dg_i_{k}": (f, 66, 72, 20) for k, f in I_.items()}}
F2 = {**{f"f_dgw{n}": (L_(drops, n), 40, 26, 13) for n in (1, 2, 3)}, **{f"f_dgg{n}": (L_(drops, n, True), 46, 26, 13) for n in (1, 2, 3)}, "f_dgp": (flood, 72, 40, 20)}
base.P.update(B2); base.P.update(F2); base.FLATS.update(F2)

if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["sheet"]:
        from PIL import Image
        L = a[2:] or [*B2, *F2]; I = Image.new("RGB", (12 * 150, 172 * -(-len(L) // 12)), (120, 96, 72))
        for i, n in enumerate(L):
            im = base.job(n)[1]; I.paste(im, (i % 12 * 150 + 75 - im.width // 2, i // 12 * 172 + 170 - im.height), im.convert("RGBA"))
        I.save(a[1])
    else: base.main(a)
