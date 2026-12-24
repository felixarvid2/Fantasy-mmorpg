"""World props: trees, rocks, crystals, machinery, houses, walls. One facing each, on the 64x32 grid."""
import sys

from kit import *
from webp import twin

TAU = 2 * math.pi
RAMP = dict(
    plank=(350, 6, (0.2, 0.52), 0.045), pumpkin=(52, 7, (0.34, 0.84), 0.17), gloam=(330, 6, (0.24, 0.66), 0.12), straw=(82, 6, (0.4, 0.9), 0.09), soil=(50, 5, (0.2, 0.44), 0.05),
    bark=(45, 6, (0.22, 0.6), 0.06), leaf=(142, 7, (0.22, 0.68), 0.14), leaf2=(32, 7, (0.26, 0.66), 0.15), pine=(175, 7, (0.22, 0.6), 0.07),
    snow=(245, 6, (0.55, 0.99), 0.03), stone=(270, 7, (0.26, 0.78), 0.02), sand=(70, 7, (0.36, 0.86), 0.07), metal=(250, 7, (0.22, 0.92), 0.025),
    rust=(45, 7, (0.24, 0.68), 0.1), wood=(55, 6, (0.28, 0.72), 0.08), roof=(262, 7, (0.25, 0.68), 0.12), roof2=(22, 7, (0.27, 0.7), 0.14),
    wall=(75, 6, (0.45, 0.93), 0.04), gold=(80, 5, (0.42, 0.93), 0.125), dark=(270, 4, (0.13, 0.34), 0.03), cloth=(320, 5, (0.34, 0.76), 0.15),
    blossom=(355, 7, (0.4, 0.9), 0.12), jungle=(155, 7, (0.17, 0.62), 0.12), moss=(125, 6, (0.24, 0.6), 0.1), coral=(20, 6, (0.4, 0.86), 0.16), brass=(72, 7, (0.26, 0.9), 0.1),
    slate=(230, 7, (0.2, 0.66), 0.05), copper=(170, 7, (0.28, 0.76), 0.08), marble=(80, 7, (0.46, 0.98), 0.018), vine=(135, 5, (0.22, 0.58), 0.12), brick=(35, 7, (0.24, 0.66), 0.08), dream=(285, 7, (0.24, 0.86), 0.09), paper=(85, 5, (0.55, 0.96), 0.04),
    cloud=(250, 8, (0.62, 1.0), 0.045),
    cyan=(205, 5, (0.45, 0.96), 0.14), violet=(310, 5, (0.4, 0.92), 0.17), lime=(140, 5, (0.45, 0.95), 0.17), amber=(65, 5, (0.5, 0.95), 0.15), rose=(355, 5, (0.45, 0.9), 0.17),
)
PALETTES = [set("bark leaf leaf2 pine snow stone gold cyan violet lime amber rose cloth".split())]
MATS = {k: Material(k, gain=1.0, bias=0.04, spec=0.05) for k in RAMP}
for k_ in ("roof", "roof2", "copper", "slate", "stone", "brick", "marble", "wood", "metal", "brass", "sand", "dark", "dream", "wall", "bark", "plank"):
    MATS[k_ + "_d"] = Material(k_, gain=0.62, bias=-0.04)      # joints and shaded courses
    MATS[k_ + "_l"] = Material(k_, gain=0.95, bias=0.16)       # lit edges
MATS.update(
    roof=Material("roof", gain=0.78, bias=0.04, bump=0.35, bump_freq=9), roof2=Material("roof2", gain=0.78, bias=0.04, bump=0.35, bump_freq=9), copper=Material("copper", gain=0.8, bias=0.04, bump=0.4, bump_freq=8), slate=Material("slate", gain=0.82, bias=0.05, bump=0.4, bump_freq=8),
    brick=Material("brick", gain=0.9, bias=0.05, bump=0.6, bump_freq=10), marble=Material("marble", gain=0.86, bias=0.08, bump=0.3, bump_freq=6, spec=0.2), brass=Material("brass", gain=0.9, bias=0.03, spec=0.85, shine=18), dream=Material("dream", gain=0.95, bias=0.05, bump=0.5, bump_freq=7),
    lf=Material("leaf", gain=1.02, bias=0.02), lf2=Material("leaf2", gain=1.02, bias=0.02), lfp=Material("blossom", gain=0.95, bias=0.08), lfj=Material("jungle", gain=1.05, bias=0.02), vine=Material("vine", gain=1.0, bias=0.05), moss=Material("moss", gain=1.0, bias=0.02, bump=0.8, bump_freq=14),
    metal=Material("metal", gain=0.9, bias=0.03, spec=0.8, shine=20), gold=Material("gold", gain=0.92, bias=0.05, spec=0.9, shine=20),
    bark=Material("bark", gain=1.0, bias=0.04, bump=0.7, bump_freq=16), leaf=Material("leaf", gain=1.0, bias=0.02, bump=1.1, bump_freq=9),
    leaf2=Material("leaf2", gain=1.0, bias=0.02, bump=1.1, bump_freq=9), pine=Material("pine", gain=1.0, bias=0.04, bump=1.0, bump_freq=10),
    stone=Material("stone", gain=1.0, bias=0.03, bump=0.6, bump_freq=8), sand=Material("sand", gain=1.0, bias=0.02, bump=0.5, bump_freq=8),
    rust=Material("rust", gain=1.0, bias=0.05, bump=0.6, bump_freq=10, spec=0.25), wood=Material("wood", gain=1.0, bias=0.04, bump=0.5, bump_freq=14),
    wall=Material("wall", gain=0.9, bias=0.06, bump=0.25, bump_freq=10), snow=Material("snow", gain=0.85, bias=0.14, bump=0.25, bump_freq=6),
    **{k: Material(k, gain=0.75, bias=0.24, spec=0.6, shine=12) for k in ("cyan", "violet", "lime", "amber", "rose")})


