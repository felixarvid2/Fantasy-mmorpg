"""Eleven weapons with a face, and an opinion. They are sculpted like the icons, and looked at like people: the same seven
expressions, the same eyes that blink (portraits.py paints them), only that there is no head behind it.

python talkers.py              faces/talk.png and its part of faces/index.json
python talkers.py see OUT.png  everybody, calm, talking and cross
"""
import json
import sys

import icons
from icons import RAMP, roll, star
from kit import *
from portraits import FACES, FLAT, H, SS, W, look_at, paint, sheet, trace

RAMPS = {**RAMP, "leaf": (128, 6, (0.35, 0.86), 0.16), "bark": (62, 6, (0.24, 0.66), 0.07), "paper": (85, 6, (0.55, 0.97), 0.04), "ink": (285, 5, (0.13, 0.42), 0.07), "brass": (78, 7, (0.32, 0.95), 0.12), "blue": (255, 6, (0.26, 0.8), 0.14)}
MATS = {k: Material(k, gain=0.95, bias=0.06, spec=0.4, shine=14) for k in RAMPS}
MATS.update({k: Material(k, gain=0.92, bias=0.05, spec=0.9, shine=18) for k in ("steel", "gold", "brass")})
MATS.update({k: Material(k, gain=0.7, bias=0.28, spec=0.7, shine=14) for k in ("cyan", "violet", "lime", "amber", "rose", "fire")})


def sword(m):  # Dame Gudrun: broad, upright, and the guard is held like a pair of elbows
    m.box((0, 0.42, 0), (0.12, 1.0, 0.47), "steel", r=0.06)
    m.cyl((0, 1.40, 0), (0, 1.95, 0), 0.44, "steel", r2=0.02)
    m.box((-0.06, 0.6, 0), (0.12, 1.1, 0.53), "gold", r=0.05)
    for s in (1, -1):
        m.capsule((0.06, -0.60, 0.1 * s), (0.10, -0.78, 0.62 * s), 0.15, 0.12, "gold", k=0.05)
        m.capsule((0.10, -0.78, 0.62 * s), (0.10, -0.52, 0.88 * s), 0.12, 0.09, "gold", k=0.05)
        m.sphere((0.10, -0.46, 0.92 * s), 0.13, "rose")
    m.capsule((0, -0.7, 0), (0, -1.35, 0), 0.15, None, "wood")
    for y in (-0.9, -1.05, -1.2):
        m.torus((0, y, 0), 0.15, 0.035, "gold")
    m.box((0.14, 0.62, 0), (0.02, 0.07, 0.30), "gold", r=0.01)        # a frown line that somebody has gilded
    return "steel", (0.11, 0.08, 0), 2.15


def staff(m):  # Professor Ampersand: a ball of glass that knows better
    m.capsule((-0.1, -0.62, 0), (-0.1, -1.7, 0), 0.13, None, "wood")
    m.sphere((0, 0.12, 0), 0.62, "cyan")
    for s in (1, -1):
        m.capsule((-0.05, -0.66, 0.05 * s), (-0.1, -0.38, 0.66 * s), 0.10, 0.09, "gold", k=0.05)
        m.capsule((-0.1, -0.38, 0.66 * s), (-0.12, 0.42, 0.74 * s), 0.09, 0.05, "gold", k=0.05)
        m.torus((0.60, 0.13, 0.20 * s), 0.155, 0.022, "gold", axis=unit(V(1, 0.05, 0.28 * s)))
    m.capsule((0.66, 0.15, -0.05), (0.66, 0.15, 0.05), 0.02, None, "gold")
    m.cyl((0, 0.66, 0), (0, 0.78, 0), 0.40, "ink")                       # a mortar board, with a tassel
    m.box((0, 0.84, 0), (0.56, 0.05, 0.56), "ink", R=rot(yaw=0.5), r=0.02)
    m.capsule((0.1, 0.88, 0), (0.42, 0.86, 0.5), 0.025, None, "gold")
    m.capsule((0.42, 0.86, 0.5), (0.44, 0.52, 0.54), 0.03, 0.06, "gold")
    return "cyan", (0.56, 0.19, 0), 1.75


