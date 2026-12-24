"""An island that was not on the map, because nobody lived there. Twelve houses for twelve people who did not fit anywhere else,
and what stands between houses. Registers into props.P after windowprops.py. `python villageprops.py sheet [names]` writes a contact sheet."""
import sys

from windowprops import *
from windowprops import base, L, KModel, rot, V, math, np, F, Q, bx, face, tilt
from overprops import DIAG, FACE, flame
from scenery import window, ring
from props import ruled, masonry, planks, roofing, frame_from, unit, rng, crown

f32 = np.float32
base.RAMP.update(crust=(62, 6, (0.36, 0.86), 0.13), crumb=(84, 5, (0.66, 0.99), 0.07), teal2=(195, 7, (0.24, 0.84), 0.1), plum2=(330, 7, (0.18, 0.72), 0.12), hide=(60, 7, (0.2, 0.7), 0.09), gleam=(95, 5, (0.74, 1.0), 0.11))
for k_, a_ in dict(crust=dict(gain=0.86, bias=0.12), crumb=dict(gain=0.76, bias=0.24), teal2=dict(gain=0.95, bias=0.06, spec=0.35, shine=16), plum2=dict(gain=0.95, bias=0.06, spec=0.3, shine=14), hide=dict(gain=0.95, bias=0.06), gleam=dict(gain=0.4, bias=0.5)).items():
    base.MATS[k_] = base.Material(k_, **a_)
    base.MATS[k_ + "_d"] = base.Material(k_, gain=0.7, bias=0.0)
    base.MATS[k_ + "_l"] = base.Material(k_, gain=0.9, bias=0.24)
for k_ in ("gloam", "moond", "plum2", "wood", "plank", "slate", "bark", "straw", "crumb", "cream", "roof2", "teal2"):
    if k_ in base.RAMP:
        base.MATS.setdefault(k_ + "_d", base.Material(k_, gain=0.7, bias=0.0))
        base.MATS.setdefault(k_ + "_l", base.Material(k_, gain=0.9, bias=0.24))
TAU = 6.28318


def slab(m, s=1.16, mat="stone"):
    m.box((0, 0.06, 0), (s, 0.08, s), mat, r=0.05)


def door(m, a, w=0.2, h=0.4, axis="x", wall=1.0, mat="wood", trim="stone_l", y0=0.12, knob=True):
    p, q = face(axis, wall)
    m.box(p(a, y0 + h), q(w + 0.06, h + 0.05, 0.05), trim, r=0.03)
    m.box(p(a, y0 + h - 0.01, 0.025), q(w, h, 0.05), mat, r=0.02)
    if knob:
        m.sphere(p(a - w * 0.55, y0 + h, 0.09), 0.034, "gold")
    m.box(p(a, y0 - 0.03, 0.18), q(w + 0.1, 0.05, 0.16), "stone_l", r=0.02)


def sign(m, axis, wall, a, y, make):
    """An iron arm, and something hanging from it."""
    p, _ = face(axis, wall)
    m.capsule(p(a, y), p(a, y, 0.46), 0.022, None, "dark")
    m.capsule(p(a, y, 0.32), p(a, y - 0.1, 0.32), 0.01, None, "dark")
    make(p(a, y - 0.22, 0.32))


def gores(mats, over, cols, n, turn=0.0):
    """Rule: cut anything of this material, above that height, into slices like an orange."""
    def f(P_, nr, names):
        a = ((np.arctan2(P_[:, 2], P_[:, 0]) + turn) % TAU) / TAU * n
        return [(cols[int(a[i]) % len(cols)] + ("_d" if a[i] % 1 < 0.05 else "")) if nm in mats and P_[i, 1] > over else nm for i, nm in enumerate(names)]
    return f


# ---------------------------------------------------------------- the twelve
def loaf():
    """A bakery. It was meant to have a roof. It rose."""
    m = KModel()
    slab(m)
    m.box((0, 0.5, 0), (1.0, 0.42, 0.92), "crumb", r=0.06)
    m.ellipsoid((0, 1.02, 0), (1.22, 0.74, 1.12), "crust", k=0.05)
    m.ellipsoid((0, 0.96, 0.03), (1.27, 0.34, 1.17), "crust", k=0.06)
    for i in range(4):                                       # the baker's four cuts
        x = -0.75 + i * 0.5
        h = 0.72 * math.sqrt(max(0.0, 1 - (x / 1.22) ** 2))
        for j in range(9):
            t = -0.62 + j * 0.155
            y = 1.02 + h * math.sqrt(max(0.0, 1 - (t / 1.05) ** 2))
            m.ellipsoid((x + t * 0.38, y - 0.015, t), (0.085, 0.055, 0.12), "crumb", k=0.02)
    window(m, (1.0, 0.56, -0.36), "x", "amber", 0.24, 0.2)
    door(m, 0.36, 0.21, 0.36, "x", 1.0, "roof2")
    for x in (-0.5, 0.42):
        window(m, (x, 0.58, 0.92), "z", "amber", 0.25, 0.18)
    m.box((-0.04, 0.3, 1.08), (0.84, 0.03, 0.14), "wood", r=0.01)          # a shelf outside, for what is too hot
    g = rng(4)
    for i in range(6):
        m.ellipsoid((-0.72 + i * 0.27, 0.39, 1.09), (0.115, 0.075, 0.075), "crust" if i % 3 else "straw", R=rot(yaw=g.uniform(-0.6, 0.6)))
    m.cyl((-0.5, 1.4, -0.3), (-0.5, 2.24, -0.3), 0.19, "brick", r2=0.16)
    m.cyl((-0.5, 2.22, -0.3), (-0.5, 2.31, -0.3), 0.22, "stone_l")
    sign(m, "x", 1.08, -0.86, 1.06, lambda p: (m.torus(p, 0.09, 0.045, "crust", axis=(1, 0, 0)), m.torus(p + V(0, -0.09, 0.0), 0.05, 0.03, "crust", axis=(1, 0, 0))))
    return ruled(m, masonry({"brick"}, 0.18, 0.1), planks({"wood"}, 0.1))


def keelup():
    """A fishing boat that has retired. It is lying on its stomach."""
    m = KModel()
    slab(m, 1.16, "sand")
    m.box((0, 0.42, 0), (0.98, 0.34, 0.72), "marble", r=0.03)
    for i in range(15):                                      # the hull, rib by rib, keel to the sky
        x = -1.26 + i * 0.18
        k = max(0.12, 1 - abs(x / 1.34) ** 2.6)
        m.ellipsoid((x, 0.76, 0), (0.24, 0.84 * (0.72 + 0.28 * k), 0.98 * k), "teal2", k=0.06)
    m.box((0, 1.6, 0), (1.3, 0.06, 0.06), "bark", r=0.02)
    m.capsule((1.24, 0.8, 0), (1.4, 1.62, 0), 0.06, 0.05, "bark")
    m.capsule((-1.24, 0.8, 0), (-1.4, 1.62, 0), 0.06, 0.05, "bark")
    m.torus((0.0, 0.78, 0), 0.0001, 0.0001, "gold")
    for z in (-0.9, 0.9):
        m.box((0, 0.77, z), (1.18, 0.055, 0.05), "bark", r=0.02)
    door(m, 0.1, 0.2, 0.36, "x", 0.99, "sunny", "bark")
    for x in (-0.55, 0.45):                                  # portholes
        m.torus((x, 0.98, 0.83), 0.17, 0.04, "gold", axis=(0, 0.35, 1))
        m.ellipsoid((x, 0.98, 0.82), (0.15, 0.15, 0.035), "amber", R=frame_from((0, 0.35, 1), (1, 0, 0)))
    for x, h in ((-0.95, 0.9), (-0.3, 0.66)):                # nets and floats along the wall
        m.capsule((x, 0.1, 1.1), (x, h, 1.1), 0.03, None, "wood")
    m.capsule((-0.95, 0.86, 1.1), (-0.3, 0.62, 1.1), 0.02, None, "straw")
    for i in range(6):
        m.capsule((-0.9 + i * 0.12, 0.8 - i * 0.04, 1.1), (-0.86 + i * 0.12, 0.34 + 0.05 * (i % 2), 1.12), 0.014, None, "straw")
    for x, c in ((-0.84, "rose"), (-0.6, "sunny"), (-0.4, "rose")):
        m.sphere((x, 0.28, 1.14), 0.07, c)
    m.cyl((-0.42, 1.36, -0.2), (-0.42, 2.0, -0.2), 0.1, "metal")
    m.cyl((-0.42, 1.98, -0.2), (-0.42, 2.12, -0.2), 0.17, "metal", r2=0.03)
    m.ellipsoid((1.02, 1.12, -0.42), (0.03, 0.09, 0.17), "metal")          # the fish that he did not catch
    m.box((1.0, 1.12, -0.62), (0.02, 0.09, 0.05), "metal", r=0.01)

    def strakes(P_, nr, names):
        a = np.arctan2(P_[:, 1] - 0.72, np.abs(P_[:, 2]) + 1e-6) / 1.5708 * 6
        return [("teal2_d" if a[i] % 1 < 0.1 else "roof2" if 1 <= a[i] < 2 else "cream" if a[i] < 1 else nm) if nm == "teal2" else nm for i, nm in enumerate(names)]
    for c_ in ("cream", "roof2"):                            # the paint has to be on the palette
        m.sphere((0, 0.5, 0), 0.02, c_)
    return ruled(m, strakes, planks({"bark"}, 0.12))


