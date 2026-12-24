"""Hovering mounts: flat things a hero can stand on, in 8 directions. The rider is drawn on top by the client."""
import kit
from headgear import RAMP, MATS
from kit import *


def mount(m, n):
    if n == "board":
        m.ellipsoid((0, 0, 0), (0.56, 0.045, 0.2), "navy")
        m.ellipsoid((0, 0.03, 0), (0.5, 0.035, 0.15), "cyan")
        m.box((0.02, 0.055, 0), (0.3, 0.02, 0.1), "dark", r=0.02)
        for x in (-0.33, 0.33):
            for s in (-1, 1):
                m.cyl((x, -0.03, 0.15 * s), (x, -0.1, 0.17 * s), 0.07, "steel", r2=0.055)
                m.sphere((x, -0.11, 0.17 * s), 0.05, "cyan")
        m.capsule((-0.42, 0.03, 0), (-0.58, 0.12, 0), 0.04, 0.02, "rose", k=0.03)
        for s in (-1, 1):
            m.capsule((0.42, 0.04, 0.07 * s), (-0.36, 0.04, 0.17 * s), 0.02, None, "gold")
    elif n == "leaf":
        m.ellipsoid((0.02, 0, 0), (0.52, 0.04, 0.3), "lime")
        m.cyl((0.42, 0, 0), (0.68, 0.07, 0), 0.13, "lime", k=0.08, r2=0.01)
        m.capsule((0.55, 0.05, 0), (-0.42, 0.045, 0), 0.02, 0.032, "moss")
        for i in range(5):
            for s in (-1, 1):
                m.capsule((0.36 - i * 0.17, 0.045, 0), (0.44 - i * 0.17, 0.04, 0.22 * s), 0.014, 0.01, "moss")
        m.capsule((-0.42, 0.04, 0), (-0.68, 0.17, 0.05), 0.034, 0.022, "moss")
        m.sphere((-0.2, 0.05, 0.16), 0.035, "white")
        m.sphere((0.2, 0.05, -0.17), 0.028, "white")
    elif n == "rug":
        for i in range(9):
            x = -0.52 + i * 0.13
            y = 0.045 * math.sin(i * 1.05)
            m.box((x, y, 0), (0.082, 0.022, 0.31), "violet" if i % 4 else "amber", r=0.02, k=0.02)
            if i % 2 == 0:
                m.box((x, y + 0.02, 0), (0.05, 0.014, 0.12), "rose", r=0.01)
                m.box((x, y + 0.028, 0), (0.026, 0.012, 0.06), "gold", r=0.01)
        for x in (-0.6, 0.6):
            for z in np.linspace(-0.28, 0.28, 7):
                m.capsule((x * 0.98, 0.0, z), (x * 1.14, -0.05, z), 0.018, 0.012, "gold")
    elif n == "cloud":
        g = np.random.default_rng(4)
        for i in range(16):
            a = i * 2.4
            r = 0.1 + 0.36 * math.sqrt(i / 16)
            m.sphere((r * math.cos(a) * 1.2, g.uniform(-0.05, 0.03), r * math.sin(a) * 0.8), g.uniform(0.13, 0.19), "white", k=0.03)
        for a in (0.5, 2.6, 4.4):
            m.sphere((0.45 * math.cos(a), -0.1, 0.32 * math.sin(a)), 0.1, "cyan", k=0.04)
    elif n == "manta":
        m.ellipsoid((0.02, 0, 0), (0.42, 0.07, 0.24), "navy", k=0.03)
        for s in (-1, 1):
            m.capsule((0.12, 0.0, 0.18 * s), (-0.12, 0.05, 0.55 * s), 0.09, 0.02, "navy", k=0.08)
            m.capsule((0.2, 0.0, 0.12 * s), (-0.05, 0.04, 0.45 * s), 0.09, 0.03, "navy", k=0.08)
            m.capsule((0.4, 0, 0.1 * s), (0.55, -0.02, 0.13 * s), 0.035, 0.018, "navy", k=0.03)
            m.sphere((0.32, 0.05, 0.14 * s), 0.036, "cyan")
            for i in range(3):
                m.sphere((0.1 - i * 0.12, 0.065, 0.13 * s), 0.028, "cyan")
        m.capsule((-0.36, 0, 0), (-0.8, 0.1, 0), 0.045, 0.01, "navy", k=0.05)
        m.ellipsoid((0.05, -0.05, 0), (0.36, 0.05, 0.2), "white")
    elif n == "tome":
        for s in (-1, 1):
            R = rot(roll=0.16 * s)
            m.box((0, 0.0, 0.24 * s), (0.36, 0.028, 0.25), "wood", R=R, r=0.02)
            m.box((0, 0.045, 0.23 * s), (0.33, 0.03, 0.22), "white", R=R, r=0.02)
            for i in range(4):
                m.box((-0.2 + i * 0.13, 0.082, 0.23 * s), (0.022, 0.006, 0.15), "dark", R=R)
            for x in (-0.36, 0.36):
                m.sphere((x, 0.01, 0.46 * s), 0.05, "gold")
        m.capsule((-0.38, 0.0, 0), (0.38, 0.0, 0), 0.045, None, "gold")
        m.capsule((-0.36, 0.06, 0.03), (-0.62, -0.05, 0.06), 0.03, 0.025, "rose")
    elif n == "comet":
        for i in range(5):
            a = i * 1.2566
            m.capsule((0, 0, 0), (0.5 * math.cos(a), 0, 0.42 * math.sin(a)), 0.15, 0.035, "amber", k=0.05)
        m.ellipsoid((0, 0.04, 0), (0.24, 0.07, 0.22), "white", k=0.02)
        for i, z in enumerate((-0.16, 0, 0.16)):
            m.capsule((-0.35, -0.02, z), (-0.78 + abs(z), 0.02, z * 1.5), 0.05, 0.012, ("cyan", "violet", "rose")[i])
    elif n == "sleigh":                                    # Lanternfall mail, express
        for s in (-1, 1):
            pr = np.array((-0.6, -0.12, 0.17 * s))
            for x, y in ((0.4, -0.12), (0.62, -0.05), (0.7, 0.08), (0.6, 0.15)):
                q = np.array((x, y, 0.17 * s))
                m.capsule(pr, q, 0.026, None, "gold")
                pr = q
            for x in (-0.36, 0.22):
                m.capsule((x, -0.12, 0.17 * s), (x, 0.0, 0.15 * s), 0.02, None, "gold")
            m.box((-0.06, 0.06, 0.22 * s), (0.42, 0.075, 0.03), "rose", r=0.03)
            m.capsule((-0.48, 0.17, 0.22 * s), (0.38, 0.13, 0.22 * s), 0.026, None, "gold")
        m.box((-0.06, 0.0, 0), (0.42, 0.03, 0.21), "wood", r=0.02)
        m.box((-0.48, 0.14, 0), (0.04, 0.15, 0.21), "rose", r=0.04)
        m.box((0.36, 0.08, 0), (0.04, 0.09, 0.21), "rose", r=0.04)
        m.ellipsoid((-0.42, 0.19, 0), (0.13, 0.12, 0.17), "moss", k=0.02)
        m.sphere((0.42, 0.17, 0), 0.05, "amber")
    elif n == "basket":                                    # a balloon basket that has got rid of the balloon
        m.box((0, 0.02, 0), (0.36, 0.13, 0.27), "wood", r=0.07)
        for y in (-0.05, 0.05):
            for s in (-1, 1):
                m.box((0, y, 0.275 * s), (0.33, 0.022, 0.012), "amber", r=0.008)
                m.box((0.365 * s, y, 0), (0.012, 0.022, 0.24), "amber", r=0.008)
        m.box((0, 0.15, 0), (0.4, 0.03, 0.31), "gold", r=0.03)
        for s in (-1, 1):
            for x in (-0.24, 0.24):
                m.ellipsoid((x, 0.0, 0.33 * s), (0.07, 0.1, 0.06), "white")
            m.capsule((-0.36, 0.1, 0.2 * s), (-0.62, 0.22, 0.34 * s), 0.02, None, "gold")
            m.box((-0.66, 0.2, 0.36 * s), (0.07, 0.11, 0.012), "rose", r=0.01)
        m.capsule((0.4, 0.12, 0), (0.72, 0.16, 0), 0.026, 0.02, "gold")
        for q in range(4):
            a = q * 1.5708 + 0.5
            m.capsule((0.72, 0.16, 0), (0.73, 0.16 + 0.19 * math.sin(a), 0.19 * math.cos(a)), 0.035, 0.05, "white" if q % 2 else "rose")
        m.sphere((0.75, 0.16, 0), 0.04, "amber")


NAMES = "board leaf rug cloud manta tome comet sleigh basket".split()
SIZE, FOOT = (124, 84), 38
BIG = kit.PPU * 1.3  # mounts are drawn a little larger than life so they read under the rider


def pal_for(n):
    return Palette.generated({k: dict(hue=h, n=q, light=l, chroma=c, shift_dark=25) for k, (h, q, l, c) in RAMP.items()})


def one(job):
    n, d, yaw = job
    m = KModel()
    mount(m, n)
    kit.PPU = BIG
    return f"{n}{d}", sprite(m, MATS, pal_for(n), SIZE, FOOT, yaw=yaw, ss=4)


if __name__ == "__main__":
    ys = yaws()
    fr = dict(parallel(one, [(n, d, ys[d]) for n in NAMES for d in range(8)]))
    write_json(OUT / "heroes" / "mounts.json", dict(frames=pack_atlas(fr, pal_for(""), OUT / "heroes" / "mounts.png", SIZE[0] // 2, SIZE[1] - FOOT, 512)))
    print("mounts", len(fr))
