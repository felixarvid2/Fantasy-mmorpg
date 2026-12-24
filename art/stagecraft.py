"""Stage props for the scripted tales. Registers into props.P after lantern.py. `python stagecraft.py sheet [names]` writes a contact sheet."""
import sys

import lantern as V5
from lantern import *

base = V5.base


def mirror(flip=0):
    """A tall mirror on a turntable. Unflipped it faces the viewer, flipped it stands edge-on."""
    m = KModel()
    yaw = (np.pi / 4) * (-1 if flip else 1)
    R = rot(yaw=yaw)
    m.cyl((0, 0, 0), (0, 0.1, 0), 0.34, "metal")
    m.torus((0, 0.11, 0), 0.3, 0.035, "brass")
    m.cyl((0, 0.1, 0), (0, 0.3, 0), 0.07, "brass")
    c = V(0, 0.95, 0)
    m.box(c, (0.4, 0.62, 0.05), "brass", R=R, r=0.04)
    m.box(c, (0.33, 0.55, 0.065), "cyan", R=R, r=0.02)
    m.sphere(c + V(0, 0.68, 0), 0.07, "cyan")
    return m


def vault():
    m = KModel()
    m.box((0, 0.7, 0), (0.62, 0.7, 0.5), "metal", r=0.06)
    m.cyl((0, 0.72, 0.46), (0, 0.72, 0.6), 0.47, "dark")
    m.cyl((0, 0.72, 0.5), (0, 0.72, 0.66), 0.4, "metal")
    m.torus((0, 0.72, 0.66), 0.34, 0.035, "brass", axis=(0, 0, 1))
    for q in range(5):
        a = q * 2 * np.pi / 5
        d = V(np.cos(a), np.sin(a), 0)
        m.capsule(V(0, 0.72, 0.72), V(0, 0.72, 0.72) + d * 0.25, 0.028, None, "brass")
        m.sphere(V(0, 0.72, 0.72) + d * 0.27, 0.05, "gold")
    m.sphere((0, 0.72, 0.74), 0.07, "gold")
    m.box((0.5, 1.2, 0.5), (0.06, 0.05, 0.04), "lime")
    return m


def bucket():
    m = KModel()
    for q in range(4):
        m.cyl((0, 0.08 * q, 0), (0, 0.08 * q + 0.09, 0), 0.17 + 0.022 * q, "wood" if q % 2 else "brass")
    m.cyl((0, 0.3, 0), (0, 0.345, 0), 0.215, "cyan")
    m.torus((0, 0.34, 0), 0.235, 0.022, "brass")
    for q in range(9):
        a = np.pi * q / 8
        m.sphere((0.24 * np.cos(a), 0.34 + 0.2 * np.sin(a), 0), 0.022, "metal")
    return m


def bowl():
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.06, 0), 0.14, "rose")
    m.ellipsoid((0, 0.16, 0), (0.32, 0.15, 0.32), "snow")
    m.torus((0, 0.22, 0), 0.3, 0.03, "rose")
    m.cyl((0, 0.2, 0), (0, 0.25, 0), 0.27, "amber")
    g = rng(4)
    for q in range(9):
        a = g.uniform(0, 6.28)
        m.torus((0.1 * np.cos(a), 0.26, 0.1 * np.sin(a)), 0.09, 0.02, "gold")
    m.ellipsoid((0.12, 0.28, 0.08), (0.08, 0.04, 0.08), "snow")
    m.sphere((0.12, 0.31, 0.08), 0.035, "amber")
    m.capsule((-0.1, 0.26, -0.2), (0.2, 0.62, -0.3), 0.014, None, "dark")
    m.capsule((-0.04, 0.26, -0.22), (0.28, 0.6, -0.3), 0.014, None, "dark")
    return m


def lever(kind="rose"):
    m = KModel()
    m.box((0, 0.3, 0), (0.24, 0.3, 0.2), "metal", r=0.04)
    m.box((0, 0.62, 0), (0.28, 0.04, 0.24), "brass", r=0.02)
    m.capsule((0, 0.62, 0), (0.12, 1.12, 0), 0.04, None, "metal")
    m.sphere((0.13, 1.17, 0), 0.12, kind)
    m.box((0, 0.34, 0.2), (0.12, 0.1, 0.03), kind, r=0.02)
    return m


