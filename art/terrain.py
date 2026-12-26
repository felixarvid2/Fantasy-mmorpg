"""Seamless ground textures (256x128 in screen space = 4x4 iso tiles) and the painted UI/icon set.

Organic ground is built from tiled value noise mapped to PixelForge ramps; man-made floors
are drawn in tile coordinates, so plates and stones line up with the 64x32 grid. The client
blends terrains per pixel, so there are no hard diamond edges."""
import sys

from kit import *
from webp import twin
from pixelforge import Doc
from scipy import ndimage

W, H = 256, 128
YY, XX = np.mgrid[0:H, 0:W]
# iso tile coordinates of every pixel (periodic over 4 tiles)
U = (XX / 32 + YY / 16) / 2
Vv = (YY / 16 - XX / 32) / 2


def tnoise(fx, fy, seed, octaves=1):
    """Value noise that tiles over the texture: fx, fy = cells across."""
    out, amp, tot = 0, 1.0, 0
    for o in range(octaves):
        g = np.random.default_rng(seed + o * 17).random((fy * 2 ** o, fx * 2 ** o))
        cx, cy = XX / W * g.shape[1], YY / H * g.shape[0]
        x0, y0 = np.floor(cx).astype(int), np.floor(cy).astype(int)
        tx, ty = cx - x0, cy - y0
        tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
        a = lambda i, j: g[(y0 + j) % g.shape[0], (x0 + i) % g.shape[1]]
        out = out + amp * ((a(0, 0) * (1 - tx) + a(1, 0) * tx) * (1 - ty) + (a(0, 1) * (1 - tx) + a(1, 1) * tx) * ty)
        tot += amp
        amp *= 0.5
    return out / tot


def cells(n, seed):
    """Tiled Voronoi in tile space: (F1, F2, id)."""
    g = np.random.default_rng(seed)
    pts = g.random((n, 2)) * 4
    d = np.full((H, W, n), 1e9)
    for i, (px, py) in enumerate(pts):
        du = (U - px + 2) % 4 - 2
        dv = (Vv - py + 2) % 4 - 2
        d[..., i] = np.hypot(du, dv)
    o = np.sort(d, -1)
    return o[..., 0], o[..., 1], d.argmin(-1)


def ramp(hue, n, light, chroma, **k):
    return np.array(Palette.generated({"x": dict(hue=hue, n=n, light=light, chroma=chroma, **k)}).ramps["x"], np.uint8)


def paint(level, cols):
    return cols[np.clip(np.floor(level * len(cols)), 0, len(cols) - 1).astype(int)]


