"""The Museum of Nearly Everything: six kinds of furniture that one can pass for, four and twenty things that ought to be given back, and the walls between them. Registers into props.P after nightprops.py."""
import sys

from nightprops import *
from nightprops import base, KModel, math, np
rot = base.rot


# ---- furniture. A person has to fit inside each of them
def chair():
    m = KModel()
    m.box((0, 0.3, 0), (0.31, 0.09, 0.31), "roof2", r=0.06); m.box((0, 0.2, 0), (0.33, 0.05, 0.33), "gold", r=0.02)
    for x in (-0.27, 0.27):
        for z in (-0.27, 0.27):
            m.capsule((x, 0, z), (x, 0.2, z), 0.045, 0.06, "wood")
    m.box((-0.28, 0.75, 0), (0.06, 0.4, 0.3), "gold", r=0.05); m.box((-0.22, 0.75, 0), (0.04, 0.32, 0.23), "roof2", r=0.05)
    m.sphere((-0.28, 1.2, 0), 0.075, "gold")
    for z in (-0.3, 0.3):
        m.sphere((-0.28, 1.15, z), 0.055, "gold"); m.capsule((-0.24, 0.6, z), (0.2, 0.56, z), 0.045, None, "gold"); m.capsule((0.2, 0.56, z), (0.2, 0.3, z), 0.035, None, "gold")
    return m


def palm():
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.42, 0), 0.25, "brass", r2=0.33); m.torus((0, 0.42, 0), 0.33, 0.045, "brass"); m.torus((0, 0.2, 0), 0.29, 0.025, "roof2"); m.cyl((0, 0.38, 0), (0, 0.42, 0), 0.3, "bark")
    for i in range(12):
        a, up, p = i * 2.4, 0.5 + 0.7 * (i / 12), (0, 0.42, 0)
        for q in range(1, 6):
            t = q / 5; r = 0.62 * t * (1.2 - up * 0.55); w = (math.cos(a) * r, 0.42 + 1.15 * up * math.sin(min(2.1, t * 2.2)), math.sin(a) * r)
            m.capsule(p, w, 0.07 * (1.2 - t) + 0.02, 0.07 * (1.0 - t) + 0.015, "leaf" if i % 3 else "leaf2", k=0.01); p = w
    return m


def vase():
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.1, 0), 0.18, "cyan", r2=0.15); m.ellipsoid((0, 0.5, 0), (0.33, 0.42, 0.33), "snow"); m.cyl((0, 0.85, 0), (0, 1.12, 0), 0.13, "snow", r2=0.21); m.torus((0, 1.12, 0), 0.2, 0.04, "cyan"); m.cyl((0, 1.08, 0), (0, 1.125, 0), 0.17, "dark")
    for y, r in ((0.32, 0.315), (0.72, 0.29), (0.9, 0.15)):
        m.torus((0, y, 0), r, 0.03, "cyan")
    for i in range(7):
        a = i * math.tau / 7; m.sphere((0.31 * math.cos(a), 0.52, 0.31 * math.sin(a)), 0.065, "cyan"); m.sphere((0.355 * math.cos(a), 0.52, 0.355 * math.sin(a)), 0.03, "gold")
    return m


def armour():
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.1, 0), 0.36, "wood")
    for z in (-0.13, 0.13):
        m.capsule((0.03, 0.14, z), (0, 0.55, z), 0.09, 0.1, "metal"); m.ellipsoid((0.08, 0.14, z), (0.14, 0.06, 0.08), "metal"); m.sphere((0.07, 0.38, z), 0.07, "gold")
    m.ellipsoid((0, 0.82, 0), (0.2, 0.28, 0.26), "metal"); m.torus((0, 0.6, 0), 0.2, 0.04, "gold"); m.box((0.17, 0.85, 0), (0.03, 0.14, 0.03), "gold", r=0.02)
    for z in (-0.29, 0.29):
        m.sphere((0, 0.99, z), 0.12, "metal"); m.capsule((0, 0.95, z * 1.1), (0.14, 0.7, z * 0.95), 0.06, None, "metal")
    m.ellipsoid((0.01, 1.25, 0), (0.16, 0.19, 0.155), "metal"); m.box((0.12, 1.26, 0), (0.06, 0.018, 0.11), "dark", r=0.01); m.box((0.14, 1.16, 0), (0.05, 0.06, 0.02), "gold", r=0.01)
    m.capsule((-0.06, 1.42, 0), (-0.26, 1.5, 0), 0.055, 0.02, "roof2"); m.capsule((-0.26, 1.5, 0), (-0.32, 1.3, 0), 0.045, 0.015, "roof2"); m.capsule((0.2, 0.1, 0.32), (0.14, 1.5, 0.32), 0.022, None, "wood"); m.ellipsoid((0.135, 1.56, 0.32), (0.05, 0.12, 0.03), "metal")
    return m