def bow(m):  # Finch: all nerves, and most of them are stretched
    for s in (1, -1):
        m.capsule((0, 0.30 * s, 0.04), (-0.02, 0.86 * s, 0.24), 0.17, 0.12, "bark", k=0.08)
        m.capsule((-0.02, 0.86 * s, 0.24), (-0.02, 1.32 * s, 0.02), 0.12, 0.08, "bark", k=0.05)
        m.capsule((-0.02, 1.32 * s, 0.02), (-0.02, 1.52 * s, -0.24), 0.08, 0.05, "gold", k=0.05)
        m.torus((0, 0.62 * s, 0.15), 0.17, 0.035, "gold", axis=unit(V(0, 1, 0.36 * s)))
    m.capsule((-0.05, 1.45, -0.22), (-0.05, -1.45, -0.22), 0.018, None, "white")
    m.ellipsoid((0.05, 0, 0.06), (0.34, 0.52, 0.54), "leaf", k=0.03)
    for i, a in enumerate((0.5, 0.9, 1.3)):                              # feathers behind the ears, and they stand up
        for s in (1, -1):
            m.capsule((-0.12, 0.26 + 0.05 * i, 0.06 + 0.40 * s), (-0.2, 0.30 + 0.62 * math.sin(a), 0.06 + s * (0.46 + 0.62 * math.cos(a))), 0.07, 0.03, ("amber", "fire", "amber")[i])
    return "leaf", (0.27, 0.05, 0.06), 1.72


def dagger(m):  # Nib: point down, eyes up, and a hood in case of anything
    m.box((-0.02, -1.05, 0), (0.05, 0.5, 0.20), "steel", r=0.03)
    m.cyl((-0.02, -1.5, 0), (-0.02, -1.9, 0), 0.18, "steel", r2=0.01)
    for s in (1, -1):
        m.capsule((0, -0.58, 0.1 * s), (0, -0.44, 0.62 * s), 0.10, 0.05, "gold", k=0.04)
    m.ellipsoid((0.06, 0.02, 0), (0.46, 0.56, 0.58), "paper")
    m.ellipsoid((-0.16, 0.12, 0), (0.50, 0.66, 0.66), "violet", k=0.04)
    m.cyl((-0.22, 0.55, 0), (-0.52, 1.12, 0.22), 0.36, "violet", r2=0.03, k=0.10)
    m.sphere((-0.54, 1.12, 0.22), 0.10, "amber")
    m.capsule((0.24, -0.50, -0.05), (0.30, -0.52, 0.05), 0.13, None, "amber", k=0.04)
    return "paper", (0.40, 0.06, 0), 1.78


def mace(m):  # Mother Ember: a small sun that has been up all night
    m.capsule((-0.1, -0.7, 0), (-0.1, -1.7, 0), 0.13, None, "white")
    m.torus((-0.1, -0.78, 0), 0.17, 0.06, "gold")
    m.ellipsoid((0, 0.05, 0), (0.42, 0.60, 0.60), "amber")
    for i in range(12):
        t = i * TAU12 + 0.26
        r = 1.02 if i % 2 else 0.88
        m.cyl((-0.14, 0.05 + 0.52 * math.sin(t), 0.52 * math.cos(t)), (-0.18, 0.05 + r * math.sin(t), r * math.cos(t)), 0.13, "gold" if i % 2 else "fire", r2=0.02)
    m.torus((-0.05, 0.05, 0), 0.60, 0.07, "gold", axis=(1, 0, 0))
    return "amber", (0.37, 0.09, 0), 1.95


def hammer(m):  # Clamp: a block with rights
    m.capsule((-0.1, -0.5, 0), (-0.1, -1.7, 0), 0.14, None, "wood")
    m.box((0, 0.05, 0), (0.42, 0.50, 0.70), "steel", r=0.10)
    for s in (1, -1):
        m.box((0, 0.05, 0.80 * s), (0.48, 0.58, 0.16), "brass", r=0.05)
        for y in (-0.33, 0.43):
            m.sphere((0.46, y, 0.80 * s), 0.07, "dark")
    m.ellipsoid((0, 0.60, 0), (0.50, 0.32, 0.56), "amber")                # a hard hat, as laid down in paragraph four
    m.cyl((0.0, 0.52, 0), (0.0, 0.58, 0), 0.70, "amber")
    m.capsule((-0.4, 0.86, 0), (0.42, 0.80, 0), 0.07, None, "white", k=0.03)
    return "steel", (0.41, 0.03, 0), 2.0