def lectern():
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.08, 0), 0.32, "wood")
    m.cyl((0, 0.08, 0), (0, 0.86, 0), 0.09, "wood", r2=0.06)
    R = rot(pitch=0.5)
    m.box((0, 0.98, 0), (0.42, 0.04, 0.3), "wood", R=R, r=0.02)
    for x in (-0.18, 0.18):
        m.box((x, 1.06, 0.01), (0.17, 0.035, 0.23), "paper", R=R, r=0.02)
        m.box((x, 1.03, 0.01), (0.19, 0.03, 0.25), "rose", R=R, r=0.02)
    m.capsule((0.3, 1.04, -0.1), (0.42, 1.36, -0.16), 0.022, None, "snow")
    return m


def cot():
    m = KModel()
    for x in (-0.62, 0.62):
        for z in (-0.3, 0.3):
            m.cyl((x, 0, z), (x, 0.32, z), 0.04, "wood")
    m.box((0, 0.32, 0), (0.72, 0.05, 0.36), "wood", r=0.02)
    m.box((0, 0.4, 0), (0.68, 0.06, 0.33), "snow", r=0.05)
    m.box((0.16, 0.45, 0), (0.5, 0.05, 0.35), "leaf2", r=0.05)
    m.ellipsoid((-0.48, 0.5, 0), (0.16, 0.08, 0.24), "paper")
    m.box((0.5, 0.505, 0), (0.05, 0.012, 0.16), "rose")
    m.box((0.5, 0.506, 0), (0.13, 0.012, 0.05), "rose")
    return m


def chime(col="rose", tall=1.0):
    """A tuned pipe with a hammer."""
    m = KModel()
    h = 0.75 + 0.6 * tall
    m.cyl((0, 0, 0), (0, 0.1, 0), 0.36, "wood")
    m.torus((0, 0.1, 0), 0.34, 0.03, "brass")
    m.cyl((0, 0.1, 0), (0, h, 0), 0.17, col)
    m.cyl((0, h, 0), (0, h + 0.03, 0), 0.12, "dark")
    m.torus((0, h, 0), 0.17, 0.035, "brass")
    m.torus((0, 0.42, 0), 0.18, 0.025, "brass")
    m.box((0, 0.3, 0.16), (0.07, 0.08, 0.04), "dark")
    m.capsule((0.34, 0.12, 0.1), (0.3, 0.62, 0.16), 0.025, None, "wood")
    m.sphere((0.29, 0.66, 0.16), 0.08, "gold")
    return m


def egg():
    """Somebody very large left this in a very small nest."""
    m, g = KModel(), rng(8)
    for q in range(26):
        a = q * 2 * np.pi / 13 + g.uniform(-0.1, 0.1)
        r = 0.78 + g.uniform(-0.06, 0.1)
        m.capsule((r * np.cos(a), 0.1 + 0.12 * (q % 3), r * np.sin(a)), (r * np.cos(a + 0.62), 0.16 + 0.12 * ((q + 1) % 3), r * np.sin(a + 0.62)), 0.05, None, "wood" if q % 3 else "straw")
    m.ellipsoid((0, 0.95, 0), (0.66, 0.9, 0.66), "paper")
    for x, y, s, c in ((-0.3, 1.2, 0.16, "cyan"), (0.2, 0.86, 0.2, "cyan"), (0.42, 1.34, 0.12, "violet"), (-0.1, 1.58, 0.13, "violet"), (-0.5, 0.78, 0.13, "violet"), (0.02, 1.22, 0.09, "cyan"), (0.5, 0.66, 0.1, "cyan")):
        z = 0.66 * np.sqrt(max(0.05, 1 - (x / 0.66) ** 2 - ((y - 0.95) / 0.9) ** 2))
        m.ellipsoid((x, y, z), (s, s, 0.06), c)
    return m