def rng(n):
    return np.random.default_rng(n)


LEAF = dict(leaf="lf", leaf2="lf2", blossom="lfp", jungle="lfj")


def crown(m, c, r, mat, seed, n=8, squash=0.75, fruit=None, leaf=0.085, per=34):
    """A canopy: dark core blobs, then real leaf clusters scattered over every blob."""
    g = rng(seed)
    lm = LEAF.get(mat, mat)
    blobs = [(np.asarray(c, f32), r * 0.72)]
    for i in range(n):
        t, u = i * 2.4 + g.uniform(-0.3, 0.3), g.uniform(-0.3, 0.95)
        w = math.sqrt(1 - min(u * u, 1))
        blobs.append((c + V(math.cos(t) * w, u * squash, math.sin(t) * w) * r * 0.66, r * g.uniform(0.34, 0.48)))
    for p, q in blobs:
        m.ellipsoid(p, (q * 0.94, q * 0.86, q * 0.94), lm)
    for p, q in blobs[1:]:
        k = int(per * (q / 0.3) ** 2 * (0.085 / leaf) ** 1.2)
        for i in range(k):
            u = 1 - 2 * (i + 0.5) / k
            t = i * 2.39996 + g.uniform(-0.3, 0.3)
            w = math.sqrt(1 - u * u)
            d = V(math.cos(t) * w, u, math.sin(t) * w)
            at = p + d * q * g.uniform(0.9, 1.1)
            if any(np.linalg.norm(at - p2) < q2 * 0.86 for p2, q2 in blobs if p2 is not p):
                continue
            tilt = unit(d + V(g.uniform(-0.5, 0.5), g.uniform(-0.1, 0.6), g.uniform(-0.5, 0.5)))
            m.ellipsoid(at, (leaf * 0.36, leaf * g.uniform(0.75, 1.2), leaf * g.uniform(0.75, 1.2)), lm, R=frame_from(tilt, (0.3, 1, 0.2)))
    if fruit:
        for i in range(9):
            p, q = blobs[1 + i % n]
            d = unit(V(g.uniform(0.2, 1), g.uniform(-0.4, 0.5), g.uniform(0.2, 1)))
            m.sphere(p + d * q * 1.12, 0.05, fruit)


def bricks(P_, w=0.3, h=0.16, joint=0.022):
    """Mask of mortar joints on vertical faces, from world position."""
    y = P_[:, 1]
    row = np.floor(y / h)
    side = P_[:, 0] + P_[:, 2]
    u = (side + row * w * 0.5) % w
    return ((y % h) < joint) | (u < joint * 1.2)


def tree(seed, mat="leaf", fruit="cyan", h=1.5, r=0.75):
    m, g = KModel(), rng(seed)
    b = V(g.uniform(-0.1, 0.1), h * 0.55, g.uniform(-0.1, 0.1))
    m.capsule((0, 0, 0), b, 0.15, 0.1, "bark", k=0.05)
    for a in range(5):
        t = a * TAU / 5 + seed
        m.capsule((0, 0.08, 0), (0.28 * math.cos(t), -0.02, 0.28 * math.sin(t)), 0.08, 0.03, "bark", k=0.06)
    for a in range(3):
        t = a * TAU / 3 + seed * 2
        m.capsule(b - V(0, 0.1, 0), b + V(0.35 * math.cos(t), 0.35, 0.35 * math.sin(t)), 0.07, 0.04, "bark", k=0.04)
    crown(m, b + V(0, 0.6, 0), r, mat, seed, fruit=fruit)
    return m


def shroomtree(cap="violet", spot="cyan", h=1.4, seed=0):
    m = KModel()
    m.capsule((0, 0, 0), (0.06, h, 0.03), 0.17, 0.11, "wall", k=0.05)
    for y in (0.4, 0.52):
        m.torus((0.03, h * y + 0.2, 0.015), 0.13, 0.03, "wall", k=0.03)
    m.ellipsoid((0.06, h - 0.03, 0.03), (0.6, 0.09, 0.6), "wall")
    m.ellipsoid((0.06, h + 0.04, 0.03), (0.68, 0.36, 0.68), "cloth" if cap == "cloth" else cap)
    g = rng(seed + 5)
    for i in range(10):
        t, u = g.uniform(0, TAU), g.uniform(0.1, 0.9)
        d = V(math.cos(t) * math.sqrt(1 - u * u) * 0.66, u * 0.35, math.sin(t) * math.sqrt(1 - u * u) * 0.66)
        m.sphere(V(0.06, h + 0.04, 0.03) + d, g.uniform(0.05, 0.09), spot)
    m.capsule((0.3, 0, 0.2), (0.32, 0.3, 0.2), 0.05, 0.035, "wall")
    m.ellipsoid((0.32, 0.33, 0.2), (0.16, 0.1, 0.16), "cloth" if cap == "cloth" else cap)
    return m


