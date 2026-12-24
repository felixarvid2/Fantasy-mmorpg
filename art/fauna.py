"""Small life for the background: birds, fish, crabs, butterflies, flying cars and one very large whale."""
import kit
from headgear import RAMP as HR, MATS as HM
from kit import *
from webp import twin

TAU = 2 * math.pi
# kind: (sculpt, coat, wing, belly) with ramps as (hue, (light range), chroma)
KINDS = {
    "pigeon": ("bird", (265, (0.4, 0.78), 0.03), (270, (0.28, 0.6), 0.04), (165, (0.4, 0.75), 0.08)),
    "crow": ("bird", (285, (0.14, 0.42), 0.04), (285, (0.1, 0.34), 0.04), (280, (0.16, 0.46), 0.05)),
    "finch": ("bird", (230, (0.6, 0.98), 0.02), (240, (0.42, 0.82), 0.07), (60, (0.7, 0.98), 0.03)),
    "sparrow": ("bird", (55, (0.38, 0.8), 0.11), (40, (0.26, 0.6), 0.09), (85, (0.6, 0.96), 0.06)),
    "parrot": ("bird", (25, (0.38, 0.74), 0.2), (240, (0.34, 0.76), 0.16), (90, (0.5, 0.92), 0.16)),
    "gull": ("gull", (240, (0.62, 0.99), 0.01), (250, (0.36, 0.8), 0.03), (90, (0.7, 0.99), 0.02)),
    "vulture": ("gull", (40, (0.2, 0.5), 0.05), (35, (0.16, 0.44), 0.05), (30, (0.4, 0.7), 0.12)),
    "fly_a": ("butterfly", (60, (0.4, 0.85), 0.16), (70, (0.45, 0.92), 0.16), (30, (0.4, 0.8), 0.18)),
    "fly_b": ("butterfly", (240, (0.4, 0.85), 0.12), (230, (0.45, 0.93), 0.13), (300, (0.4, 0.8), 0.15)),
    "fly_c": ("butterfly", (340, (0.45, 0.88), 0.12), (345, (0.48, 0.94), 0.14), (80, (0.5, 0.94), 0.12)),
    "fish_a": ("fish", (45, (0.4, 0.86), 0.17), (60, (0.5, 0.94), 0.12), (80, (0.6, 0.98), 0.06)),
    "fish_b": ("fish", (245, (0.34, 0.8), 0.13), (195, (0.45, 0.92), 0.12), (220, (0.6, 0.98), 0.05)),
    "crab": ("crab", (25, (0.34, 0.76), 0.18), (30, (0.3, 0.66), 0.17), (60, (0.6, 0.96), 0.05)),
    "lizard": ("lizard", (75, (0.34, 0.76), 0.11), (45, (0.28, 0.6), 0.12), (90, (0.6, 0.94), 0.06)),
    "car_a": ("car", (350, (0.32, 0.8), 0.19), (270, (0.16, 0.42), 0.05), (200, (0.5, 0.95), 0.1)),
    "car_b": ("car", (200, (0.32, 0.8), 0.12), (270, (0.16, 0.42), 0.05), (340, (0.5, 0.92), 0.14)),
    "car_c": ("van", (75, (0.4, 0.86), 0.15), (270, (0.16, 0.42), 0.05), (200, (0.5, 0.95), 0.1)),
    "ray": ("ray", (285, (0.24, 0.66), 0.14), (200, (0.45, 0.92), 0.12), (310, (0.5, 0.92), 0.1)),
    "whale": ("whale", (265, (0.24, 0.68), 0.1), (190, (0.46, 0.93), 0.1), (230, (0.55, 0.97), 0.05)),
}
FRAMES = dict(bird=6, gull=4, butterfly=4, fish=3, crab=2, lizard=2, car=1, van=1, ray=4, whale=4)
SIZE = dict(whale=(300, 190), ray=(96, 70), car=(76, 60), van=(80, 64))
SCALE = dict(bird=0.62, gull=0.8, butterfly=0.62, fish=0.8, crab=0.75, lizard=0.75, car=0.95, van=1.0, ray=1.0, whale=2.15)