def turned(yaw):
    """A small helper: boxes and tubes in a frame that has been turned."""
    m, R = KModel(), rot(yaw=yaw)
    q = lambda p: R @ V(*p)
    return m, R, q


def tram():
    """Number nine. It is never late, which is the trouble with it."""
    m, R, q = turned(0)
    m.box(q((0, 0.2, 0)), (1.75, 0.08, 0.62), "dark", R=R, r=0.04)
    for x in (-1.15, -0.65, 0.65, 1.15):
        for z in (-0.5, 0.5):
            m.cyl(q((x, 0.17, z - 0.05)), q((x, 0.17, z + 0.05)), 0.17, "metal")
    m.box(q((0, 0.62, 0)), (1.8, 0.36, 0.64), "rose", R=R, r=0.12)
    m.box(q((0, 0.66, 0)), (1.83, 0.05, 0.67), "gold", R=R, r=0.02)
    m.box(q((0, 1.2, 0)), (1.72, 0.32, 0.58), "paper", R=R, r=0.1)
    for x in (-1.3, -0.78, -0.26, 0.26, 0.78, 1.3):
        for z in (-0.57, 0.57):
            m.box(q((x, 1.2, z)), (0.2, 0.2, 0.04), "cyan", R=R, r=0.03)
    for x in (-1.7, 1.7):
        m.box(q((x, 1.2, 0)), (0.04, 0.2, 0.42), "cyan", R=R, r=0.03)
        m.sphere(q((x * 1.06, 0.6, 0)), 0.13, "gold")
    m.box(q((0, 1.6, 0)), (1.82, 0.1, 0.68), "brass", R=R, r=0.08)
    m.box(q((0, 1.72, 0)), (1.2, 0.07, 0.36), "rose", R=R, r=0.05)
    m.capsule(q((-0.3, 1.78, 0)), q((0.4, 2.3, 0)), 0.035, None, "metal")
    m.capsule(q((0.4, 2.3, -0.3)), q((0.4, 2.3, 0.3)), 0.035, None, "metal")
    return m


def skiff(col="rose", sail="paper"):
    """A small ship that is lighter than it looks."""
    m, R, q = turned(0)
    for k in range(9):
        t = k / 8 * 2 - 1
        w = 0.42 * (1 - t * t) ** 0.5 + 0.08
        m.ellipsoid(q((t * 1.15, 0.5 + 0.22 * t * t, 0)), (0.26, 0.3, w), "wood" if k % 2 else "bark")
    m.capsule(q((-1.15, 0.82, 0)), q((1.3, 0.86, 0)), 0.05, None, col)
    m.box(q((0, 0.76, 0)), (0.9, 0.04, 0.4), "straw", R=R, r=0.02)
    m.box(q((-0.62, 0.98, 0)), (0.26, 0.2, 0.26), "wood", R=R, r=0.04)
    m.box(q((-0.62, 1.2, 0)), (0.32, 0.05, 0.32), col, R=R, r=0.03)
    for z in (-0.34, 0.34):
        m.cyl(q((-0.3, 0.8, z)), q((-0.3, 1.7, z * 0.6)), 0.025, "metal")
        m.cyl(q((0.6, 0.8, z)), q((0.6, 1.7, z * 0.6)), 0.025, "metal")
    m.ellipsoid(q((0.1, 2.05, 0)), (0.98, 0.46, 0.46), sail, R=R)
    for x in (-0.45, 0.1, 0.65):
        m.torus(q((x, 2.05, 0)), 0.44 if x == 0.1 else 0.38, 0.03, col, axis=q((1, 0, 0)))
    m.box(q((-0.95, 2.1, 0)), (0.2, 0.32, 0.03), col, R=R, r=0.02)
    m.box(q((-0.95, 2.1, 0)), (0.2, 0.03, 0.32), col, R=R, r=0.02)
    m.sphere(q((1.32, 0.88, 0)), 0.1, "gold")
    return m