def pine(seed=0, snow=True):
    m = KModel()
    m.capsule((0, 0, 0), (0, 0.5, 0), 0.12, 0.09, "bark")
    for q in range(4):
        y, r = 0.4 + q * 0.42, 0.66 - q * 0.14
        m.cyl((0, y, 0), (0, y + 0.52, 0), r, "pine", k=0.03, r2=0.06)
        if snow:
            m.cyl((0, y + 0.16, 0), (0, y + 0.56, 0), r * 0.74, "snow", k=0.0, r2=0.05)
    return m


def deadtree(seed=0):
    m, g = KModel(), rng(seed)
    p = V(0, 0, 0)
    for q in range(4):
        n = p + V(g.uniform(-0.12, 0.16), 0.36, g.uniform(-0.12, 0.12))
        m.capsule(p, n, 0.13 - 0.025 * q, 0.105 - 0.025 * q, "bark", k=0.03)
        for s in (-1, 1):
            t = g.uniform(0, TAU)
            e = n + V(0.4 * math.cos(t), 0.25, 0.4 * math.sin(t))
            m.capsule(n, e, 0.05, 0.02, "bark", k=0.02)
            m.capsule(e, e + V(0.15 * math.cos(t + 1), 0.16, 0.15 * math.sin(t + 1)), 0.02, 0.006, "bark")
        p = n
    return m


def bush(mat="leaf", fruit="rose", seed=0):
    m = KModel()
    crown(m, V(0, 0.2, 0), 0.36, mat, seed, n=8, fruit=fruit)
    return m


def roofing(names_mats, h=0.13, w=0.26):
    """Rule: overlapping shingles on every sloped face of the given roof materials."""
    def f(P_, nr, names):
        y = P_[:, 1]
        row = np.floor(y / h)
        ax = np.where(np.abs(nr[:, 0]) > np.abs(nr[:, 2]), P_[:, 2], P_[:, 0])
        u = (ax + row * w * 0.5) % w
        v = y % h
        return [n + ("_d" if v[i] < 0.03 or (u[i] < 0.026 and v[i] < 0.1) else "_l" if v[i] > h - 0.022 else "") if n in names_mats and nr[i, 1] < 0.97 else n for i, n in enumerate(names)]
    return f


def masonry(mats, w=0.3, h=0.16, joint=0.022):
    def f(P_, nr, names):
        j = bricks(P_, w, h, joint) & (np.abs(nr[:, 1]) < 0.6)
        return [n + "_d" if n in mats and j[i] else n for i, n in enumerate(names)]
    return f


def planks(mats, w=0.14):
    def f(P_, nr, names):
        s_ = np.where(np.abs(nr[:, 1]) > 0.6, P_[:, 2], P_[:, 1])
        j = (s_ % w) < 0.02
        return [n + "_d" if n in mats and j[i] else n for i, n in enumerate(names)]
    return f


def chain(*fs):
    def f(P_, nr, names):
        for q in fs:
            names = q(P_, nr, names)
        return names
    return f


def ruled(m, *fs):
    m.rules = chain(*fs)
    return m


def rock(mat="stone", seed=0, top=None, s=1.0):
    m, g = KModel(), rng(seed)
    for i in range(5):
        c = V(g.uniform(-0.22, 0.22), 0.1 + g.uniform(0, 0.1), g.uniform(-0.22, 0.22)) * s
        h = V(g.uniform(0.16, 0.26), g.uniform(0.14, 0.3), g.uniform(0.16, 0.26)) * s
        m.box(c, h, mat, R=rot(yaw=g.uniform(0, 3), pitch=g.uniform(-0.3, 0.3), roll=g.uniform(-0.3, 0.3)), r=0.05 * s, k=0.02)
        if top:
            m.ellipsoid(c + V(0, h[1] * 0.95, 0), (h[0] * 0.95, 0.07 * s, h[2] * 0.95), top, k=0.02)
    return m


def crystal(mat="cyan", seed=0, s=1.0, base="stone"):
    m, g = KModel(), rng(seed)
    m.ellipsoid((0, 0.02, 0), (0.32 * s, 0.1, 0.32 * s), base)
    for i in range(6):
        t = i * TAU / 6 + g.uniform(-0.3, 0.3)
        ln = g.uniform(0.45, 0.8) * s if i else 1.15 * s
        lean = g.uniform(0.25, 0.5) if i else 0.05
        a = V(0.12 * math.cos(t), 0, 0.12 * math.sin(t)) * s if i else V(0, 0, 0)
        d = unit(V(math.cos(t) * lean, 1, math.sin(t) * lean))
        r = (0.085 if i else 0.13) * s
        m.box(a + d * ln * 0.42, (ln * 0.42, r, r), mat, R=basis_(d, t), r=0.01)
        m.cyl(a + d * ln * 0.8, a + d * ln * 1.08, r * 1.18, mat, r2=0.004)
    return m


def basis_(d, t):
    return frame_from(d, (math.cos(t), 0.1, math.sin(t)))


def grass(mat="leaf", tip=None, seed=0, n=9):
    m, g = KModel(), rng(seed)
    for i in range(n):
        t = g.uniform(0, TAU)
        b = V(0.12 * math.cos(t), 0, 0.12 * math.sin(t))
        e = b * 2.0 + V(0, g.uniform(0.16, 0.34), 0)
        m.capsule(b, e, 0.03, 0.008, mat)
        if tip and i % 2:
            m.sphere(e, 0.045, tip)
    return m


