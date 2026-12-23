"""Seamless ground textures (256x128 in screen space = 4x4 iso tiles) and the painted UI/icon set.

Organic ground is built from tiled value noise mapped to PixelForge ramps; man-made floors
are drawn in tile coordinates, so plates and stones line up with the 64x32 grid. The client
blends terrains per pixel, so there are no hard diamond edges."""
import sys

from kit import *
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


def grass(hue, seed, light=(0.36, 0.66), chroma=0.1, dots=None):
    cols = ramp(hue, 7, light, chroma, shift_dark=22)
    v = tnoise(6, 6, seed, 3) * 0.55 + tnoise(32, 32, seed + 3, 2) * 0.35 + 0.02
    img = paint(v, cols)
    blades(img, cols, seed, 900, under=2)
    if dots is not None:
        g = np.random.default_rng(seed + 9)
        for _ in range(46):
            x, y = g.integers(W), g.integers(H)
            img[y, x] = dots
            img[(y + 1) % H, x] = cols[1]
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


def liquid(hue, seed, light, chroma, t, foam=0.8):
    cols = ramp(hue, 6, light, chroma, shift_light=8)
    a = tnoise(8, 8, seed, 2)
    b = tnoise(8, 8, seed + 40, 2)
    p = 2 * math.pi * t
    v = 0.5 + 0.28 * np.sin(a * 14 + p) * 0.7 + 0.28 * np.sin(b * 12 - p + 1.4) * 0.7
    img = paint(np.clip(v * 0.82, 0, 0.99), cols)
    img[v > foam + 0.05] = cols[-1]
    return img


TEX = {
    "meadow": lambda: grass(140, 1, dots=(236, 226, 150)), "moss": lambda: grass(165, 2, (0.28, 0.54), 0.08, dots=(120, 240, 220)), "rustgrass": lambda: grass(95, 3, (0.3, 0.58), 0.07, dots=(226, 140, 70)),
    "bog": lambda: grass(120, 4, (0.22, 0.44), 0.06, dots=(190, 240, 110)), "dirt": lambda: soil(60, 5), "path": lambda: soil(75, 6, (0.44, 0.74), 0.06, 90), "mud": lambda: soil(50, 7, (0.22, 0.44), 0.045, 20),
    "sand": lambda: soil(78, 8, (0.62, 0.88), 0.07, 26, 0.35), "redsand": lambda: soil(45, 9, (0.46, 0.74), 0.09, 34, 0.25), "cobble": lambda: cobble(265, 10, tint=(74, 122, 84)), "flag": lambda: cobble(75, 11, (0.42, 0.8), 0.03, n=26),
    "plaza": lambda: runes(262, 12, (0.36, 0.74), 0.025, (92, 226, 240)), "deck": lambda: plates(255, 13, glow=(90, 226, 240)), "deckrust": lambda: plates(250, 14, rust=0.45), "chrome": lambda: plates(245, 15, (0.4, 0.86), 0.02, 2.0),
    "grate": lambda: plates(260, 16, (0.16, 0.42), 0.02, 0.5), "snow": lambda: snow(17), "ice": lambda: ice(18), "ash": lambda: soil(30, 19, (0.22, 0.44), 0.02, 40), "basalt": lambda: lava_rock(20), "basaltc": lambda: lava_rock(21, False),
    "voidf": lambda: voidfloor(22), "voidtile": lambda: runes(295, 23, (0.18, 0.46), 0.05, (226, 110, 255)), "crystalf": lambda: ice_v(24),
}


def ice_v(seed):
    cols = ramp(300, 7, (0.34, 0.8), 0.09)
    f1, f2, cid = cells(18, seed)
    v = 0.36 + 0.34 * np.random.default_rng(seed).random(18)[cid] + 0.16 * tnoise(24, 32, seed, 1)
    img = paint(v, cols)
    e = f2 - f1
    img[e < 0.03] = cols[-1]
    img[(e >= 0.03) & (e < 0.055)] = cols[0]
    return img


LIQ = {"water": (225, 31, (0.36, 0.86), 0.1), "swamp": (150, 32, (0.24, 0.62), 0.09), "lava": (40, 33, (0.45, 0.9), 0.2), "coolant": (190, 34, (0.4, 0.94), 0.13), "void": (300, 35, (0.1, 0.5), 0.14)}


def main():
    names = list(TEX)
    sheet = np.zeros((H * len(names), W, 3), np.uint8)
    for i, n in enumerate(names):
        sheet[i * H:(i + 1) * H] = TEX[n]()
    (OUT / "world").mkdir(parents=True, exist_ok=True)
    Image.fromarray(sheet).quantize(255, dither=Image.Dither.NONE).save(OUT / "world" / "terrain.png", optimize=True)
    F = 4
    liq = np.zeros((H * len(LIQ), W * F, 3), np.uint8)
    for i, (n, (h, s, l, c)) in enumerate(LIQ.items()):
        for f in range(F):
            liq[i * H:(i + 1) * H, f * W:(f + 1) * W] = liquid(h, s, l, c, f / F)
    Image.fromarray(liq).quantize(128, dither=Image.Dither.NONE).save(OUT / "world" / "liquid.png", optimize=True)
    write_json(OUT / "world" / "terrain.json", dict(w=W, h=H, tex=names, liquid=list(LIQ), frames=F))
    print("terrain", len(names), "liquid", len(LIQ))


if __name__ == "__main__":
    main()