def tallclock():
    m = KModel()
    m.box((0, 0.13, 0), (0.24, 0.13, 0.27), "wood", r=0.03); m.box((0, 0.65, 0), (0.17, 0.42, 0.2), "wood", r=0.03); m.box((0.16, 0.64, 0), (0.02, 0.32, 0.12), "dark", r=0.01)
    m.capsule((0.185, 0.92, 0), (0.185, 0.52, 0.04), 0.014, None, "gold"); m.sphere((0.19, 0.5, 0.04), 0.06, "gold"); m.box((0, 1.22, 0), (0.22, 0.2, 0.25), "wood", r=0.04)
    m.cyl((0.2, 1.22, 0), (0.235, 1.22, 0), 0.17, "gold"); m.cyl((0.23, 1.22, 0), (0.245, 1.22, 0), 0.14, "wall"); m.capsule((0.25, 1.22, 0), (0.25, 1.32, 0), 0.014, None, "dark"); m.capsule((0.25, 1.22, 0), (0.25, 1.2, -0.08), 0.014, None, "dark")
    m.box((0, 1.45, 0), (0.24, 0.04, 0.28), "gold", r=0.02); m.sphere((0, 1.54, 0), 0.06, "gold")
    return m


def lamp():
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.07, 0), 0.24, "gold", r2=0.19); m.capsule((0, 0.05, 0), (0, 1.05, 0), 0.04, None, "gold"); m.sphere((0, 0.5, 0), 0.075, "gold"); m.cyl((0, 0.98, 0), (0, 1.4, 0), 0.34, "rose", r2=0.17); m.torus((0, 0.98, 0), 0.34, 0.03, "gold"); m.torus((0, 1.4, 0), 0.17, 0.025, "gold")
    for i in range(12):
        a = i * math.tau / 12; m.capsule((0.33 * math.cos(a), 0.96, 0.33 * math.sin(a)), (0.33 * math.cos(a), 0.88, 0.33 * math.sin(a)), 0.02, None, "amber")
    return m


FURN = dict(chair=(chair, 74, 98, 22), palm=(palm, 92, 122, 22), vase=(vase, 62, 90, 20), armour=(armour, 76, 114, 24), clock=(tallclock, 66, 112, 22), lamp=(lamp, 66, 104, 20))