def flower(mat="cyan", seed=0):
    m, g = KModel(), rng(seed)
    for i in range(3):
        t = i * TAU / 3 + seed
        b = V(0.14 * math.cos(t), 0, 0.14 * math.sin(t))
        e = b + V(0.02, g.uniform(0.2, 0.36), 0.02)
        m.capsule(b, e, 0.016, None, "leaf")
        for a in range(5):
            u = a * TAU / 5
            m.ellipsoid(e + V(0.06 * math.cos(u), 0.015, 0.06 * math.sin(u)), (0.05, 0.02, 0.05), mat)
        m.sphere(e + V(0, 0.03, 0), 0.03, "amber")
    m.ellipsoid((0, 0.02, 0), (0.2, 0.03, 0.2), "leaf")
    return m


def lamp(mat="cyan"):
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.12, 0), 0.16, "stone", r2=0.12)
    m.cyl((0, 0.1, 0), (0, 1.2, 0), 0.045, "metal")
    m.torus((0, 0.65, 0), 0.055, 0.02, "gold")
    m.torus((0, 1.42, 0), 0.17, 0.028, "gold", axis=(1, 0, 1))
    m.sphere((0, 1.42, 0), 0.1, mat)
    m.cyl((0, 1.2, 0), (0, 1.27, 0), 0.08, "gold", r2=0.03)
    return m


def house(roof="roof", seed=0, glow="amber"):
    """3x3 tiles: fantasy timber frame with ship plating and a rooftop dish."""
    m = KModel()
    m.box((0, 0.08, 0), (1.32, 0.1, 1.32), "stone", r=0.03)
    m.box((0, 0.75, 0), (1.18, 0.65, 1.18), "wall", r=0.03)
    for x in (-1.18, 0, 1.18):
        for z in (-1.18, 1.18):
            m.box((x, 0.75, z), (0.07, 0.66, 0.07), "wood", r=0.015)
            m.box((z, 0.75, x), (0.07, 0.66, 0.07), "wood", r=0.015)
    for z in (-1.2, 1.2):
        m.box((0, 1.38, z), (1.26, 0.07, 0.07), "wood", r=0.015)
        m.box((z, 1.38, 0), (0.07, 0.07, 1.26), "wood", r=0.015)
    for s in (-1, 1):                                     # gable roof, ridge along x
        n = unit(V(0, 0.8, s * 1.0))
        t = unit(V(0, -1.0, s * 0.8))
        F = np.stack([V(1, 0, 0), n, np.cross(V(1, 0, 0), n)], 1).astype(f32)
        m.box(V(0, 1.98, s * 0.72), (1.45, 0.07, 1.0), roof, R=F, r=0.02)
        for q in range(5):
            m.box(V(0, 2.62, s * 0.05) + t * (0.2 + 0.4 * q) + n * 0.03, (1.46, 0.035, 0.03), "metal" if q == 2 else roof, R=F, r=0.01)
    m.capsule((-1.45, 2.66, 0), (1.45, 2.66, 0), 0.08, None, "gold")
    for q in range(6):
        m.box((1.14, 1.42 + 0.2 * q, 0), (0.06, 0.12, 1.12 - 0.21 * q), "wall", r=0.01)
    m.box((1.22, 0.55, 0.5), (0.05, 0.45, 0.26), "wood", r=0.02)
    m.sphere((1.28, 0.55, 0.33), 0.035, "gold")
    m.box((1.25, 1.1, 0.5), (0.1, 0.03, 0.34), "metal", r=0.01)
    m.box((1.2, 0.85, -0.5), (0.05, 0.24, 0.26), "wood", r=0.01)
    m.box((1.215, 0.85, -0.5), (0.05, 0.19, 0.21), glow, r=0.01)
    m.box((1.225, 0.85, -0.5), (0.05, 0.19, 0.018), "wood", r=0.005)
    for x in (-0.55, 0.55):
        m.box((x, 0.85, 1.2), (0.26, 0.24, 0.05), "wood", r=0.01)
        m.box((x, 0.85, 1.215), (0.21, 0.19, 0.05), glow, r=0.01)
        m.box((x, 0.85, 1.225), (0.018, 0.19, 0.05), "wood", r=0.005)
        m.box((x, 0.56, 1.28), (0.28, 0.06, 0.08), "leaf", r=0.03)
    m.sphere((1.26, 1.85, 0), 0.13, glow)
    m.torus((1.26, 1.85, 0), 0.15, 0.03, "gold", axis=(1, 0, 0))
    m.cyl((-0.6, 2.2, -0.5), (-0.6, 3.0, -0.5), 0.14, "stone")
    m.cyl((-0.6, 2.95, -0.5), (-0.6, 3.08, -0.5), 0.18, "metal")
    m.capsule((0.6, 2.5, 0.2), (0.6, 3.1, 0.2), 0.03, None, "metal")
    m.ellipsoid((0.62, 3.16, 0.24), (0.3, 0.3, 0.07), "metal", R=frame_from((0, 0.5, 1), (1, 0, 0)))
    m.sphere((0.66, 3.28, 0.42), 0.05, glow)
    return m


def stall(mat="cloth", glow="amber"):
    m = KModel()
    for x in (-0.55, 0.55):
        for z in (-0.7, 0.7):
            m.capsule((x, 0, z), (x, 1.25 + 0.2 * (x < 0), z), 0.045, None, "wood")
    m.box((0.45, 0.35, 0), (0.2, 0.35, 0.72), "wood", r=0.02)
    m.box((0.45, 0.72, 0), (0.26, 0.04, 0.78), "metal", r=0.02)
    for q in range(6):
        m.box((0.05, 1.42, -0.75 + 0.3 * q), (0.8, 0.04, 0.15), mat if q % 2 else "wall", R=rot(pitch=-0.26), r=0.02)
        m.sphere((0.8, 1.17, -0.75 + 0.3 * q), 0.13, mat if q % 2 else "wall")
    for z, k in ((-0.5, "rose"), (-0.25, "cyan"), (0.05, "lime"), (0.3, glow), (0.55, "violet")):
        m.cyl((0.45, 0.76, z), (0.45, 0.9, z), 0.06, k, r2=0.045)
        m.sphere((0.45, 0.93, z), 0.03, "gold")
    return m