def twin():
    """One greenhouse for two sisters, and a wall straight through the middle of it."""
    m = KModel()
    slab(m, 1.2, "brick")
    for sd, roof_, bloom, plant in ((-1, "teal2", "violet", "leaf2"), (1, "plum2", "sunny", "leaf")):
        z = sd * 0.62
        m.box((0, 0.3, z), (1.1, 0.16, 0.52), "brick", r=0.02)
        m.box((-0.05, 0.66, z), (0.86, 0.26, 0.36), plant, r=0.1)
        g = rng(8 + sd)
        for i in range(13):
            m.sphere((g.uniform(-0.85, 0.85), g.uniform(0.6, 1.08), z + g.uniform(-0.36, 0.36)), g.uniform(0.07, 0.15), (plant, bloom, plant)[i % 3])
        for x in (-1.08, -0.36, 0.36, 1.08):                 # the frame
            m.capsule((x, 0.42, z - 0.5), (x, 1.2, z - 0.5), 0.028, None, "marble")
            m.capsule((x, 0.42, z + 0.5), (x, 1.2, z + 0.5), 0.028, None, "marble")
            m.capsule((x, 1.2, z - 0.5), (x, 1.66, z), 0.03, None, roof_)
            m.capsule((x, 1.2, z + 0.5), (x, 1.66, z), 0.03, None, roof_)
        for zz, y in ((z - 0.5, 1.2), (z + 0.5, 1.2), (z - 0.5, 0.8), (z + 0.5, 0.8)):
            m.capsule((-1.08, y, zz), (1.08, y, zz), 0.024, None, "marble")
        m.capsule((-1.12, 1.68, z), (1.12, 1.68, z), 0.045, None, roof_)
        for s in (-1, 1):                                    # half of the panes: the rest are open, it is warm in there
            R = np.array([[1, 0, 0], [0, 0.735, s * 0.678], [0, -s * 0.678, 0.735]], dtype=f32)
            for x in ((-0.72, 0.72) if s > 0 else (0.0,)):
                m.box((x, 1.44, z + s * 0.25), (0.33, 0.012, 0.31), "ice2", R=R, r=0.005)
        m.box((1.1, 0.62, z), (0.03, 0.44, 0.2), roof_, r=0.03)
        m.sphere((1.15, 0.62, z - 0.12), 0.03, "gold")
        m.sphere((0, 1.8, z), 0.07, bloom)
    m.box((0, 0.98, 0), (1.18, 0.86, 0.075), "brick", r=0.02)              # the wall. It is higher than both of them
    m.box((0, 1.86, 0), (1.22, 0.05, 0.12), "stone_l", r=0.02)
    for i, x in enumerate((-0.9, -0.3, 0.3, 0.9)):           # and one of them has put pots on it. And so has the other
        m.cyl((x, 1.9, 0), (x, 2.05, 0), 0.08, "pumpkin", r2=0.11)
        m.sphere((x, 2.15, 0), 0.12, "leaf" if i % 2 else "leaf2")
        m.sphere((x + 0.05, 2.22, 0.05), 0.05, "sunny" if i % 2 else "violet")
    return ruled(m, masonry({"brick"}, 0.22, 0.11))


def lamphouse():
    """The narrowest house, and the best lit one. He counts the bulbs before he goes to bed."""
    m = KModel()
    slab(m, 1.2)
    m.box((0, 0.85, 0), (0.62, 0.76, 0.62), "slate", r=0.04)
    m.box((0, 1.62, 0), (0.74, 0.06, 0.74), "metal", r=0.02)
    m.box((0, 1.98, 0), (0.5, 0.34, 0.5), "gleam", r=0.03)                 # the top room is a lantern
    for x in (-0.52, 0, 0.52):
        for z in (-0.52, 0.52):
            m.box((x, 1.98, z), (0.035, 0.36, 0.035), "dark", r=0.01)
            m.box((z, 1.98, x), (0.035, 0.36, 0.035), "dark", r=0.01)
    m.box((0, 2.34, 0), (0.72, 0.05, 0.72), "dark", r=0.02)
    for i in range(6):
        a, b = 0.7 - i * 0.12, 0.05
        m.box((0, 2.42 + i * 0.09, 0), (a, b, a), "roof2", r=0.02)
    m.sphere((0, 3.0, 0), 0.11, "gleam")
    door(m, 0.24, 0.19, 0.38, "x", 0.63, "sunny")
    window(m, (0.63, 0.98, -0.26), "x", "lit", 0.15, 0.2)
    window(m, (0.0, 1.0, 0.63), "z", "lit", 0.22, 0.24)
    g = rng(3)
    for i, (ca, sa) in enumerate(ring(9, 1.02, 0.2)):        # and all the others, in case
        h = 0.36 + 0.5 * g.random()
        if ca > 0.75 and sa < 0.6:
            continue
        m.capsule((ca, 0.1, sa), (ca, h, sa), 0.026, None, "dark")
        m.sphere((ca, h + 0.09, sa), 0.1, ("gleam", "amber", "lit")[i % 3])
        m.cyl((ca, h + 0.15, sa), (ca, h + 0.22, sa), 0.09, "dark", r2=0.03)
    for s in (-1, 1):                                        # a string of small ones up to the roof
        p = V(1.02, 0.8, s * 0.95)
        q = V(0.5, 2.3, s * 0.4)
        for i in range(8):
            t = i / 7
            c = p * (1 - t) + q * t + V(0, -0.22 * math.sin(t * math.pi), 0)
            m.sphere(c, 0.042, ("gleam", "rose", "cyan", "amber")[i % 4])
    return ruled(m, planks({"slate"}, 0.15))