# ---- what has to go back. Each of them small enough to be carried on the head
def good(k):
    m = KModel()
    if k == "spoon":
        m.ellipsoid((0, 0.16, 0), (0.15, 0.2, 0.05), "gold"); m.capsule((0, 0.32, 0), (0, 0.72, 0), 0.035, 0.05, "gold"); m.sphere((0, 0.76, 0), 0.07, "roof2")
    elif k == "crown":
        m.cyl((0, 0.08, 0), (0, 0.26, 0), 0.24, "gold", r2=0.27); m.cyl((0, 0.24, 0), (0, 0.27, 0), 0.23, "roof2")
        for i in range(6):
            a = i * math.tau / 6; p = (0.26 * math.cos(a), 0.26, 0.26 * math.sin(a)); m.capsule(p, (p[0] * 1.1, 0.42, p[2] * 1.1), 0.055, 0.02, "gold"); m.sphere((p[0] * 1.12, 0.45, p[2] * 1.12), 0.045, "coral" if i % 2 else "cyan")
    elif k == "mask":
        m.ellipsoid((0, 0.38, 0), (0.12, 0.32, 0.24), "wood"); m.box((0.1, 0.45, -0.09), (0.05, 0.025, 0.055), "dark"); m.box((0.1, 0.45, 0.09), (0.05, 0.025, 0.055), "dark"); m.ellipsoid((0.11, 0.2, 0), (0.04, 0.045, 0.1), "dark"); m.capsule((0.12, 0.42, 0), (0.14, 0.3, 0), 0.035, None, "roof2")
        for z in (-1, 0, 1):
            m.capsule((-0.02, 0.62, 0.1 * z), (-0.06, 0.84, 0.2 * z), 0.05, 0.015, "leaf" if z else "coral")
    elif k == "teapot":
        m.ellipsoid((0, 0.24, 0), (0.24, 0.2, 0.24), "rose"); m.cyl((0, 0.4, 0), (0, 0.45, 0), 0.12, "gold"); m.sphere((0, 0.49, 0), 0.045, "gold"); m.capsule((0.18, 0.2, 0.08), (0.36, 0.42, 0.16), 0.055, 0.03, "rose"); m.torus((-0.26, 0.26, -0.08), 0.11, 0.03, "gold", axis=(0.2, 0, 1))
    elif k == "book":
        m.box((0, 0.16, 0), (0.25, 0.09, 0.2), "wall", r=0.02); m.box((0, 0.26, 0), (0.28, 0.025, 0.23), "violet", r=0.01); m.box((0, 0.06, 0), (0.28, 0.025, 0.23), "violet", r=0.01); m.box((-0.26, 0.16, 0), (0.025, 0.12, 0.23), "violet", r=0.01); m.cyl((0, 0.28, 0), (0, 0.3, 0), 0.1, "gold")
    elif k == "egg":
        m.cyl((0, 0, 0), (0, 0.1, 0), 0.15, "gold", r2=0.09); m.ellipsoid((0, 0.38, 0), (0.2, 0.28, 0.2), "cyan"); m.torus((0, 0.38, 0), 0.2, 0.025, "gold"); m.torus((0, 0.5, 0), 0.17, 0.015, "gold")
        for i in range(6):
            a = i * math.tau / 6; m.sphere((0.21 * math.cos(a), 0.38, 0.21 * math.sin(a)), 0.035, "coral")
        m.sphere((0, 0.67, 0), 0.045, "gold")
    elif k == "boot":
        m.capsule((-0.08, 0.1, 0), (-0.08, 0.52, 0), 0.14, 0.17, "wood"); m.ellipsoid((0.1, 0.1, 0), (0.24, 0.1, 0.13), "wood"); m.torus((-0.08, 0.55, 0), 0.17, 0.04, "gold"); m.box((0.06, 0.02, 0), (0.28, 0.025, 0.13), "dark", r=0.01); m.sphere((-0.24, 0.12, 0), 0.05, "gold")
    elif k == "key":
        m.torus((0, 0.62, 0), 0.13, 0.045, "gold", axis=(1, 0, 0.6)); m.capsule((0, 0.48, 0), (0, 0.08, 0), 0.045, None, "gold"); m.box((0.06, 0.12, -0.08), (0.03, 0.045, 0.1), "gold", r=0.01); m.box((0.06, 0.24, -0.06), (0.03, 0.035, 0.08), "gold", r=0.01); m.sphere((0, 0.62, 0), 0.05, "coral")
    elif k == "medal":
        m.cyl((-0.03, 0.26, 0), (0.05, 0.26, 0), 0.22, "gold"); m.cyl((0.04, 0.26, 0), (0.07, 0.26, 0), 0.15, "cyan"); m.box((0, 0.58, -0.07), (0.02, 0.14, 0.06), "roof2"); m.box((0, 0.58, 0.07), (0.02, 0.14, 0.06), "snow"); m.sphere((0.07, 0.26, 0), 0.06, "gold")
    elif k == "cup":
        m.cyl((0, 0, 0), (0, 0.06, 0), 0.17, "gold", r2=0.1); m.capsule((0, 0.05, 0), (0, 0.26, 0), 0.04, None, "gold"); m.cyl((0, 0.26, 0), (0, 0.56, 0), 0.12, "gold", r2=0.23); m.cyl((0, 0.5, 0), (0, 0.555, 0), 0.2, "dark")
        for s in (-1, 1):
            m.torus((0, 0.42, 0.24 * s), 0.1, 0.028, "gold", axis=(1, 0, 0))
        m.sphere((0.17, 0.4, 0), 0.05, "coral")
    elif k == "fish":
        m.box((0, 0.06, 0), (0.28, 0.05, 0.13), "wood", r=0.02); m.capsule((0, 0.1, 0), (0, 0.24, 0), 0.02, None, "gold"); m.ellipsoid((0.02, 0.38, 0), (0.3, 0.17, 0.1), "coral"); m.sphere((0.19, 0.43, 0.07), 0.04, "wall"); m.sphere((0.2, 0.43, 0.1), 0.02, "dark")
        for s in (-1, 1):
            m.capsule((-0.26, 0.38, 0), (-0.42, 0.38 + 0.15 * s, 0), 0.06, 0.03, "coral")
    elif k == "duck":
        m.ellipsoid((0, 0.18, 0), (0.28, 0.17, 0.2), "amber"); m.sphere((0.16, 0.42, 0), 0.14, "amber"); m.ellipsoid((0.31, 0.4, 0), (0.08, 0.035, 0.06), "coral"); m.sphere((0.24, 0.47, 0.08), 0.025, "dark"); m.capsule((-0.24, 0.22, 0), (-0.34, 0.34, 0), 0.07, 0.03, "amber"); m.cyl((0.14, 0.55, 0), (0.14, 0.62, 0), 0.08, "gold", r2=0.1)
    elif k == "bell":
        m.cyl((0, 0.08, 0), (0, 0.4, 0), 0.29, "gold", r2=0.15); m.ellipsoid((0, 0.4, 0), (0.15, 0.12, 0.15), "gold"); m.torus((0, 0.1, 0), 0.29, 0.035, "gold"); m.sphere((0, 0.05, 0), 0.075, "dark"); m.torus((0, 0.57, 0), 0.07, 0.025, "wood", axis=(1, 0, 0))
    elif k == "cuckoo":
        m.box((0, 0.3, 0), (0.12, 0.2, 0.2), "wood", r=0.02); m.box((0, 0.56, -0.11), (0.16, 0.03, 0.19), "roof2", R=rot(roll=0.6), r=0.01); m.box((0, 0.56, 0.11), (0.16, 0.03, 0.19), "roof2", R=rot(roll=-0.6), r=0.01); m.cyl((0.11, 0.24, 0), (0.14, 0.24, 0), 0.12, "wall"); m.capsule((0.15, 0.24, 0), (0.15, 0.32, 0), 0.012, None, "dark"); m.sphere((0.2, 0.44, 0), 0.055, "cyan"); m.capsule((0.24, 0.44, 0), (0.3, 0.44, 0), 0.02, 0.008, "amber")
        for z in (-0.09, 0.09):
            m.ellipsoid((0.03, 0.02, z), (0.035, 0.06, 0.035), "bark")
    elif k == "drum":
        m.cyl((0, 0.05, 0), (0, 0.42, 0), 0.28, "roof2"); m.cyl((0, 0.42, 0), (0, 0.44, 0), 0.27, "wall"); m.torus((0, 0.42, 0), 0.28, 0.03, "gold"); m.torus((0, 0.06, 0), 0.28, 0.03, "gold"); m.capsule((-0.1, 0.48, 0.1), (0.24, 0.52, -0.1), 0.024, None, "wood"); m.capsule((-0.1, 0.48, -0.1), (0.24, 0.52, 0.12), 0.024, None, "wood")
    elif k == "horn":
        p = (-0.3, 0.52, 0)
        for i in range(1, 9):
            t = i / 8; w = (-0.3 + 0.55 * t, 0.52 - 0.42 * math.sin(t * 2.2), 0); m.capsule(p, w, 0.03 + 0.11 * (t - 0.125), 0.03 + 0.11 * t, "wall" if i % 3 else "gold"); p = w
        m.torus((0.28, 0.2, 0), 0.15, 0.03, "gold", axis=(1, 0.5, 0))
    elif k == "parrot":
        m.cyl((0, 0, 0), (0, 0.06, 0), 0.17, "wood"); m.capsule((0, 0.05, 0), (0, 0.2, 0), 0.03, None, "gold"); m.ellipsoid((0, 0.38, 0), (0.14, 0.2, 0.13), "brass"); m.sphere((0.05, 0.61, 0), 0.12, "brass"); m.capsule((0.15, 0.62, 0), (0.2, 0.53, 0), 0.05, 0.015, "dark"); m.sphere((0.12, 0.66, 0.08), 0.03, "cyan"); m.capsule((-0.08, 0.28, 0), (-0.2, 0.05, 0), 0.06, 0.03, "coral")
        for z in (-0.12, 0.12):
            m.ellipsoid((-0.03, 0.38, z), (0.1, 0.15, 0.035), "leaf")
    elif k == "bust":
        m.cyl((0, 0, 0), (0, 0.12, 0), 0.17, "marble", r2=0.13); m.ellipsoid((0, 0.24, 0), (0.17, 0.14, 0.26), "marble"); m.cyl((0, 0.3, 0), (0, 0.44, 0), 0.075, "marble"); m.ellipsoid((0.02, 0.58, 0), (0.15, 0.18, 0.13), "marble"); m.capsule((0.15, 0.6, 0), (0.18, 0.53, 0), 0.035, None, "marble"); m.ellipsoid((-0.03, 0.68, 0), (0.16, 0.11, 0.15), "slate"); m.ellipsoid((0.13, 0.46, 0), (0.06, 0.07, 0.08), "slate")
    elif k == "anvil":
        m.box((0, 0.07, 0), (0.2, 0.07, 0.17), "slate", r=0.03); m.box((0, 0.2, 0), (0.1, 0.1, 0.1), "slate", r=0.03); m.box((-0.03, 0.36, 0), (0.24, 0.08, 0.15), "metal", r=0.03); m.capsule((0.2, 0.38, 0), (0.42, 0.42, 0), 0.08, 0.02, "metal")
    elif k == "tooth":
        m.ellipsoid((0, 0.5, 0), (0.24, 0.2, 0.2), "snow"); m.capsule((0.1, 0.45, 0.04), (0.14, 0.04, 0.06), 0.12, 0.03, "snow"); m.capsule((-0.1, 0.45, -0.04), (-0.13, 0.08, -0.06), 0.12, 0.03, "snow"); m.torus((0, 0.36, 0), 0.23, 0.03, "gold")
    elif k == "meteor":
        rg = np.random.default_rng(5); m.sphere((0, 0.28, 0), 0.24, "slate")
        for i in range(9):
            a, b = rg.random() * 6.28, rg.random() * 2 - 0.6; m.sphere((0.17 * math.cos(a), 0.3 + 0.13 * b, 0.17 * math.sin(a)), 0.09 + 0.06 * rg.random(), "slate" if i % 3 else "coral")
    elif k == "lantern":
        m.cyl((0, 0, 0), (0, 0.07, 0), 0.19, "gold"); m.cyl((0, 0.07, 0), (0, 0.42, 0), 0.14, "amber"); m.cyl((0, 0.42, 0), (0, 0.55, 0), 0.2, "gold", r2=0.05); m.torus((0, 0.63, 0), 0.08, 0.02, "gold", axis=(1, 0, 0))
        for i in range(4):
            a = i * math.pi / 2 + 0.78; m.capsule((0.16 * math.cos(a), 0.06, 0.16 * math.sin(a)), (0.16 * math.cos(a), 0.44, 0.16 * math.sin(a)), 0.022, None, "gold")
    elif k == "gem":
        m.cyl((0, 0.04, 0), (0, 0.32, 0), 0.03, "cyan", r2=0.27); m.cyl((0, 0.32, 0), (0, 0.44, 0), 0.27, "cyan", r2=0.16); m.cyl((0, 0.435, 0), (0, 0.45, 0), 0.15, "snow")
    elif k == "star":
        m.cyl((0, 0, 0), (0, 0.05, 0), 0.19, "wood"); m.cyl((0, 0.5, 0), (0, 0.58, 0), 0.15, "wood"); m.torus((0, 0.06, 0), 0.18, 0.02, "cyan"); m.torus((0, 0.48, 0), 0.17, 0.02, "cyan"); m.sphere((0, 0.27, 0), 0.1, "amber")
        for i in range(5):
            a = i * math.tau / 5 + 0.3; m.capsule((0, 0.27, 0), (0.05 * math.cos(a), 0.27 + 0.19 * math.sin(a), 0.19 * math.cos(a)), 0.05, 0.012, "amber")
    return m