def core():
    """The plaza core: a floating starship heart over a rune basin."""
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.16, 0), 1.25, "stone")
    m.cyl((0, 0.1, 0), (0, 0.3, 0), 1.0, "metal")
    m.torus((0, 0.3, 0), 1.0, 0.07, "gold")
    m.cyl((0, 0.2, 0), (0, 0.33, 0), 0.88, "cyan")
    for a in range(4):
        t = a * TAU / 4 + TAU / 8
        d = V(math.cos(t), 0, math.sin(t))
        m.capsule(d * 1.05, d * 1.0 + V(0, 1.0, 0), 0.11, 0.08, "stone")
        m.capsule(d * 1.0 + V(0, 1.0, 0), d * 0.62 + V(0, 1.5, 0), 0.08, 0.02, "gold", k=0.02)
        m.sphere(d * 1.0 + V(0, 1.05, 0), 0.12, "metal")
    m.cyl((0, 1.55, 0), (0, 2.35, 0), 0.34, "cyan", r2=0.01)
    m.cyl((0, 1.0, 0), (0, 1.55, 0), 0.01, "cyan", r2=0.34)
    m.torus((0, 1.55, 0), 0.6, 0.045, "gold", axis=(0.3, 1, 0.1))
    m.torus((0, 1.55, 0), 0.76, 0.03, "metal", axis=(-0.4, 1, 0.3))
    return m


def hull():
    """The Hollowstar: the crashed prow, half swallowed by roots."""
    m = KModel()
    R = rot(yaw=0.0, pitch=0.16, roll=0.12)
    P = lambda *o: V(0, 0.9, 0) + R @ V(*o)
    m.ellipsoid(P(0, 0.6, 0), (4.2, 1.9, 1.75), "metal", R=R)
    m.ellipsoid(P(-0.3, 0.6, 0), (3.7, 1.7, 1.9), "stone", R=R)
    for q in range(8):
        x = -3.0 + 0.82 * q
        r = math.sqrt(max(0.05, 1 - (x / 4.2) ** 2))
        m.torus(P(x, 0.6, 0), 1.84 * r, 0.09, "metal" if q % 3 else "gold", axis=R @ V(1, 0, 0))
    for q in range(6):
        x = -2.3 + 0.82 * q
        r = math.sqrt(1 - (x / 4.2) ** 2)
        m.sphere(P(x, 0.95, 1.77 * r), 0.2, "cyan")
        m.torus(P(x, 0.95, 1.78 * r), 0.22, 0.05, "gold", axis=R @ V(0, 0.2, 1))
    m.ellipsoid(P(3.3, 1.2, 0), (0.75, 0.5, 0.75), "cyan", R=R)
    m.box(P(-1.2, 2.5, 0), (1.4, 0.55, 0.09), "metal", R=R @ rot(pitch=0.25), r=0.05)
    m.box(P(-2.0, 3.1, 0), (0.7, 0.5, 0.07), "roof", R=R @ rot(pitch=0.4), r=0.05)
    m.box(P(-0.8, 0.3, 1.9), (1.3, 0.08, 0.75), "metal", R=R @ rot(roll=0.3), r=0.04)
    m.box(P(0.7, 0.0, 1.62), (0.42, 0.75, 0.22), "dark", R=R, r=0.08)
    m.box(P(0.7, 0.0, 1.7), (0.5, 0.05, 0.22), "gold", R=R, r=0.02)
    g = rng(4)
    for i in range(12):
        x = g.uniform(-3.6, 3.4)
        z = 1.6 * math.sqrt(1 - (x / 4.2) ** 2)
        a, b, c = V(x, 0, z + 0.9), P(x * 0.9, 0.9, z + 0.25), P(x * 0.8, 2.2, 0.4)
        m.capsule(a, b, 0.15, 0.11, "bark", k=0.04)
        m.capsule(b, c, 0.11, 0.05, "bark", k=0.04)
    for i in range(14):
        x = g.uniform(-3.8, 3.8)
        m.sphere(V(x, g.uniform(0.0, 0.3), 1.9 * math.sqrt(max(0.02, 1 - (x / 4.3) ** 2)) + g.uniform(0.1, 0.8)), g.uniform(0.22, 0.42), "leaf", k=0.05)
    for i in range(8):
        x = g.uniform(-3, 2.6)
        m.sphere(P(x, 2.35 - 0.12 * x * x * 0.4, g.uniform(-0.2, 0.7)), g.uniform(0.2, 0.36), "leaf", k=0.05)
    return m


def gate(mat="cyan"):
    """Warp gate: a rune ring standing across a tile."""
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.1, 0), 0.85, "stone")
    m.cyl((0, 0.08, 0), (0, 0.13, 0), 0.7, "metal")
    m.torus((0, 0.13, 0), 0.6, 0.035, mat)
    ax = unit(V(1, 0, 1))
    m.torus((0, 0.95, 0), 0.78, 0.09, "metal", axis=ax)
    m.torus((0, 0.95, 0), 0.68, 0.035, mat, axis=ax)
    u = unit(V(1, 0, -1))
    for a in range(8):
        t = a * TAU / 8
        c = V(0, 0.95, 0) + u * 0.78 * math.cos(t) + V(0, 0.78 * math.sin(t), 0)
        m.box(c, (0.1, 0.1, 0.13), "gold" if a % 2 else "metal", R=frame_from(ax), r=0.03)
    for s in (-1, 1):
        m.box(u * 0.62 * s + V(0, 0.2, 0), (0.2, 0.22, 0.2), "stone", r=0.05)
    return m