def lute(m):  # Fortissima: the sound comes out of where it ought to
    m.ellipsoid((0, -0.08, 0), (0.34, 0.74, 0.70), "rose")
    m.ellipsoid((0.10, -0.08, 0), (0.28, 0.66, 0.62), "straw")
    m.capsule((0.02, 0.55, 0), (0.0, 1.5, 0), 0.13, None, "ink")
    m.box((0, 1.6, 0), (0.09, 0.24, 0.20), "gold", r=0.04)
    for s in (1, -1):
        for y in (1.48, 1.66):
            m.capsule((0, y, 0.2 * s), (0, y, 0.34 * s), 0.05, None, "white")
        m.capsule((0.12, 0.62, 0.03 * s), (0.10, 1.46, 0.03 * s), 0.012, None, "white")
        for i in range(3):                                                 # a boa. It was a present from an admirer
            m.sphere((0.16, -0.66 + 0.06 * i, s * (0.20 + 0.20 * i)), 0.17, "violet", k=0.04)
    m.capsule((0.0, 0.66, 0.34), (0.05, 0.92, 0.62), 0.05, 0.10, "violet")
    return "straw", (0.36, 0.10, 0), 1.95


def bell(m):  # Marigold: a cowbell, with a flower behind the ear
    m.torus((0, 0.92, 0), 0.20, 0.07, "bark", axis=(1, 0, 0))
    m.sphere((0, 0.50, 0), 0.42, "brass")
    m.cyl((0, 0.50, 0), (0, -0.56, 0), 0.44, "brass", r2=0.74, k=0.08)
    m.torus((0, -0.56, 0), 0.73, 0.09, "gold")
    m.sphere((0.08, -0.78, 0.02), 0.20, "wood")
    for i in range(7):
        t = i * 0.8976
        m.sphere((0.24, 0.66 + 0.17 * math.sin(t), 0.44 + 0.17 * math.cos(t)), 0.10, "amber")
    m.sphere((0.33, 0.66, 0.44), 0.09, "bark")
    for s in (1, -1):
        m.capsule((-0.05, 0.36, 0.42 * s), (-0.08, 0.40, 0.86 * s), 0.14, 0.05, "bark", k=0.03)
    return "brass", (0.56, 0.02, 0), 1.85


def gun(m):  # Dusty: the muzzle points at the sky. It is on purpose
    m.capsule((-0.1, 0.4, 0), (-0.1, 1.7, 0), 0.24, 0.20, "steel")
    m.torus((-0.1, 1.62, 0), 0.21, 0.05, "gold")
    m.cyl((-0.02, 0.62, 0), (-0.02, -0.56, 0), 0.60, "steel", k=0.05)
    m.torus((-0.02, 0.56, 0), 0.60, 0.05, "gold")
    m.torus((-0.02, -0.56, 0), 0.60, 0.07, "gold")
    m.capsule((-0.1, -0.6, 0), (-0.25, -1.6, 0.18), 0.32, 0.36, "wood")
    m.cyl((-0.1, 0.98, 0), (-0.1, 1.03, 0), 0.78, "bark")                 # a hat. It goes over the barrel
    m.cyl((-0.1, 1.02, 0), (-0.1, 1.42, 0), 0.40, "bark", r2=0.34)
    m.torus((-0.1, 1.08, 0), 0.40, 0.045, "rose")
    m.capsule((0.42, -0.60, 0.12), (0.46, -0.86, -0.10), 0.20, 0.05, "rose", k=0.03)
    return "steel", (0.55, 0.05, 0), 1.80


def tome(m):  # The Index: closed. It would rather tell you
    R = rot(yaw=0.0)
    m.box((-0.06, 0, 0.04), (0.20, 0.80, 0.60), "paper", R=R, r=0.03)
    m.box((0.18, 0, 0), (0.05, 0.86, 0.66), "ink", R=R, r=0.03)
    m.box((-0.30, 0, 0), (0.05, 0.86, 0.66), "ink", R=R, r=0.03)
    m.capsule((-0.06, 0.82, -0.62), (-0.06, -0.82, -0.62), 0.20, None, "ink")
    m.ellipsoid((0.17, 0.05, 0.02), (0.13, 0.62, 0.56), "paper")
    for a in (1, -1):
        for s in (1, -1):
            m.box((0.22, 0.76 * a, 0.54 * s), (0.04, 0.10, 0.12), "gold", r=0.02)
            m.capsule((0.22, 0.66 * a, 0.0), (0.22, 0.60 * a, 0.40 * s), 0.025, None, "gold")
    m.capsule((0.0, 0.82, 0.30), (0.02, 1.02, 0.34), 0.07, None, "rose")
    m.capsule((0.1, -0.80, 0.24), (0.2, -1.25, 0.36), 0.08, 0.05, "rose")
    return "paper", (0.27, 0.08, 0.02), 1.85