GOODS = "spoon crown mask teapot book egg boot key medal cup fish duck bell cuckoo drum horn parrot bust anvil tooth meteor lantern gem star".split()


# ---- the house
def wall(c="slate"):
    """Cut off at the waist, with a dark top, so that one can look over it. Guards cannot."""
    m = KModel(); m.box((0, 0.29, 0), (0.5, 0.29, 0.5), c, r=0.0); m.box((0, 0.6, 0), (0.5, 0.03, 0.5), "dark", r=0.0); m.box((0, 0.06, 0), (0.505, 0.06, 0.505), "gold", r=0.0); return m


def plinth(on=0):
    m = KModel(); m.box((0, 0.05, 0), (0.36, 0.05, 0.36), "gold" if on else "marble", r=0.02); m.box((0, 0.27, 0), (0.27, 0.2, 0.27), "marble", r=0.02); m.box((0, 0.5, 0), (0.33, 0.045, 0.33), "gold" if on else "marble", r=0.02); m.box((0.28, 0.3, 0), (0.015, 0.05, 0.13), "gold", r=0.0)
    return m


def blanket():
    """What the society spreads out by the window: a chequered cloth, a basket, and a candle that nobody else is supposed to see."""
    m = KModel()
    for i in range(-3, 4):
        for j in range(-3, 4):
            m.box((i * 0.27, 0.015, j * 0.27), (0.135, 0.015, 0.135), "wall" if (i + j) % 2 else "coral", r=0.0)
    return m


