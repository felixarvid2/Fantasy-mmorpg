"""Props for the racecourse at Cloudline Downs. Registers into props.P after isles.py. `python derby.py sheet [names]` writes a contact sheet."""
import sys

import isles
from village import *

base = isles.base
LANE = ("rose", "amber", "lime", "cyan", "violet", "wall")


def rail(end=0):
    """One tile of white rail, along x."""
    m = KModel()
    for x in (-0.5, 0.0) if not end else (-0.5, 0.0, 0.5):
        m.capsule((x, 0, 0), (x, 0.42, 0), 0.032, None, "wall")
    m.capsule((-0.5, 0.42, 0), (0.5, 0.42, 0), 0.042, None, "wall")
    m.capsule((-0.5, 0.24, 0), (0.5, 0.24, 0), 0.022, None, "wall")
    return m


def stand(roof=True):
    """Three rows of seats and an awning, looking over the track (towards +z)."""
    m = KModel()
    for q in range(3):
        y, z = 0.22 + 0.27 * q, 0.42 - 0.42 * q
        m.box((0, y, z), (0.98, 0.035, 0.17), "wood", r=0.01)
        m.box((0, y - 0.13, z - 0.19), (0.98, 0.1, 0.025), "wall" if q % 2 else "cloth", r=0.01)
        for x in (-0.9, 0, 0.9):
            m.box((x, y / 2, z), (0.035, y / 2, 0.05), "metal", r=0.01)
    if roof:
        for x in (-0.95, 0.95):
            m.capsule((x, 0, -0.62), (x, 1.75, -0.62), 0.045, None, "metal")
        for q in range(8):
            c = "cloth" if q % 2 else "wall"
            x = -0.875 + 0.25 * q
            m.box((x, 1.7, -0.2), (0.125, 0.035, 0.6), c, R=rot(roll=0.2), r=0.02)
            m.sphere((x, 1.58, 0.4), 0.115, c)
    return m


def gatebox(i):
    """A starting box with its number colour."""
    m = KModel()
    c = LANE[i]
    for z in (-0.46, 0.46):
        m.box((0, 0.38, z), (0.42, 0.38, 0.035), "metal", r=0.02)
        m.box((0.36, 0.5, z), (0.05, 0.5, 0.055), c, r=0.02)
    m.box((0.36, 1.02, 0), (0.07, 0.11, 0.5), c, r=0.03)
    m.sphere((0.36, 1.2, 0), 0.075, "amber")
    for q in range(i + 1):                                               # as many studs as its number
        m.sphere((0.44, 1.02, (q - i / 2) * 0.15), 0.045, "wall" if c != "wall" else "dark")
    return m


def board():
    """The odds board: slate, chalk and a row of little lamps."""
    m = KModel()
    for x in (-0.85, 0.85):
        m.capsule((x, 0, 0), (x, 2.0, 0), 0.06, None, "wood")
    m.box((0, 1.3, 0), (0.95, 0.62, 0.05), "wood", r=0.03)
    m.box((0, 1.3, 0.035), (0.86, 0.53, 0.04), "slate", r=0.01)
    g = rng(4)
    for q in range(6):
        y = 1.71 - 0.165 * q
        m.sphere((-0.74, y, 0.08), 0.052, LANE[q])
        m.capsule((-0.6, y, 0.085), (-0.6 + g.uniform(0.45, 0.75), y, 0.085), 0.021, None, "paper")
        m.capsule((0.42, y, 0.085), (0.42 + g.uniform(0.15, 0.33), y, 0.085), 0.024, None, "cyan" if q % 3 else "gold")
    for q in range(9):
        m.sphere((-0.88 + 0.22 * q, 1.98, 0.02), 0.05, "amber" if q % 2 else "rose")
    return m