def watcher(pose=0):
    """Stone, and polite about it. pose 0 hides its face, 1 looks up, 2 reaches."""
    m, R, q = turned(0.75)
    for k in range(6):
        m.cyl(q((0, 0.02 + k * 0.17, 0)), q((0, 0.2 + k * 0.17, 0)), 0.4 - k * 0.045, "marble")
    for k in range(7):
        a = k * 2 * np.pi / 7
        m.capsule(q((0.38 * np.cos(a), 0.03, 0.38 * np.sin(a))), q((0.16 * np.cos(a), 0.95, 0.16 * np.sin(a))), 0.05, None, "stone")
    m.ellipsoid(q((0, 1.12, 0)), (0.24, 0.26, 0.17), "marble")
    m.sphere(q((0, 1.52, 0.02)), 0.19, "marble")
    m.ellipsoid(q((0, 1.6, -0.06)), (0.23, 0.2, 0.2), "stone")
    for s in (-1, 1):
        for k in range(5):
            m.ellipsoid(q((s * (0.26 + k * 0.1), 1.3 + 0.1 * k - 0.03 * k * k, -0.2)), (0.09, 0.32 - 0.02 * k, 0.05), "stone" if k % 2 else "marble")
        sh = q((s * 0.24, 1.26, 0.04))
        if pose == 0:
            el, ha = q((s * 0.32, 1.2, 0.3)), q((s * 0.08, 1.5, 0.24))
        elif pose == 1:
            el, ha = q((s * 0.36, 1.0, 0.14)), q((s * 0.2, 0.86, 0.32))
        else:
            el, ha = q((s * 0.3, 1.24, 0.34)), q((s * 0.2, 1.36, 0.66))
        m.capsule(sh, el, 0.065, None, "marble")
        m.capsule(el, ha, 0.055, None, "marble")
        m.sphere(ha, 0.07, "marble")
        if pose:
            m.sphere(q((s * 0.075, 1.54, 0.19)), 0.035, "cyan" if pose == 1 else "gold")
    return m


def candletable():
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.05, 0), 0.26, "brass")
    m.cyl((0, 0.05, 0), (0, 0.5, 0), 0.06, "brass")
    m.cyl((0, 0.5, 0), (0, 0.55, 0), 0.62, "paper")
    m.torus((0, 0.5, 0), 0.6, 0.035, "rose")
    for k in range(10):
        a = k * 2 * np.pi / 10
        m.capsule((0.6 * np.cos(a), 0.5, 0.6 * np.sin(a)), (0.62 * np.cos(a), 0.3, 0.62 * np.sin(a)), 0.07, None, "paper")
    m.cyl((0, 0.55, 0), (0, 0.6, 0), 0.1, "gold")
    m.cyl((0, 0.6, 0), (0, 0.86, 0), 0.035, "snow")
    m.sphere((0, 0.93, 0), 0.055, "gold")
    for x in (-0.36, 0.36):
        m.cyl((x, 0.55, 0.05), (x, 0.57, 0.05), 0.16, "snow")
        m.cyl((x * 0.62, 0.55, -0.26), (x * 0.62, 0.78, -0.26), 0.045, "rose")
    return m


def beacon():
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.06, 0), 0.17, "brass")
    m.cyl((0, 0.06, 0), (0, 0.36, 0), 0.13, "gold")
    m.cyl((0, 0.36, 0), (0, 0.42, 0), 0.18, "brass")
    m.torus((0, 0.52, 0), 0.12, 0.025, "metal", axis=(0, 0, 1))
    return m


def plate():
    """Something to stand on. It knows if you do."""
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.05, 0), 0.62, "metal")
    m.torus((0, 0.05, 0), 0.56, 0.05, "brass")
    m.cyl((0, 0.05, 0), (0, 0.08, 0), 0.44, "dark")
    m.torus((0, 0.08, 0), 0.24, 0.035, "gold")
    return m


def letter():
    m, R, q = turned(0.5)
    m.box(q((0, 0.2, 0)), (0.34, 0.22, 0.02), "paper", R=rot(yaw=0.6), r=0.01)
    m.box(q((0, 0.2, 0.03)), (0.07, 0.07, 0.015), "rose", R=rot(yaw=0.6), r=0.02)
    m.box(q((0.1, 0.02, 0.1)), (0.3, 0.012, 0.2), "paper", R=rot(yaw=0.1))
    return m