def creak():
    m = KModel()
    for i in range(3):
        m.box((0, 0.012 + 0.012 * (i == 1), (i - 1) * 0.31), (0.47, 0.012, 0.145), "straw" if i == 1 else "wood", r=0.01)
    for x in (-0.38, 0.38):
        m.sphere((x, 0.04, 0), 0.025, "dark")
    return m


def signp():
    """A chair on a pole. It is looking the other way."""
    m = KModel(); m.capsule((0, 0, 0), (0, 1.0, 0), 0.05, None, "wood"); m.box((0, 1.02, 0), (0.3, 0.03, 0.3), "gold", r=0.02)
    m.box((0.02, 1.22, 0), (0.17, 0.045, 0.17), "roof2", r=0.03); m.box((-0.14, 1.42, 0), (0.035, 0.2, 0.17), "roof2", r=0.03)
    for x in (-0.13, 0.15):
        for z in (-0.13, 0.13):
            m.capsule((x, 1.04, z), (x, 1.2, z), 0.022, None, "wood")
    return m


def sheet():
    """Somebody important, under a dust sheet with a gold cord. One can see where the nose is."""
    m = KModel(); m.cyl((0, 0, 0), (0, 0.3, 0), 0.5, "marble", r2=0.46); m.cyl((0, 0.24, 0), (0, 1.5, 0), 0.5, "wall", r2=0.27); m.sphere((0, 1.52, 0), 0.29, "wall"); m.capsule((0.24, 1.5, 0), (0.4, 1.46, 0), 0.07, 0.05, "wall", k=0.05); m.torus((0, 1.2, 0), 0.345, 0.035, "gold")
    for i in range(11):
        a = i * math.tau / 11; m.capsule((0.5 * math.cos(a), 0.24, 0.5 * math.sin(a)), (0.3 * math.cos(a), 1.3, 0.3 * math.sin(a)), 0.075, 0.03, "wall", k=0.05)
    m.capsule((0.34, 1.18, 0.05), (0.46, 0.85, 0.07), 0.03, 0.03, "gold"); m.sphere((0.47, 0.8, 0.07), 0.06, "gold")
    return m