def stick(m):  # Twig: a stick. It has not been told
    m.capsule((0, 0.62, 0.0), (-0.04, 1.65, 0.22), 0.30, 0.13, "bark", k=0.08)
    m.capsule((0, -0.55, 0), (0, -1.7, -0.12), 0.34, 0.20, "bark", k=0.08)
    m.ellipsoid((0, 0.05, 0), (0.44, 0.74, 0.52), "bark", k=0.10)
    m.ellipsoid((0.16, 0.05, 0), (0.33, 0.60, 0.50), "straw")
    m.capsule((-0.02, 0.62, 0.32), (0.0, 0.92, 0.72), 0.10, 0.05, "bark", k=0.05)
    for y, z, a in ((1.06, 0.86, 0.6), (0.98, 0.62, 2.0)):
        m.ellipsoid((0.02, y, z), (0.05, 0.24, 0.12), "leaf", R=roll(a))
    m.box((0.06, -0.72, 0), (0.12, 0.07, 0.62), "wood", r=0.03)           # a guard, tied on with string by somebody aged six
    for d in (-0.06, 0.06):
        m.capsule((0.38, -0.62 + d, -0.14), (0.38, -0.82 - d, 0.14), 0.035, None, "white")
    return "straw", (0.44, 0.08, 0), 1.72


def claw(m):  # Righty and Lefty: a pair of gloves, sewn together at the thumbs. They were not asked
    m.ellipsoid((0, 0.05, 0), (0.42, 0.72, 0.62), "bark", k=0.12)
    for z, l in ((-0.42, 0.62), (-0.14, 0.86), (0.16, 0.84), (0.44, 0.60)):   # fingers
        m.capsule((0, 0.52, z), (0, 0.55 + l * 0.6, z * 1.25), 0.17, 0.15, "bark", k=0.06)
        m.capsule((0.02, 0.60 + l * 0.6, z * 1.27), (0.06, 0.92 + l * 0.72, z * 1.5), 0.10, 0.015, "white")
    m.capsule((0, -0.05, 0.56), (0.02, 0.36, 0.98), 0.18, 0.14, "bark", k=0.06)
    m.cyl((0, -0.60, 0), (0, -1.05, 0), 0.52, "straw", r2=0.60)                # a woolly cuff
    m.torus((0, -0.62, 0), 0.54, 0.08, "straw")
    m.ellipsoid((0.16, 0.0, 0), (0.33, 0.56, 0.50), "straw")
    for d in (-0.06, 0.06):                                                    # a stitch
        m.capsule((0.45, -0.46 + d, -0.24), (0.45, -0.46 - d, 0.02), 0.03, None, "fire")
    m.capsule((0.1, -0.98, 0.42), (0.16, -1.42, 0.62), 0.09, 0.06, "fire")      # the end of a red scarf
    return "straw", (0.44, 0.03, 0), 1.72


TAU12 = 6.2832 / 12
WHO = dict(vanguard=(sword, "f", 250, ("old",)), arcanist=(staff, "m", 60, ("tash",)), strider=(bow, "m", 140, ()), shade=(dagger, "m", 300, ()), acolyte=(mace, "f", 40, ("old", "lips")), tinker=(hammer, "m", 245, ()),
           minstrel=(lute, "f", 150, ("lips",)), caller=(bell, "f", 95, ("freckles",)), gunner=(gun, "m", 60, ("old",)), summoner=(tome, "m", 265, ("old",)), changer=(claw, "f", 35, ("freckles",)), novice=(stick, "m", 140, ("freckles",)))
VOICE = dict(vanguard="O", arcanist="o", strider="k", shade="k", acolyte="O", tinker="r", minstrel="f", caller="f", gunner="o", summoner="o", changer="f", novice="k")
BROW = dict(steel="dark", cyan="ink", bark="straw", leaf="bark", paper="ink", amber="fire", straw="bark", brass="bark")