def block(kind="metal", glow="cyan", seed=0, h=1.15):
    """Dungeon wall cube, one tile."""
    m = KModel()
    m.box((0, h / 2, 0), (0.5, h / 2, 0.5), kind, r=0.012)
    m.box((0, h - 0.04, 0), (0.5, 0.05, 0.5), "dark" if kind == "metal" else kind, r=0.01)
    m.box((0, h - 0.01, 0), (0.42, 0.05, 0.42), kind + "_d", r=0.02)
    m.box((0, h + 0.03, 0), (0.2, 0.02, 0.2), "dark", r=0.01)
    for s in (1,):
        m.box((0.49, h * 0.5, 0), (0.03, h * 0.36, 0.4), kind, r=0.015)
        m.box((0, h * 0.5, 0.49), (0.4, h * 0.36, 0.03), kind, r=0.015)
        m.box((0.5, 0.07, 0), (0.03, 0.07, 0.5), "dark", r=0.01)
        m.box((0, 0.07, 0.5), (0.5, 0.07, 0.03), "dark", r=0.01)
    if seed == 1:
        m.box((0.515, h * 0.62, 0), (0.02, 0.05, 0.3), glow, r=0.01)
        m.box((0, h * 0.62, 0.515), (0.3, 0.05, 0.02), glow, r=0.01)
    if seed == 2:
        for q in (-0.2, 0, 0.2):
            m.capsule((0.53, 0.1, q), (0.53, h - 0.12, q), 0.045, None, "rust")
            m.box((q, h * 0.5, 0.53), (0.05, h * 0.3, 0.03), "dark", r=0.01)
    return m


def wreck(seed=0):
    """A dead war-mech, half sunk."""
    m = KModel()
    R = rot(yaw=0.5, pitch=0.35, roll=0.3)
    P = lambda *o: V(0, 0.35, 0) + R @ V(*o)
    m.box(P(0, 0.1, 0), (0.45, 0.36, 0.5), "rust", R=R, r=0.12)
    m.sphere(P(0.42, 0.12, 0), 0.18, "dark")
    m.torus(P(0.44, 0.12, 0), 0.19, 0.04, "metal", axis=R @ V(1, 0, 0))
    m.box(P(0.05, 0.55, 0), (0.18, 0.14, 0.2), "metal", R=R, r=0.05)
    m.box(P(0.22, 0.55, 0), (0.03, 0.03, 0.13), "amber", R=R, r=0.01)
    m.capsule(P(0, 0.3, 0.6), V(0.5, 0.06, 0.95), 0.14, 0.12, "metal")
    m.box((0.62, 0.1, 1.0), (0.18, 0.12, 0.14), "rust", R=rot(yaw=0.6), r=0.05)
    m.capsule(P(-0.1, 0.35, -0.6), P(-0.1, 1.0, -0.75), 0.12, 0.09, "rust")
    m.capsule(P(-0.1, 1.0, -0.75), P(0.25, 1.15, -0.7), 0.09, 0.06, "metal")
    for i in range(6):
        t = i * 1.1
        m.sphere((0.5 * math.cos(t), 0.05, 0.55 * math.sin(t)), 0.2, "leaf", k=0.05)
    m.ellipsoid(P(-0.1, 0.45, 0.1), (0.3, 0.08, 0.3), "leaf", R=R, k=0.03)
    return m


def ribs():
    m = KModel()
    for q in range(5):
        x = -0.8 + 0.4 * q
        h = 1.15 - 0.09 * (q - 2) ** 2
        for s in (-1, 1):
            m.capsule((x, 0, 0.55 * s), (x - 0.05, h * 0.6, 0.62 * s), 0.075, 0.065, "wall", k=0.02)
            m.capsule((x - 0.05, h * 0.6, 0.62 * s), (x - 0.1, h, 0.12 * s), 0.065, 0.02, "wall", k=0.02)
    m.capsule((-1.0, 0.1, 0), (0.95, 0.06, 0), 0.1, 0.07, "wall")
    m.ellipsoid((0, -0.02, 0), (1.1, 0.12, 0.6), "sand")
    return m


def pillar(broken=False, mat="stone", glow="cyan"):
    m = KModel()
    m.box((0, 0.08, 0), (0.32, 0.09, 0.32), mat, r=0.02)
    h = 0.75 if broken else 1.7
    m.cyl((0, 0.1, 0), (0, h, 0), 0.21, mat, r2=0.19)
    m.box((0.19, h * 0.55, 0), (0.03, h * 0.28, 0.035), glow, r=0.01)
    m.box((0, h * 0.55, 0.19), (0.035, h * 0.28, 0.03), glow, r=0.01)
    if broken:
        m.box((0.02, h, 0.02), (0.17, 0.1, 0.16), mat, R=rot(yaw=0.5, pitch=0.3), r=0.03)
        m.cyl((0.4, 0.12, 0.3), (0.75, 0.12, 0.05), 0.15, mat)
    else:
        m.box((0, h + 0.05, 0), (0.3, 0.08, 0.3), mat, r=0.02)
        m.sphere((0, h + 0.28, 0), 0.14, glow)
    return m