def drum():
    """You can live in a drum. It is a matter of being the one who beats it."""
    m = KModel()
    slab(m, 1.16, "wood")
    m.cyl((0, 0.1, 0), (0, 1.3, 0), 1.02, "roof2")
    for y in (0.16, 1.28):
        m.torus((0, y, 0), 1.04, 0.075, "gold")
    m.cyl((0, 1.3, 0), (0, 1.37, 0), 0.99, "cream")
    pts = ring(12, 1.05, 0.13)
    for i in range(12):                                      # the cords go down and up
        a, b = pts[i], pts[(i + 1) % 12]
        m.capsule((a[0], 1.22, a[1]), ((a[0] + b[0]) / 2 * 1.03, 0.22, (a[1] + b[1]) / 2 * 1.03), 0.026, None, "cream")
        m.capsule(((a[0] + b[0]) / 2 * 1.03, 0.22, (a[1] + b[1]) / 2 * 1.03), (b[0], 1.22, b[1]), 0.026, None, "cream")
    d = DIAG
    m.box(d * 1.04 + V(0, 0.52, 0), (0.05, 0.42, 0.24), "gold", R=FACE, r=0.08)
    m.box(d * 1.07 + V(0, 0.5, 0), (0.05, 0.38, 0.19), "navy", R=FACE, r=0.07)
    m.sphere(d * 1.13 + V(0, 0.5, 0) + FACE[:, 2] * 0.12, 0.032, "gold")
    for t in (-0.72, 0.72):
        e = V(math.cos(0.785 + t), 0, math.sin(0.785 + t))
        m.sphere(e * 0.98 + V(0, 0.74, 0), 0.19, "gold")
        m.sphere(e * 1.04 + V(0, 0.74, 0), 0.15, "amber")
    for s, a in ((-1, 0.4), (1, -0.55)):                     # sticks, on the roof, where one can reach them from the bed
        c, sn = math.cos(a), math.sin(a)
        p, q = V(-c * 0.75, 1.42, -sn * 0.75 + s * 0.12), V(c * 0.7, 1.5, sn * 0.7 + s * 0.12)
        m.capsule(p, q, 0.05, 0.035, "wood")
        m.sphere(q, 0.1, "cream")
    p = V(-0.55, 1.36, -0.5)                                 # the horn does for a chimney
    m.capsule(p, p + V(0, 0.6, 0), 0.07, None, "gold")
    m.capsule(p + V(0, 0.6, 0), p + V(0.16, 0.76, 0.16), 0.08, 0.1, "gold")
    m.cyl(p + V(0.12, 0.72, 0.12), p + V(0.5, 0.98, 0.5), 0.1, "gold", r2=0.36)
    m.cyl(p + V(0.47, 0.96, 0.47), p + V(0.505, 0.985, 0.505), 0.3, "dark", r2=0.31)
    return ruled(m, planks({"wood"}, 0.16))


def skyhouse():
    """There is a room under the telescope as well, but nobody has found the floor."""
    m = KModel()
    slab(m, 1.14)
    m.cyl((0, 0.1, 0), (0, 1.0, 0), 0.92, "navy", r2=0.84)
    m.torus((0, 1.0, 0), 0.87, 0.06, "gold")
    m.sphere((0, 1.02, 0), 0.83, "slate")
    d = DIAG
    for i in range(6):                                       # the slit in the dome
        t = 0.25 + i * 0.22
        m.box(d * 0.8 * math.cos(t) + V(0, 1.02 + 0.8 * math.sin(t), 0), (0.08, 0.12, 0.15), "dark", R=FACE @ rot(pitch=0), r=0.02)
    a = d * 0.35 + V(0, 1.42, 0)
    b = d * 1.12 + V(0, 2.16, 0)
    m.cyl(a, b, 0.15, "gold", r2=0.19)
    m.cyl(b, b + unit(b - a) * 0.1, 0.22, "gold_l" if "gold_l" in base.MATS else "gold")
    m.sphere(b + unit(b - a) * 0.09, 0.16, "cyan")
    m.torus(a + (b - a) * 0.45, 0.18, 0.03, "dark", axis=tuple(b - a))
    g = rng(12)
    for i in range(16):                                      # stars, where the paint has come off
        t, h = g.uniform(0, TAU), g.uniform(0.25, 0.86)
        m.sphere((math.cos(t) * 0.89, h, math.sin(t) * 0.89), 0.035, "gleam")
    m.box(d * 0.9 + V(0, 0.44, 0), (0.05, 0.36, 0.2), "gold", R=FACE, r=0.05)
    m.box(d * 0.93 + V(0, 0.42, 0), (0.05, 0.32, 0.155), "plum2", R=FACE, r=0.04)
    for t in (-0.8, 0.8):
        e = V(math.cos(0.785 + t), 0, math.sin(0.785 + t))
        m.box(e * 0.88 + V(0, 0.62, 0), (0.05, 0.17, 0.13), "gold", R=frame_from(e, (0, 1, 0)), r=0.04)
        m.box(e * 0.91 + V(0, 0.62, 0), (0.05, 0.13, 0.09), "violet", R=frame_from(e, (0, 1, 0)), r=0.03)
    for i, (r, c) in enumerate(((0.12, "roof2"), (0.09, "cyan"), (0.07, "sunny"))):   # three planets on a stick
        x, z = (-0.95, 0.75, -0.3)[i], (0.85, -0.98, 1.05)[i]
        m.capsule((x, 0.1, z), (x, 0.55 + 0.2 * i, z), 0.02, None, "gold")
        m.sphere((x, 0.62 + 0.2 * i, z), r, c)
        if not i:
            m.torus((x, 0.62, z), 0.19, 0.018, "gold", axis=(0.4, 1, 0.2))
    return m


def spoonforge():
    """The only smithy in the world that makes nothing but spoons."""
    m = KModel()
    slab(m)
    m.box((-0.2, 0.62, -0.2), (0.86, 0.52, 0.86), "brick", r=0.02)
    for z in (-0.95, 0.95):                                  # an open side, with a roof on posts
        m.box((1.0, 0.66, z), (0.06, 0.58, 0.06), "bark", r=0.015)
    m.box((-0.98, 0.66, 0.95), (0.06, 0.58, 0.06), "bark", r=0.015)
    for i in range(7):
        w = 1.24 - i * 0.16
        m.box((0, 1.28 + i * 0.1, 0), (w, 0.06, w), "slate", r=0.02)
    m.box((-0.45, 1.75, -0.45), (0.27, 0.75, 0.27), "brick", r=0.02)
    m.box((-0.45, 2.5, -0.45), (0.33, 0.06, 0.33), "stone_l", r=0.02)
    m.box((0.66, 0.42, -0.36), (0.05, 0.22, 0.26), "dark", r=0.05)          # the fire
    m.box((0.68, 0.38, -0.36), (0.05, 0.16, 0.2), "amber", r=0.05)
    m.sphere((0.74, 0.3, -0.36), 0.09, "rose")
    door(m, 0.32, 0.18, 0.36, "x", 0.66, "wood")
    window(m, (-0.35, 0.7, 0.66), "z", "amber", 0.24, 0.18)
    m.cyl((0.98, 0.1, 0.42), (0.98, 0.34, 0.42), 0.13, "bark")              # the anvil
    m.box((0.98, 0.42, 0.42), (0.1, 0.07, 0.2), "metal", r=0.02)
    m.capsule((0.98, 0.43, 0.6), (0.98, 0.45, 0.74), 0.05, 0.01, "metal")
    for i in range(5):                                       # spoons, in order of importance
        x, s = -0.78 + i * 0.3, 0.7 + 0.15 * (i % 3)
        m.capsule((x, 1.16, 1.0), (x, 1.16 - 0.24 * s, 1.0), 0.02, None, "metal")
        m.ellipsoid((x, 1.16 - 0.34 * s, 1.0), (0.075 * s, 0.11 * s, 0.03), "metal")
    m.capsule((-0.98, 1.18, 1.0), (1.0, 1.18, 1.0), 0.02, None, "dark")
    p = V(0.98, 1.72, 0.0)                                   # and the one on the roof
    m.capsule(p, p + V(0, 0.72, 0), 0.05, 0.04, "gold")
    m.ellipsoid(p + V(0.0, 0.98, 0), (0.09, 0.3, 0.2), "gold")
    m.ellipsoid(p + V(0.06, 0.99, 0), (0.06, 0.22, 0.14), "brass_d")
    return ruled(m, masonry({"brick"}, 0.24, 0.12), roofing({"slate"}, 0.1, 0.2), planks({"bark", "wood"}, 0.13))