def standbell():
    """The watch bell, on its frame."""
    m = KModel()
    for q in (-0.62, 0.62):
        m.box((q, 0.75, 0), (0.075, 0.75, 0.075), "wood")
        m.box((q, 0.05, 0), (0.12, 0.05, 0.34), "wood")
        m.capsule((q, 0.12, 0.28), (q, 0.62, 0), 0.045, 0.045, "wood")
    m.box((0, 1.52, 0), (0.8, 0.075, 0.1), "wood")
    m.cyl((0, 1.38, 0), (0, 1.46, 0), 0.05, "metal")
    m.sphere((0, 1.22, 0), 0.2, "gold")
    for q in range(5):
        m.cyl((0, 1.2 - q * 0.1, 0), (0, 1.1 - q * 0.1, 0), 0.2 + 0.018 * q * q * 0.7, "gold")
    m.torus((0, 0.74, 0), 0.4, 0.045, "brass")
    m.sphere((0, 0.68, 0), 0.075, "metal")
    m.capsule((0, 0.66, 0), (0.05, 0.36, 0), 0.018, 0.018, "straw")
    return m


def duck():
    """A wooden duck. It has done nothing to deserve any of this."""
    m, R, q = turned(0.75)
    m.sphere(q((0, 0.2, 0)), 0.2, "amber")
    m.sphere(q((0.12, 0.2, 0)), 0.16, "amber")
    m.sphere(q((-0.17, 0.27, 0)), 0.09, "amber")
    m.sphere(q((0.17, 0.44, 0)), 0.135, "amber")
    m.capsule(q((0.28, 0.42, 0)), q((0.36, 0.41, 0)), 0.045, 0.045, "roof")
    for z in (-0.08, 0.08):
        m.sphere(q((0.26, 0.49, z)), 0.026, "dark")
    return m


def boot():
    m, R, q = turned(0.75)
    m.cyl(q((-0.05, 0.08, 0)), q((-0.05, 0.42, 0)), 0.13, "bark")
    m.torus(q((-0.05, 0.42, 0)), 0.125, 0.035, "straw")
    m.capsule(q((-0.04, 0.09, 0)), q((0.2, 0.08, 0)), 0.1, 0.1, "bark")
    m.capsule(q((-0.08, 0.015, 0)), q((0.22, 0.015, 0)), 0.055, 0.055, "dark")
    return m


def tophat():
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.035, 0), 0.3, "dark")
    m.cyl((0, 0.03, 0), (0, 0.36, 0), 0.19, "dark")
    m.cyl((0, 0.05, 0), (0, 0.11, 0), 0.198, "rose")
    m.capsule((0.16, 0.08, 0.1), (0.24, 0.42, 0.14), 0.025, 0.025, "cyan")
    return m


def teapot():
    m, R, q = turned(0.75)
    m.sphere(q((0, 0.2, 0)), 0.2, "cyan")
    m.sphere(q((0, 0.37, 0)), 0.07, "gold")
    m.capsule(q((0.17, 0.18, 0)), q((0.34, 0.33, 0)), 0.04, 0.04, "cyan")
    m.torus(q((-0.22, 0.22, 0)), 0.1, 0.028, "gold", axis=tuple(q((0, 0, 1))))
    m.cyl((0, 0, 0), (0, 0.04, 0), 0.13, "gold")
    return m