def bird(m, f):
    if f < 2:                                             # on the ground: standing, pecking
        tip = 0.5 * f
        R = rot(pitch=-0.15 - tip)
        m.ellipsoid((0, 0.16, 0), (0.17, 0.1, 0.1), "coat", R=R)
        h = V(0.13 + 0.05 * f, 0.29 - 0.17 * f, 0)
        m.capsule((0.08, 0.2, 0), h, 0.06, 0.055, "belly", k=0.03)
        m.sphere(h, 0.068, "coat", k=0.02)
        m.cyl(h + V(0.05, -0.01 - 0.02 * f, 0), h + V(0.13, -0.03 - 0.05 * f, 0), 0.025, "amber", r2=0.004)
        for z in (-1, 1):
            m.sphere(h + V(0.035, 0.015, 0.05 * z), 0.015, "dark")
            m.ellipsoid((-0.05, 0.175, 0.08 * z), (0.16, 0.07, 0.035), "wing", R=R)
            m.capsule((0.01, 0.09, 0.04 * z), (0.02, 0.0, 0.045 * z), 0.012, None, "amber")
        m.capsule((-0.14, 0.15 + 0.08 * f, 0), (-0.3, 0.11 + 0.16 * f, 0), 0.05, 0.025, "wing", k=0.02)
        return
    a = math.sin((f - 2) / 4 * TAU)
    m.ellipsoid((0, 0.2, 0), (0.18, 0.085, 0.09), "coat")
    m.sphere((0.18, 0.25, 0), 0.068, "coat", k=0.03)
    m.cyl((0.23, 0.24, 0), (0.31, 0.225, 0), 0.025, "amber", r2=0.004)
    m.capsule((-0.14, 0.2, 0), (-0.33, 0.2, 0), 0.045, 0.06, "wing", k=0.02)
    for z in (-1, 1):
        e = V(-0.02, 0.24 + 0.16 * a, 0.22 * z)
        m.capsule((0.03, 0.24, 0.05 * z), e, 0.06, 0.055, "wing", k=0.02)
        m.capsule(e, e + V(-0.1, 0.15 * a - 0.02, 0.2 * z), 0.052, 0.018, "wing", k=0.02)


def gull(m, f):
    a = 0.75 * math.sin(f / 4 * TAU)
    m.ellipsoid((0, 0.2, 0), (0.2, 0.075, 0.08), "coat")
    m.sphere((0.19, 0.24, 0), 0.062, "belly", k=0.03)
    m.cyl((0.24, 0.235, 0), (0.33, 0.215, 0), 0.024, "amber", r2=0.004)
    m.capsule((-0.15, 0.2, 0), (-0.32, 0.2, 0), 0.04, 0.05, "coat", k=0.02)
    for z in (-1, 1):
        e = V(0.05, 0.26 + 0.1 * a, 0.27 * z)
        m.capsule((0.04, 0.23, 0.05 * z), e, 0.055, 0.045, "coat", k=0.02)
        m.capsule(e, e + V(-0.13, 0.12 * a - 0.03, 0.3 * z), 0.045, 0.012, "wing", k=0.02)


def butterfly(m, f):
    a = (1.25, 0.7, 0.05, 0.6)[f]
    m.capsule((0.09, 0.2, 0), (-0.11, 0.18, 0), 0.02, 0.012, "dark")
    for z in (-1, 1):
        u = V(0, math.sin(a), math.cos(a) * z)
        R = np.stack([V(1, 0, 0), np.cross(u, V(1, 0, 0)), u], 1).astype(f32)
        m.ellipsoid(V(0.05, 0.2, 0) + u * 0.12, (0.1, 0.012, 0.12), "wing", R=R)
        m.ellipsoid(V(-0.08, 0.19, 0) + u * 0.09, (0.075, 0.012, 0.085), "belly", R=R)
        m.capsule((0.09, 0.21, 0), (0.17, 0.27, 0.04 * z), 0.007, None, "dark")


def fish(m, f):
    s = (-0.07, 0, 0.07)[f]
    m.ellipsoid((0.04, 0.2, 0), (0.2, 0.1, 0.055), "coat")
    m.ellipsoid((0.05, 0.15, 0), (0.15, 0.06, 0.045), "belly", k=0.02)
    m.capsule((-0.13, 0.2, 0), (-0.22, 0.2, s), 0.045, 0.025, "coat", k=0.03)
    for y in (0.09, -0.09):
        m.capsule((-0.21, 0.2, s), (-0.34, 0.2 + y, s * 2.4), 0.028, 0.012, "wing")
    m.capsule((0.05, 0.29, 0), (-0.08, 0.33, 0), 0.022, 0.01, "wing", k=0.02)
    for z in (-1, 1):
        m.sphere((0.17, 0.215, 0.036 * z), 0.02, "dark")


