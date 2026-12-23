"""Flipbook effects: explosions, smoke, rune circles, slashes, energy columns, vortices, flames and crystals.

Every frame uses four tones (1 = brightest, 4 = darkest). The atlas stores them as grey steps and the
client swaps in the ramp of an element, so one explosion serves fire, frost, void and the rest."""
import json

from PIL import Image

from kit import *

GREY = [0, 255, 190, 125, 60]


def noise(shape, cell, seed, t=0.0, wrap=False):
    """Smooth value noise in 0..1; `t` moves through a third axis."""
    g = np.random.default_rng(seed)
    h, w = shape
    gh, gw = int(h / cell) + 3, int(w / cell) + 3
    vol = g.random((6, gh, gw))
    y, x = np.mgrid[0:h, 0:w] / cell
    z0 = int(np.floor(t)) % 6
    tz = t - np.floor(t)
    v = vol[z0] * (1 - tz) + vol[(z0 + 1) % 6] * tz
    x0, y0 = x.astype(int), y.astype(int)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    return (v[y0, x0] * (1 - tx) + v[y0, x0 + 1] * tx) * (1 - ty) + (v[y0 + 1, x0] * (1 - tx) + v[y0 + 1, x0 + 1] * tx) * ty


def fbm(shape, cell, seed, t=0.0):
    return (noise(shape, cell, seed, t) * 0.55 + noise(shape, cell / 2, seed + 1, t * 1.3) * 0.3 + noise(shape, max(1.5, cell / 4), seed + 2, t * 1.7) * 0.15)


BAYER = np.array([[0, 2], [3, 1]]) / 4.0 - 0.375


