"""The Long Watch: what one can put on a plinth to keep a lamp lit. Registers into props.P after carriage.py. `python watch.py sheet [names]` writes a contact sheet.
Five things, three sizes of each. Everything has been washed ashore at some time, and it looks like it."""
import sys

import carriage
from village import *

base = carriage.base
G = "gold"


def stand(m, l=0, top="wood"):
    """The round stone that all of them stand on. It grows a brass band for every improvement."""
    m.cyl((0, 0, 0), (0, 0.2, 0), 0.62, "stone", r2=0.56)
    m.cyl((0, 0.18, 0), (0, 0.27, 0), 0.5, top)
    for q in range(l):
        m.torus((0, 0.08 + 0.09 * q, 0), 0.62 - 0.03 * q, 0.03, G)
    return m


def plinth():
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.2, 0), 0.62, "stone", r2=0.56)
    m.cyl((0, 0.19, 0), (0, 0.23, 0), 0.42, "dark")
    m.torus((0, 0.22, 0), 0.42, 0.03, "metal")
    for a in (0.4, 2.5, 4.6):
        m.sphere((0.5 * math.cos(a), 0.22, 0.5 * math.sin(a)), 0.04, "metal")
    return m


def harp(l=0):
    """A harpoon gun off a whaler. It has never hit a whale, and it is proud of that."""
    m = stand(KModel(), l)
    m.cyl((0, 0.25, 0), (0, 0.72, 0), 0.13, "metal", r2=0.09)
    m.sphere((0, 0.78, 0), 0.15, "metal")
    for z in ([0], [-0.12, 0.12], [-0.17, 0, 0.17])[l]:
        m.capsule((-0.42, 0.84, z), (0.34, 1.02, z), 0.07 + 0.01 * l, None, "metal" if l < 2 else "marble")
        m.capsule((0.3, 1.01, z), (0.72, 1.11, z), 0.026, None, "wood_l")
        m.cyl((0.7, 1.105, z), (0.9, 1.153, z), 0.075, "cyan" if l == 2 else "metal", r2=0.005)
        m.torus((0.3, 1.01, z), 0.085, 0.022, G)
    m.box((-0.36, 0.72, 0), (0.05, 0.13, 0.06), "wood", r=0.02)
    m.torus((-0.05, 0.55, 0.2), 0.12, 0.045, "wall")
    if l:
        m.box((-0.05, 0.98 + 0.03 * l, 0), (0.14, 0.03, 0.26), "roof2", r=0.01)
    if l == 2:
        m.capsule((-0.35, 0.9, 0), (-0.35, 1.5, 0), 0.02, None, "wood")
        m.box((-0.21, 1.4, 0), (0.15, 0.1, 0.012), "rose", r=0.01)
    return m


def kettle(l=0):
    """The ship's soup kettle. Throws what is in it. Nobody has asked what is in it."""
    m = stand(KModel(), l, "dark")
    s = 1 + 0.13 * l
    for a in (0.5, 2.6, 4.7):
        m.capsule((0.36 * math.cos(a), 0.25, 0.36 * math.sin(a)), (0.2 * math.cos(a), 0.55, 0.2 * math.sin(a)), 0.045, None, "metal")
    for a in range(5):
        m.cyl((0.12 * math.cos(a * 1.3), 0.26, 0.12 * math.sin(a * 1.3)), (0.05 * math.cos(a * 1.3), 0.5, 0.05 * math.sin(a * 1.3)), 0.07, "amber", r2=0.01)
    m.ellipsoid((0, 0.72, 0), (0.4 * s, 0.32 * s, 0.4 * s), "dark" if l < 2 else "copper")
    m.torus((0, 0.72 + 0.23 * s, 0), 0.31 * s, 0.05, "metal" if l < 1 else G)
    m.cyl((0, 0.72 + 0.17 * s, 0), (0, 0.72 + 0.25 * s, 0), 0.29 * s, "amber")
    for a in range(3 + l * 2):
        m.sphere((0.17 * math.cos(a * 2.1), 0.72 + 0.28 * s, 0.17 * math.sin(a * 2.1)), 0.05 + 0.015 * (a % 2), "amber")
    m.torus((0.4 * s, 0.78, 0), 0.08, 0.025, "metal")
    m.capsule((-0.1, 0.8, 0.05), (-0.38, 1.35, 0.2), 0.03, None, "wood")
    return m


def horn(l=0):
    """A fog horn. It does not hurt anybody. They just all remember something that they had to do elsewhere."""
    m = stand(KModel(), l)
    m.cyl((0, 0.25, 0), (0, 0.62, 0), 0.26, "metal")
    m.torus((0, 0.45, 0), 0.26, 0.03, G)
    m.capsule((-0.1, 0.62, 0), (-0.1, 0.95, 0), 0.07, None, "copper")
    s = 1 + 0.16 * l
    for q in ([0], [0.42, -0.42], [0.62, 0, -0.62])[l]:
        d = V(math.cos(q), 0.18, math.sin(q))
        a = V(-0.1, 0.98, 0)
        m.capsule(tuple(a), tuple(a + d * 0.3), 0.06, None, "copper")
        m.cyl(tuple(a + d * 0.26), tuple(a + d * 0.62 * s), 0.07, "copper", r2=0.25 * s)
        m.cyl(tuple(a + d * (0.62 * s - 0.03)), tuple(a + d * (0.62 * s + 0.005)), 0.19 * s, "dark")
        m.sphere(tuple(a + d * (0.62 * s - 0.05)), 0.07, "cyan")
    return m