def crab(m, f):
    m.ellipsoid((0, 0.12, 0), (0.12, 0.075, 0.17), "coat")
    for z in (-1, 1):
        m.capsule((0.08, 0.15, 0.05 * z), (0.1, 0.23, 0.06 * z), 0.012, None, "coat")
        m.sphere((0.1, 0.24, 0.06 * z), 0.022, "dark")
        m.capsule((0.07, 0.12, 0.15 * z), (0.18, 0.15 + 0.03 * f, 0.22 * z), 0.022, None, "wing")
        m.ellipsoid((0.23, 0.17 + 0.03 * f, 0.2 * z), (0.065, 0.045, 0.04), "wing")
        for i in range(3):
            k = 0.03 * (1 if (i + f) % 2 else -1)
            m.capsule((-0.06 + 0.05 * i, 0.11, 0.14 * z), (-0.1 + 0.07 * i + k, 0.0, 0.27 * z), 0.017, 0.009, "wing")


def lizard(m, f):
    s = 0.05 if f else -0.05
    m.capsule((0.12, 0.07, 0.01 * s), (-0.1, 0.07, 0), 0.055, 0.05, "coat")
    m.ellipsoid((0.22, 0.09, s * 0.3), (0.075, 0.045, 0.05), "coat", k=0.03)
    p = V(-0.12, 0.07, 0)
    for i in range(1, 7):
        t = i / 6
        q = V(-0.12 - 0.3 * t, 0.07 - 0.04 * t, s * 1.6 * math.sin(t * 4))
        m.capsule(p, q, 0.042 * (1.1 - t), 0.042 * (1.05 - t), "wing" if i % 2 else "coat")
        p = q
    for z in (-1, 1):
        m.sphere((0.24, 0.125, 0.035 * z), 0.016, "dark")
        for x, g in ((0.1, s * z), (-0.09, -s * z)):
            m.capsule((x, 0.06, 0.04 * z), (x + g, 0.01, 0.13 * z), 0.018, 0.012, "wing")


def car(m, van=False):
    if van:
        m.box((-0.06, 0.3, 0), (0.5, 0.2, 0.23), "coat", r=0.07)
        m.box((0.36, 0.34, 0), (0.12, 0.11, 0.2), "belly", r=0.05)
        m.box((-0.12, 0.52, 0), (0.22, 0.045, 0.15), "wing", r=0.02)
    else:
        m.ellipsoid((0, 0.22, 0), (0.58, 0.115, 0.25), "coat")
        m.ellipsoid((-0.06, 0.31, 0), (0.27, 0.115, 0.17), "belly", k=0.02)
        m.capsule((-0.42, 0.3, -0.2), (-0.42, 0.3, 0.2), 0.03, None, "wing")
        for z in (-1, 1):
            m.capsule((-0.4, 0.22, 0.17 * z), (-0.42, 0.31, 0.17 * z), 0.02, None, "wing")
    m.box((0, 0.13, 0), (0.42, 0.045, 0.2), "wing", r=0.03)
    for z in (-1, 1):
        for x in (-0.3, 0.3):
            m.cyl((x, 0.12, 0.2 * z), (x, 0.05, 0.21 * z), 0.1, "wing", r2=0.08)
            m.cyl((x, 0.055, 0.21 * z), (x, 0.03, 0.21 * z), 0.07, "cyan")
        m.sphere((0.53 if not van else 0.45, 0.22, 0.15 * z), 0.045, "white")
        m.sphere((-0.55, 0.24, 0.15 * z), 0.045, "rose")


def ray(m, f):
    a = math.sin(f / 4 * TAU)
    m.ellipsoid((0, 0.2, 0), (0.4, 0.075, 0.17), "coat")
    for z in (-1, 1):
        e = V(-0.02, 0.2 + 0.13 * a, 0.36 * z)
        m.capsule((0.08, 0.2, 0.08 * z), e, 0.15, 0.09, "coat", k=0.06)
        m.capsule(e, e + V(-0.16, 0.15 * a, 0.26 * z), 0.085, 0.012, "coat", k=0.05)
        m.capsule((0.26, 0.24, 0.05 * z), e + V(-0.02, 0.085, 0.02 * z), 0.014, None, "wing")
        m.capsule((0.37, 0.2, 0.09 * z), (0.5, 0.17, 0.12 * z), 0.04, 0.015, "coat", k=0.02)
        for i in range(3):
            m.sphere((0.12 - i * 0.14, 0.275, 0.09 * z), 0.024, "wing")
    m.capsule((-0.35, 0.2, 0), (-0.95, 0.2 - 0.06 * a, 0.03 * a), 0.035, 0.006, "wing", k=0.04)