def blades(img, cols, seed, n, length=(2, 5), top=-1, under=1):
    """Short upright strokes with a lit tip: reads as grass at 1x."""
    g = np.random.default_rng(seed)
    for _ in range(n):
        x, y, l = g.integers(W), g.integers(H), g.integers(*length)
        for q in range(l):
            img[(y - q) % H, (x + (q > l // 2) * g.integers(-1, 2)) % W] = cols[min(under + q, len(cols) - 1)]
    return img


def grass(hue, seed, light=(0.36, 0.66), chroma=0.1, dots=None, dry=None, clover=26):
    """Turf in three layers: soft tonal drifts, dense blades with lit tips, and tufts that cast a dark root line."""
    cols = ramp(hue, 9, light, chroma, shift_dark=26)
    v = tnoise(4, 4, seed, 3) * 0.42 + tnoise(14, 14, seed + 5, 2) * 0.24 + tnoise(64, 48, seed + 3, 1) * 0.2 + 0.03
    img = paint(v, cols)
    if dry is not None:                                   # patches of a second grass
        c2 = ramp(dry, 9, light, chroma * 0.9)
        m = tnoise(5, 5, seed + 21, 3) + (tnoise(64, 64, seed + 22, 1) - 0.5) * 0.3 > 0.6
        img[m] = paint(v, c2)[m]
    lum = np.clip((v * 9).astype(int), 0, 8)
    g = np.random.default_rng(seed)
    for _ in range(2300):
        x, y, l = g.integers(W), g.integers(H), g.integers(2, 5)
        k = lum[y, x]
        for q in range(l):
            img[(y - q) % H, x] = cols[min(8, k + (0, 1, 1, 2)[min(q, 3)])]
        img[(y + 1) % H, x] = cols[max(0, k - 1)]
    for _ in range(120):                                  # tufts
        x, y = g.integers(W), g.integers(H)
        k = lum[y, x]
        for dx, l in ((-2, 3), (-1, 5), (0, 6), (1, 5), (2, 3)):
            for q in range(l):
                img[(y - q) % H, (x + dx + (q > 2) * np.sign(dx)) % W] = cols[min(8, k + 1 + q // 2)]
        for dx in range(-3, 4):
            img[(y + 1) % H, (x + dx) % W] = cols[max(0, k - 2)]
    if dots is not None:
        for _ in range(clover):
            x, y = g.integers(W), g.integers(H)
            for dx, dy in ((0, 0), (1, 0), (0, -1), (-1, 0), (0, 1)):
                img[(y + dy) % H, (x + dx) % W] = dots if dx or dy else (255, 246, 214)
            img[(y + 2) % H, x] = cols[1]
    return img


def paving(hue, seed, light, chroma, row=0.5, lens=(0.5, 0.75, 1.0), gap=0.03, moss=None, inlay=None, polish=0.0):
    """Dressed slabs laid in courses along the tile grid, with worn corners and bevels."""
    cols = ramp(hue, 9, light, chroma)
    g = np.random.default_rng(seed)
    n = int(round(4 / row))
    v = np.zeros((H, W))
    edge = np.zeros((H, W))
    ids = np.zeros((H, W), int)
    r_ = np.floor((Vv % 4) / row).astype(int) % n
    fv = (Vv % row)
    for r in range(n):
        cuts, x = [0.0], 0.0
        while x < 4 - 1e-6:
            x = min(4.0, x + g.choice(lens))
            if 4 - x < min(lens) * 0.9:
                x = 4.0
            cuts.append(x)
        off = g.uniform(0, 4)
        u = (U + off) % 4
        for i in range(len(cuts) - 1):
            m = (r_ == r) & (u >= cuts[i]) & (u < cuts[i + 1])
            fu = u - cuts[i]
            w = cuts[i + 1] - cuts[i]
            e = np.minimum(np.minimum(fu, w - fu), np.minimum(fv, row - fv))
            edge[m] = e[m]
            t = g.uniform(-0.13, 0.13)
            v[m] = (0.5 + t + np.where(np.minimum(fu, fv) < gap * 2.2, 0.13, 0) - np.where(np.minimum(w - fu, row - fv) < gap * 2.2, 0.14, 0))[m]
            ids[m] = r * 16 + i
    v += (tnoise(48, 32, seed + 2, 2) - 0.5) * 0.22 + (tnoise(5, 5, seed + 3, 2) - 0.5) * 0.18
    if polish:
        v += polish * np.clip(np.sin((U - Vv) * math.pi * 0.5 + tnoise(4, 4, seed + 4) * 2), 0, 1) ** 6
    img = paint(v, cols)
    img[edge < gap] = cols[0]
    for _ in range(26):                                   # chips and hairline cracks
        x, y = g.integers(W), g.integers(H)
        for q in range(g.integers(3, 9)):
            img[y % H, x % W] = cols[1]
            x, y = x + g.integers(0, 3), y + g.integers(-1, 2)
    if moss is not None:
        mc = ramp(moss, 5, (0.3, 0.56), 0.09)
        mm = (edge < gap * 1.9) & (tnoise(9, 9, seed + 4, 2) > 0.54)
        img[mm] = paint(tnoise(64, 64, seed + 6, 1), mc)[mm]
    if inlay is not None:
        m = (ids % 11 == 3) & (edge > 0.09) & (edge < 0.125)
        img[m] = inlay
    return img


def soil(hue, seed, light=(0.32, 0.62), chroma=0.06, pebbles=60, ripple=0.0):
    cols = ramp(hue, 7, light, chroma)
    v = tnoise(8, 8, seed, 3) * 0.6 + tnoise(64, 48, seed + 5, 1) * 0.28 + 0.06
    if ripple:
        v = v * (1 - ripple) + ripple * (0.5 + 0.5 * np.sin((U * 1.0 + Vv * 3.0) * math.pi * 2 + tnoise(4, 4, seed + 1, 2) * 5))
    img = paint(v, cols)
    g = np.random.default_rng(seed + 2)
    for _ in range(pebbles):
        x, y, r = g.integers(W), g.integers(H), g.integers(1, 4)
        for q in range(r):
            img[y, (x + q) % W] = cols[-1]
            img[(y + 1) % H, (x + q) % W] = cols[1]
    return img


def cobble(hue, seed, light=(0.34, 0.74), chroma=0.02, n=64, gap=0.05, tint=None):
    cols = ramp(hue, 8, light, chroma)
    f1, f2, cid = cells(n, seed)
    edge = f2 - f1
    base = np.random.default_rng(seed + 1).random(n)[cid]
    v = 0.36 + 0.26 * base + 0.18 * np.clip(edge * 5, 0, 1) + 0.12 * tnoise(48, 32, seed, 2)
    lit = ndimage.shift(edge, (2, 1), mode="grid-wrap") - edge     # upper-left bevel
    v = v + np.clip(-lit * 1.4, -0.16, 0.16)
    img = paint(v, cols)
    img[edge < gap] = cols[0]
    if tint is not None:
        img[(edge < gap) & (tnoise(10, 10, seed + 4, 2) > 0.52)] = tint
    return img


def plates(hue, seed, light=(0.24, 0.6), chroma=0.025, size=1.0, glow=None, rust=0.0):
    """Metal deck: plates, bevels, rivets, the odd light strip."""
    cols = ramp(hue, 8, light, chroma)
    fu, fv = (U / size) % 1, (Vv / size) % 1
    iu, iv = np.floor(U / size).astype(int) % int(4 / size), np.floor(Vv / size).astype(int) % int(4 / size)
    base = np.random.default_rng(seed).random((16, 16))[iu, iv]
    v = 0.4 + 0.16 * base + 0.12 * tnoise(40, 24, seed, 2)
    px = 0.045 / size
    v[(fu < 2 * px) | (fv < 2 * px)] += 0.2
    v[(fu > 1 - 2 * px) | (fv > 1 - 2 * px)] -= 0.18
    img = paint(v, cols)
    img[(fu < px) | (fv < px)] = cols[0]
    for a in (0.12, 0.88):
        for b in (0.12, 0.88):
            r = np.hypot(fu - a, fv - b) * size
            img[r < 0.05] = cols[-2]
            img[(r >= 0.05) & (r < 0.075)] = cols[1]
    if rust:
        rc = ramp(45, 5, (0.3, 0.56), 0.08)
        rn = tnoise(8, 8, seed + 8, 3)
        img[rn > 1 - rust] = paint(tnoise(48, 32, seed + 6, 2), rc)[rn > 1 - rust]
    if glow is not None:
        strip = (np.abs(fv - 0.5) * size < 0.05) & (fu > 0.2) & (fu < 0.8) & (base > 0.72)
        halo = (np.abs(fv - 0.5) * size < 0.1) & (fu > 0.17) & (fu < 0.83) & (base > 0.72)
        img[halo] = cols[0]
        img[strip] = glow
    return img


def runes(hue, seed, light, chroma, glow):
    """Paved plaza with inlaid circuitry."""
    img = cobble(hue, seed, light, chroma, n=16, gap=0.035)
    gc = np.array(glow, np.uint8)
    fu, fv = U % 2, Vv % 2
    r = np.hypot(fu - 1, fv - 1)
    line = np.abs(r - 0.72) < 0.03
    line |= ((np.abs(fu - 1) < 0.028) | (np.abs(fv - 1) < 0.028)) & (r > 0.72)
    img[ndimage.binary_dilation(line)] = (img[ndimage.binary_dilation(line)] * 0.55).astype(np.uint8)
    img[line] = gc
    return img


def ice(seed):
    cols = ramp(225, 7, (0.6, 0.95), 0.05)
    f1, f2, cid = cells(14, seed)
    v = 0.42 + 0.2 * tnoise(6, 6, seed, 2) + 0.16 * tnoise(24, 48, seed + 1, 1) + 0.12 * np.random.default_rng(seed).random(14)[cid]
    img = paint(v, cols)
    e = f2 - f1
    img[e < 0.03] = cols[-1]
    img[(e >= 0.03) & (e < 0.055)] = cols[1]
    return img


def snow(seed):
    cols = ramp(245, 7, (0.72, 0.985), 0.025)
    v = tnoise(6, 6, seed, 3) * 0.62 + tnoise(40, 40, seed + 2, 1) * 0.16 + 0.24
    img = paint(v, cols)
    g = np.random.default_rng(seed)
    for _ in range(70):
        img[g.integers(H), g.integers(W)] = (255, 255, 255)
    return img


def lava_rock(seed, hot=True):
    cols = ramp(20, 7, (0.17, 0.42), 0.03)
    f1, f2, cid = cells(26, seed)
    e = f2 - f1
    v = 0.28 + 0.3 * np.random.default_rng(seed).random(26)[cid] + 0.22 * tnoise(32, 24, seed, 2) + 0.1 * np.clip(e * 4, 0, 1)
    img = paint(v, cols)
    img[e < 0.05] = cols[0]
    if hot:
        m = tnoise(7, 7, seed + 3, 2)
        img[(e < 0.075) & (m > 0.55)] = (214, 74, 34)
        img[(e < 0.035) & (m > 0.55)] = (255, 190, 92)
    return img


def voidfloor(seed):
    cols = ramp(295, 7, (0.15, 0.4), 0.06)
    v = tnoise(5, 5, seed, 3) * 0.5 + 0.12 + tnoise(48, 32, seed + 3, 1) * 0.2
    img = paint(v, cols)
    f1, f2, _ = cells(12, seed + 1)
    e = f2 - f1
    img[e < 0.05] = cols[0]
    img[(e < 0.022)] = (190, 92, 236)
    g = np.random.default_rng(seed)
    for _ in range(60):
        img[g.integers(H), g.integers(W)] = (214, 196, 255)
    return img


def strata(seed, hue=38):
    """Canyon rock: bands of red and orange that somebody has been laying down for a very long time."""
    cols = ramp(hue, 9, (0.34, 0.74), 0.115)
    w = tnoise(6, 5, seed, 3)
    b = 0.5 + 0.5 * np.sin((U - Vv) * math.pi * 1.5 + w * 7)
    v = 0.24 + 0.34 * b + 0.26 * tnoise(56, 40, seed + 3, 2) + 0.1 * tnoise(9, 9, seed + 4, 2)
    img = paint(v, cols)
    f1, f2, _ = cells(26, seed)
    e = f2 - f1
    img[(e < 0.022) & (tnoise(6, 6, seed + 5, 2) > 0.45)] = cols[0]
    g = np.random.default_rng(seed)
    for _ in range(70):
        x, y = g.integers(W), g.integers(H)
        img[y, x:x + 2] = cols[-1]
        img[(y + 1) % H, x:x + 2] = cols[1]
    return img


def hexes_(seed, hue, light, chroma, rim, lit=None, size=0.5):
    """Wax cells, drawn on the tile grid so that nobody has to look at half of one."""
    cols, rc = ramp(hue, 9, light, chroma), ramp(rim, 5, (0.4, 0.86), 0.13)
    f1, f2, cid = None, None, None
    pts, n = [], int(4 / size)
    for i in range(n):
        for j in range(n):
            pts.append(((i + 0.5 * (j % 2)) * size, j * size))
    d = np.stack([np.hypot((U - a + 2) % 4 - 2, (Vv - b + 2) % 4 - 2) for a, b in pts], -1)
    o = np.sort(d, -1)
    e, cid = (o[..., 1] - o[..., 0]) / size, d.argmin(-1)
    rnd = np.random.default_rng(seed).random(len(pts))[cid]
    v = 0.34 + 0.3 * rnd + 0.18 * tnoise(24, 16, seed, 2) + 0.16 * np.clip(0.5 - o[..., 0] / size, 0, 0.5)
    img = paint(v, cols)
    if lit is not None:
        full = rnd > 0.74
        img[full] = paint(np.clip(v + 0.1, 0, 0.99), lit)[full]
    img[e < 0.2] = rc[2]
    img[e < 0.1] = rc[4]
    img[(e >= 0.2) & (e < 0.27)] = cols[0]
    return img


def saltpan(seed):
    """Polygons of salt, with a white lip where one meets the next."""
    cols = ramp(245, 9, (0.66, 1.0), 0.018)
    f1, f2, cid = cells(20, seed)
    e = f2 - f1
    v = 0.42 + 0.18 * np.random.default_rng(seed).random(20)[cid] + 0.24 * tnoise(20, 14, seed, 3) + 0.1 * tnoise(70, 50, seed + 1, 1)
    img = paint(v, cols)
    img[e < 0.07] = cols[-1]
    img[(e >= 0.07) & (e < 0.1)] = cols[1]
    img[e < 0.02] = cols[2]
    return img


def mirrorpan(seed):
    """A finger of water on the salt. There is another sky in it."""
    cols = ramp(228, 9, (0.5, 0.97), 0.07)
    v = 0.3 + 0.5 * tnoise(4, 4, seed, 3) + 0.12 * tnoise(10, 24, seed + 2, 2)
    img = paint(v, cols)
    pk = ramp(350, 5, (0.72, 0.95), 0.07)
    m = tnoise(3, 5, seed + 7, 2) > 0.62
    img[m] = paint(np.clip(v, 0, 0.99), pk)[m]
    g = np.random.default_rng(seed)
    for _ in range(26):
        x, y, l = g.integers(W), g.integers(H), g.integers(4, 13)
        for q in range(l):
            img[y, (x + q) % W] = cols[-1]
    return img


def paperfloor(seed, ink=0.0):
    """A page. It is ruled, and there is a margin; in places somebody has been careless with a pen."""
    cols = ramp(85, 8, (0.72, 0.99), 0.032)
    v = 0.5 + 0.24 * tnoise(7, 7, seed, 3) + 0.14 * tnoise(80, 60, seed + 1, 1)
    img = paint(v, cols)
    blue, red = ramp(245, 5, (0.6, 0.86), 0.07), ramp(20, 5, (0.6, 0.86), 0.11)
    img[(Vv % 0.25) < 0.03] = blue[3]
    img[np.abs((U % 4) - 0.55) < 0.02] = red[2]
    g = np.random.default_rng(seed)
    dk = ramp(285, 6, (0.16, 0.5), 0.04)
    for r_ in range(16):                                  # writing: nobody can read it, but it goes on
        if g.random() < 0.55:
            u, end = g.uniform(0.7, 1.6), g.uniform(2.4, 3.9)
            while u < end:
                w = g.uniform(0.08, 0.3)
                m = (U > u) & (U < u + w) & (np.abs(Vv - (r_ * 0.25 + 0.17) - 0.022 * np.sin(U * 95 + r_)) < 0.02)
                img[m] = dk[4]
                u += w + 0.07
    if ink:
        n = tnoise(5, 5, seed + 9, 3)
        img[n > 1 - ink] = paint(tnoise(30, 22, seed + 5, 2), dk[:4])[n > 1 - ink]
        e = (n > 1 - ink - 0.02) & (n <= 1 - ink)
        img[e] = dk[5]
    return img


def patina(seed):
    """Copper tiles, gone green, with gold in the lines."""
    img = paving(172, seed, (0.3, 0.72), 0.075, 0.5, (0.5, 1.0), moss=138, inlay=(236, 190, 96))
    cu = ramp(45, 6, (0.32, 0.66), 0.1)
    n = tnoise(7, 7, seed + 11, 3)
    m = n > 0.63
    img[m] = paint(np.clip(tnoise(50, 36, seed + 12, 2), 0, 0.99), cu)[m]
    return img


def runner(seed):
    """The Morrow's best carpet. It has been vacuumed every night, and nobody has ever walked on it."""
    cols, gold = ramp(262, 9, (0.24, 0.62), 0.13), ramp(82, 5, (0.55, 0.92), 0.12)
    au, av = np.abs((U % 1) - 0.5), np.abs((Vv % 1) - 0.5)
    r = np.hypot(au, av)
    v = 0.4 + 0.12 * tnoise(48, 34, seed, 1) + 0.05 * np.sin((U + Vv) * 100) + np.where((r > 0.26) & (r < 0.36), 0.16, 0)
    img = paint(v, cols)
    img[np.abs(r - 0.39) < 0.018] = gold[2]
    img[(np.minimum(au, av) < 0.02) & (r < 0.2)] = gold[3]
    img[(np.abs(au - av) < 0.02) & (r < 0.13)] = gold[4]
    img[(au + av) > 0.955] = gold[2]
    return img


def liquid(hue, seed, light, chroma, t, foam=0.8):
    """Two drifting ridged fields make a caustic net; crests get the lightest colour."""
    cols = ramp(hue, 8, light, chroma, shift_light=8)
    a = tnoise(8, 8, seed, 2)
    b = tnoise(8, 8, seed + 40, 2)
    p = 2 * math.pi * t
    r1 = 1 - np.abs(np.sin(a * 9 + p))
    r2 = 1 - np.abs(np.sin(b * 8 - p + 1.4))
    deep = tnoise(4, 4, seed + 7, 2)
    v = 0.16 + 0.34 * deep + 0.34 * (r1 * r2) ** 1.4 + 0.16 * np.maximum(r1, r2) ** 4
    img = paint(np.clip(v, 0, 0.99), cols)
    img[(r1 * r2) > 0.8] = cols[-1]
    return img


def clouds(seed, t):
    cols = ramp(240, 8, (0.6, 0.99), 0.05)
    p = 2 * math.pi * t
    a, b = tnoise(5, 5, seed, 4), tnoise(6, 6, seed + 9, 3)
    v = 0.5 * a + 0.4 * b + 0.05 * np.sin(p + a * 8) + 0.04
    return paint(np.clip(v * 1.25 - 0.1, 0, 0.99), cols)


def cavefloor(seed, hue=250, glow=(110, 240, 220)):
    cols = ramp(hue, 8, (0.18, 0.5), 0.03)
    f1, f2, cid = cells(70, seed)
    e = f2 - f1
    v = 0.3 + 0.2 * np.random.default_rng(seed).random(70)[cid] + 0.24 * tnoise(10, 10, seed, 3) + 0.12 * tnoise(56, 40, seed + 2, 1)
    lit = ndimage.shift(e, (2, 1), mode="grid-wrap") - e
    img = paint(v + np.clip(-lit * 1.2, -0.14, 0.14), cols)
    img[e < 0.025] = cols[0]
    g = np.random.default_rng(seed)
    mc = ramp(165, 5, (0.24, 0.5), 0.08)
    m = tnoise(6, 6, seed + 8, 3) > 0.6
    img[m] = paint(tnoise(64, 64, seed + 9, 1), mc)[m]
    for _ in range(40):
        img[g.integers(H), g.integers(W)] = glow
    return img


def litter(seed, hue=140, leaves=((96, 74, 40), (140, 92, 44), (58, 110, 62))):
    """Jungle floor: dark humus with fallen leaves and roots."""
    cols = ramp(hue, 8, (0.17, 0.44), 0.05)
    v = tnoise(6, 6, seed, 3) * 0.5 + tnoise(40, 32, seed + 1, 2) * 0.34 + 0.02
    img = paint(v, cols)
    g = np.random.default_rng(seed)
    for _ in range(420):
        x, y, c = g.integers(W), g.integers(H), np.array(leaves[g.integers(len(leaves))])
        d = g.choice((-1, 1))
        for q in range(g.integers(3, 6)):
            img[(y + (q // 2) * d) % H, (x + q) % W] = c * (1.15 if q < 2 else 0.85)
            img[(y + (q // 2) * d + 1) % H, (x + q) % W] = cols[0]
    return blades(img, cols, seed + 3, 500, under=3)


def boards(seed):
    cols = ramp(55, 8, (0.28, 0.66), 0.07)
    r = np.floor((Vv % 4) / 0.25).astype(int)
    g = np.random.default_rng(seed)
    off = g.uniform(0, 4, 16)[r]
    u = (U + off) % 2
    fv = Vv % 0.25
    base = g.random((16, 4))[r, np.floor((U + off) / 2).astype(int) % 2]
    grain = np.sin(fv * 90 + tnoise(8, 8, seed, 2) * 9) * 0.07
    v = 0.42 + 0.26 * base + grain + np.where(fv < 0.04, 0.12, 0) - np.where(fv > 0.21, 0.14, 0)
    img = paint(v, cols)
    img[(fv < 0.018) | (u < 0.03)] = cols[0]
    img[(np.abs(u - 0.09) < 0.02) & (np.abs(fv - 0.125) < 0.03)] = cols[-1]
    return img


def dreamfloor(seed):
    cols = ramp(285, 9, (0.24, 0.72), 0.09)
    f1, f2, cid = cells(9, seed)
    v = 0.3 + 0.22 * tnoise(4, 4, seed, 3) + 0.26 * (0.5 + 0.5 * np.sin(f1 * 26 + tnoise(4, 4, seed + 1, 2) * 3)) + 0.1 * tnoise(48, 32, seed + 2, 1)
    img = paint(v, cols)
    g = np.random.default_rng(seed)
    for _ in range(90):
        img[g.integers(H), g.integers(W)] = ((255, 226, 255), (190, 240, 255), (255, 210, 150))[g.integers(3)]
    return img


def stagefloor(seed):
    """Boards that have been walked on by everybody who ever pretended to be somebody."""
    img = boards(seed)
    img = (img * 0.62 + np.array([10, 6, 14])).astype(np.uint8)
    g = np.random.default_rng(seed)
    a, b = U % 2, Vv % 2
    chalk, tape = np.array([214, 206, 190]), np.array([232, 178, 74])
    rub = tnoise(40, 30, seed + 4, 1)
    m = (np.abs(np.hypot(a - 0.7, b - 1.3) - 0.42) < 0.014) & (rub > 0.4)
    img[m] = (img[m] * 0.5 + chalk * 0.5).astype(np.uint8)
    m = (np.abs(a - b * 0.5 - 0.9) < 0.012) & (b > 0.2) & (b < 0.9) & (rub > 0.35)
    img[m] = (img[m] * 0.55 + chalk * 0.45).astype(np.uint8)
    for x, y in ((1.5, 0.45), (0.35, 0.5)):
        m = ((np.abs(a - x) < 0.022) & (np.abs(b - y) < 0.1)) | ((np.abs(b - y) < 0.022) & (np.abs(a - x) < 0.1))
        img[m] = tape
    del g
    return img


def cloth(seed, hue, hue2, light, clouds_=False):
    """Painted canvas, laid out flat. From the tenth row it is a meadow."""
    a, b = ramp(hue, 8, light, 0.12), ramp(hue2, 7, (light[0] + 0.12, min(1.0, light[1] + 0.12)), 0.06 if clouds_ else 0.13)
    stroke = tnoise(5, 70, seed, 2) * 0.6 + tnoise(9, 5, seed + 1, 2) * 0.4
    img = paint(np.clip(0.16 + 0.72 * stroke, 0, 0.99), a)
    n = tnoise(5, 4, seed + 2, 3) if clouds_ else tnoise(26, 7, seed + 2, 2)
    m = n > (0.58 if clouds_ else 0.66)
    img[m] = paint(np.clip((n - 0.5) * 2.2, 0, 0.99), b)[m]
    seam = (np.abs(U % 2 - 1) < 0.012)
    img[seam] = (img[seam] * 0.6).astype(np.uint8)
    st = (np.abs(np.abs(U % 2 - 1) - 0.035) < 0.01) & ((Vv * 10 % 1) < 0.5)
    img[st] = np.array([236, 226, 204])
    return img


CY = (92, 226, 240)
TEX = {
    "meadow": lambda: grass(138, 1, (0.37, 0.72), 0.12, dots=(244, 226, 120), dry=122), "moss": lambda: grass(162, 2, (0.28, 0.58), 0.09, dots=(150, 240, 225), dry=145), "rustgrass": lambda: grass(100, 3, (0.32, 0.64), 0.09, dots=(236, 130, 70), dry=62),
    "bog": lambda: grass(125, 4, (0.22, 0.48), 0.07, dots=(200, 240, 120), dry=165), "dirt": lambda: soil(60, 5, (0.34, 0.66), 0.065, 90), "path": lambda: soil(76, 6, (0.46, 0.78), 0.065, 110), "mud": lambda: soil(48, 7, (0.23, 0.48), 0.05, 34),
    "sand": lambda: soil(78, 8, (0.62, 0.9), 0.075, 26, 0.35), "redsand": lambda: soil(45, 9, (0.46, 0.76), 0.1, 34, 0.25), "cobble": lambda: cobble(265, 10, (0.36, 0.76), 0.022, n=190, gap=0.036, tint=(74, 122, 84)), "flag": lambda: paving(70, 11, (0.42, 0.82), 0.035, 0.5, moss=135),
    "plaza": lambda: paving(262, 12, (0.36, 0.78), 0.028, 0.5, (0.5, 0.5, 1.0), inlay=CY), "deck": lambda: plates(255, 13, glow=CY), "deckrust": lambda: plates(250, 14, rust=0.45), "chrome": lambda: plates(245, 15, (0.4, 0.86), 0.02, 1.0),
    "grate": lambda: plates(260, 16, (0.16, 0.42), 0.02, 0.5), "snow": lambda: snow(17), "ice": lambda: ice(18), "ash": lambda: soil(30, 19, (0.22, 0.46), 0.022, 70), "basalt": lambda: lava_rock(20), "basaltc": lambda: lava_rock(21, False),
    "voidf": lambda: voidfloor(22), "voidtile": lambda: paving(295, 23, (0.17, 0.5), 0.055, 0.5, (0.5, 1.0), inlay=(226, 110, 255)), "crystalf": lambda: ice_v(24),
    "marble": lambda: paving(85, 25, (0.52, 0.95), 0.018, 1.0, (1.0,), 0.022, polish=0.1, inlay=(226, 190, 110)), "brickf": lambda: paving(38, 26, (0.24, 0.6), 0.06, 0.25, (0.5,), 0.02, inlay=(240, 180, 90)), "cave": lambda: cavefloor(27), "litter": lambda: litter(28),
    "boards": lambda: boards(29), "dreamf": lambda: dreamfloor(30), "wetsand": lambda: soil(72, 41, (0.44, 0.7), 0.055, 40, 0.2), "azure": lambda: grass(200, 42, (0.36, 0.72), 0.09, dots=(255, 190, 230), dry=225), "asphalt": lambda: asphalt(51), "tilework": lambda: plates(300, 52, (0.18, 0.46), 0.04, 0.5, glow=(255, 96, 170)), "mosaic": lambda: mosaic(53), "reef": lambda: grass(190, 54, (0.3, 0.6), 0.08, dots=(255, 150, 130), dry=30), "keepstone": lambda: paving(255, 55, (0.26, 0.64), 0.03, 0.5, (0.5, 1.0), moss=140),
    "gloamgrass": lambda: grass(318, 61, (0.24, 0.5), 0.055, dots=(255, 170, 80), dry=60), "gravesoil": lambda: soil(20, 62, (0.2, 0.42), 0.035, 46), "oldcobble": lambda: cobble(290, 63, (0.26, 0.62), 0.03, n=170, gap=0.05, tint=(110, 84, 60)),
    "field": lambda: soil(48, 43, (0.26, 0.52), 0.07, 20, 0.55),
    "skygrass": lambda: grass(118, 64, (0.44, 0.8), 0.115, dots=(255, 250, 235), dry=98), "skystone": lambda: paving(82, 65, (0.5, 0.88), 0.028, 0.5, (0.5, 0.5, 1.0), moss=128),
    "carpet": lambda: carpet(66), "coachroof": lambda: coachroof(67),
    "strata": lambda: strata(71), "ballast": lambda: cobble(50, 72, (0.3, 0.64), 0.03, n=230, gap=0.03), "comb": lambda: hexes_(73, 72, (0.46, 0.9), 0.13, 85, ramp(58, 6, (0.5, 0.82), 0.16)), "waxf": lambda: soil(80, 74, (0.62, 0.92), 0.095, 12, 0.3),
    "saltpan": lambda: saltpan(75), "mirrorpan": lambda: mirrorpan(76), "page": lambda: paperfloor(77), "inked": lambda: paperfloor(78, 0.46), "verdgrass": lambda: grass(158, 79, (0.3, 0.62), 0.12, dots=(255, 170, 120), dry=175), "patina": lambda: patina(80),
    "shipdeck": lambda: plates(235, 81, (0.62, 0.98), 0.02, 1.0, glow=(120, 214, 255)), "runner": lambda: runner(82),
    "partygrass": lambda: sprinkle(grass(140, 83, (0.42, 0.74), 0.13, dots=(255, 236, 150)), 84, 150, (10, 75, 200, 310)), "gingham": lambda: gingham(85), "nightglass": lambda: nightglass(86), "glassrime": lambda: nightglass(87, 0.5), "hushf": lambda: hushfloor(88), "chalkf": lambda: hushfloor(89, 1.0),
    "dewgrass": lambda: grass(146, 90, (0.4, 0.76), 0.125, dots=(168, 208, 255), dry=118), "rainsoil": lambda: sprinkle(soil(40, 91, (0.24, 0.52), 0.05, 40, 0.3), 92, 110, (215, 230, 245), 1),
    "crayboard": lambda: crayon_(93, "board", 74, 52), "crayrug": lambda: crayon_(94, "rug", 8, 40), "craytile": lambda: crayon_(95, "tile", 225, 200), "craynight": lambda: crayon_(96, "night", 268, 92), "drawing": lambda: crayon_(97, "bare", 230, 230),
    "felt": lambda: felt(101), "glaze": lambda: glaze(102), "delft": lambda: delft(103), "kintsugi": lambda: glaze(104, True), "biscuit": lambda: biscuit(105), "doily": lambda: doily(106),
    "stagef": lambda: stagefloor(108), "lawncloth": lambda: cloth(109, 142, 126, (0.42, 0.7)), "skycloth": lambda: cloth(110, 238, 230, (0.5, 0.78), True),
}


def crayon_(seed, kind, hue, hue2):
    """A floor that somebody seven and a half years old has coloured in. The paper shines through, and the lines are not quite straight."""
    paper, a, b = ramp(90, 5, (0.86, 0.97), 0.025), ramp(hue, 7, (0.6, 0.86), 0.13 if kind != "night" else 0.1), ramp(hue2, 6, (0.5, 0.86), 0.15)
    img = paint(0.45 + 0.5 * tnoise(56, 40, seed, 1), paper)
    wob = 0.075 * (tnoise(9, 9, seed + 1, 2) - 0.5)
    u, v = (U + wob) % 4, (Vv + 0.075 * (tnoise(9, 9, seed + 2, 2) - 0.5)) % 4
    fu, fv, iu, iv = u % 1, v % 1, np.floor(u).astype(int), np.floor(v).astype(int)
    wax = tnoise(72, 52, seed + 3, 1)
    # strokes back and forth, all in one direction, and pressed harder in some places than in others
    stroke = 0.5 + 0.5 * np.sin((XX / W * 26 + YY / H * 22) * 2 * math.pi + tnoise(8, 6, seed + 4, 2) * 5)
    ink = stroke * 0.62 + wax * 0.3 + tnoise(5, 5, seed + 5, 2) * 0.32
    tone = 0.3 + 0.45 * tnoise(5, 5, seed + 6, 2) + 0.22 * stroke
    line = np.zeros(U.shape, bool)
    if kind == "board":
        q = (v % 0.5)
        r = np.floor(v / 0.5).astype(int)
        off = np.random.default_rng(seed).uniform(0.2, 1.8, 8)[r % 8]
        w = (u + off) % 2
        fill = (q > 0.07) & (q < 0.45) & (w > 0.06) & (ink > 0.37)
        img[fill] = paint(tone + np.random.default_rng(seed + 9).uniform(-0.16, 0.14, 8)[r % 8], a)[fill]
        line = (q < 0.035) | (w < 0.03)
    elif kind == "tile":
        fill = ((iu + iv) % 2 == 0) & (np.minimum(fu, fv) > 0.07) & (np.maximum(fu, fv) < 0.94) & (ink > 0.38)
        img[fill] = paint(tone, a)[fill]
        line = (np.minimum(fu, fv) < 0.03)
    elif kind == "rug":
        fill = ink > 0.35
        img[fill] = paint(tone, a)[fill]
        z = np.abs((fv + 0.16 * np.abs((u * 2 % 1) * 2 - 1)) % 1 - 0.5)       # a zigzag, all the way across
        zz = (z < 0.055) & (iv % 2 == 0) & (wax > 0.22)
        img[zz] = paint(tone, b)[zz]
        d = np.hypot(((u * 1.0) % 1) - 0.5, fv - 0.5)
        dot = (d < 0.15) & (iv % 2 == 1) & (wax > 0.16)
        img[dot] = paper[3]
        ring = (np.abs(d - 0.17) < 0.022) & (iv % 2 == 1)
        img[ring] = b[1]
    elif kind == "night":
        fill = ink > 0.36
        img[fill] = paint(tone, a)[fill]
        ang = np.arctan2(fv - 0.5, fu - 0.5)
        d = np.hypot(fu - 0.5, fv - 0.5)
        star = (d < 0.13 + 0.1 * np.cos(ang * 5 + iu * 2.1 + iv)) & ((iu * 3 + iv) % 4 == 1) & (wax > 0.14)
        img[star] = paint(0.5 + 0.4 * wax, ramp(92, 5, (0.8, 0.95), 0.13))[star]
    else:
        line = (fv % 0.5 < 0.022) & (wax > 0.2)
    if line.any():
        img[line & (wax > 0.15)] = (b[1] if kind != "bare" else ramp(230, 5, (0.76, 0.9), 0.06)[2])
    return img


def carpet(seed):
    """What the first class walks on: woven stars and diamonds, a little worn in the middle of the night."""
    cols = ramp(12, 9, (0.2, 0.58), 0.13)
    au, av = np.abs((U % 1) - 0.5), np.abs((Vv % 1) - 0.5)
    d = au + av
    v = 0.36 + 0.12 * tnoise(48, 34, seed, 1) + 0.05 * np.sin((U + Vv) * 100) + np.where(d < 0.3, 0.2, 0) + np.where((d > 0.16) & (d < 0.2), -0.24, 0)
    img = paint(v, cols)
    gold = ramp(80, 5, (0.5, 0.86), 0.12)
    img[(np.abs(d - 0.38) < 0.022)] = gold[2]
    img[(np.maximum(au, av) < 0.05)] = gold[4]
    img[(np.minimum(au, av) < 0.018) & (np.maximum(au, av) < 0.12)] = gold[3]
    return img


def coachroof(seed):
    """The top of a carriage: green canvas on ribs, and eighty years of soot."""
    cols = ramp(168, 9, (0.18, 0.52), 0.06)
    u = U % 1
    v = 0.4 + 0.16 * tnoise(9, 7, seed, 3) + 0.08 * tnoise(56, 40, seed + 1, 1) + np.where(u < 0.06, 0.3, 0) - np.where((u > 0.06) & (u < 0.12), 0.2, 0)
    img = paint(v, cols)
    img[(np.abs(u - 0.03) < 0.016) & (np.abs((Vv % 0.25) - 0.125) < 0.02)] = cols[-1]
    return img


def asphalt(seed):
    """Street under neon: patched tarmac, wet enough to hold a little of every sign."""
    cols = ramp(280, 9, (0.13, 0.4), 0.03)
    v = 0.34 + 0.2 * tnoise(56, 40, seed, 1) + 0.24 * (tnoise(5, 5, seed + 1, 3) - 0.4)
    img = paint(v, cols)
    f1, f2, cid = cells(7, seed)
    img[(f2 - f1 < 0.03) & (tnoise(6, 6, seed + 2, 2) > 0.52)] = cols[0]
    wet = tnoise(4, 4, seed + 5, 3)
    streak = tnoise(40, 3, seed + 6, 2)
    for hue, sd, off in ((350, 7, 0.0), (200, 8, 0.02), (300, 9, 0.01)):
        w = (wet > 0.6) & (tnoise(5, 5, seed + sd, 2) + 0.16 * (tnoise(64, 6, seed + 11, 1) - 0.5) > 0.56 + off) & (streak > 0.42)
        c = ramp(hue, 5, (0.26, 0.58), 0.12)
        img[w] = paint(streak * 0.9, c)[w]
    img[(wet > 0.6) & (wet < 0.614)] = cols[5]
    return img


def mosaic(seed):
    """The nave floor: small sea-glass tesserae in fans, with gold where a saint used to be."""
    r = np.floor((Vv % 4) / 1.0).astype(int)
    u = (U + (r % 2) * 1.0) % 2 - 1
    fv = Vv % 1.0
    up = np.hypot(u, fv) > 1.0                               # outside this fan: the one behind it shows
    u = np.where(up, np.where(u > 0, u - 1, u + 1), u)
    fv = np.where(up, fv + 1, fv)
    r = np.where(up, r + 7, r)
    d = np.hypot(u, fv)
    d = np.where(up, d - 0.414, d)
    ring_ = np.floor(np.clip(d, 0, 0.999) / 0.2).astype(int)
    a = np.arctan2(fv, u) / math.pi
    n = 3 + ring_ * 3
    seg = np.floor(a * n).astype(int)
    rnd = np.random.default_rng(seed).random(4096)[(ring_ * 131 + seg * 17 + r * 57 + np.floor(U / 2).astype(int) % 2 * 911) % 4096]
    A, G_, W_ = ramp(195, 8, (0.3, 0.76), 0.08), ramp(80, 6, (0.5, 0.86), 0.12), ramp(235, 8, (0.24, 0.6), 0.09)
    v = 0.3 + 0.42 * rnd + 0.16 * tnoise(6, 6, seed + 1, 2) + 0.12 * (tnoise(48, 32, seed + 3, 1) - 0.5)
    img = paint(v, A)
    img[ring_ % 2 == 1] = paint(v, W_)[ring_ % 2 == 1]
    img[ring_ == 4] = paint(v * 0.7, W_)[ring_ == 4]
    g_ = (d > 0.8) & (d < 0.9)
    img[g_] = paint(v, G_)[g_]
    grout = ((d % 0.2) < 0.03) | (((a * n) % 1) < 0.05 + 0.05 / (d + 0.2) * 0.5)
    img[grout] = W_[0]
    worn = tnoise(5, 5, seed + 4, 3) > 0.64
    s_ = soil(72, seed + 9, (0.44, 0.68), 0.05, 20, 0.2)
    img[worn] = s_[worn]
    return img


def ice_v(seed):
    cols = ramp(300, 7, (0.34, 0.8), 0.09)
    f1, f2, cid = cells(18, seed)
    v = 0.36 + 0.34 * np.random.default_rng(seed).random(18)[cid] + 0.16 * tnoise(24, 32, seed, 1)
    img = paint(v, cols)
    e = f2 - f1
    img[e < 0.03] = cols[-1]
    img[(e >= 0.03) & (e < 0.055)] = cols[0]
    return img


def sprinkle(img, seed, n, hues, size=2):
    """Somebody threw something in the air."""
    g = np.random.default_rng(seed)
    pal = [ramp(h, 4, (0.6, 0.92), 0.15) for h in hues]
    for _ in range(n):
        x, y, c = g.integers(W), g.integers(H), pal[g.integers(len(pal))]
        for q in range(size):
            img[y, (x + q) % W] = c[2]
        img[(y + 1) % H, x] = c[0]
    return img


def gingham(seed):
    """A picnic blanket, rather a large one."""
    red, pale = ramp(18, 7, (0.46, 0.8), 0.16), ramp(80, 7, (0.7, 1.0), 0.03)
    a, b = ((U * 2) % 1) < 0.5, ((Vv * 2) % 1) < 0.5
    w = 0.42 + 0.2 * tnoise(6, 6, seed, 2) + 0.12 * (np.sin(U * 200) * np.sin(Vv * 200))
    img = paint(w, pale)
    both, one_ = a & b, a ^ b
    img[both] = paint(w * 0.8, red)[both]
    img[one_] = paint(np.clip(w * 0.7 + 0.36, 0, 0.99), red)[one_]
    sprinkle(img, seed + 3, 60, (75,), 1)
    return img


def nightglass(seed, rime=0.0):
    """The sea, on the night that it stopped. There are stars in it, and they are not reflections."""
    cols = ramp(262, 9, (0.1, 0.44), 0.075)
    f1, f2, cid = cells(16, seed)
    e = f2 - f1
    v = 0.16 + 0.26 * tnoise(3, 4, seed, 3) + 0.16 * np.random.default_rng(seed).random(16)[cid] + 0.2 * np.clip(np.sin((U + Vv * 0.6) * math.pi * 1.5 + 5 * tnoise(3, 3, seed + 8, 2)), 0, 1) ** 6
    img = paint(v, cols)
    ed = ramp(215, 6, (0.4, 0.92), 0.09)
    img[e < 0.022] = ed[3]
    img[(e >= 0.022) & (e < 0.045)] = cols[1]
    g = np.random.default_rng(seed + 1)
    for _ in range(130):
        x, y, b = g.integers(W), g.integers(H), g.random()
        img[y, x] = ed[5] if b > 0.4 else ed[3]
        if b > 0.88:
            for a, c in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                img[(y + c) % H, (x + a) % W] = ed[3]
    if rime:
        n = tnoise(5, 5, seed + 9, 3)
        wh = ramp(225, 6, (0.56, 0.98), 0.04)
        m = n > 1 - rime
        img[m] = paint(np.clip(0.3 + tnoise(40, 30, seed + 5, 2) * 0.7, 0, 0.99), wh)[m]
        img[(n > 1 - rime - 0.02) & ~m] = ed[4]
    return img


def hushfloor(seed, chalk=0.0):
    """Nothing has ever happened here. One can tell."""
    cols = ramp(265, 8, (0.74, 0.97), 0.01)
    v = 0.5 + 0.2 * tnoise(3, 3, seed, 2) + 0.05 * tnoise(60, 44, seed + 1, 1)
    img = paint(v, cols)
    m = (np.minimum(U % 1, Vv % 1) < 0.012)
    img[m] = cols[2]
    if chalk:
        g = np.random.default_rng(seed)
        ln = ramp(262, 5, (0.5, 0.8), 0.03)
        for _ in range(9):                                # what somebody meant to put here
            cx, cy, r = g.uniform(0, 4), g.uniform(0, 4), g.uniform(0.18, 0.55)
            d = np.hypot((U - cx + 2) % 4 - 2, (Vv - cy + 2) % 4 - 2)
            img[(np.abs(d - r) < 0.014) & (tnoise(20, 20, seed + 2, 1) > 0.25)] = ln[1]
            img[(np.abs((U - cx + 2) % 4 - 2) < 0.012) & (np.abs((Vv - cy + 2) % 4 - 2) < r)] = ln[2]
    return img


def felt(seed):
    """Mown twice a day, in stripes, by somebody who means it."""
    a, b = ramp(142, 7, (0.5, 0.72), 0.135), ramp(138, 7, (0.58, 0.79), 0.14)
    v = 0.5 + 0.22 * (tnoise(6, 6, seed, 2) - 0.5) + 0.34 * (tnoise(110, 80, seed + 1, 1) - 0.5)
    img = paint(v, a)
    m = ((U * 1) % 2) < 1
    img[m] = paint(v, b)[m]
    return img


def glaze(seed, gold=False):
    """White porcelain that one can walk on, with something painted under the glaze here and there. Or cracked, and mended with gold."""
    cols, blue = ramp(235, 9, (0.72, 0.99), 0.018), ramp(258, 6, (0.36, 0.78), 0.15)
    v = 0.62 + 0.42 * (tnoise(3, 3, seed, 2) - 0.5) + 0.3 * np.clip(np.sin((U - Vv * 0.5) * math.pi + 4 * tnoise(2, 2, seed + 4, 2)), 0, 1) ** 9
    img = paint(v, cols)
    g = np.random.default_rng(seed)
    if gold:
        f1, f2, _ = cells(11, seed)
        e = f2 - f1 + (tnoise(20, 20, seed + 2, 2) - 0.5) * 0.05
        au = ramp(82, 6, (0.5, 0.95), 0.15)
        img[e < 0.075] = cols[3]
        img[e < 0.052] = au[3]
        img[(e < 0.03) & (tnoise(24, 24, seed + 7, 1) > 0.42)] = au[5]
        return img
    f1, f2, _ = cells(5, seed + 9)                            # a vine that wanders, with leaves on it
    n = tnoise(3, 3, seed + 11, 1)
    line = np.abs(n - 0.5)
    img[line < 0.011] = blue[3]
    ys, xs = np.nonzero(line < 0.006)
    for q in g.choice(len(ys), 46, replace=False):
        cx, cy, t, s = xs[q], ys[q], g.uniform(0, math.pi), g.choice((-1, 1))
        flower = g.random() < 0.24
        for dy in range(-5, 6):
            for dx in range(-9, 10):
                if flower:
                    r, a = math.hypot(dx, dy * 2), math.atan2(dy * 2, dx)
                    if r < 6.5 + 2.4 * math.cos(5 * a):
                        img[(cy + dy) % H, (cx + dx) % W] = cols[8] if r < 2.2 else blue[1 if r < 4 else 3]
                else:
                    x, y = dx - 5 * math.cos(t) * s, dy - 2.5 * math.sin(t) * s
                    a, b = x * math.cos(t) + y * 2 * math.sin(t), -x * math.sin(t) + y * 2 * math.cos(t)
                    if (a / 4.6) ** 2 + (b / 2.0) ** 2 < 1:
                        img[(cy + dy) % H, (cx + dx) % W] = blue[2 if b < 0 else 4]
    return img


def delft(seed):
    """Tiles, each with a small blue something in the middle. No two people agree about what it is."""
    cols, blue = ramp(230, 8, (0.68, 0.98), 0.02), ramp(258, 6, (0.36, 0.76), 0.15)
    a, b = U * 2 % 1, Vv * 2 % 1
    i, j = np.floor(U * 2).astype(int) % 8, np.floor(Vv * 2).astype(int) % 8
    k = np.random.default_rng(seed).integers(0, 4, (8, 8))[j, i]
    v = 0.66 + 0.24 * (tnoise(5, 5, seed, 2) - 0.5) + 0.1 * (np.random.default_rng(seed + 1).random((8, 8))[j, i] - 0.5)
    img = paint(v, cols)
    x, y = a - 0.5, b - 0.5
    r, t = np.hypot(x, y), np.arctan2(y, x)
    c = np.hypot(np.abs(x) - 0.5, np.abs(y) - 0.5)
    img[(c < 0.2) & (c > 0.13)] = blue[3]
    img[c < 0.07] = blue[1]
    img[(k == 0) & (r < 0.17 + 0.08 * np.cos(4 * t)) ] = blue[2]
    img[(k == 1) & (np.abs(r - 0.2) < 0.035)] = blue[3]
    img[(k == 1) & (r < 0.08)] = blue[1]
    img[(k == 2) & (np.abs(x) + np.abs(y) < 0.24) & (np.abs(x) + np.abs(y) > 0.15)] = blue[2]
    img[(k == 3) & (r < 0.2 + 0.07 * np.cos(6 * t)) & (r > 0.09)] = blue[3]
    m = np.minimum(np.minimum(a, 1 - a), np.minimum(b, 1 - b))
    img[m < 0.022] = cols[1]
    img[(m >= 0.022) & (m < 0.05) & ((a < 0.1) | (b < 0.1))] = cols[7]
    return img


def biscuit(seed):
    """What porcelain looks like before anybody has been nice to it."""
    cols = ramp(58, 8, (0.62, 0.86), 0.06)
    img = paint(0.5 + 0.7 * (tnoise(5, 5, seed, 3) - 0.5) + 0.25 * (tnoise(90, 70, seed + 1, 1) - 0.5), cols)
    return sprinkle(img, seed + 2, 90, (45, 70, 235), 1)


def doily(seed):
    """A path of lace. Somebody's aunt has been busy."""
    cols, un = ramp(80, 7, (0.84, 1.0), 0.015), ramp(250, 6, (0.5, 0.72), 0.06)
    img = paint(0.5 + 0.4 * (tnoise(30, 24, seed, 1) - 0.5), cols)
    a, b = U * 2 % 1 - 0.5, Vv * 2 % 1 - 0.5
    r, t = np.hypot(a, b), np.arctan2(b, a)
    hole = ((np.abs(r - 0.33) < 0.05) & (np.cos(10 * t) > 0.1)) | ((np.abs(r - 0.19) < 0.035) & (np.cos(6 * t) > 0)) | (r < 0.05) | (np.hypot(np.abs(a) - 0.5, np.abs(b) - 0.5) < 0.1)
    img[hole] = paint(0.5 + 0.3 * tnoise(8, 8, seed + 1, 1), un)[hole]
    return img


LIQ_NEW = {"sea": (215, 36, (0.34, 0.84), 0.12), "clouds": (240, 37, (0.66, 0.98), 0.035), "honey": (72, 38, (0.5, 0.93), 0.16), "ink": (285, 39, (0.08, 0.42), 0.05), "brine": (222, 40, (0.6, 0.99), 0.06), "tea": (56, 107, (0.4, 0.86), 0.13)}
LIQ = {"water": (225, 31, (0.36, 0.86), 0.1), "swamp": (150, 32, (0.24, 0.62), 0.09), "lava": (40, 33, (0.45, 0.9), 0.2), "coolant": (190, 34, (0.4, 0.94), 0.13), "void": (300, 35, (0.1, 0.5), 0.14), **LIQ_NEW}


def main():
    names = list(TEX)
    sheet = np.zeros((H * len(names), W, 3), np.uint8)
    for i, n in enumerate(names):
        sheet[i * H:(i + 1) * H] = TEX[n]()
    (OUT / "world").mkdir(parents=True, exist_ok=True)
    Image.fromarray(sheet).quantize(256, dither=Image.Dither.NONE).save(OUT / "world" / "terrain.png", optimize=True)
    F = 8
    liq = np.zeros((H * len(LIQ), W * F, 3), np.uint8)
    for i, (n, (h, s, l, c)) in enumerate(LIQ.items()):
        for f in range(F):
            liq[i * H:(i + 1) * H, f * W:(f + 1) * W] = clouds(s, f / F) if n == "clouds" else liquid(h, s, l, c, f / F)
    Image.fromarray(liq).quantize(224, dither=Image.Dither.NONE).save(OUT / "world" / "liquid.png", optimize=True)
    write_json(OUT / "world" / "terrain.json", dict(w=W, h=H, tex=names, liquid=list(LIQ), frames=F))
    twin("terrain", "liquid")
    print("terrain", len(names), "liquid", len(LIQ))


if __name__ == "__main__":
    main()