def jar(l=0):
    """Weather, pickled. Keep the lid on."""
    m = stand(KModel(), l, "copper")
    s = 1 + 0.12 * l
    m.cyl((0, 0.27, 0), (0, 0.27 + 0.72 * s, 0), 0.27 * s, "cyan", r2=0.25 * s)
    for q in range(4):
        a = q * TAU / 4 + 0.4
        m.capsule((0.3 * s * math.cos(a), 0.25, 0.3 * s * math.sin(a)), (0.28 * s * math.cos(a), 0.27 + 0.74 * s, 0.28 * s * math.sin(a)), 0.028, None, G if l else "metal")
    y = 0.27 + 0.74 * s
    m.cyl((0, y, 0), (0, y + 0.08, 0), 0.31 * s, "copper")
    m.torus((0, 0.27 + 0.36 * s, 0), 0.285 * s, 0.03, G if l else "metal")
    m.capsule((0, y, 0), (0, y + 0.3 + 0.08 * l, 0), 0.035, None, "metal")
    m.sphere((0, y + 0.36 + 0.08 * l, 0), 0.1 + 0.02 * l, "cyan" if l < 2 else "violet")
    for q in range(l * 3):
        a = q * TAU / max(1, l * 3)
        m.capsule((0, y + 0.1, 0), (0.24 * math.cos(a), y + 0.26, 0.24 * math.sin(a)), 0.018, None, "metal")
        m.sphere((0.25 * math.cos(a), y + 0.28, 0.25 * math.sin(a)), 0.045, "cyan")
    return m


def gram(l=0):
    """The keeper's gramophone. Everything nearby works faster when it knows the tune."""
    m = stand(KModel(), l)
    m.box((0, 0.46, 0), (0.33, 0.19, 0.3), "wood" if l < 2 else "marble", r=0.03)
    m.box((0, 0.65, 0), (0.36, 0.02, 0.33), "wood_l" if l < 2 else G, r=0.01)
    m.cyl((0, 0.67, 0), (0, 0.7, 0), 0.25, "dark")
    m.cyl((0, 0.69, 0), (0, 0.715, 0), 0.08, "rose")
    s = 1 + 0.17 * l
    a, b = V(-0.24, 0.7, -0.12), V(-0.18, 1.02, -0.1)
    m.capsule(tuple(a), tuple(b), 0.04, None, G)
    d = V(0.62, 0.42, 0.36)
    m.cyl(tuple(b), tuple(b + d * 0.52 * s), 0.05, G, r2=0.2 * s)
    m.cyl(tuple(b + d * 0.5 * s), tuple(b + d * 0.8 * s), 0.19 * s, G if l < 2 else "rose", r2=0.4 * s)
    m.cyl(tuple(b + d * 0.79 * s), tuple(b + d * 0.81 * s), 0.31 * s, "amber")
    m.capsule((0.33, 0.48, 0.05), (0.5, 0.48, 0.05), 0.02, None, "metal")
    m.capsule((0.5, 0.48, 0.05), (0.5, 0.36, 0.05), 0.02, None, "metal")
    for q in range(l):
        m.sphere((-0.18 + 0.36 * q, 0.46, 0.31), 0.05, "amber")
    return m


def bell():
    """Rung when one is ready. Or when one is brave."""
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.12, 0), 0.42, "stone")
    for z in (-0.32, 0.32):
        m.capsule((0, 0.1, z), (0, 1.25, z), 0.055, None, "wood")
    m.capsule((0, 1.27, -0.42), (0, 1.27, 0.42), 0.06, None, "wood_l")
    m.cyl((0, 0.72, 0), (0, 0.86, 0), 0.28, G, r2=0.21)
    m.cyl((0, 0.84, 0), (0, 1.12, 0), 0.21, G, r2=0.13)
    m.sphere((0, 1.12, 0), 0.13, G)
    m.sphere((0, 0.7, 0), 0.07, "dark")
    m.capsule((0, 0.7, 0), (0.08, 0.36, 0.05), 0.018, None, "wall")
    m.sphere((0.08, 0.35, 0.05), 0.045, "rose")
    return m


WATCH = {"vg_plinth": (plinth, 90, 70, 34), "vg_bell": (bell, 80, 110, 28)}
for _n, _f, _h in (("harp", harp, 118), ("kettle", kettle, 110), ("horn", horn, 116), ("jar", jar, 128), ("gram", gram, 128)):
    for _l in range(3):
        WATCH[f"vg_{_n}{_l}"] = (L(_f, _l), 110, _h, 36)
base.P.update(WATCH)

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main(a[1:] or [*WATCH] if a[:1] == ["sheet"] else a)