def whale(m, f):
    a = math.sin(f / 4 * TAU)
    m.ellipsoid((0.15, 0.3, 0), (0.72, 0.29, 0.32), "coat")
    m.capsule((-0.2, 0.31, 0), (-0.85, 0.34 + 0.05 * a, 0), 0.25, 0.08, "coat", k=0.08)
    m.ellipsoid((0.27, 0.19, 0), (0.58, 0.2, 0.27), "belly", k=0.02)
    for q in range(-3, 4):                                # throat grooves
        m.capsule((0.72, 0.12, 0.055 * q), (0.05, 0.02, 0.07 * q), 0.012, None, "wing")
    for z in (-1, 1):
        m.capsule((0.3, 0.18, 0.26 * z), (0.04, 0.05 + 0.13 * a, 0.72 * z), 0.09, 0.03, "coat", k=0.05)
        m.capsule((-0.84, 0.35 + 0.05 * a, 0), (-1.12, 0.38 + 0.14 * a, 0.32 * z), 0.075, 0.018, "coat", k=0.04)
        m.sphere((0.62, 0.27, 0.245 * z), 0.03, "white")
        for i in range(6):
            m.sphere((0.5 - i * 0.2, 0.42 + 0.06 * math.sin(i * 1.3) - 0.012 * i, (0.2 - 0.018 * i) * z), 0.024 if i % 2 else 0.034, "wing")
    m.capsule((-0.28, 0.54, 0), (-0.42, 0.66, 0), 0.05, 0.012, "coat", k=0.04)
    for i, (x, z, r) in enumerate(((0.3, 0.06, 0.1), (0.14, -0.08, 0.13), (-0.05, 0.07, 0.09))):  # a small garden grows on it
        m.ellipsoid((x, 0.59, z), (r * 1.5, 0.05, r), "lime", k=0.02)
        m.capsule((x, 0.6, z), (x + 0.01, 0.7 + 0.03 * i, z), 0.018, None, "wood")
        m.sphere((x + 0.01, 0.75 + 0.03 * i, z), r * 0.75, "lime")


SCULPT = dict(bird=bird, gull=gull, butterfly=butterfly, fish=fish, crab=crab, lizard=lizard, car=lambda m, f: car(m), van=lambda m, f: car(m, True), ray=ray, whale=whale)
MATS = {**HM, **{k: Material(k, gain=0.88, bias=0.1, spec=0.2, shine=10) for k in ("coat", "wing", "belly")}}


def pal_for(kind):
    _, a, b, c = KINDS[kind]
    base = {k: dict(hue=h, n=q, light=l, chroma=ch, shift_dark=25) for k, (h, q, l, ch) in HR.items() if k in ("amber", "dark", "cyan", "white", "rose", "lime", "wood")}
    base.update({k: dict(hue=h, n=6, light=l, chroma=ch, shift_dark=25) for k, (h, l, ch) in zip(("coat", "wing", "belly"), (a, b, c))})
    return Palette.generated(base)


def one(job):
    n, d, f, yaw = job
    s = KINDS[n][0]
    m = KModel()
    SCULPT[s](m, f)
    kit.PPU = P0 * SCALE[s]
    size = SIZE.get(s, (56, 48))
    return (n, f"{d}{f}"), to_rgba(sprite(m, MATS, pal_for(n), size, 20 if s not in ("whale",) else 50, yaw=yaw, ss=4 if s != "whale" else 2), pal_for(n))


P0 = kit.PPU

if __name__ == "__main__":
    from PIL import Image
    ys = yaws()
    jobs = [(n, d, f, ys[d]) for n, k in KINDS.items() for d in range(8) for f in range(FRAMES[k[0]])]
    out, items = {}, []
    for (n, key), im in parallel(one, jobs):
        s = KINDS[n][0]
        a = np.asarray(im)[..., 3]
        yy, xx = np.nonzero(a)
        size, foot = SIZE.get(s, (56, 48)), (20 if s != "whale" else 50)
        x0, x1, y0, y1 = xx.min(), xx.max() + 1, yy.min(), yy.max() + 1
        assert x0 > 0 and y0 > 0 and x1 < size[0] and y1 < size[1], f"{n}{key} clipped by the cell"
        items.append((n, key, im.crop((x0, y0, x1, y1)), int(x0 - size[0] // 2), int(y0 - (size[1] - foot))))
    items.sort(key=lambda t: -t[2].height)
    W, x, y, row = 1024, 0, 0, 0
    for n, key, im, ox, oy in items:
        if x + im.width + 1 > W:
            x, y, row = 0, y + row + 1, 0
        out.setdefault(n, {})[key] = [x, y, im.width, im.height, ox, oy]
        x += im.width + 1
        row = max(row, im.height)
    sheet = Image.new("RGBA", (W, y + row))
    for n, key, im, ox, oy in items:
        sheet.paste(im, tuple(out[n][key][:2]))
    sheet.save(OUT / "world" / "fauna.png", optimize=True)
    write_json(OUT / "world" / "fauna.json", out)
    twin("fauna")
    print("fauna", len(items), sheet.size)