def draughty():
    """Tall and thin, with a gap under the door and one under the roof. She chose it for the gaps."""
    m = KModel()
    slab(m, 1.16, "slate")
    y = 0.12
    g = rng(7)
    for i in range(3):                                       # three floors, none of which had been told about the others
        a = (0.1, -0.13, 0.12)[i]
        dx = (0, 0.07, -0.05)[i]
        R = rot(yaw=a, roll=(0.02, -0.05, 0.05)[i])
        w = (0.72, 0.66, 0.6)[i]
        m.box((dx, y + 0.36, dx), (w, 0.35, w), "moond" if i % 2 else "gloam", R=R, r=0.02)
        m.box((dx, y + 0.73, dx), (w + 0.07, 0.035, w + 0.07), "bark", R=R, r=0.01)
        for s in (-1, 1):
            m.box(V(dx, y + 0.36, dx) + R @ V(w, 0, s * w), (0.045, 0.36, 0.045), "bark", R=R, r=0.01)
            m.box(V(dx, y + 0.36, dx) + R @ V(s * w, 0, w), (0.045, 0.36, 0.045), "bark", R=R, r=0.01)
        for ax in (0, 1):
            for s in ((-1, 1) if i == 1 else (0.35,) if i == 0 and ax else (0,) if i else ()):
                c = V(dx, y + 0.4, dx) + R @ (V(w, 0, s * 0.3) if ax == 0 else V(s * 0.3, 0, w))
                hs = (0.03, 0.17, 0.12) if ax == 0 else (0.12, 0.17, 0.03)
                m.box(c, tuple(h + 0.035 for h in hs), "bark", R=R, r=0.01)
                m.box(c + R @ (V(0.03, 0, 0) if ax == 0 else V(0, 0, 0.03)), hs, "cyan" if (i + ax) % 2 else "ice2", R=R, r=0.01)
        y += 0.76
    door(m, 0.0, 0.18, 0.36, "x", 0.73, "plum2", "bark", 0.18)
    for i in range(7):                                       # a hat of a roof, and the point has fallen over
        r = 0.88 * (1 - i / 7) ** 0.9 + 0.06
        m.box((-0.05 + 0.03 * i, y + 0.05 + i * 0.13, -0.05), (r, 0.075, r), "plum2", R=rot(yaw=0.1 + i * 0.05), r=0.03)
    p = V(0.14, y + 0.96, -0.05)
    m.capsule(p, p + V(0.16, 0.2, 0.05), 0.07, 0.05, "plum2")
    m.capsule(p + V(0.16, 0.2, 0.05), p + V(0.36, 0.1, 0.12), 0.05, 0.02, "plum2")
    m.sphere(p + V(0.4, 0.07, 0.13), 0.05, "ice2")
    for i in range(5):                                       # what comes out of the gaps
        t = i * 1.3 + 0.4
        m.capsule((0.85 * math.cos(t), 0.5 + i * 0.42, 0.85 * math.sin(t)), (1.0 * math.cos(t + 0.5), 0.58 + i * 0.42, 1.0 * math.sin(t + 0.5)), 0.045, 0.01, "ice2")
    m.box((0.95, 0.24, 0.72), (0.06, 0.2, 0.15), "marble", R=rot(roll=0.1), r=0.06)
    return ruled(m, planks({"gloam", "moond"}, 0.16), roofing({"plum2"}, 0.13, 0.2))


def potty():
    """An upturned flowerpot. It is large. It is the inhabitant who is small."""
    m = KModel()
    m.cyl((0, 0.02, 0), (0, 0.12, 0), 1.24, "moss", r2=1.16)
    m.cyl((0, 0.1, 0), (0, 1.0, 0), 0.92, "pumpkin", r2=0.68)
    m.cyl((0, 0.1, 0), (0, 0.36, 0), 1.0, "pumpkin", r2=0.97)
    m.cyl((0, 0.97, 0), (0, 1.02, 0), 0.66, "roof2")
    m.cyl((0, 0.98, 0), (0, 1.26, 0), 0.17, "metal")
    d = DIAG
    m.box(d * 0.99 + V(0, 0.29, 0), (0.04, 0.22, 0.12), "bark", R=FACE, r=0.05)
    m.box(d * 1.015 + V(0, 0.28, 0), (0.04, 0.18, 0.085), "teal2", R=FACE, r=0.04)
    m.sphere(d * 1.07 + V(0, 0.28, 0) + FACE[:, 2] * 0.045, 0.018, "gold")
    for t, y in ((-0.62, 0.62), (0.62, 0.62), (0.0, 0.76)):
        e = V(math.cos(0.785 + t), 0, math.sin(0.785 + t))
        r = 0.92 - 0.27 * (y - 0.1)
        m.sphere(e * (r - 0.02) + V(0, y, 0), 0.105, "bark")
        m.sphere(e * (r + 0.03) + V(0, y, 0), 0.08, "amber")
    for i, (x, z, h, c) in enumerate(((-0.6, 0.98, 1.5, "rose"), (1.02, -0.5, 1.2, "sunny"), (-0.98, 0.42, 0.9, "violet"))):   # ordinary flowers
        m.capsule((x, 0.06, z), (x * 1.05, h, z * 1.05), 0.035, 0.03, "leaf")
        m.ellipsoid((x + 0.12, h * 0.4, z + 0.04), (0.17, 0.035, 0.08), "leaf", R=rot(roll=0.5))
        for k in range(8):
            t = k * TAU / 8
            m.ellipsoid(V(x * 1.05, h, z * 1.05) + d * 0.03 + FACE[:, 2] * math.cos(t) * 0.14 + V(0, math.sin(t) * 0.14, 0), (0.085, 0.085, 0.085), c)
        m.sphere(V(x * 1.05, h, z * 1.05) + d * 0.08, 0.085, "gold")
    for x, z in ((0.62, 1.0), (0.98, 0.36)):                 # two mushrooms, for sitting on
        m.cyl((x, 0.08, z), (x, 0.24, z), 0.05, "cream")
        m.ellipsoid((x, 0.26, z), (0.15, 0.09, 0.15), "roof2")
    m.capsule((-0.1, 0.1, 1.12), (-0.1, 0.4, 1.12), 0.018, None, "metal")     # a teaspoon, for a gate
    m.ellipsoid((-0.1, 0.48, 1.12), (0.07, 0.1, 0.025), "metal")
    return m


def bookhouse():
    """He meant to build it from bricks. Then he thought of what he had more of."""
    m = KModel()
    slab(m, 1.2)
    cols = ("roof2", "navy", "plum2", "leaf", "crust", "teal2", "violet", "bark")
    g = rng(21)
    y = 0.12
    for i in range(6):
        h = (0.15, 0.13, 0.17, 0.12, 0.15, 0.12)[i]
        a, w, dp = (0.05, -0.09, 0.07, -0.04, 0.11, -0.06)[i], 0.98 - 0.03 * i, 0.86 - 0.02 * i
        R = rot(yaw=a)
        c = V(0, y + h, 0)
        m.box(c, (w - 0.05, h - 0.03, dp - 0.05), "paper2", R=R, r=0.01)     # the pages
        m.box(c + V(0, h - 0.025, 0), (w, 0.03, dp), cols[i], R=R, r=0.01)
        m.box(c - V(0, h - 0.025, 0), (w, 0.03, dp), cols[i], R=R, r=0.01)
        sd = 1 if i % 2 else -1
        m.box(c + R @ V(0, 0, sd * dp), (w, h, 0.045), cols[i], R=R, r=0.03)
        if sd > 0:
            for x in (-0.6, 0.6):
                m.box(c + R @ V(x, 0, dp + 0.035), (0.03, h - 0.01, 0.03), "gold", R=R, r=0.01)
            m.box(c + R @ V(0, 0, dp + 0.035), (0.3, 0.035, 0.03), "gold", R=R, r=0.01)
        y += h * 2
    for s in (-1, 1):                                        # an open book makes a decent roof
        n = unit(V(0, 0.86, s * 0.6))
        R = np.stack([V(1, 0, 0), n, np.cross(V(1, 0, 0), n)], 1).astype(f32)
        m.box(V(0, y + 0.3, s * 0.52), (1.12, 0.035, 0.68), "roof", R=R, r=0.02)
        m.box(V(0, y + 0.22, s * 0.5), (1.04, 0.05, 0.62), "paper2", R=R, r=0.02)
    m.capsule((-1.13, y + 0.66, 0), (1.13, y + 0.66, 0), 0.065, None, "gold")
    m.box((1.0, y - 0.1, 0.9), (0.03, 0.34, 0.07), "roof2", R=rot(roll=0.06), r=0.01)   # so as not to lose one's place
    for i in range(4):
        m.box((0.98, y + 0.05 + 0.13 * i, 0), (0.03, 0.065, 0.6 - 0.15 * i), "paper2", r=0.01)
    door(m, 0.28, 0.19, 0.38, "x", 1.0, "wood")
    window(m, (1.0, 1.3, -0.36), "x", "amber", 0.18, 0.18)
    for x in (-0.44, 0.44):
        window(m, (x, 1.02, 0.95), "z", "amber", 0.19, 0.2)
    for i in range(3):                                       # and three that he is still reading
        m.box((0.74, 0.18 + 0.1 * i, 1.08), (0.2 - 0.02 * i, 0.045, 0.14), cols[(i * 3 + 1) % 8], R=rot(yaw=0.3 * i), r=0.01)
    m.cyl((-0.5, y + 0.3, -0.3), (-0.5, y + 0.98, -0.3), 0.1, "brick")
    return ruled(m, planks({"wood"}, 0.1))