def booth():
    """Where the credits go in, and now and then come out."""
    m = KModel()
    m.box((0, 0.42, 0), (0.75, 0.42, 0.5), "wood", r=0.03)
    for q in range(6):
        m.box((-0.625 + 0.25 * q, 0.42, 0.51), (0.115, 0.36, 0.02), "wall" if q % 2 else "violet", r=0.01)
    m.box((0, 0.88, 0.1), (0.86, 0.045, 0.62), "marble", r=0.02)
    for x in (-0.72, 0.72):
        for z in (-0.45, 0.45):
            m.capsule((x, 0.8, z), (x, 1.75, z), 0.04, None, "gold")
    m.box((0, 1.35, -0.46), (0.72, 0.45, 0.03), "slate", r=0.01)
    for q in range(8):
        a = q * TAU / 8
        c = "violet" if q % 2 else "wall"
        d = V(math.cos(a), 0, math.sin(a) * 0.75)
        m.capsule(V(0, 2.25, 0), V(0, 1.72, 0) + d * 0.95, 0.06, 0.2, c, k=0.02)
    m.sphere((0, 2.32, 0), 0.1, "gold")
    m.capsule((0, 2.3, 0), (0, 2.62, 0), 0.018, None, "gold")
    m.box((0.14, 2.53, 0), (0.14, 0.075, 0.012), "rose", r=0.01)
    for x, h in ((-0.4, 0.05), (-0.28, 0.09), (-0.16, 0.06)):
        m.cyl((x, 0.92, 0.4), (x, 0.92 + h, 0.4), 0.055, "gold")
    m.box((0.35, 0.98, 0.38), (0.16, 0.05, 0.12), "paper", R=rot(yaw=0.3), r=0.01)
    return m


def cup():
    """The Cloudline Cup. Nobody is allowed to drink from it. Everybody has."""
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.18, 0), 0.62, "marble")
    m.cyl((0, 0.18, 0), (0, 0.62, 0), 0.42, "marble", r2=0.36)
    m.torus((0, 0.62, 0), 0.37, 0.05, "gold")
    m.cyl((0, 0.62, 0), (0, 0.72, 0), 0.24, "gold")
    m.capsule((0, 0.7, 0), (0, 1.0, 0), 0.07, 0.06, "gold")
    for q in range(5):
        m.cyl((0, 0.98 + 0.11 * q, 0), (0, 1.1 + 0.11 * q, 0), 0.16 + 0.055 * q, "gold", r2=0.215 + 0.055 * q)
    m.torus((0, 1.55, 0), 0.4, 0.04, "gold")
    m.ellipsoid((0, 1.53, 0), (0.37, 0.05, 0.37), "cyan")
    for s in (-1, 1):
        m.torus((0.46 * s, 1.3, 0), 0.17, 0.035, "gold", axis=(0, 0, 1))
    m.sphere((0, 1.25, 0.33), 0.09, "rose")
    return m


def post(c="rose"):
    """The winning post."""
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.14, 0), 0.22, "stone")
    for q in range(8):
        m.cyl((0, 0.14 + 0.24 * q, 0), (0, 0.38 + 0.24 * q, 0), 0.075, c if q % 2 else "wall")
    m.sphere((0, 2.16, 0), 0.15, "amber")
    m.torus((0, 2.16, 0), 0.2, 0.025, "gold")
    for q in range(5):                                                   # a chequered flag, a little tired
        for w in range(4):
            m.box((0.12 + 0.13 * q, 1.86 - 0.11 * w - 0.02 * q, 0.05 * math.sin(q * 1.3)), (0.066, 0.056, 0.012), "dark" if (q + w) % 2 else "wall", r=0.004)
    return m


def f_cheq():
    m = KModel()
    for q in range(4):
        for w in range(8):
            m.box((-0.375 + 0.25 * q, 0.01, -0.4375 + 0.125 * w), (0.125, 0.012, 0.0625), "dark" if (q + w) % 2 else "wall", r=0.0)
    return m


def f_lane():
    m = KModel()
    m.box((0, 0.008, 0), (0.33, 0.01, 0.028), "wall", r=0.0)
    return m


L = lambda f, *a: (lambda: f(*a))
DERBY = {
    "dr_rail": (rail, 80, 70, 30), "dr_stand": (stand, 200, 190, 66), "dr_seat": (L(stand, False), 200, 150, 66), **{f"dr_box{i}": (L(gatebox, i), 110, 120, 40) for i in range(6)},
    "dr_board": (board, 170, 190, 50), "dr_booth": (booth, 170, 210, 56), "dr_cup": (cup, 120, 160, 40), "dr_post": (post, 110, 170, 30), "dr_post2": (L(post, "cyan"), 110, 170, 30),
}
FLAT6 = {"f_cheq": (f_cheq, 80, 48, 24), "f_lane": (f_lane, 64, 40, 20)}
base.P.update(DERBY)
base.P.update(FLAT6)
base.FLATS.update(FLAT6)

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main(a[1:] or [*DERBY, *FLAT6] if a[:1] == ["sheet"] else a)