def tone(heat, cut=0.0):
    """heat 0..1 -> index 1..4, clear below `cut`; the band edges are dithered in a 2x2 grid."""
    h, w = heat.shape
    d = np.tile(BAYER, (h // 2 + 1, w // 2 + 1))[:h, :w] * 0.09
    v = np.clip(heat + d, 0, 0.999)
    return np.where(heat > cut, 4 - np.floor(v * 4).astype(int), 0)


def boom(i, n, S=112):
    f = i / (n - 1)
    y, x = np.mgrid[0:S, 0:S] - (S - 1) / 2
    y = y + 6 * f
    r = np.hypot(x, y * 1.12) / (S / 2)
    a = np.arctan2(y, x)
    lump = fbm((S, S), 17, 11, f * 2.2) - 0.5 + 0.07 * np.sin(a * 5 + 1)
    R = 0.3 + 0.62 * (1 - (1 - f) ** 2.6)
    d = R - r + lump * 0.5
    core = np.clip(d / R * 1.7, 0, 1) * (1 - f * 0.8)
    if f > 0.32:  # hollow out from the middle and break up
        q = (f - 0.32) / 0.68
        d = np.minimum(d, r - q * 1.02 * R + (fbm((S, S), 11, 31, f * 3) - 0.5) * 0.9)
        core = np.clip(d * 2.3, 0, 1) * (1 - q * 0.62)
    return np.where(d > 0.02, np.maximum(tone(core + 0.02, -1), 1), 0)


def puff(i, n, S=48):
    f = i / (n - 1)
    out = np.zeros((S, S), int)
    y, x = np.mgrid[0:S, 0:S] - (S - 1) / 2
    g = np.random.default_rng(5)
    for k in range(7):
        a, d, s = g.random() * 6.28, g.random() * 0.5 + 0.35, g.random() * 0.4 + 0.7
        cx, cy = math.cos(a) * d * (6 + 13 * f), math.sin(a) * d * (4 + 8 * f) - 7 * f
        r = s * (8.5 * math.sin(min(1, f * 1.5 + 0.3) * 1.57)) * (1 - f ** 2.2)
        dd = np.hypot(x - cx, y - cy)
        lit = np.hypot(x - cx + r * 0.35, y - cy + r * 0.4)
        out = np.where(dd < r, np.where(lit < r * 0.55, 1, np.where(lit < r * 1.02, 2, 3)), out)
    return out


def rune(i, n, W=208, H=104):
    """A magic circle on the ground; eight-fold symmetric, so n frames of an eighth turn loop."""
    y, x = np.mgrid[0:H, 0:W]
    ss = 3
    acc = np.zeros((H, W))
    th = i / n * math.pi / 4
    for sy in range(ss):
        for sx in range(ss):
            u = (x + (sx + 0.5) / ss - W / 2) / (W / 2)
            v = (y + (sy + 0.5) / ss - H / 2) / (H / 2)
            r, a = np.hypot(u, v), np.arctan2(v, u)
            hit = (np.abs(r - 0.97) < 0.016) | (np.abs(r - 0.88) < 0.008) | (np.abs(r - 0.42) < 0.012)
            b = a + th
            for o in (0, math.pi / 4):  # two squares
                p = (b + o + math.pi / 4) % (math.pi / 2) - math.pi / 4
                hit |= np.abs(r * np.cos(p) - 0.62) < 0.012
            c = a - th
            p = c % (math.pi / 4) - math.pi / 8
            hit |= (np.hypot(r * np.cos(p) - 0.76, r * np.sin(p)) < 0.052) & (np.hypot(r * np.cos(p) - 0.76, r * np.sin(p)) > 0.03)
            q = (c * 24 / math.pi) % 2
            hit |= (r > 0.9) & (r < 0.95) & (q < 0.7)
            hit |= (r < 0.4) & (np.abs(r * np.cos((b * 1.0) % (math.pi / 4) - math.pi / 8) - 0.26) < 0.014)
            hit |= r < 0.05
            acc += hit
    acc /= ss * ss
    return np.where(acc > 0.62, 1, np.where(acc > 0.36, 2, np.where(acc > 0.18, 3, 0)))


def slash(i, n, S=96):
    f = (i + 0.6) / n
    y, x = np.mgrid[0:S, 0:S] - (S - 1) / 2
    r, a = np.hypot(x, y * 1.25) / (S / 2), np.arctan2(y * 1.25, x)
    span = 1.75
    head = -span + 2 * span * min(1, f * 1.9)
    tail = -span + 2 * span * max(0, f * 1.55 - 0.5)
    u = (a - tail) / max(0.01, head - tail)
    w = 0.30 * np.sin(np.clip(u, 0, 1) * math.pi) ** 0.7 * (1 - 0.55 * f)
    d = 1 - np.abs(r - 0.76 + w * 0.35) / np.maximum(w, 1e-3)
    ok = (u > 0) & (u < 1) & (d > 0)
    e = np.where(r > 0.76 - w * 0.2, 0.95, 0.62) * np.clip(0.5 + u * 0.7, 0, 1) - (noise((S, S), 7, 3, f * 3) - 0.5) * 0.35
    return np.where(ok, tone(np.clip(e, 0.05, 0.99), -1), 0)


def pillar(i, n, W=72, H=208):
    y, x = np.mgrid[0:H, 0:W].astype(float)
    x -= (W - 1) / 2
    f = i / n
    flow = noise((H + 80, W), 12, 7)[(int(0)) : H, :]
    yy = (np.arange(H) + int(f * 48)) % 48
    strip = noise((48, W), 9, 21)
    strip = np.concatenate([strip] * 6)[:H]
    s = strip[(np.arange(H) + int(f * 48)) % 48]
    r = np.abs(x + 2.4 * np.sin(y / 17 + f * 6.283)) / (W / 2)
    foot = np.clip((y - (H - 34)) / 34, 0, 1)
    w = 0.46 + 0.42 * foot ** 2 + 0.05 * np.sin(y / 9 - f * 6.283)
    h = np.clip((w - r) / w, 0, 1) * 1.15 + (s - 0.5) * 0.4 + flow * 0.0
    fade = np.clip(y / 70, 0, 1)
    base = ((y - (H - 17)) / 16) ** 2 + (x / (W / 2 - 1)) ** 2 < 1
    d = np.tile(BAYER, (H // 2 + 1, W // 2 + 1))[:H, :W]
    ok = ((r < w) & (y < H - 17) | base & (r < 1)) & (fade + d > 0.4)
    return np.where(ok, tone(np.clip(h, 0.02, 0.99), -1), 0)


def vortex(i, n, W=224, H=112):
    y, x = np.mgrid[0:H, 0:W]
    u, v = (x + 0.5 - W / 2) / (W / 2), (y + 0.5 - H / 2) / (H / 2)
    r, a = np.hypot(u, v), np.arctan2(v, u)
    f = i / n * 2 * math.pi / 4
    s = 0.5 + 0.5 * np.cos(4 * (a - f + 2.1 * np.log(r + 0.06)))
    h = s * np.clip(1 - r, 0, 1) ** 0.6 * 1.05 - (noise((H, W), 6, 9) - 0.5) * 0.3
    out = np.where((r < 0.98) & (h > 0.3), tone(np.clip(h, 0, 0.99), -1), 0)
    out = np.where((r < 0.98) & (h <= 0.3) & (h > 0.14), 4, out)
    return np.where(r < 0.2, 4, out)


def flame(i, n, W=30, H=44):
    y, x = np.mgrid[0:H, 0:W].astype(float)
    f = i / n
    x = x - (W - 1) / 2 + 2.6 * np.sin(f * 6.283 + y / 6.5) * (1 - y / H)
    v = (H - 1 - y) / H
    s = np.concatenate([noise((H, W), 7, 40)] * 3)[(np.arange(H) + int(f * H))]
    w = 0.92 * (v + 0.05) ** 0.35 * np.clip(1 - v, 0, 1) ** 0.75 + 0.03
    r = np.abs(x) / (W / 2)
    d = (w - r) + (s - 0.55) * 0.5 * (0.2 + v)
    return np.where(d > 0.03, tone(np.clip(d * 2.1 * (1.15 - v * 0.75), 0.02, 0.99), -1), 0)


def crystal(i, n, W=40, H=60):
    """Faceted spikes pushing out of the ground; n variants."""
    g = np.random.default_rng(60 + i)
    out = np.zeros((H, W), int)
    y, x = np.mgrid[0:H, 0:W].astype(float)
    parts = [(0, 1.0)] + [(g.choice([-1, 1]) * g.uniform(6, 11), g.uniform(0.4, 0.62)) for _ in range(2)]
    for ox, k in parts[::-1]:
        h, w, lean = k * (H - 7), 4 + 4.5 * k, ox * 0.6 + g.uniform(-3, 3)
        by = H - 4 - (0 if ox == 0 else 0)
        t = (by - y) / h
        cx = W / 2 + ox + lean * t
        ww = np.where(t < 0.62, w * (0.72 + 0.45 * t), w * np.clip((1 - t) / 0.38, 0, 1))
        dx = x - cx
        ok = (t > -0.06) & (t < 1) & (np.abs(dx) < ww)
        ridge = -ww * 0.15
        c = np.where(dx < ridge, 2, 3)
        c = np.where((np.abs(dx - ridge) < 0.9) | (t > 0.62) & (dx < ridge), 1, c)
        c = np.where((dx > ww * 0.55), 4, c)
        out = np.where(ok, c, out)
    return out


def orb(i, n, S=30):
    y, x = np.mgrid[0:S, 0:S] - (S - 1) / 2
    r, a = np.hypot(x, y) / (S / 2), np.arctan2(y, x)
    f = i / n * 2 * math.pi / 3
    s = np.cos(3 * (a - f) + r * 5)
    edge = 0.72 + 0.16 * s
    h = np.clip(1.15 - r * 1.25 + 0.16 * s, 0, 0.99)
    return np.where(r < edge, tone(h, -1), 0)


def impact(i, n, S=72):
    f = (i + 0.5) / n
    y, x = np.mgrid[0:S, 0:S] - (S - 1) / 2
    r, a = np.hypot(x, y) / (S / 2), np.arctan2(y, x)
    k = np.abs(((a + 0.35) * 8 / 6.283) % 1 - 0.5) * 2
    long = np.where(((a + 0.35) * 8 / 6.283).astype(int) % 2 == 0, 1.0, 0.66)
    R = long * (0.45 + 0.55 * min(1, f * 2.2))
    inner = max(0, f * 1.5 - 0.5) * R
    w = np.clip((R - r) / R, 0, 1) * (1 - f * 0.75)
    ok = (r < R) & (r > inner) & (1 - k < w * 0.95) | (r < 0.24 * (1 - f * 1.6))
    return np.where(ok, np.where(r < R * 0.5, 1, np.where(r < R * 0.78, 2, 3)), 0)


# name: (painter, frames, anchor as a share of the frame, seconds per loop or 0)
SETS = dict(boom=(boom, 12, (0.5, 0.62)), puff=(puff, 8, (0.5, 0.7)), rune=(rune, 8, (0.5, 0.5)), slash=(slash, 7, (0.5, 0.5)), pillar=(pillar, 8, (0.5, 0.92)),
            vortex=(vortex, 8, (0.5, 0.5)), flame=(flame, 8, (0.5, 0.95)), crystal=(crystal, 6, (0.5, 0.93)), orb=(orb, 6, (0.5, 0.5)), impact=(impact, 6, (0.5, 0.5)))


def main():
    rects = []
    for k, (fn, n, (ax, ay)) in SETS.items():
        for i in range(n):
            im = fn(i, n)
            ys, xs = np.nonzero(im)
            if not len(ys):
                continue
            y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
            rects.append((f"{k}{i}", im[y0:y1, x0:x1], int(x0 - ax * im.shape[1]), int(y0 - ay * im.shape[0])))
    rects.sort(key=lambda r: -r[1].shape[0])
    W, x, y, shelf, meta, put = 1024, 0, 0, 0, {}, []
    for k, c, ox, oy in rects:
        h, w = c.shape
        if x + w > W:
            x, y, shelf = 0, y + shelf + 1, 0
        put.append((x, y, c))
        meta[k] = [x, y, w, h, ox, oy]
        x += w + 1
        shelf = max(shelf, h)
    sheet = np.zeros((y + shelf, W), np.uint8)
    for x, y, c in put:
        sheet[y:y + c.shape[0], x:x + c.shape[1]] = c
    im = Image.fromarray(sheet, "P")
    im.putpalette(sum(([v] * 3 for v in GREY), []))
    im.save(OUT / "world" / "fx.png", transparency=0, optimize=True)
    write_json(OUT / "world" / "fx.json", dict(frames=meta, n={k: v[1] for k, v in SETS.items()}))
    print("fx", len(meta), im.size, (OUT / "world" / "fx.png").stat().st_size)


main()