def teahouse():
    """A teapot with a door in it. The tea comes out of the same place as it always did."""
    m = KModel()
    slab(m, 1.14, "wood")
    m.ellipsoid((0, 0.82, 0), (0.98, 0.74, 0.98), "teal2")
    m.cyl((0, 0.1, 0), (0, 0.24, 0), 0.72, "teal2", r2=0.8)
    m.torus((0, 0.84, 0), 0.975, 0.035, "gold")
    for i, (ca, sa) in enumerate(ring(10, 1.0, 0.1)):
        m.sphere((ca * 0.955, 1.02, sa * 0.955), 0.06, "cream" if i % 2 else "rose")
    m.cyl((0, 1.46, 0), (0, 1.56, 0), 0.52, "gold", r2=0.5)
    m.ellipsoid((0, 1.55, 0), (0.48, 0.2, 0.48), "teal2")
    m.sphere((0, 1.83, 0), 0.13, "rose")
    m.torus((0, 1.72, 0), 0.07, 0.03, "gold")
    s = V(0.7071, 0, -0.7071)                                # the spout goes to the right, the handle to the left
    p = V(0, 0, 0)
    pts = [p + s * 0.82 + V(0, 0.62, 0), p + s * 1.12 + V(0, 0.76, 0), p + s * 1.27 + V(0, 1.06, 0), p + s * 1.48 + V(0, 1.34, 0)]
    for a, b, r1, r2 in ((0, 1, 0.24, 0.17), (1, 2, 0.17, 0.12), (2, 3, 0.12, 0.09)):
        m.capsule(pts[a], pts[b], r1, r2, "teal2", k=0.06)
    m.torus(pts[3], 0.085, 0.03, "gold", axis=tuple(s + V(0, 1.2, 0)))
    h = -s
    prev = None
    for i in range(9):
        t = -1.15 + i * 0.29
        q = h * (0.9 + 0.46 * math.cos(t)) + V(0, 0.86 + 0.5 * math.sin(t), 0)
        if prev is not None:
            m.capsule(prev, q, 0.075, None, "gold")
        prev = q
    d = DIAG
    m.box(d * 0.88 + V(0, 0.52, 0), (0.12, 0.38, 0.23), "gold", R=FACE, r=0.1)
    m.box(d * 0.94 + V(0, 0.5, 0), (0.09, 0.34, 0.18), "roof2", R=FACE, r=0.08)
    m.sphere(d * 1.05 + V(0, 0.48, 0) + FACE[:, 2] * 0.1, 0.03, "gold")
    m.box(d * 1.08 + V(0, 0.1, 0), (0.16, 0.05, 0.28), "stone_l", R=FACE, r=0.03)
    for t in (-0.66, 0.66):
        e = V(math.cos(0.785 + t), 0, math.sin(0.785 + t))
        m.sphere(e * 0.86 + V(0, 0.66, 0), 0.18, "gold")
        m.sphere(e * 0.93 + V(0, 0.66, 0), 0.145, "amber")
    for x, z, c in ((0.3, 1.08, "rose"), (1.06, 0.24, "cream")):            # cups, big enough to sit in
        m.cyl((x, 0.14, z), (x, 0.3, z), 0.09, c, r2=0.14)
        m.torus((x, 0.3, z), 0.13, 0.016, "gold")
    return ruled(m, planks({"wood"}, 0.16))


def airhouse():
    """It is moored to four pegs. The pegs have been told how important they are."""
    m = KModel()
    m.box((0, 0.05, 0), (1.18, 0.06, 1.18), "moss", r=0.05)
    m.box((0, 0.72, 0), (0.56, 0.3, 0.56), "straw", r=0.05)                 # a basket, with a window box
    m.box((0, 1.04, 0), (0.62, 0.05, 0.62), "bark", r=0.02)
    m.box((0, 0.44, 0), (0.6, 0.04, 0.6), "bark", r=0.02)
    door(m, 0.12, 0.16, 0.24, "x", 0.57, "navy", "bark", 0.46)
    window(m, (0.0, 0.76, 0.57), "z", "amber", 0.24, 0.14)
    for q in range(5):
        m.sphere((-0.24 + 0.12 * q, 0.6, 0.68), 0.055, ("rose", "sunny")[q % 2])
    for i in range(3):                                       # steps, for as long as there is a ground
        m.box((0.76 + 0.13 * i, 0.38 - 0.12 * i, 0.12), (0.08, 0.025, 0.18), "wood", r=0.01)
    c = V(0, 2.46, 0)
    m.ellipsoid(c, (1.02, 1.1, 1.02), "cream")
    m.cyl((0, 1.5, 0), (0, 2.0, 0), 0.36, "cream", r2=0.86, k=0.1)
    m.cyl((0, 1.42, 0), (0, 1.66, 0), 0.2, "bark", r2=0.42)
    m.sphere((0, 1.3, 0), 0.09, "amber")
    m.capsule((0, 3.5, 0), (0, 3.86, 0), 0.02, None, "gold")
    m.box((0.0, 3.76, 0.14), (0.015, 0.09, 0.14), "roof2", r=0.01)
    for sx in (-1, 1):
        for sz in (-1, 1):
            m.capsule((0.56 * sx, 1.05, 0.56 * sz), (0.4 * sx, 1.72, 0.4 * sz), 0.018, None, "straw")
            m.capsule((0.6 * sx, 1.02, 0.6 * sz), (1.05 * sx, 0.12, 1.05 * sz), 0.018, None, "straw")
            m.cyl((1.05 * sx, 0.04, 1.05 * sz), (1.08 * sx, 0.24, 1.08 * sz), 0.045, "wood")
            m.sphere((0.62 * sx, 0.6, 0.62 * sz), 0.09, "sand")
    for c_ in ("teal2", "roof2"):
        m.sphere(c, 0.02, c_)
    return ruled(m, gores({"cream"}, 1.45, ("roof2", "cream", "teal2", "cream"), 12, 0.26), planks({"straw"}, 0.09))


# ---------------------------------------------------------------- and what stands between them
def plot():
    """Four sticks and a string. It is a house, for those who know how to look."""
    m = KModel()
    c = 1.15
    for sx in (-1, 1):
        for sz in (-1, 1):
            m.capsule((c * sx, 0, c * sz), (c * sx, 0.44, c * sz), 0.045, 0.038, "wood")
            m.sphere((c * sx, 0.47, c * sz), 0.055, "roof2")
    for s in (-1, 1):
        m.capsule((-c, 0.34, c * s), (c, 0.34, c * s), 0.016, None, "cream")
        m.capsule((c * s, 0.34, -c), (c * s, 0.34, c), 0.016, None, "cream")
    m.capsule((0.0, 0, 0.0), (0.0, 0.78, 0.0), 0.045, None, "wood")
    m.box(DIAG * 0.05 + V(0, 0.76, 0), (0.03, 0.17, 0.27), "crumb", R=FACE, r=0.02)
    for y in (0.82, 0.72):
        m.box(DIAG * 0.085 + V(0, y, 0), (0.01, 0.018, 0.18), "dark", R=FACE, r=0.004)
    return m