def crate():
    m = KModel()
    m.box((0, 0.26, 0), (0.27, 0.26, 0.27), "wood", r=0.02)
    for a in (-0.25, 0.25):
        m.box((a, 0.26, 0), (0.035, 0.28, 0.29), "metal", r=0.01)
        m.box((0, 0.26, a), (0.29, 0.28, 0.035), "metal", r=0.01)
    m.box((0.28, 0.27, 0), (0.02, 0.07, 0.09), "amber", r=0.01)
    return m


def barrel(glow="lime"):
    m = KModel()
    m.cyl((0, 0, 0), (0, 0.55, 0), 0.23, "rust")
    for y in (0.08, 0.3, 0.5):
        m.torus((0, y, 0), 0.23, 0.025, "metal")
    m.cyl((0, 0.53, 0), (0, 0.57, 0), 0.18, glow)
    return m


def console(glow="cyan"):
    m = KModel()
    m.box((-0.05, 0.3, 0), (0.22, 0.3, 0.36), "metal", r=0.04)
    m.box((0.1, 0.62, 0), (0.22, 0.03, 0.38), "dark", R=rot(pitch=-0.5), r=0.01)
    m.box((0.11, 0.65, 0), (0.18, 0.02, 0.32), glow, R=rot(pitch=-0.5), r=0.01)
    m.box((-0.18, 0.95, 0), (0.03, 0.26, 0.36), "dark", r=0.02)
    m.box((-0.15, 0.95, 0), (0.02, 0.21, 0.31), glow, r=0.01)
    m.box((0.18, 0.2, 0.2), (0.02, 0.1, 0.08), "amber", r=0.01)
    return m


def banner(mat="roof2"):
    m = KModel()
    m.capsule((0, 0, 0), (0, 1.75, 0), 0.04, None, "wood")
    m.sphere((0, 1.8, 0), 0.07, "gold")
    m.capsule((0, 1.6, -0.02), (0.0, 1.6, 0.46), 0.03, None, "gold")
    m.box((0, 1.15, 0.25), (0.02, 0.42, 0.18), mat, r=0.01)
    m.cyl((0, 0.74, 0.25), (0, 0.55, 0.25), 0.12, mat, r2=0.01)
    m.sphere((0.03, 1.22, 0.25), 0.08, "gold")
    return m


def tent():
    m = KModel()
    m.cyl((0, 0, 0), (0, 1.15, 0), 1.05, "sand", r2=0.09)
    for a in range(8):
        t = a * TAU / 8
        m.capsule((1.07 * math.cos(t), 0, 1.07 * math.sin(t)), (0.1 * math.cos(t), 1.17, 0.1 * math.sin(t)), 0.04, 0.03, "roof2")
    m.sphere((0, 1.25, 0), 0.09, "gold")
    m.box((0.68, 0.25, 0.68), (0.12, 0.34, 0.24), "dark", R=rot(yaw=-0.785, pitch=0.7), r=0.06)
    return m


def spire(mat="violet", seed=0):
    """Core Sanctum: an obsidian spine with void light."""
    m, g = KModel(), rng(seed)
    for i in range(4):
        t = i * TAU / 4 + seed
        d = unit(V(math.cos(t) * 0.35, 1, math.sin(t) * 0.35)) if i else V(0, 1, 0)
        ln = 2.1 if i == 0 else g.uniform(0.7, 1.3)
        b = V(0.2 * math.cos(t), 0, 0.2 * math.sin(t)) if i else V(0, 0, 0)
        m.cyl(b, b + d * ln, 0.22 if i == 0 else 0.15, "dark", r2=0.01)
        for q in range(4):
            f = 0.15 + 0.17 * q
            m.sphere(b + d * ln * f + V(0.17, 0, 0.17) * (1 - f) * (0.75 if i else 1), 0.04, mat)
    return m