def draw(name):
    """-> palette, {face: (H, W) palette indices}"""
    fn, sex, hue, traits = WHO[name[3:]]
    m = KModel()
    skin, fc, k = fn(m)
    used = {p.mat for p in m.prims} | {BROW[skin]}
    pal = Palette.generated({q: dict(hue=h, n=n, light=li, chroma=c, shift_dark=25) for q, (h, n, li, c) in RAMPS.items() if q in used})
    pal.ramps.update({q: v for q, v in Palette.generated({
        "iris": dict(hue=hue, n=5, light=(0.3, 0.86), chroma=0.14, shift_dark=25), "sclera": dict(hue=260, n=4, light=(0.74, 0.99), chroma=0.012), "lash": dict(hue=300, n=2, light=(0.17, 0.26), chroma=0.04),
        "lip": dict(hue=22, n=4, light=(0.3, 0.72), chroma=0.12, shift_dark=10), "tear": dict(hue=225, n=3, light=(0.7, 0.96), chroma=0.08)}).ramps.items()})
    pal.ramps["skin2"] = [np.array(c) for c in pal.ramps[skin]]
    dk = pal.ramps[BROW[skin]]
    pal.ramps["brow"] = [np.array([max(0, int(v) - 1) for v in dk[1]]), np.array([max(0, int(v) - 2) for v in dk[1]])]
    pal._rebuild()
    mats = {**MATS, **{q: Material(r, gain=0.0, bias=b) for q, (r, b) in FLAT.items()}}
    cam = look_at(0, 0.14, 0, max(W, H) / 2 / 50.0, 90 - 22.0, 7.0)
    S, N = max(W, H), max(W, H) * SS
    pid, P, nr, ao, sh = trace(m, cam, N)
    hit = np.nonzero(pid >= 0)[0]
    base = np.array([m.prims[i].mat for i in pid[hit]], dtype=object)
    P, nr, ao, sh = P[hit], nr[hit], ao[hit], sh[hit]
    Q = (P - np.array(fc, f32)) / (k * 1.32)
    Q[:, 0] = np.where(Q[:, 0] > -0.16, 0.2, 0.0)
    can = np.where((base == skin) & (nr[:, 0] > 0.2), "skin", "other").astype(object)
    out = {}
    for e in FACES:
        got = np.array(paint(name, sex, e, np.zeros(3, f32), np.eye(3, dtype=f32), 1, [t for t in traits if t != "tash"])(Q, nr, can), dtype=object)
        names = np.where((got == "skin") | (got == "other"), base, got)
        ml = sorted(set(names))
        look = {q: i for i, q in enumerate(ml)}
        midx = np.array([look[q] for q in names], np.int32)
        get = lambda a: np.array([getattr(mats[q], a) for q in ml], f32)[midx]  # noqa: E731
        lum = shade(nr, ao, sh, get("spec"), get("shine"), cam)
        fm, fl = np.full(N * N, -1, np.int32), np.zeros(N * N, f32)
        fm[hit], fl[hit] = midx, lum
        res = RenderResult((fm >= 0).reshape(N, N), fm.reshape(N, N), fl.reshape(N, N), np.zeros((N, N), f32), ml)
        img = to_doc(res, {q: mats[q] for q in ml}, pal, S, SS, dither=0.10, edge_dark=1).layers["body"]
        x0 = (S - W) // 2
        out[e] = img[:, x0:x0 + W].copy()
    return pal, out


def cut(name):
    pal, f = draw(name)
    base = f["calm"]
    lips = np.isin(np.stack(list(f.values())), [pal.c(f"lip:{i}") for i in range(4)]).any(0)
    ys, xs = np.nonzero(lips)
    mouth = [int(xs.min()) - 1, int(ys.min()) - 1, int(xs.max() - xs.min()) + 3, int(ys.max() - ys.min()) + 3]
    parts = {}
    for e in FACES:
        ys, xs = np.nonzero(base if e == "calm" else f[e] != base)
        if len(ys):
            box = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)
            parts[e] = (box[0], box[1], to_rgba(f[e], pal).crop(box))
    return name, parts, None, mouth


NAMES = [f"tk_{k}" for k in WHO]

if __name__ == "__main__":
    if sys.argv[1:2] == ["see"]:
        im = Image.new("RGBA", (W * 12, H * 4), (222, 214, 196, 255))
        for i, (n, parts, _, _) in enumerate(parallel(cut, NAMES)):
            for j, e in enumerate(("calm", "talk", "cross", "glad")):
                for q in dict.fromkeys(("calm", e)):
                    if q in parts:
                        x, y, p = parts[q]
                        im.paste(p, (i * W + x, j * H + y), p)
        im.convert("RGB").save(sys.argv[2])
    else:
        idx = OUT / "faces" / "index.json"
        index = json.loads(idx.read_text())
        for n, f in sheet(NAMES, OUT / "faces" / "talk.png", cut).items():
            index[n] = ["talk", f, VOICE[n[3:]]]
        write_json(idx, index)
        print("faces", len(NAMES))
