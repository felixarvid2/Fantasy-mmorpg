"""Costume headgear: drawn as a separate layer over bare-headed heroes, so any hat fits any class.
Each hat is rendered in 8 directions around an invisible head that cuts away what it would hide."""
import kit
from kit import *
from livehats import LIVE, live

RAMP = dict(
    steel=(250, 7, (0.25, 0.97), 0.02), dark=(270, 5, (0.14, 0.42), 0.03), gold=(82, 6, (0.4, 0.95), 0.13), wood=(55, 6, (0.26, 0.7), 0.08), white=(250, 6, (0.5, 0.99), 0.015),
    rose=(12, 6, (0.32, 0.85), 0.19), amber=(65, 6, (0.4, 0.93), 0.15), lime=(140, 6, (0.36, 0.92), 0.17), cyan=(215, 6, (0.38, 0.94), 0.13), violet=(305, 6, (0.34, 0.88), 0.18),
    fire=(42, 6, (0.45, 0.94), 0.18), skin=(60, 5, (0.45, 0.88), 0.07), straw=(90, 6, (0.45, 0.93), 0.1), navy=(262, 6, (0.18, 0.55), 0.09), moss=(130, 6, (0.25, 0.68), 0.1), pink=(355, 5, (0.55, 0.92), 0.12))
# the hats that do something have a palette of their own: one cannot have more than 94 colours at a time
RAMP2 = {**{k: (h, min(q, 5), l, c) for k, (h, q, l, c) in RAMP.items()}, **dict(storm=(250, 5, (0.42, 0.86), 0.03), foam=(230, 4, (0.76, 0.99), 0.02), water=(225, 5, (0.5, 0.92), 0.08), rock=(40, 4, (0.2, 0.52), 0.035), ghost=(260, 4, (0.74, 0.99), 0.03), skin=(60, 3, (0.6, 0.88), 0.07), violet=(305, 4, (0.4, 0.85), 0.18), navy=(262, 4, (0.18, 0.5), 0.09), moss=(130, 4, (0.28, 0.66), 0.1), straw=(90, 4, (0.5, 0.92), 0.1), white=(250, 4, (0.56, 0.99), 0.015))}
MATS = {k: Material(k, gain=0.88, bias=0.1, spec=0.2, shine=10) for k in RAMP2}
MATS.update(steel=Material("steel", gain=0.92, bias=0.04, spec=1.0, shine=18), gold=Material("gold", gain=0.92, bias=0.06, spec=1.0, shine=18), cyan=Material("cyan", gain=0.6, bias=0.4, spec=0.7), wood=Material("wood", gain=0.9, bias=0.08, bump=0.4, bump_freq=22.0))
YY = V(0, 1, 0)


def ears(m, a, b, h=0.17, w=0.075, z=0.14, lean=0.05):
    for s in (-1, 1):
        m.cyl((-0.01, 0.16, z * s), (-0.02, 0.2 + h, (z + lean) * s), w, a, k=0.015, r2=0.012)
        m.cyl((0.03, 0.17, z * s), (0.022, 0.17 + h, (z + lean * 0.9) * s), w * 0.6, b, r2=0.008)


def curve(m, pts, r0, r1, mat, k=0.01):
    n = len(pts) - 1
    for i in range(n):
        a, b = i / n, (i + 1) / n
        m.capsule(pts[i], pts[i + 1], r0 + (r1 - r0) * a, r0 + (r1 - r0) * b, mat, k=k)


def brim(m, r, y, mat, pitch=0.08, th=0.028):
    m.ellipsoid((-0.02, y, 0), (r, th, r), mat, R=rot(pitch=pitch))


def horns(m, mat, r=0.13, thick=0.06, turns=1.5, z=0.2, y=0.12):
    for s in (-1, 1):
        t = np.linspace(0, turns * math.pi, 12)
        curve(m, [(-0.02 - r * math.sin(a) * 0.9, y + r * (1 - math.cos(a)) * -0.6 + 0.08 * math.sin(a), (z + 0.035 * a) * s) for a in t], thick, 0.014, mat)


def hood(m, mat, r=0.262):
    m.ellipsoid((-0.05, 0.045, 0), (r, r, r + 0.005), mat)
    m.torus((0.075, 0.03, 0), 0.222, 0.036, mat, axis=(1, 0.18, 0), k=0.02)
    m.capsule((-0.12, -0.12, 0), (-0.13, -0.2, 0), 0.17, 0.15, mat, k=0.04)