# name: (builder, cell w, cell h, foot)
P = {
    "tree_a": (lambda: tree(1), 136, 150, 34), "tree_b": (lambda: tree(4, fruit="lime", h=1.7, r=0.85), 150, 170, 36), "tree_c": (lambda: tree(9, fruit=None, h=1.3, r=0.66), 124, 132, 32),
    "rust_a": (lambda: tree(2, "leaf2", "amber", 1.6, 0.8), 140, 160, 34), "rust_b": (lambda: tree(6, "leaf2", None, 1.9, 0.9), 156, 180, 36), "dead": (lambda: deadtree(3), 110, 110, 26),
    "shroom_a": (lambda: shroomtree("violet", "cyan"), 110, 110, 28), "shroom_b": (lambda: shroomtree("cloth", "amber", 1.0, 3), 110, 96, 28),
    "pine_a": (lambda: pine(), 100, 126, 26), "pine_b": (lambda: pine(snow=False), 100, 126, 26),
    "bush_a": (lambda: bush(), 60, 52, 18), "bush_b": (lambda: bush("leaf2", None, 3), 60, 52, 18),
    "rock_a": (lambda: rock(seed=1), 70, 56, 22), "rock_b": (lambda: rock(seed=5, s=1.7, top="leaf"), 110, 90, 32), "rock_s": (lambda: rock("sand", 2, s=1.6), 110, 90, 32),
    "rock_i": (lambda: rock("stone", 3, "snow", 1.5), 100, 80, 30), "rock_v": (lambda: rock("dark", 4, None, 1.5), 100, 80, 30),
    "cry_c": (lambda: crystal("cyan", 1), 70, 74, 20), "cry_v": (lambda: crystal("violet", 2, 1.25), 84, 90, 22), "cry_a": (lambda: crystal("amber", 3, 1.1, "sand"), 78, 80, 20), "cry_r": (lambda: crystal("rose", 6, 0.9), 70, 70, 20),
    "cry_big": (lambda: crystal("cyan", 8, 2.0), 130, 138, 32),
    "grass_a": (lambda: grass(seed=1), 40, 32, 12), "grass_b": (lambda: grass("leaf2", None, 2), 40, 32, 12), "reed": (lambda: grass("leaf", "amber", 3, 11), 40, 34, 12), "dry": (lambda: grass("sand", None, 4), 40, 32, 12),
    "flower_c": (lambda: flower("cyan", 1), 40, 36, 12), "flower_r": (lambda: flower("rose", 2), 40, 36, 12), "flower_v": (lambda: flower("violet", 3), 40, 36, 12),
    "lamp": (lamp, 44, 84, 14), "lamp_a": (lambda: lamp("amber"), 44, 84, 14),
    "house_a": (lambda: house("roof"), 210, 210, 62), "house_b": (lambda: house("roof2", 1, "amber"), 210, 210, 62),
    "stall_a": (lambda: stall("cloth"), 124, 150, 40), "stall_b": (lambda: stall("roof", "rose"), 124, 150, 40),
    "core": (core, 136, 150, 40), "hull": (hull, 420, 330, 110), "gate": (gate, 100, 124, 30),
    "wall_a": (block, 70, 84, 20), "wall_b": (lambda: block(seed=1), 70, 84, 20), "wall_c": (lambda: block(seed=2), 70, 84, 20), "wall_v": (lambda: block("dark", "violet", 1), 70, 84, 20),
    "wreck": (wreck, 130, 140, 42), "ribs": (ribs, 140, 104, 42), "pillar": (pillar, 56, 104, 18), "pillar_b": (lambda: pillar(True), 90, 72, 28), "pillar_v": (lambda: pillar(glow="violet", mat="dark"), 56, 104, 18),
    "crate": (crate, 48, 50, 16), "barrel": (barrel, 44, 46, 14), "console": (console, 60, 90, 20), "banner": (banner, 50, 92, 14), "tent": (tent, 120, 100, 40), "spire": (spire, 90, 116, 24),
}


FLATS = set()                                             # names drawn onto the ground, without an outline


def used_palette(m):
    ramps = {MATS[p.mat].ramp for p in m.prims}
    return Palette.generated({r: dict(hue=RAMP[r][0], n=RAMP[r][1], light=RAMP[r][2], chroma=RAMP[r][3], shift_dark=30) for r in RAMP if r in ramps})


def job(name):
    fn, w, h, foot = P[name]
    m = fn()
    pal = used_palette(m)
    idx = sprite(m, MATS, pal, (w, h), foot, ss=4, dither=0.12, edge=0 if name in FLATS else 1, rules=getattr(m, "rules", None))
    return name, to_rgba(idx, pal), (w, h, foot)


def main(only=None, out=None):
    """No names: render everything. `+ name ...` renders those and keeps the rest of the sheet as it is."""
    ims, clipped = {}, []
    if only and only[0] == "+":
        import json
        old, meta = Image.open(OUT / "world" / "props.png"), json.loads((OUT / "world" / "props.json").read_text())
        only, keep = only[1:], True
        ims = {n: (old.crop((q[0], q[1], q[0] + q[2], q[1] + q[3])), q[4], q[5]) for n, q in meta.items() if n in P and n not in only}
    else:
        keep = False
    for name, im, (w, h, foot) in parallel(job, [n for n in P if not only or n in only]):
        a = np.array(im)
        ys_, xs = np.nonzero(a[..., 3])
        if ys_.min() <= 0 or xs.min() <= 0 or xs.max() >= w - 1 or ys_.max() >= h - 1:
            clipped.append(f"{name}: x {xs.min()}..{xs.max()} of {w}, y {ys_.min()}..{ys_.max()} of {h}")
        x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys_.min(), ys_.max() + 1
        ims[name] = (im.crop((x0, y0, x1, y1)), int(x0 - w // 2), int(y0 - (h - foot)))
    if clipped and (keep or not only):
        raise SystemExit("clipped by the cell:\n" + "\n".join(clipped))
    only = None if keep else only
    W_ = 1024 if only else 2048
    x = y = sh = 0
    meta, sheet = {}, Image.new("RGBA", (W_, 4096))
    for n, (im, ox, oy) in sorted(ims.items(), key=lambda q: -q[1][0].height):
        if x + im.width + 1 > W_:
            x, y, sh = 0, y + sh + 1, 0
        sheet.paste(im, (x, y))
        meta[n] = [x, y, im.width, im.height, ox, oy]
        x, sh = x + im.width + 1, max(sh, im.height)
    sheet = sheet.crop((0, 0, W_, y + sh))
    if only:                                              # a contact sheet for a look at a few props
        print(meta, clipped)
        return sheet.save("preview.png")
    (OUT / "world").mkdir(parents=True, exist_ok=True)
    sheet.save(OUT / "world" / "props.png", optimize=True)
    write_json(OUT / "world" / "props.json", meta)
    twin("props")
    print("props", len(meta), sheet.size)


if __name__ == "__main__":
    import sundayprops as village                                    # registers the later sets and renders everything
    village.base.main(sys.argv[1:])