def scaffold():
    """Somebody is moving in."""
    m = KModel()
    slab(m, 1.2)
    for x in (-1.05, 0, 1.05):
        for z in (-1.05, 0, 1.05):
            if x or z:
                m.capsule((x, 0.1, z), (x, 1.9, z), 0.04, None, "wood")
    for y in (0.75, 1.45):
        for s in (-1.05, 1.05):
            m.box((0, y, s), (1.14, 0.03, 0.17), "plank", r=0.01)
            m.box((s, y, 0), (0.17, 0.03, 1.14), "plank", r=0.01)
    m.capsule((1.08, 0.1, -1.0), (1.08, 0.75, 0.0), 0.03, None, "wood")
    m.capsule((-1.0, 0.75, 1.08), (0.0, 1.45, 1.08), 0.03, None, "wood")
    m.box((0, 0.5, 0), (0.8, 0.4, 0.8), "cloth", r=0.12)
    m.ellipsoid((0, 1.0, 0), (0.86, 0.5, 0.86), "cloth", k=0.1)
    m.capsule((1.24, 0.1, 0.5), (1.12, 1.6, 0.5), 0.03, None, "bark")                      # a ladder
    m.capsule((1.24, 0.1, 0.8), (1.12, 1.6, 0.8), 0.03, None, "bark")
    for i in range(6):
        y = 0.3 + 0.22 * i
        m.capsule((1.235 - 0.08 * (y - 0.1), y, 0.5), (1.235 - 0.08 * (y - 0.1), y, 0.8), 0.022, None, "bark")
    m.box((0.55, 0.8, 1.2), (0.16, 0.05, 0.08), "metal", r=0.02)
    return ruled(m, planks({"plank"}, 0.09))


def office():
    """The Registry of Places. The registrar has brought the desk herself."""
    m = KModel()
    m.box((0, 0.06, 0), (0.86, 0.05, 0.86), "plank", r=0.02)
    bx(m, 0, 0.36, 0.1, 0.46, 0.26, 0.2, "wood", r=0.02)
    bx(m, 0, 0.64, 0.1, 0.54, 0.035, 0.26, "bark", r=0.01)
    for x in (-0.27, 0.27):
        bx(m, x, 0.4, 0.32, 0.16, 0.13, 0.02, "wood_l", r=0.01)
        m.sphere(Q(x, 0.4, 0.35), 0.026, "gold")
    for i in range(5):
        bx(m, -0.32 + 0.01 * i, 0.69 + 0.028 * i, 0.08, 0.14, 0.012, 0.1, "paper2" if i % 2 else "crumb", r=0.004)
    m.cyl(Q(0.0, 0.67, 0.16), Q(0.0, 0.76, 0.16), 0.045, "navy")
    m.capsule(Q(0.0, 0.76, 0.16), Q(0.1, 0.98, 0.1), 0.012, 0.025, "cream")
    m.cyl(Q(0.3, 0.67, 0.12), Q(0.3, 0.72, 0.12), 0.09, "roof2")                            # the stamp
    m.capsule(Q(0.3, 0.72, 0.12), Q(0.3, 0.84, 0.12), 0.03, 0.045, "wood")
    m.capsule(Q(0, 0.1, -0.5), Q(0, 2.0, -0.42), 0.04, None, "wood")
    top = Q(0, 0, -0.42)                                     # the umbrella belongs to the office
    m.cyl(top + V(0, 1.74, 0), top + V(0, 2.14, 0), 0.98, "cream", r2=0.04)
    for i in range(8):
        a = i * TAU / 8 + 0.3927
        m.sphere(top + V(math.cos(a) * 0.96, 1.74, math.sin(a) * 0.96), 0.045, "gold")
    m.sphere(Q(0, 2.16, -0.42), 0.06, "gold")
    bx(m, 0, 0.33, 0.36, 0.3, 0.1, 0.012, "crumb", r=0.01)

    def slices(P_, nr, names):
        a = ((np.arctan2(P_[:, 2] - top[2], P_[:, 0] - top[0]) + 0.3927) % TAU) / TAU * 8
        return [("navy" if int(a[i]) % 2 else "cream") if nm == "cream" and P_[i, 1] > 1.6 else nm for i, nm in enumerate(names)]
    return ruled(m, slices, planks({"plank"}, 0.12))


def notice(n=4):
    m = KModel()
    for x in (-0.44, 0.44):
        m.capsule(Q(x, 0), Q(x, 1.0), 0.05, None, "bark")
    bx(m, 0, 0.74, 0, 0.54, 0.3, 0.035, "wood", r=0.02)
    bx(m, 0, 1.08, 0.03, 0.64, 0.035, 0.12, "roof2", r=0.01)
    g = rng(2)
    for i in range(n):
        x, y = -0.34 + 0.23 * i, 0.74 + g.uniform(-0.1, 0.1)
        bx(m, x, y, 0.05, 0.09, 0.115, 0.008, ("paper2", "crumb", "cream")[i % 3], roll=g.uniform(-0.15, 0.15), r=0.004)
        m.sphere(Q(x, y + 0.09, 0.065), 0.02, ("rose", "sunny", "cyan")[i % 3])
    return ruled(m, planks({"wood"}, 0.13))


def monument(n=0):
    """The square needed something in the middle. It became a goat."""
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.16, 0), 0.62, "stone", r2=0.58)
    m.cyl((0, 0.16, 0), (0, 0.5, 0), 0.4, "marble", r2=0.36)
    m.cyl((0, 0.5, 0), (0, 0.58, 0), 0.46, "stone_l")
    if n:
        c = V(0, 1.0, 0)
        ax, sd = unit(V(1, 0, -1)), unit(V(1, 0, 1))
        m.capsule(c - ax * 0.22, c + ax * 0.2, 0.19, 0.2, "brass")
        for a in (-0.24, 0.2):
            for s in (-1, 1):
                m.capsule(c + ax * a + sd * 0.1 * s, c + ax * (a + 0.02) + sd * 0.12 * s + V(0, -0.42, 0), 0.055, 0.04, "brass")
        h = c + ax * 0.42 + V(0, 0.3, 0)
        m.capsule(c + ax * 0.2 + V(0, 0.08, 0), h, 0.12, 0.1, "brass")
        m.capsule(h, h + ax * 0.2 + V(0, -0.06, 0), 0.11, 0.07, "brass")
        m.capsule(h + ax * 0.16 + V(0, -0.1, 0), h + ax * 0.14 + V(0, -0.3, 0), 0.05, 0.01, "brass_l")
        for s in (-1, 1):
            m.capsule(h + sd * 0.06 * s + V(0, 0.08, 0), h - ax * 0.12 + sd * 0.12 * s + V(0, 0.26, 0), 0.04, 0.03, "brass_l")
            m.capsule(h - ax * 0.12 + sd * 0.12 * s + V(0, 0.26, 0), h - ax * 0.28 + sd * 0.16 * s + V(0, 0.18, 0), 0.03, 0.012, "brass_l")
        m.capsule(c - ax * 0.38 + V(0, 0.08, 0), c - ax * 0.5 + V(0, 0.22, 0), 0.05, 0.02, "brass_l")
        m.torus(c + ax * 0.3 + V(0, 0.14, 0), 0.17, 0.03, "gold", axis=tuple(ax + V(0, 0.8, 0)))
    else:
        for i in range(3):
            m.box((0.1 * i - 0.1, 0.66, 0.05 * i), (0.12, 0.08, 0.1), "stone", R=rot(yaw=i), r=0.03)
    return m