def pie(left=6):
    """Mrs. Straw has baked it. There is a table under it."""
    m = KModel(); m.cyl((0, 0.42, 0), (0, 0.48, 0), 0.62, "wood"); m.torus((0, 0.45, 0), 0.62, 0.035, "bark")
    for q in range(4):
        a = q * math.pi / 2 + 0.78; m.capsule((0.42 * math.cos(a), 0, 0.42 * math.sin(a)), (0.38 * math.cos(a), 0.44, 0.38 * math.sin(a)), 0.05, None, "bark")
    m.cyl((0, 0.48, 0), (0, 0.51, 0), 0.5, "metal")
    for q in range(6):
        if q >= left:
            continue
        a = q * math.pi / 3 + 0.5
        for r_, w in ((0.13, 0.07), (0.27, 0.12), (0.38, 0.13)):
            m.ellipsoid((r_ * math.cos(a), 0.58, r_ * math.sin(a)), (w, 0.085, w), "coral" if r_ < 0.3 else "straw")
        for d in (-0.35, 0.0, 0.35):
            m.sphere((0.44 * math.cos(a + d), 0.6, 0.44 * math.sin(a + d)), 0.07, "straw")
        m.sphere((0.25 * math.cos(a), 0.68, 0.25 * math.sin(a)), 0.05, "roof2")
    return m


