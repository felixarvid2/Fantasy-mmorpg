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


STAGE = {
    "st_egg": (egg, 140, 160, 44),
    "st_lectern": (lectern, 80, 110, 26), "st_cot": (cot, 130, 90, 36), "st_chime1": (L(chime, "rose", 1.0), 70, 120, 24), "st_chime2": (L(chime, "gold", 0.75), 70, 120, 24), "st_chime3": (L(chime, "lime", 0.5), 70, 120, 24), "st_chime4": (L(chime, "cyan", 0.25), 70, 120, 24),
    "st_mirror_a": (mirror, 90, 130, 30), "st_mirror_b": (L(mirror, 1), 90, 130, 30), "st_vault": (vault, 120, 140, 40), "st_bucket": (bucket, 60, 64, 18), "st_bowl": (bowl, 66, 66, 20),
    "st_lever_r": (L(lever, "rose"), 70, 104, 24), "st_lever_b": (L(lever, "cyan"), 70, 104, 24), "st_lever_g": (L(lever, "gold"), 70, 104, 24),
}
base.P.update(STAGE)

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main(a[1:] or [*STAGE] if a[:1] == ["sheet"] else a)