def garland(c=0):
    """A pole with flags. The next pole is on somebody else's ground."""
    m = KModel()
    m.capsule(Q(0, 0), Q(0, 1.7), 0.045, 0.035, "wood")
    m.sphere(Q(0, 1.76), 0.07, "gold")
    cs = ("rose", "sunny", "cyan", "violet", "leaf2")
    for s in (-1, 1):
        for i in range(5):
            t0, t1 = i / 5, (i + 1) / 5
            f = lambda t: Q(s * t * 0.78, 1.62 - 0.42 * t - 0.14 * math.sin(t * 3.14), 0)
            m.capsule(f(t0), f(t1), 0.012, None, "cream")
            q = f((t0 + t1) / 2)
            m.box(q + V(0, -0.09, 0), (0.012, 0.075, 0.055), cs[(i + c + (s > 0)) % 5], R=F, r=0.01)
    return m


def table():
    m = KModel()
    for x in (-0.7, 0.7):
        for z in (-0.2, 0.2):
            m.capsule(Q(x, 0, z), Q(x, 0.4, z), 0.04, None, "wood")
    bx(m, 0, 0.43, 0, 0.86, 0.035, 0.34, "plank", r=0.01)
    bx(m, 0, 0.45, 0, 0.5, 0.035, 0.36, "cream", r=0.01)
    m.ellipsoid(Q(-0.36, 0.55, 0.05), (0.1, 0.085, 0.17), "crust", R=F)
    m.sphere(Q(0.05, 0.56, 0.02), 0.11, "teal2")
    m.capsule(Q(0.12, 0.55, 0.05), Q(0.24, 0.62, 0.08), 0.03, 0.018, "teal2")
    m.sphere(Q(0.05, 0.68, 0.02), 0.03, "gold")
    for x, c in ((0.36, "rose"), (0.48, "sunny"), (0.42, "leaf2")):
        m.sphere(Q(x, 0.53 + (0.08 if c == "leaf2" else 0), 0.05 - (0.03 if c == "leaf2" else 0)), 0.065, c)
    m.cyl(Q(-0.1, 0.48, 0.2), Q(-0.1, 0.56, 0.2), 0.04, "marble")
    return m


def jetty():
    m = KModel()
    for i in range(7):
        m.box((0, 0.2, -0.9 + 0.3 * i), (0.42, 0.03, 0.13), "plank" if i % 2 else "plank_d", R=rot(yaw=0.03 * (i % 3 - 1)), r=0.01)
    for z in (-0.95, 0, 0.95):
        for x in (-0.42, 0.42):
            m.capsule((x, -0.05, z), (x, 0.42, z), 0.05, 0.045, "bark")
    m.torus((0.42, 0.34, 0.95), 0.08, 0.022, "straw")
    return m


def goatseat():
    """The Mayor's stone. It is the highest point on the island, so there has never been an election."""
    m = KModel()
    m.ellipsoid((0, 0.14, 0), (0.7, 0.26, 0.62), "stone")
    m.ellipsoid((-0.1, 0.34, -0.06), (0.48, 0.24, 0.44), "stone")
    m.ellipsoid((-0.06, 0.5, -0.04), (0.4, 0.1, 0.36), "moss")
    g = rng(5)
    for i in range(7):
        t = g.uniform(0, TAU)
        m.sphere((math.cos(t) * 0.62, 0.1, math.sin(t) * 0.56), 0.07, "leaf")
    return m


def parcel():
    """Everything that somebody owns, with a string round it."""
    m = KModel()
    bx(m, 0, 0.24, 0, 0.34, 0.22, 0.24, "hide", r=0.04)
    bx(m, 0, 0.24, 0, 0.35, 0.035, 0.25, "dark", r=0.01)
    bx(m, 0.02, 0.55, 0, 0.25, 0.1, 0.19, "teal2", r=0.03, roll=0.06)
    m.capsule(Q(-0.24, 0.62, 0.04), Q(-0.28, 1.02, 0), 0.03, None, "wood")
    m.ellipsoid(Q(-0.28, 1.04, 0), (0.14, 0.06, 0.14), "sunny")
    m.sphere(Q(0.12, 0.74, 0.02), 0.11, "metal")
    m.capsule(Q(0.2, 0.74, 0.04), Q(0.31, 0.82, 0.06), 0.03, 0.018, "metal")
    for x in (-0.06, 0.06):
        m.capsule(Q(x, 0.44, 0.25), Q(x * 1.3, 0.5, 0.27), 0.016, None, "gold")
    return m


def arms(kind=0):
    """A weapon with nobody holding it. It stands on its point in the air and does not know what to do."""
    m = KModel()
    if kind == 0:  # a longsword
        m.box((0, 0.62, 0), (0.075, 0.46, 0.022), "metal_l", r=0.02); m.box((0, 0.62, 0), (0.016, 0.42, 0.03), "metal", r=0.01); m.box((0, 0.14, 0), (0.045, 0.07, 0.02), "metal_l", r=0.02)
        m.box((0, 1.1, 0), (0.26, 0.04, 0.05), "gold", r=0.02); m.capsule((0, 1.12, 0), (0, 1.36, 0), 0.04, None, "wood_d"); m.sphere((0, 1.42, 0), 0.07, "gold")
    elif kind == 1:  # an axe
        m.capsule((0, 0.08, 0), (0, 1.4, 0), 0.036, None, "wood"); m.box((0.17, 1.12, 0), (0.15, 0.2, 0.03), "metal_l", r=0.06); m.box((0.3, 1.12, 0), (0.03, 0.26, 0.022), "metal_l", r=0.02); m.box((-0.1, 1.12, 0), (0.07, 0.08, 0.04), "metal", r=0.02); m.sphere((0, 0.08, 0), 0.05, "gold")
    elif kind == 2:  # a mace with spikes
        m.capsule((0, 0.1, 0), (0, 0.96, 0), 0.036, None, "wood_d"); m.sphere((0, 1.14, 0), 0.19, "metal")
        for i in range(8):
            a = i / 8 * TAU; m.capsule((math.cos(a) * 0.17, 1.14 + math.sin(a) * 0.17, 0), (math.cos(a) * 0.29, 1.14 + math.sin(a) * 0.29, 0), 0.028, None, "metal_l")
        m.capsule((0, 1.14, 0.12), (0, 1.14, 0.3), 0.03, None, "metal_l"); m.sphere((0, 0.1, 0), 0.05, "gold")
    else:  # a halberd
        m.capsule((0, 0.04, 0), (0, 1.62, 0), 0.03, None, "wood"); m.box((0, 1.78, 0), (0.05, 0.16, 0.022), "metal_l", r=0.03); m.box((0.15, 1.46, 0), (0.12, 0.14, 0.024), "metal_l", r=0.05); m.box((-0.13, 1.5, 0), (0.1, 0.03, 0.02), "metal_l", r=0.02); m.box((0, 1.3, 0), (0.06, 0.1, 0.05), "roof", r=0.02)
    return m


def big(name, k):
    """The same thing, seen by somebody who is eleven centimetres tall."""
    def make():
        m = base.P[name][0]()
        for p in m.prims:
            p.a = np.asarray(p.a, f32) * k
            p.b = None if p.b is None else np.asarray(p.b, f32) * k
            p.r, p.k = tuple(x * k for x in p.r), p.k * k
        return m
    return make


def straw(m, x, z, h, lean, turn, w=0.085, mat="leaf"):
    """One blade of grass, as thick as an arm and as tall as a house."""
    n, q = 9, None
    for i in range(n + 1):
        t = i / n
        d = lean * t * t
        c = V(x + math.cos(turn) * d, h * (t - 0.18 * t * t * abs(lean)), z + math.sin(turn) * d)
        if q is not None:
            r = w * (1 - 0.82 * t)
            m.capsule(q, c, r + w * 0.09, max(r, 0.014), mat, k=0.02)
        q = c
    return q