def piano():
    """A grand piano on three brass wheels. It has opinions about cobbles."""
    m, R, q = turned(0.4)
    m.box(q((-0.12, 0.62, 0)), (0.5, 0.15, 0.62), "dark", R=R, r=0.05)
    m.ellipsoid(q((0.42, 0.62, -0.2)), (0.46, 0.15, 0.42), "dark", R=R, k=0.05)
    m.box(q((0.1, 0.72, 0)), (0.62, 0.03, 0.5), "gold", R=R, r=0.02)
    m.box(q((-0.66, 0.6, 0)), (0.17, 0.06, 0.6), "dark", R=R, r=0.03)
    m.box(q((-0.67, 0.675, 0)), (0.12, 0.025, 0.52), "marble", R=R, r=0.01)
    for i in range(11):
        if i % 7 not in (2, 6):
            m.box(q((-0.63, 0.705, -0.45 + 0.09 * i)), (0.075, 0.018, 0.022), "dark", R=R)
    m.box(q((-0.42, 0.92, 0)), (0.025, 0.14, 0.36), "dark", R=R, r=0.02)
    m.box(q((-0.455, 0.95, 0.02)), (0.012, 0.11, 0.17), "paper", R=R)
    L = R @ rot(roll=0.72)                                 # the lid, propped open
    m.box(q((0.16, 1.02, -0.3)), (0.54, 0.02, 0.44), "dark", R=L, r=0.02)
    m.capsule(q((0.3, 0.72, 0.38)), q((0.3, 1.2, 0.02)), 0.02, 0.02, "gold")
    for x, z in ((-0.5, 0.48), (-0.5, -0.48), (0.6, -0.15)):
        m.cyl(q((x, 0.12, z)), q((x, 0.5, z)), 0.05, "dark", r2=0.085)
        m.torus(q((x, 0.44, z)), 0.07, 0.02, "gold")
        m.cyl(q((x - 0.03, 0.09, z)), q((x + 0.03, 0.09, z)), 0.09, "brass")
    return m


def goodpot():
    m = KModel()
    m.sphere((0, 0.24, 0), 0.27, "dark")
    m.cyl((0, 0.36, 0), (0, 0.46, 0), 0.27, "dark")
    m.torus((0, 0.46, 0), 0.26, 0.03, "metal")
    for a in (-0.32, 0.32):
        m.torus((a, 0.4, 0), 0.07, 0.022, "metal", axis=(0, 0, 1))
    return m


STAGE = {
    "st_bell": (standbell, 120, 140, 38), "st_duck": (duck, 60, 60, 20), "st_boot": (boot, 56, 60, 18), "st_tophat": (tophat, 60, 64, 20), "st_teapot": (teapot, 64, 60, 20), "st_pot": (goodpot, 64, 64, 22),
    "st_letter": (letter, 60, 60, 20),
    "st_piano": (piano, 140, 130, 40), "st_tram": (tram, 260, 250, 74), "st_skiff": (skiff, 190, 210, 56), "st_skiff2": (L(skiff, "cyan", "straw"), 190, 210, 56), "st_skiff3": (L(skiff, "violet", "rose"), 190, 210, 56), "st_skiff4": (L(skiff, "dark", "stone"), 190, 210, 56),
    "st_watch0": (L(watcher, 0), 110, 130, 34), "st_watch1": (L(watcher, 1), 110, 130, 34), "st_watch2": (L(watcher, 2), 110, 130, 34), "st_ctable": (candletable, 100, 100, 36), "st_beacon": (beacon, 50, 60, 18), "st_plate": (plate, 100, 70, 34),
    "st_egg": (egg, 140, 160, 44),
    "st_lectern": (lectern, 80, 110, 26), "st_cot": (cot, 130, 90, 36), "st_chime1": (L(chime, "rose", 1.0), 70, 120, 24), "st_chime2": (L(chime, "gold", 0.75), 70, 120, 24), "st_chime3": (L(chime, "lime", 0.5), 70, 120, 24), "st_chime4": (L(chime, "cyan", 0.25), 70, 120, 24),
    "st_mirror_a": (mirror, 90, 130, 30), "st_mirror_b": (L(mirror, 1), 90, 130, 30), "st_vault": (vault, 120, 140, 40), "st_bucket": (bucket, 60, 64, 18), "st_bowl": (bowl, 66, 66, 20),
    "st_lever_r": (L(lever, "rose"), 70, 104, 24), "st_lever_b": (L(lever, "cyan"), 70, 104, 24), "st_lever_g": (L(lever, "gold"), 70, 104, 24),
}
base.P.update(STAGE)

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main(a[1:] or [*STAGE] if a[:1] == ["sheet"] else a)