def hat(m, n):
    if n in LIVE:
        return live(m, n)
    if n in ("cat", "cat2"):
        ears(m, "dark" if n == "cat2" else "amber", "violet" if n == "cat2" else "pink")
        m.torus((-0.02, 0.06, 0), 0.236, 0.014, "dark", axis=(0, 0.1, 1) if 0 else (1, 0.02, 0))
        if n == "cat2":
            for s in (-1, 1):
                m.sphere((0.0, 0.2, 0.2 * s), 0.03, "violet")
    elif n == "bunny":
        for s in (-1, 1):
            m.capsule((-0.01, 0.2, 0.09 * s), (-0.03, 0.5, (0.13 if s < 0 else 0.16) * s), 0.052, 0.06, "white", k=0.02)
            m.capsule((0.03, 0.24, 0.092 * s), (0.02, 0.48, (0.13 if s < 0 else 0.16) * s), 0.028, 0.034, "pink")
        m.capsule((-0.03, 0.5, 0.16), (0.07, 0.42, 0.25), 0.06, 0.04, "white", k=0.03)
        m.torus((-0.01, 0.05, 0), 0.238, 0.02, "rose", axis=(1, 0.02, 0))
    elif n == "straw":
        brim(m, 0.4, 0.13, "straw")
        m.ellipsoid((-0.02, 0.17, 0), (0.225, 0.14, 0.225), "straw", k=0.02)
        m.torus((-0.02, 0.165, 0), 0.224, 0.024, "rose")
        for r in (0.3, 0.36):
            m.torus((-0.02, 0.146, 0), r, 0.008, "wood", axis=rot(pitch=0.08) @ YY)
    elif n == "beanie":
        for i, c in enumerate(("rose", "amber", "lime", "cyan")):
            a = i * math.pi / 2
            m.ellipsoid((-0.02 + 0.06 * math.cos(a), 0.13, 0.06 * math.sin(a)), (0.2, 0.17, 0.2), c)
        m.torus((-0.02, 0.11, 0), 0.236, 0.026, "navy")
        m.capsule((-0.02, 0.28, 0), (-0.02, 0.37, 0), 0.016, None, "steel")
        for s in (-1, 1):
            m.ellipsoid((-0.02, 0.375, 0.11 * s), (0.036, 0.012, 0.11), "amber", R=rot(pitch=0.3 * s))
        m.sphere((-0.02, 0.38, 0), 0.028, "rose")
    elif n == "tophat":
        brim(m, 0.33, 0.14, "dark", 0.05, 0.024)
        m.cyl((-0.02, 0.14, 0), (-0.03, 0.44, 0), 0.2, "dark", r2=0.225)
        m.cyl((-0.02, 0.16, 0), (-0.022, 0.215, 0), 0.206, "violet", r2=0.209)
        m.sphere((0.17, 0.19, 0.08), 0.03, "gold")
    elif n == "pirate":
        for a in (0, 2.094, 4.189):
            c, s = math.cos(a + 1.047), math.sin(a + 1.047)
            m.ellipsoid((-0.02 + 0.2 * c, 0.21, 0.2 * s), (0.05, 0.11, 0.27), "navy", R=rot(yaw=-(a + 1.047)) @ rot(pitch=0.25))
        m.ellipsoid((-0.02, 0.16, 0), (0.24, 0.15, 0.24), "navy")
        m.sphere((0.225, 0.22, 0.09), 0.055, "white")
        m.box((0.25, 0.165, 0.09), (0.02, 0.022, 0.034), "white", r=0.01)
        curve(m, [(-0.1, 0.2, -0.2), (-0.2, 0.36, -0.26), (-0.32, 0.38, -0.26)], 0.03, 0.05, "rose", 0.03)
        m.torus((-0.02, 0.12, 0), 0.25, 0.02, "gold")
    elif n in ("wreath", "laurel"):
        for i in range(14):
            a = i / 14 * 2 * math.pi
            p = V(-0.02 + 0.235 * math.cos(a), 0.115 + 0.012 * math.cos(a), 0.235 * math.sin(a))
            if n == "laurel":
                if abs(a - math.pi * 0) > 0.3 and a < 6:
                    m.ellipsoid(p + V(0, 0.03, 0), (0.02, 0.06, 0.034), "gold", R=rot(yaw=-a) @ rot(roll=0.6 if a < math.pi else -0.6))
            else:
                m.sphere(p, 0.036, "moss")
                if i % 2 == 0:
                    c = ("rose", "white", "amber", "violet", "pink", "cyan", "white")[i // 2]
                    for q in range(5):
                        b = q * 1.2566
                        m.sphere(p * 1.06 + V(-math.sin(a) * 0.036 * math.cos(b), 0.02 + 0.036 * math.sin(b), math.cos(a) * 0.036 * math.cos(b)), 0.027, c)
                    m.sphere(p * 1.17 + V(0, 0.0, 0), 0.02, "gold")
        if n == "laurel":
            m.torus((-0.02, 0.11, 0), 0.235, 0.012, "gold")
    elif n == "phones":
        curve(m, [(-0.01, 0.06 + 0.245 * math.sin(a), 0.262 * math.cos(a)) for a in np.linspace(0.1, math.pi - 0.1, 12)], 0.026, 0.026, "dark")
        for s in (-1, 1):
            m.cyl((0, 0.0, 0.225 * s), (0, 0.0, 0.29 * s), 0.09, "steel")
            m.torus((0, 0.0, 0.29 * s), 0.055, 0.018, "cyan", axis=(0, 0, 1))
        curve(m, [(0.02, -0.06, 0.27), (0.13, -0.15, 0.22), (0.22, -0.15, 0.1)], 0.012, 0.012, "steel")
        m.sphere((0.225, -0.15, 0.09), 0.024, "rose")
    elif n == "chef":
        m.cyl((-0.02, 0.1, 0), (-0.02, 0.24, 0), 0.226, "white", r2=0.21)
        for i in range(7):
            a = i / 7 * 6.283
            m.sphere((-0.02 + 0.15 * math.cos(a), 0.33, 0.15 * math.sin(a)), 0.115, "white", k=0.02)
        m.sphere((-0.02, 0.38, 0), 0.15, "white", k=0.03)
    elif n == "miner":
        m.ellipsoid((-0.03, 0.09, 0), (0.262, 0.2, 0.262), "amber")
        brim(m, 0.31, 0.09, "amber", 0.1, 0.022)
        m.capsule((-0.2, 0.22, 0), (0.17, 0.25, 0), 0.028, None, "wood")
        m.cyl((0.2, 0.19, 0), (0.29, 0.2, 0), 0.066, "steel")
        m.sphere((0.29, 0.2, 0), 0.05, "cyan")
    elif n == "fishhat":
        m.ellipsoid((0.0, 0.2, 0), (0.33, 0.13, 0.14), "cyan")
        m.ellipsoid((0.02, 0.16, 0), (0.3, 0.1, 0.12), "white")
        for s in (-1, 1):
            m.capsule((-0.3, 0.2, 0), (-0.43, 0.2 + 0.12 * s, 0), 0.05, 0.03, "cyan", k=0.03)
            m.sphere((0.2, 0.225, 0.105 * s), 0.045, "white")
            m.sphere((0.225, 0.23, 0.135 * s), 0.024, "dark")
        m.ellipsoid((-0.03, 0.34, 0), (0.12, 0.07, 0.018), "cyan", R=rot(pitch=-0.3), k=0.02)
    elif n == "cogs":
        brim(m, 0.32, 0.14, "wood", 0.06, 0.026)
        m.cyl((-0.02, 0.14, 0), (-0.03, 0.37, 0), 0.2, "wood", r2=0.19)
        m.torus((-0.02, 0.17, 0), 0.204, 0.022, "gold")
        for c, r, mt in (((0.18, 0.28, 0.06), 0.075, "gold"), ((0.17, 0.22, -0.08), 0.052, "steel")):
            m.torus(c, r, 0.02, mt, axis=(1, 0.05, 0))
            for i in range(8):
                a = i * 0.785
                m.sphere((c[0], c[1] + (r + 0.02) * math.sin(a), c[2] + (r + 0.02) * math.cos(a)), 0.02, mt)
            m.sphere(c, 0.026, "cyan")
        m.capsule((-0.08, 0.36, -0.1), (-0.09, 0.47, -0.11), 0.034, None, "gold")
    elif n == "shroom":
        m.ellipsoid((-0.02, 0.14, 0), (0.38, 0.2, 0.38), "violet")
        m.ellipsoid((-0.02, 0.09, 0), (0.34, 0.08, 0.34), "white")
        for a, r, y, s in ((0.3, 0.27, 0.24, 0.055), (1.7, 0.22, 0.285, 0.065), (3.0, 0.27, 0.24, 0.05), (4.3, 0.24, 0.27, 0.06), (5.3, 0.3, 0.2, 0.045), (0.9, 0.1, 0.335, 0.05)):
            m.sphere((-0.02 + r * math.cos(a), y, r * math.sin(a)), s, "cyan")
    elif n == "frog":
        hood(m, "lime")
        for s in (-1, 1):
            m.sphere((0.05, 0.27, 0.13 * s), 0.085, "lime", k=0.02)
            m.sphere((0.11, 0.285, 0.135 * s), 0.054, "white")
            m.sphere((0.155, 0.29, 0.135 * s), 0.026, "dark")
            m.ellipsoid((0.17, 0.15, 0.13 * s), (0.02, 0.02, 0.035), "pink")
    elif n == "sprout":
        m.capsule((0, 0.2, 0), (-0.01, 0.35, 0.01), 0.02, 0.016, "moss")
        for s in (-1, 1):
            m.ellipsoid((-0.01, 0.4, 0.1 * s), (0.06, 0.025, 0.11), "lime", R=rot(roll=0.4 * s))
        m.sphere((0, 0.22, 0), 0.045, "wood", k=0.02)
    elif n == "slime":
        m.ellipsoid((-0.02, 0.3, 0), (0.2, 0.15, 0.2), "cyan")
        m.ellipsoid((-0.02, 0.22, 0), (0.235, 0.08, 0.235), "cyan", k=0.05)
        for s in (-1, 1):
            m.sphere((0.155, 0.3, 0.07 * s), 0.028, "dark")
            m.sphere((0.03, 0.42, 0.06 * s), 0.02, "cyan")
            m.capsule((-0.02, 0.42, 0.05 * s), (-0.02, 0.52, 0.09 * s), 0.012, None, "steel")
            m.sphere((-0.02, 0.53, 0.09 * s), 0.028, "amber")
        m.ellipsoid((0.08, 0.38, 0.07), (0.04, 0.03, 0.04), "white")
    elif n == "devil":
        for s in (-1, 1):
            curve(m, [(0.05, 0.18, 0.12 * s), (0.07, 0.27, 0.19 * s), (0.04, 0.35, 0.2 * s), (0.0, 0.41, 0.17 * s)], 0.055, 0.012, "rose")
            m.torus((0.05, 0.19, 0.125 * s), 0.05, 0.015, "dark", axis=(0.1, 1, 0.5 * s))
    elif n == "halo":
        m.torus((-0.04, 0.4, 0), 0.19, 0.028, "amber", axis=(-0.18, 1, 0))
        m.torus((-0.04, 0.4, 0), 0.19, 0.013, "white", axis=(-0.18, 1, 0))
        for s in (-1, 1):
            for i in range(3):
                m.capsule((-0.09, 0.1 - 0.05 * i, 0.22 * s), (-0.19, 0.2 - 0.075 * i, (0.38 - 0.03 * i) * s), 0.04, 0.02, "white")
    elif n in ("crown", "starhat"):
        g = "gold" if n == "crown" else "steel"
        y, r = (0.2, 0.15) if n == "crown" else (0.13, 0.236)
        m.torus((-0.02, y, 0), r, 0.026, g)
        if n == "crown":
            m.cyl((-0.02, y, 0), (-0.02, y + 0.09, 0), r + 0.012, g, r2=r + 0.03)
            for i in range(6):
                a = i * 1.047
                q = V(-0.02 + (r + 0.02) * math.cos(a), y + 0.09, (r + 0.02) * math.sin(a))
                m.cyl(q - V(0, 0.03, 0), q + V(0.02 * math.cos(a), 0.11, 0.02 * math.sin(a)), 0.055, g, r2=0.012)
                m.sphere(q + V(0.02 * math.cos(a), 0.11, 0.02 * math.sin(a)), 0.024, "rose" if i % 2 else "cyan")
        else:
            for z, h, c in ((0, 0.12, "amber"), (-0.12, 0.075, "cyan"), (0.12, 0.075, "cyan")):
                x = 0.21 - abs(z) * 0.45
                for i in range(5):
                    a = math.pi / 2 + i * 1.2566
                    m.cyl((x + 0.02, y + 0.05 + h * 0.5, z), (x + 0.02, y + 0.05 + h * 0.5 + h * math.sin(a), z + h * math.cos(a)), h * 0.4, c, r2=0.008, k=0.01)
    elif n == "visor":
        m.ellipsoid((-0.02, 0.02, 0), (0.29, 0.285, 0.285), "navy")
        m.ellipsoid((0.09, 0.0, 0), (0.215, 0.17, 0.225), "cyan")
        m.torus((0.1, 0.0, 0), 0.215, 0.026, "steel", axis=(1, 0.08, 0))
        for s in (-1, 1):
            m.cyl((-0.02, 0.0, 0.26 * s), (-0.02, 0.0, 0.32 * s), 0.07, "steel")
        m.capsule((-0.06, 0.28, 0.17), (-0.08, 0.46, 0.2), 0.014, 0.01, "steel")
        m.sphere((-0.08, 0.47, 0.2), 0.026, "rose")
    elif n == "jester":
        m.ellipsoid((-0.02, 0.09, 0), (0.25, 0.2, 0.255), "violet")
        m.torus((-0.02, 0.09, 0), 0.248, 0.03, "gold")
        for a, c in ((1.2, "rose"), (3.3, "cyan"), (5.2, "violet")):
            d = V(math.cos(a), 0, math.sin(a))
            curve(m, [V(-0.02, 0.2, 0) + d * 0.08, V(-0.02, 0.4, 0) + d * 0.19, V(-0.02, 0.4, 0) + d * 0.34, V(-0.02, 0.27, 0) + d * 0.4], 0.12, 0.03, c, 0.03)
            m.sphere(V(-0.02, 0.22, 0) + d * 0.41, 0.046, "gold")
    elif n == "ram":
        horns(m, "straw", 0.12, 0.066, 1.7, 0.21, 0.13)
        for i in range(9):
            a = i * 0.7
            m.sphere((-0.03 + 0.12 * math.cos(a) * (i % 3 > 0), 0.24 + 0.02 * (i % 2), 0.12 * math.sin(a) * (i % 3 > 0)), 0.075, "white", k=0.01)
    elif n == "moth":
        for s in (-1, 1):
            pts = [(0.09, 0.2, 0.07 * s), (0.13, 0.33, 0.13 * s), (0.14, 0.44, 0.22 * s), (0.11, 0.48, 0.33 * s)]
            curve(m, pts, 0.018, 0.01, "straw")
            for i in range(9):
                f = i / 8 * 2.99
                j = int(f)
                q = V(*pts[j]) * (1 - f + j) + V(*pts[j + 1]) * (f - j)
                L = 0.075 * math.sin((i + 1) / 10 * math.pi) + 0.02
                m.capsule(q, q + V(0, L * 0.7, L * 0.8 * s), 0.014, 0.007, "straw")
                m.capsule(q, q + V(0, -L * 0.7, L * 0.5 * s), 0.014, 0.007, "straw")
            m.sphere((0.11, 0.48, 0.33 * s), 0.03, "cyan")
        m.torus((-0.02, 0.1, 0), 0.24, 0.02, "white")
    elif n == "fin":
        hood(m, "navy")
        m.ellipsoid((-0.05, 0.36, 0), (0.17, 0.16, 0.03), "navy", R=rot(pitch=-0.5), k=0.03)
        for i in range(9):
            a = -1.2 + i * 0.3
            m.cyl((0.13, 0.03 + 0.21 * math.cos(a), 0.21 * math.sin(a)), (0.19, 0.03 + 0.15 * math.cos(a), 0.15 * math.sin(a)), 0.034, "white", r2=0.006)
        for s in (-1, 1):
            m.sphere((0.12, 0.2, 0.17 * s), 0.036, "rose")
    elif n == "antler":
        m.torus((-0.02, 0.12, 0), 0.236, 0.03, "moss")
        for s in (-1, 1):
            b = [(0, 0.19, 0.12 * s), (-0.03, 0.32, 0.22 * s), (-0.02, 0.45, 0.25 * s), (0.0, 0.56, 0.21 * s)]
            curve(m, b, 0.036, 0.016, "wood")
            m.capsule(b[1], (0.05, 0.4, 0.33 * s), 0.024, 0.01, "wood")
            m.capsule(b[2], (-0.08, 0.54, 0.35 * s), 0.02, 0.01, "wood")
            m.ellipsoid((0.05, 0.42, 0.33 * s), (0.03, 0.045, 0.03), "lime")
            m.ellipsoid((0.0, 0.58, 0.2 * s), (0.03, 0.045, 0.03), "lime")
        m.sphere((0.2, 0.15, 0.05), 0.04, "rose")
    elif n == "moon":
        for i in range(11):
            a = -1.25 + i * 0.25
            m.sphere((-0.02, 0.47 + 0.125 * math.sin(a), -0.03 + 0.125 * math.cos(a)), 0.055 * math.cos(a * 1.05) + 0.012, "amber", k=0.01)
        for p in ((0.05, 0.4, -0.16), (0.0, 0.55, -0.12)):
            m.sphere(p, 0.022, "white")
        m.torus((-0.02, 0.3, 0), 0.16, 0.01, "cyan", axis=(0.25, 1, 0.1))
    elif n == "mask":                                    # a veil of kelp and pearls hung from a silver circlet
        m.torus((-0.02, 0.12, 0), 0.236, 0.024, "steel")
        m.sphere((0.21, 0.15, 0), 0.036, "cyan")
        for q in range(13):
            a = 0.75 + q * 0.4
            x, z = -0.02 + 0.236 * math.cos(a), 0.236 * math.sin(a)
            L = 0.26 + 0.06 * (q % 3)
            curve(m, [(x, 0.12, z), (x * 1.12, 0.12 - L * 0.5, z * 1.12), (x * 1.06, 0.12 - L, z * 1.08)], 0.034, 0.02, "moss" if q % 2 else "cyan", 0.01)
            m.sphere((x * 1.1, 0.12 - L * 0.55, z * 1.12), 0.024, "white")
    elif n == "neko":                                    # a lucky-cat mask pushed up on the forehead
        m.ellipsoid((0.13, 0.2, 0), (0.09, 0.15, 0.17), "white", R=rot(pitch=0.5))
        for s in (-1, 1):
            m.cyl((0.08, 0.29, 0.1 * s), (0.05, 0.42, 0.13 * s), 0.055, "white", r2=0.01)
            m.cyl((0.11, 0.3, 0.1 * s), (0.08, 0.39, 0.125 * s), 0.03, "rose", r2=0.006)
            m.capsule((0.2, 0.235, 0.04 * s), (0.185, 0.25, 0.1 * s), 0.014, None, "dark")
            m.ellipsoid((0.2, 0.18, 0.1 * s), (0.02, 0.018, 0.03), "rose")
        m.sphere((0.225, 0.2, 0), 0.016, "rose")
        m.torus((-0.02, 0.1, 0), 0.24, 0.014, "rose", axis=(0.2, 1, 0))
        m.sphere((0.2, 0.08, 0.13), 0.035, "gold")
    elif n == "neon":                                    # a mohawk of light tubes
        m.torus((-0.02, 0.1, 0), 0.24, 0.022, "dark")
        for q in range(9):
            a = 0.35 + q * 0.27
            c, s_ = math.cos(a), math.sin(a)
            L = 0.17 + 0.05 * math.sin(q / 8 * math.pi)
            m.capsule((-0.03 + 0.225 * c, 0.03 + 0.225 * s_, 0), (-0.05 + (0.225 + L) * c, 0.04 + (0.225 + L) * s_, 0), 0.034, 0.014, ("rose", "pink", "violet")[q % 3])
        for s in (-1, 1):
            m.cyl((-0.02, 0.0, 0.23 * s), (-0.02, 0.0, 0.265 * s), 0.05, "steel")
            m.sphere((-0.02, 0.0, 0.265 * s), 0.028, "cyan")
    elif n == "crownk":                                  # the keepholder's crown, with a splinter of the Heartstone
        m.cyl((-0.02, 0.1, 0), (-0.02, 0.19, 0), 0.236, "gold", r2=0.25)
        m.torus((-0.02, 0.1, 0), 0.236, 0.022, "rose")
        for q in range(8):
            a = q * TAU / 8 if "TAU" in globals() else q * math.pi / 4
            c, s = math.cos(a), math.sin(a)
            m.cyl((-0.02 + 0.236 * c, 0.18, 0.236 * s), (-0.02 + 0.265 * c, 0.33 if q % 2 == 0 else 0.26, 0.265 * s), 0.05, "gold", r2=0.012)
            if q % 2 == 0:
                m.sphere((-0.02 + 0.268 * c, 0.34, 0.268 * s), 0.024, "white")
        m.cyl((0.22, 0.2, 0), (0.24, 0.31, 0), 0.045, "rose", r2=0.006)
        m.cyl((0.22, 0.2, 0), (0.22, 0.13, 0), 0.045, "rose", r2=0.006)
    elif n == "pumpkin":                                 # a hollow pumpkin, worn as a very round helmet
        for q in range(8):
            a = (q + 0.5) * math.pi / 4
            m.ellipsoid((-0.02 + 0.13 * math.cos(a), 0.17, 0.13 * math.sin(a)), (0.17, 0.2, 0.17), "fire", k=0.012)
        m.capsule((-0.02, 0.36, 0), (-0.07, 0.47, 0.03), 0.04, 0.028, "moss")
        m.capsule((-0.02, 0.38, 0), (0.06, 0.43, 0.12), 0.016, 0.01, "moss")
        m.ellipsoid((0.07, 0.42, 0.15), (0.06, 0.014, 0.045), "moss")
        for s in (-1, 1):
            m.capsule((0.262, 0.23, 0.12 * s), (0.28, 0.19, 0.05 * s), 0.034, 0.022, "dark")
        for a, b in (((-0.12, 0.12), (-0.05, 0.08)), ((-0.05, 0.08), (0.0, 0.11)), ((0.0, 0.11), (0.05, 0.08)), ((0.05, 0.08), (0.12, 0.12))):
            m.capsule((0.265, a[1], a[0]), (0.265, b[1], b[0]), 0.022, None, "dark")
    elif n == "witch":                                   # a pointed hat with a candle stuck to the brim
        m.cyl((-0.03, 0.12, 0), (-0.03, 0.145, 0), 0.41, "violet")
        m.cyl((-0.03, 0.13, 0), (-0.06, 0.42, 0), 0.24, "violet", r2=0.1)
        m.cyl((-0.06, 0.41, 0), (-0.13, 0.56, 0.02), 0.102, "violet", r2=0.05)
        m.capsule((-0.13, 0.55, 0.02), (-0.24, 0.6, 0.05), 0.05, 0.015, "violet", k=0.02)
        m.torus((-0.035, 0.17, 0), 0.232, 0.028, "gold")
        m.box((0.2, 0.18, 0), (0.02, 0.045, 0.05), "gold", r=0.01)
        m.cyl((0.2, 0.14, 0.2), (0.2, 0.25, 0.2), 0.034, "white")
        m.ellipsoid((0.2, 0.29, 0.2), (0.02, 0.042, 0.02), "gold")
    elif n == "festive":                                 # Lanternfall's cap, bobble and all
        m.torus((-0.03, 0.13, 0), 0.225, 0.062, "white")
        m.cyl((-0.03, 0.13, 0), (-0.07, 0.36, 0), 0.225, "rose", r2=0.12)
        m.capsule((-0.07, 0.35, 0), (-0.2, 0.4, 0.06), 0.115, 0.07, "rose", k=0.03)
        m.capsule((-0.2, 0.4, 0.06), (-0.31, 0.28, 0.12), 0.07, 0.04, "rose", k=0.03)
        m.sphere((-0.33, 0.22, 0.13), 0.08, "white")
        for a in (-1, 0, 1):
            m.sphere((0.2, 0.17 + 0.02 * (a == 0), 0.07 * a), 0.03, "gold" if a == 0 else "moss")
    elif n == "pudding":                                 # a whole pudding, still steaming
        m.ellipsoid((-0.03, 0.24, 0), (0.27, 0.22, 0.27), "wood")
        for q in range(7):
            a = q * math.pi * 2 / 7
            m.capsule((-0.03 + 0.12 * math.cos(a), 0.42, 0.12 * math.sin(a)), (-0.03 + 0.245 * math.cos(a), 0.3 - 0.04 * (q % 3), 0.245 * math.sin(a)), 0.07, 0.045, "white", k=0.03)
            m.sphere((-0.03 + 0.25 * math.cos(a + 0.4), 0.2 - 0.03 * (q % 2), 0.25 * math.sin(a + 0.4)), 0.024, "dark")
        m.ellipsoid((-0.03, 0.43, 0), (0.16, 0.06, 0.16), "white", k=0.03)
        for s in (-1, 1):
            m.ellipsoid((-0.01, 0.51, 0.09 * s), (0.045, 0.018, 0.09), "moss", R=rot(roll=0.35 * s))
        m.sphere((0.0, 0.53, 0), 0.042, "rose")
    elif n == "dawn":                                    # a small sun, coming up behind the head
        m.ellipsoid((-0.2, 0.24, 0), (0.035, 0.24, 0.24), "gold")
        m.ellipsoid((-0.17, 0.24, 0), (0.035, 0.18, 0.18), "amber")
        for q in range(9):
            a = math.pi * (q / 8) * 1.24 - 0.12 * math.pi
            r = 0.44 if q % 2 == 0 else 0.36
            m.capsule((-0.2, 0.24 + 0.27 * math.sin(a), 0.27 * math.cos(a)), (-0.22, 0.24 + r * math.sin(a), r * math.cos(a)), 0.036, 0.008, "gold" if q % 2 == 0 else "fire")
        m.torus((0, 0.13, 0), 0.225, 0.02, "gold", axis=(0.12, 1, 0))
    elif n == "jockey":                                  # racing silks: quarters, a button and a long peak
        for q in range(4):
            a = q * math.pi / 2 + math.pi / 4
            m.ellipsoid((0.0 + 0.085 * math.cos(a), 0.31, 0.085 * math.sin(a)), (0.2, 0.17, 0.2), "rose" if q % 2 else "white", k=0.0)
        m.sphere((0.0, 0.49, 0), 0.035, "gold")
        m.ellipsoid((0.27, 0.2, 0), (0.17, 0.025, 0.16), "gold")
        m.torus((0, 0.2, 0), 0.235, 0.022, "gold")
    elif n == "goldbug":                                 # a beetle out of somebody's treasure chest; it will not say whose
        m.ellipsoid((-0.02, 0.29, 0), (0.17, 0.11, 0.135), "gold")
        m.capsule((-0.19, 0.4, 0), (0.1, 0.4, 0), 0.012, None, "dark")
        for a in (-0.1, 0.0):
            for s in (-1, 1):
                m.sphere((a, 0.375 - 0.02 * (a < -0.05), 0.07 * s), 0.024, "rose" if a else "cyan")
        m.sphere((0.17, 0.27, 0), 0.08, "gold", k=0.02)
        for s in (-1, 1):
            m.sphere((0.225, 0.3, 0.045 * s), 0.026, "dark")
            m.capsule((0.2, 0.33, 0.03 * s), (0.33, 0.44, 0.07 * s), 0.012, None, "dark")
            m.sphere((0.33, 0.44, 0.07 * s), 0.022, "gold")
            for a in (-0.12, 0.0, 0.11):
                m.capsule((a, 0.24, 0.1 * s), (a + 0.03, 0.17, 0.25 * s), 0.018, None, "dark")
    elif n == "tinstar":                                 # a hat with a brim that you can look out from under, and a star that somebody cut from a tin
        m.cyl((-0.01, 0.2, 0), (-0.02, 0.36, 0), 0.215, "wood", r2=0.18)
        m.ellipsoid((-0.02, 0.38, 0.075), (0.17, 0.06, 0.085), "wood", k=0.03)
        m.ellipsoid((-0.02, 0.38, -0.075), (0.17, 0.06, 0.085), "wood", k=0.03)
        m.ellipsoid((0.0, 0.195, 0), (0.37, 0.026, 0.3), "wood", k=0.02)
        for s in (-1, 1):
            m.ellipsoid((0.0, 0.235, 0.29 * s), (0.27, 0.05, 0.045), "wood", k=0.03)
        m.torus((-0.012, 0.235, 0), 0.212, 0.022, "dark")
        m.sphere((0.205, 0.29, 0), 0.032, "gold")
        for q in range(5):
            a = math.pi / 2 + q * math.pi * 2 / 5
            m.capsule((0.208, 0.29, 0), (0.212, 0.29 + 0.065 * math.sin(a), 0.065 * math.cos(a)), 0.02, 0.008, "gold")
    elif n == "beacon":                                  # a lighthouse, very small, for finding oneself in the dark
        m.ellipsoid((0, 0.2, 0), (0.24, 0.07, 0.22), "steel", k=0.03)
        for q in range(4):
            m.cyl((0, 0.22 + 0.09 * q, 0), (0, 0.31 + 0.09 * q, 0), 0.115 - 0.011 * q, "white" if q % 2 else "rose", r2=0.104 - 0.011 * q)
        m.cyl((0, 0.58, 0), (0, 0.6, 0), 0.115, "navy")
        m.cyl((0, 0.6, 0), (0, 0.69, 0), 0.065, "gold")
        m.cyl((0, 0.69, 0), (0, 0.77, 0), 0.09, "navy", r2=0.01)
        m.sphere((0.08, 0.645, 0), 0.03, "white")
    elif n == "press":                                   # grey felt, dented by thinking, with a card stuck in the band
        m.cyl((-0.02, 0.2, 0), (-0.04, 0.37, 0), 0.215, "steel", r2=0.185)
        m.ellipsoid((-0.04, 0.385, 0.07), (0.175, 0.05, 0.085), "steel", k=0.03)
        m.ellipsoid((-0.04, 0.385, -0.07), (0.175, 0.05, 0.085), "steel", k=0.03)
        m.ellipsoid((0.01, 0.195, 0), (0.33, 0.024, 0.29), "steel", k=0.02)
        m.torus((-0.022, 0.235, 0), 0.212, 0.026, "navy")
        m.box((0.07, 0.31, 0.2), (0.055, 0.075, 0.008), "white", r=0.006)
        m.box((0.075, 0.31, 0.211), (0.036, 0.012, 0.004), "rose", r=0.002)
    elif n == "railcap":                                 # the guard's cap: flat on top, brass on the front, peak like a small shelf
        m.cyl((-0.01, 0.2, 0), (-0.02, 0.33, 0), 0.235, "rose", r2=0.27)
        m.cyl((-0.02, 0.33, 0), (-0.03, 0.365, 0), 0.28, "rose", r2=0.25)
        m.torus((-0.01, 0.215, 0), 0.24, 0.026, "navy")
        m.torus((-0.02, 0.335, 0), 0.272, 0.014, "gold")
        m.ellipsoid((0.25, 0.19, 0), (0.15, 0.022, 0.17), "dark")
        m.sphere((0.235, 0.285, 0), 0.05, "gold")
        for s in (-1, 1):
            m.ellipsoid((0.225, 0.29, 0.075 * s), (0.02, 0.022, 0.045), "gold")
    elif n == "loco":                                    # a branch line, running round one head, stopping nowhere
        m.torus((-0.02, 0.23, 0), 0.265, 0.02, "steel")
        m.torus((-0.02, 0.23, 0), 0.215, 0.016, "steel")
        for q in range(12):
            a = q * math.pi / 6
            m.capsule((-0.02 + 0.2 * math.cos(a), 0.215, 0.2 * math.sin(a)), (-0.02 + 0.29 * math.cos(a), 0.215, 0.29 * math.sin(a)), 0.016, None, "wood")
        m.capsule((0.12, 0.35, 0.12), (0.2, 0.35, -0.08), 0.075, None, "moss")
        m.sphere((0.215, 0.35, -0.115), 0.066, "gold")
        m.sphere((0.235, 0.36, -0.16), 0.026, "amber")
        m.box((0.07, 0.39, 0.2), (0.065, 0.095, 0.065), "rose", r=0.015)
        m.box((0.07, 0.49, 0.2), (0.085, 0.016, 0.085), "dark", r=0.01)
        m.capsule((0.185, 0.42, -0.05), (0.185, 0.5, -0.05), 0.026, 0.036, "dark")
        for q, (x, y, z, r) in enumerate(((0.17, 0.55, 0.0, 0.05), (0.13, 0.6, 0.06, 0.06), (0.06, 0.64, 0.1, 0.05))):
            m.sphere((x, y, z), r, "white", k=0.02)
        for a, c in ((1.9, "cyan"), (2.7, "amber")):
            m.box((-0.02 + 0.24 * math.cos(a), 0.33, 0.24 * math.sin(a)), (0.1, 0.065, 0.055), c, R=rot(yaw=-a + 1.57), r=0.02)
    elif n == "whale":                                   # a very small sky whale that has decided this is its island
        m.ellipsoid((0.02, 0.3, 0), (0.24, 0.15, 0.17), "cyan")
        m.ellipsoid((0.05, 0.25, 0), (0.2, 0.11, 0.15), "white", k=0.02)
        m.capsule((-0.15, 0.31, 0), (-0.32, 0.4, 0), 0.09, 0.045, "cyan", k=0.04)
        for s in (-1, 1):
            m.capsule((-0.32, 0.4, 0), (-0.42, 0.47, 0.13 * s), 0.05, 0.02, "cyan", k=0.02)
            m.capsule((0.04, 0.24, 0.15 * s), (-0.04, 0.17, 0.33 * s), 0.055, 0.022, "cyan", k=0.02)
            m.sphere((0.19, 0.3, 0.115 * s), 0.028, "dark")
        m.ellipsoid((-0.02, 0.44, 0), (0.11, 0.03, 0.09), "moss", k=0.02)
        m.box((-0.0, 0.5, 0), (0.045, 0.04, 0.04), "white", r=0.006)
        for s in (-1, 1):
            m.box((-0.0, 0.555, 0.022 * s), (0.055, 0.008, 0.038), "rose", R=rot(roll=0.7 * s), r=0.003)
        for s in (-1, 0, 1):
            m.capsule((0.1, 0.44, 0), (0.12, 0.54, 0.07 * s), 0.014, 0.024, "white")
    elif n == "plushie":
        m.sphere((-0.02, 0.34, 0), 0.13, "pink")
        m.ellipsoid((-0.05, 0.22, 0), (0.11, 0.09, 0.12), "pink", k=0.02)
        for s in (-1, 1):
            m.sphere((-0.03, 0.45, 0.1 * s), 0.052, "pink")
            m.sphere((0.1, 0.36, 0.055 * s), 0.021, "dark")
            m.capsule((0.0, 0.22, 0.1 * s), (0.12, 0.18, 0.12 * s), 0.044, None, "pink")
        m.ellipsoid((0.105, 0.31, 0), (0.035, 0.032, 0.045), "white")
        m.sphere((0.135, 0.325, 0), 0.015, "rose")
    elif n == "deer":                                                        # the assistant's hat. The holes have been darned
        m.ellipsoid((-0.03, 0.12, 0), (0.262, 0.172, 0.266), "wood")
        for x in (-1, 1):
            m.ellipsoid((-0.03 + 0.2 * x, 0.1, 0), (0.155, 0.026, 0.175), "straw", R=rot(pitch=-0.3 * x))
        m.torus((-0.03, 0.13, 0), 0.26, 0.018, "dark", axis=(0, 1, 0))
        for z in (-1, 1):
            m.ellipsoid((-0.03, 0.2, 0.17 * z), (0.1, 0.08, 0.05), "wood", k=0.02)
            m.sphere((0.03, 0.262, 0.11 * z), 0.03, "straw")
        m.sphere((-0.03, 0.3, 0), 0.036, "rose")
    elif n == "twelve":                                                      # a house of one's own. Somebody is at home on every floor
        m.box((-0.03, 0.19, 0), (0.19, 0.012, 0.2), "moss", r=0.006)
        y = 0.2
        for i, c in enumerate(("gold", "pink", "cyan")):
            w = 0.125 + 0.008 * (i % 2)
            m.box((-0.03, y + 0.058, 0.008 * (i - 1)), (w, 0.058, w), c, r=0.008)
            for q in (-0.055, 0.055):
                m.box((-0.03 + w, y + 0.062, q + 0.008 * (i - 1)), (0.012, 0.03, 0.026), "white", r=0.004)
                m.box((-0.03 + q, y + 0.062, w + 0.008 * (i - 1)), (0.026, 0.03, 0.012), "white", r=0.004)
            y += 0.116
        for i in range(4):
            k = 1 - i / 4
            m.box((-0.03, y + 0.018 + i * 0.034, 0), (0.155 * k + 0.012, 0.018, 0.155 * k + 0.012), "red" if "red" in RAMP else "rose", r=0.006)
        m.capsule((0.03, y + 0.05, 0.05), (0.07, y + 0.15, 0.05), 0.02, None, "white")
    elif n == "mayor":                                                       # a mayor's hat. It has been eaten once, and has been given back
        brim(m, 0.32, 0.14, "navy", 0.05, 0.024)
        m.cyl((-0.02, 0.14, 0), (-0.04, 0.4, 0), 0.19, "navy", r2=0.215)
        m.cyl((-0.02, 0.16, 0), (-0.022, 0.21, 0), 0.197, "gold", r2=0.2)
        horns(m, "straw", 0.06, 0.05, 1.25, 0.2, 0.16)
        m.sphere((0.185, 0.2, 0), 0.042, "gold")
        for q in range(3):
            m.ellipsoid((-0.02 - 0.06 * q, 0.43 + 0.012 * q, 0.13 - 0.07 * q), (0.045, 0.03, 0.045), "moss")
    elif n in ("nettle0", "nettle1"):                                        # a kerchief in the colour of one's village. It has been mended by both
        c = "navy" if n == "nettle0" else "rose"
        m.ellipsoid((-0.045, 0.075, 0), (0.262, 0.222, 0.27), c, k=0.02)
        m.torus((-0.04, 0.09, 0), 0.245, 0.028, "white")
        for s in (-1, 1):
            m.ellipsoid((-0.3, 0.06, 0.07 * s), (0.09, 0.05, 0.06), c, k=0.02)
            m.capsule((-0.3, 0.05, 0.02 * s), (-0.38, -0.12, 0.1 * s), 0.035, 0.05, c)
        for a, b in ((0.1, 0.12), (0.02, -0.15), (-0.12, 0.05), (0.13, -0.05), (-0.1, -0.14), (-0.04, 0.17)):
            m.sphere((a - 0.03, 0.075 + 0.222 * math.sqrt(max(0, 1 - (a / 0.262) ** 2 - (b / 0.27) ** 2)), b), 0.026, "white")
    elif n == "curd":                                                        # the same cheese, only smaller. It is worn the way one wears a crown
        m.cyl((-0.02, 0.17, 0), (-0.03, 0.34, 0), 0.24, "gold", r2=0.235)
        m.cyl((-0.03, 0.335, 0), (-0.031, 0.352, 0), 0.215, "straw")
        for a, y, r in ((0.2, 0.25, 0.042), (1.0, 0.28, 0.03), (1.8, 0.23, 0.036), (2.7, 0.27, 0.045), (3.6, 0.24, 0.032), (4.4, 0.28, 0.04), (5.4, 0.24, 0.036)):
            m.sphere((-0.025 + math.cos(a) * 0.228, y, math.sin(a) * 0.228), r, "wood")
        for a, b, r in ((0.06, 0.07, 0.035), (-0.1, -0.06, 0.045), (0.05, -0.1, 0.028), (-0.1, 0.1, 0.026)):
            m.ellipsoid((a - 0.03, 0.352, b), (r, 0.012, r), "wood")
        m.box((0.05, 0.4, 0.02), (0.016, 0.05, 0.05), "rose")
        m.capsule((0.05, 0.35, 0.07), (0.05, 0.46, 0.07), 0.012, None, "white")
    elif n == "pail":                                                        # it was full a moment ago
        m.cyl((-0.02, 0.12, 0), (-0.05, 0.42, 0), 0.265, "steel", r2=0.2)
        for y, r in ((0.14, 0.266), (0.28, 0.236), (0.41, 0.206)):
            m.torus((-0.022 - (y - 0.12) * 0.1, y, 0), r, 0.016, "white")
        m.cyl((-0.05, 0.42, 0), (-0.051, 0.43, 0), 0.18, "steel")
        curve(m, [(-0.02, 0.16, 0.27), (0.22, 0.06, 0.24), (0.3, 0.02, 0.0), (0.22, 0.06, -0.24), (-0.02, 0.16, -0.27)], 0.014, 0.014, "steel")
        m.sphere((0.17, 0.3, 0.08), 0.045, "white"); m.capsule((0.2, 0.26, 0.08), (0.245, 0.14, 0.08), 0.03, 0.04, "white")
    elif n == "broody":                                                      # it came with the hat. There was never any hat
        m.torus((-0.03, 0.19, 0), 0.2, 0.045, "straw")
        for i in range(12):
            a = i / 12 * 6.283
            m.capsule((-0.03 + math.cos(a) * 0.2, 0.19, math.sin(a) * 0.2), (-0.03 + math.cos(a + 0.6) * 0.25, 0.225 - 0.05 * (i % 2), math.sin(a + 0.6) * 0.25), 0.016, 0.008, "straw")
        m.ellipsoid((-0.05, 0.31, 0), (0.2, 0.125, 0.14), "white", k=0.03)
        m.ellipsoid((-0.25, 0.37, 0), (0.08, 0.04, 0.07), "white", k=0.04)
        for s in (-1, 1):
            m.ellipsoid((-0.07, 0.33, 0.125 * s), (0.14, 0.075, 0.035), "white")
        curve(m, [(0.08, 0.34, 0), (0.14, 0.45, 0), (0.12, 0.56, 0), (0.15, 0.6, 0)], 0.055, 0.05, "white")
        m.sphere((0.15, 0.6, 0), 0.068, "white")
        m.capsule((0.2, 0.595, 0), (0.28, 0.575, 0), 0.034, 0.018, "gold")
        for s in (-1, 1):
            m.sphere((0.185, 0.625, 0.045 * s), 0.016, "navy")
    elif n == "delver":                                                      # for people who point. The candle has never been lit before
        m.ellipsoid((-0.04, 0.11, 0), (0.285, 0.235, 0.275), "gold", k=0.02)
        brim(m, 0.34, 0.12, "gold", 0.07, 0.022)
        m.box((-0.05, 0.33, 0), (0.2, 0.03, 0.045), "straw", r=0.015)
        m.torus((-0.03, 0.135, 0), 0.268, 0.022, "wood")
        m.cyl((0.16, 0.255, 0), (0.17, 0.285, 0), 0.085, "steel")
        m.capsule((0.165, 0.29, 0), (0.17, 0.4, 0), 0.042, 0.038, "white")
        m.ellipsoid((0.172, 0.475, 0), (0.028, 0.05, 0.028), "straw")
        m.sphere((0.172, 0.46, 0), 0.024, "red" if "red" in RAMP else "rose")
        m.sphere((0.2, 0.33, 0.03), 0.018, "white")
    elif n == "carrier":                                                     # a warm cap with a lamp in front, for one night in the year
        m.ellipsoid((-0.03, 0.13, 0), (0.265, 0.21, 0.262), "navy", k=0.02)
        m.torus((-0.02, 0.1, 0), 0.25, 0.05, "white", axis=(1, 0.02, 0))
        for s in (-1, 1):
            m.ellipsoid((-0.03, -0.03, 0.235 * s), (0.095, 0.15, 0.045), "navy", k=0.02)
            m.ellipsoid((-0.025, -0.05, 0.262 * s), (0.065, 0.11, 0.03), "white", k=0.01)
        m.ellipsoid((0.2, 0.17, 0), (0.06, 0.09, 0.15), "white", k=0.02)
        m.cyl((0.27, 0.13, 0), (0.27, 0.235, 0), 0.05, "straw")
        m.cyl((0.27, 0.225, 0), (0.27, 0.255, 0), 0.062, "gold", r2=0.03)
        m.cyl((0.27, 0.11, 0), (0.27, 0.13, 0), 0.06, "gold")
        m.sphere((-0.05, 0.35, 0), 0.05, "gold")
    elif n == "windup":                                                      # a key in the back of the head. Three turns, and then breakfast
        m.torus((-0.03, 0.12, 0), 0.262, 0.026, "wood")
        m.cyl((-0.2, 0.26, 0), (-0.34, 0.35, 0), 0.03, "steel")
        m.sphere((-0.2, 0.255, 0), 0.055, "gold")
        for s in (-1, 1):
            m.torus((-0.385, 0.385, 0.105 * s), 0.085, 0.032, "gold", axis=(0.84, -0.54, 0))
        m.ellipsoid((-0.37, 0.37, 0), (0.04, 0.04, 0.05), "gold")
    elif n == "bedding":                                                     # everything that came up, and all of it at once
        m.torus((-0.03, 0.13, 0), 0.255, 0.034, "moss")
        for i in range(11):
            t = i * math.tau / 11
            c = np.array([-0.03 + 0.262 * math.cos(t), 0.165 + 0.02 * (i % 2), 0.262 * math.sin(t)])
            col = ("rose", "gold", "cyan", "white", "violet")[i % 5]
            for q in range(5):
                a = q * math.tau / 5
                m.sphere(c + np.array([-math.sin(t) * math.cos(a) * 0.042, math.sin(a) * 0.042, math.cos(t) * math.cos(a) * 0.042]), 0.033, col)
            m.sphere(c + np.array([0.034 * math.cos(t), 0, 0.034 * math.sin(t)]), 0.026, "gold" if col != "gold" else "white")
        for x, z, h, col in ((-0.1, 0.05, 0.42, "gold"), (-0.02, -0.1, 0.36, "rose")):
            m.capsule((x, 0.16, z), (x, h, z), 0.014, None, "moss")
            m.sphere((x, h + 0.02, z), 0.05, col)
    elif n == "skyrocket":                                                   # do not nod
        m.torus((-0.03, 0.12, 0), 0.262, 0.024, "wood")
        m.capsule((-0.05, 0.16, 0), (-0.05, 0.3, 0), 0.016, None, "wood")
        m.cyl((-0.05, 0.26, 0), (-0.05, 0.5, 0), 0.085, "rose")
        m.cyl((-0.05, 0.34, 0), (-0.05, 0.385, 0), 0.09, "white")
        m.cyl((-0.05, 0.5, 0), (-0.05, 0.66, 0), 0.115, "navy", r2=0.008)
        for s in (-1, 1):
            m.capsule((-0.05, 0.3, 0.07 * s), (-0.09, 0.24, 0.15 * s), 0.02, 0.012, "gold")
        curve(m, [(-0.05, 0.26, 0.0), (-0.2, 0.22, 0.05), (-0.3, 0.3, 0.02)], 0.014, 0.011, "wood")
        m.sphere((-0.3, 0.31, 0.02), 0.034, "gold")
    elif n == "moonmoth":                                                    # combs for listening to the moon with
        for z in (-1, 1):
            a, b, c = np.array([0.06, 0.2, 0.08 * z]), np.array([0.11, 0.38, 0.16 * z]), np.array([0.0, 0.52, 0.27 * z])
            curve(m, [a, b, c], 0.018, 0.009, "white")
            for q in range(6):
                f = (q + 1) / 6
                p = a + (b - a) * f * 1.6 if f < 0.62 else b + (c - b) * (f - 0.5) * 2
                m.capsule(p, p + np.array([0, 0.04, 0.17 * z * (1.15 - f * 0.55)]), 0.021, 0.011, "white")
                m.capsule(p, p + np.array([0, 0.09, -0.07 * z]), 0.018, 0.01, "white")
            m.sphere(c, 0.036, "cyan")
        m.ellipsoid((-0.05, 0.2, 0), (0.17, 0.075, 0.18), "white", k=0.03)
        m.sphere((0.13, 0.215, 0), 0.034, "cyan")


NAMES = "bedding skyrocket carrier delver windup nettle0 nettle1 curd pail broody mayor twelve deer moonmoth beacon press tinstar railcap loco dawn jockey cat bunny straw beanie tophat pirate wreath phones chef miner fishhat cogs shroom frog sprout slime devil halo crown starhat visor jester ram moth fin antler moon laurel plushie cat2 mask neko neon crownk pumpkin witch festive pudding whale goldbug".split() + LIVE
OVER = {"visor"}                         # these cover the face, so the head must not cut them
SIZE, FOOT = (76, 76), 26
HOLD = dict(hue=120, n=2, light=(0.86, 0.88), chroma=0.02)


def hold(m, n):
    k = 0.985
    m.ellipsoid((0, 0, 0), (0.225 * k, 0.225 * k, 0.222 * k), "hold")
    if n not in OVER:
        m.ellipsoid((-0.035, 0.045, 0), (0.232 * k, 0.232 * k, 0.243 * k), "hold")
    m.capsule((-0.1, -0.05, 0), (-0.12, -0.2, 0), 0.15, 0.1, "hold")
    m.ellipsoid((0, -0.45, 0), (0.16, 0.2, 0.2), "hold")


def pal_for(n):
    m = KModel()
    hat(m, n)
    return Palette.generated({**{k: dict(hue=h, n=q, light=l, chroma=c, shift_dark=25) for k, (h, q, l, c) in (RAMP2 if n in LIVE else RAMP).items()}, "hold": HOLD})


def one(job):
    n, d, yaw = job
    m = KModel()
    hat(m, n)
    hold(m, n)
    pal = pal_for(n)
    im = sprite(m, {**MATS, "hold": Material("hold")}, pal, SIZE, FOOT, yaw=yaw, ss=4)
    held = {tuple(int(v) for v in c) for c in pal.ramps["hold"]}
    bad = [i for i, c in enumerate(pal.colors) if i and tuple(int(v) for v in c) in held]
    im[np.isin(im, bad)] = 0
    return f"{n}{d}", im


def sheet(names):  # python headgear.py sheet cloud tub ...: a few of them, large, to look at
    from PIL import Image
    ys = yaws()
    fr = dict(parallel(one, [(n, d, ys[d]) for n in names for d in (0, 1, 2, 3, 4)]))
    C = Image.new("RGB", (76 * 5 * 3, 76 * 3 * len(names)), (120, 140, 120))
    for j, n in enumerate(names):
        pal = pal_for(n)
        for i, d in enumerate((0, 1, 2, 3, 4)):
            a = fr[f"{n}{d}"]
            rgb = np.array([tuple(int(v) for v in c)[:3] for c in pal.colors], dtype=np.uint8)[a]
            q = Image.fromarray(np.dstack([rgb, (a > 0).astype(np.uint8) * 255]), "RGBA").resize((228, 228), 0)
            C.paste(q, (i * 228, j * 228), q)
    C.save("preview.png")


import sys
if __name__ == "__main__" and sys.argv[1:2] == ["sheet"]:
    sheet(sys.argv[2:] or LIVE)
elif __name__ == "__main__":
    ys = yaws()
    fr = dict(parallel(one, [(n, d, ys[d]) for n in NAMES for d in range(8)]))
    both, first = pal_for("cat"), pal_for("cloud")  # one picture, two palettes: the second one comes after the first
    n0 = len(both.colors)
    fr = {k: np.where(im > 0, im + n0, 0).astype(np.uint8) if k[:-1] in LIVE else im for k, im in fr.items()}
    both.colors = list(both.colors) + list(first.colors)
    rects = pack_atlas(fr, both, OUT / "heroes" / "hats.png", SIZE[0] // 2, SIZE[1] - FOOT, 512)
    write_json(OUT / "heroes" / "hats.json", dict(frames=rects))
    print("hats", len(rects))