def grassblades(kind=0):
    m = KModel()
    g = rng(90 + kind)
    for i in range(7 if kind == 0 else 5):
        a = i * 2.4 + g.uniform(-0.3, 0.3)
        r = 0.08 + 0.05 * i
        tip = straw(m, math.cos(a) * r, math.sin(a) * r, g.uniform(1.5, 2.9) * (1 if kind == 0 else 0.8), g.uniform(0.35, 1.0), a, 0.09, ("lf", "lime", "leaf")[i % 3])
        if kind == 1 and i < 3:
            m.sphere(tip + V(0, -0.06, 0), 0.11, "cyan"); m.sphere(tip + V(-0.03, 0.0, 0.05), 0.035, "moon")
    return m


def bigclover():
    m = KModel()
    g = rng(5)
    for i in range(4):
        a = i * 1.7 + 0.5
        x, z, h = math.cos(a) * 0.3, math.sin(a) * 0.3, 0.75 + 0.32 * i
        m.capsule((x * 0.3, 0, z * 0.3), (x, h, z), 0.045, 0.035, "vine")
        for j in range(3 if i != 3 else 4):
            b = j * TAU / (3 if i != 3 else 4) + a
            c = V(x + math.cos(b) * 0.24, h + 0.02, z + math.sin(b) * 0.24)
            m.ellipsoid(c, (0.22, 0.045, 0.22), "lf" if i % 2 else "leaf")
            m.ellipsoid(c + V(-math.cos(b) * 0.05, 0.035, -math.sin(b) * 0.05), (0.09, 0.02, 0.09), "lime")
    return m


def bigdaisy():
    m = KModel()
    m.capsule((0, 0, 0), (0.12, 2.3, 0.05), 0.06, 0.05, "vine")
    for a, h in ((0.4, 0.5), (3.2, 0.9)):
        m.ellipsoid((math.cos(a) * 0.36, h, math.sin(a) * 0.36), (0.36, 0.04, 0.14), "leaf")
    c = V(0.14, 2.36, 0.08)
    for j in range(13):
        b = j * TAU / 13
        for t in (0.34, 0.52, 0.68):
            m.ellipsoid(c + V(math.cos(b) * t, 0.02 - t * 0.1, math.sin(b) * t), (0.12, 0.035, 0.12), "chalk" if j % 2 else "snow", k=0.03)
    m.ellipsoid(c + V(0, 0.05, 0), (0.26, 0.13, 0.26), "gold")
    return m


def buns(kind=1):
    """A tray of buns: pale, golden, or a tray of coal."""
    m = KModel()
    m.box((0, 0.07, 0), (0.46, 0.025, 0.36), "metal", r=0.02)
    for a, b, p, q in ((0, 0.36, 0.46, 0.02), (0, -0.36, 0.46, 0.02), (0.46, 0, 0.02, 0.36), (-0.46, 0, 0.02, 0.36)):
        m.box((a, 0.1, b), (p, 0.04, q), "metal_l", r=0.01)
    mat = ("crumb", "crust", "dark")[kind]
    for i in range(3):
        for j in range(2):
            c = V(-0.29 + i * 0.29, 0.17, -0.16 + j * 0.32)
            m.ellipsoid(c, (0.145, 0.115 if kind else 0.085, 0.14), mat)
            if kind == 1:
                m.ellipsoid(c + V(0, 0.09, 0), (0.07, 0.035, 0.07), "crumb"); m.sphere(c + V(0.02, 0.125, 0.01), 0.022, "chalk")
    return m


def bigdrum():
    m = KModel()
    m.cyl((0, 0.1, 0), (0, 0.86, 0), 0.62, "roof")
    for y in (0.12, 0.84):
        m.torus((0, y, 0), 0.62, 0.05, "gold")
    m.cyl((0, 0.86, 0), (0, 0.93, 0), 0.57, "cream")
    for i in range(16):
        a, b = i / 16 * TAU, (i + 0.5) / 16 * TAU
        m.capsule((math.cos(a) * 0.65, 0.16, math.sin(a) * 0.65), (math.cos(b) * 0.65, 0.8, math.sin(b) * 0.65), 0.02, None, "cream_l")
        m.capsule((math.cos(b) * 0.65, 0.8, math.sin(b) * 0.65), (math.cos(a + TAU / 16) * 0.65, 0.16, math.sin(a + TAU / 16) * 0.65), 0.02, None, "cream_l")
    for z, t in ((-0.16, 0.4), (0.2, -0.3)):
        m.capsule((-0.25, 0.98, z), (0.42, 1.06, z + t * 0.4), 0.028, None, "wood_l"); m.sphere((-0.27, 0.98, z), 0.065, "chalk")
    return m


def tier(kind=0):
    m = KModel()
    a, b = (("crumb", "jam"), ("rose", "chalk"), ("crust", "snow"))[kind]
    m.cyl((0, 0.02, 0), (0, 0.26, 0), 0.62, a); m.cyl((0, 0.22, 0), (0, 0.32, 0), 0.63, b)
    for i in range(14):
        t = i / 14 * TAU
        m.sphere((math.cos(t) * 0.6, 0.2 - 0.05 * (i % 3), math.sin(t) * 0.6), 0.075, b, k=0.04)
        if i % 2:
            m.sphere((math.cos(t) * 0.5, 0.36, math.sin(t) * 0.5), 0.05, ("rose", "jam", "gold")[kind])
    return m


VILLAGE = {
    "vi_loaf": (loaf, 200, 230, 62), "vi_boat": (keelup, 200, 200, 62), "vi_twin": (twin, 200, 210, 62), "vi_nock": (lamphouse, 190, 240, 62), "vi_drum": (drum, 200, 210, 62), "vi_star": (skyhouse, 200, 220, 62),
    "vi_forge": (spoonforge, 200, 240, 62), "vi_ghost": (draughty, 190, 290, 62), "vi_pot": (potty, 200, 180, 62), "vi_books": (bookhouse, 200, 240, 62), "vi_tea": (teahouse, 220, 200, 62), "vi_air": (airhouse, 190, 310, 62),
    "vi_plot": (plot, 180, 140, 56), "vi_build": (scaffold, 200, 230, 62), "vi_office": (office, 130, 160, 40), "vi_board": (notice, 90, 90, 22), "vi_stand": (monument, 90, 70, 28), "vi_goat": (L(monument, 1), 100, 120, 28),
    "vi_flags": (garland, 120, 116, 22), "vi_flags2": (L(garland, 2), 120, 116, 22), "vi_table": (table, 120, 70, 28), "vi_jetty": (jetty, 120, 90, 40), "vi_stone": (goatseat, 100, 70, 30), "vi_parcel": (parcel, 64, 84, 24),
    "vi_arm0": (L(arms, 0), 60, 110, 18), "vi_arm1": (L(arms, 1), 60, 110, 18), "vi_arm2": (L(arms, 2), 60, 110, 18), "vi_arm3": (L(arms, 3), 60, 130, 18),
    "vi_tier0": (L(tier, 0), 100, 70, 34), "vi_tier1": (L(tier, 1), 100, 70, 34), "vi_tier2": (L(tier, 2), 100, 70, 34), "vi_drums": (bigdrum, 110, 110, 34), "vi_blade": (L(grassblades, 0), 170, 210, 44), "vi_blade2": (L(grassblades, 1), 170, 190, 44), "vi_clover": (bigclover, 120, 130, 36), "vi_daisy": (bigdaisy, 130, 190, 36),
    "vi_bun0": (L(buns, 0), 80, 60, 24), "vi_bun1": (L(buns, 1), 80, 60, 24), "vi_bun2": (L(buns, 2), 80, 60, 24),
}
base.P.update(VILLAGE)
base.P.update({"vi_bigpot": (big("vi_pot", 2.0), 390, 350, 120), "vi_bigboot": (big("st_boot", 3.4), 190, 200, 60), "vi_bigpail": (big("st_bucket", 3.2), 190, 200, 60), "vi_bigcap": (big("shroom_b", 1.5), *(int(v_ * 1.55) for v_ in base.P["shroom_b"][1:]))})

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main(a[1:] or [*VILLAGE] if a[:1] == ["sheet"] else a)