def board():
    """A target that somebody has painted on the lid of a barrel."""
    m = KModel(); m.capsule((0, 0, 0), (0, 0.8, 0), 0.05, None, "wood")
    for r_, c, x in ((0.36, "wall", 0.0), (0.26, "roof2", 0.02), (0.16, "wall", 0.04), (0.08, "roof2", 0.06)):
        m.cyl((0.03 + x, 1.05, 0), (0.07 + x, 1.05, 0), r_, c)
    m.torus((0.05, 1.05, 0), 0.37, 0.035, "gold", axis=(1, 0, 0)); m.capsule((0.12, 1.1, 0.06), (0.5, 1.22, 0.12), 0.018, None, "bark"); m.sphere((0.5, 1.22, 0.12), 0.045, "leaf")
    return m


def snowwall(n):
    """A wall of snowballs that somebody has been proud of. The fewer the hits, the prouder."""
    m = KModel(); r = np.random.default_rng(4 + n); rows = {3: (5, 4, 4, 3), 2: (5, 4, 2), 1: (4, 2)}[n]
    m.ellipsoid((0, 0.04, 0), (0.42, 0.09, 1.02), "snow")
    for j, c in enumerate(rows):
        for i in range(c):
            z = (i - (c - 1) / 2) * 0.38 + r.uniform(-0.03, 0.03)
            m.ellipsoid((r.uniform(-0.04, 0.04), 0.17 + j * 0.27, z), (0.24, 0.18, 0.215), "snow")
    return m


def snowball(r_):
    m = KModel(); m.ellipsoid((0, r_, 0), (r_, r_ * 0.96, r_), "snow"); m.sphere((r_ * 0.5, r_ * 1.4, r_ * 0.3), r_ * 0.45, "snow"); m.sphere((-r_ * 0.4, r_ * 0.7, r_ * 0.6), r_ * 0.5, "snow")
    return m


def streetflag(c):
    """Somebody's best tablecloth on a broom."""
    m = KModel(); m.ellipsoid((0, 0.06, 0), (0.4, 0.14, 0.4), "snow"); m.capsule((0, 0, 0), (0, 2.1, 0), 0.045, None, "wood")
    for i in range(7):
        x = 0.1 + i * 0.13
        m.capsule((x, 1.98 - 0.03 * i, 0.07 * math.sin(i * 1.1)), (x, 1.35 - 0.05 * i, 0.07 * math.sin(i * 1.1 + 0.5)), 0.075, None, c if i % 3 else "snow")
    return m


N = {f"hb_{k}": v for k, v in FURN.items()}
N.update({f"hb_g_{k}": ((lambda k=k: good(k)), 54, 66, 18) for k in GOODS})
N.update({"sb_wall3": ((lambda: snowwall(3)), 130, 110, 50), "sb_wall2": ((lambda: snowwall(2)), 130, 100, 50), "sb_wall1": ((lambda: snowwall(1)), 130, 90, 50), "sb_ball": ((lambda: snowball(0.13)), 40, 40, 16), "sb_big": ((lambda: snowball(0.42)), 90, 90, 40), "sb_roll": ((lambda: snowball(0.8)), 150, 140, 64), "sb_flag0": ((lambda: streetflag("roof2")), 120, 150, 40), "sb_flag1": ((lambda: streetflag("teal")), 120, 150, 40), "yd_pie": (pie, 100, 90, 40), "yd_pie2": ((lambda: pie(3)), 100, 90, 40), "yd_pie0": ((lambda: pie(0)), 100, 90, 40), "yd_board": (board, 80, 100, 26), "hb_sheet": (sheet, 90, 120, 34), "hb_wall": (wall, 74, 96, 38), "hb_wall2": ((lambda: wall("roof2")), 74, 96, 38), "hb_plinth": (plinth, 62, 62, 24), "hb_plinth1": ((lambda: plinth(1)), 62, 62, 24), "h_blanket": (blanket, 130, 72, 36), "h_creak": (creak, 72, 40, 20), "hb_sign": (signp, 64, 104, 18)})
base.P.update(N)
base.FLATS.update({"h_blanket", "h_creak"})

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main(a[1:] or [*N] if a[:1] == ["sheet"] else a)
