"""The icon of the installed game: the hollow star, and somebody small in front of it."""
import json
import math
import random
from pathlib import Path
from PIL import Image, ImageDraw

A = Path(__file__).parent.parent / "client/assets"


def hero(name, key):
    f = json.loads((A / f"heroes/{name}.json").read_text())["frames"][key]
    im = Image.open(A / f"heroes/{name}.png").convert("RGBA").crop((f[0], f[1], f[0] + f[2], f[1] + f[3]))
    return im


def icon(n, pad):
    im = Image.new("RGBA", (n, n))
    random.seed(5)
    px = im.load()
    a, b, c = (20, 16, 52), (74, 46, 128), (232, 120, 148)
    for y in range(n):
        for x in range(n):
            t = min(1, max(0, y / n + ((x * 7 + y * 13) % 16) / 16 * 0.06))
            t = int(t * 12) / 12
            px[x, y] = (*(int(a[i] + (b[i] - a[i]) * t / 0.62) if t < 0.62 else int(b[i] + (c[i] - b[i]) * (t - 0.62) / 0.38) for i in range(3)), 255)
    for _ in range(n // 3):
        px[random.randrange(n), random.randrange(int(n * 0.7))] = (255, 240, 214, 255)
    cx, cy, r = n / 2, n * (0.43 + pad * 0.1), n * (0.43 - pad * 0.3)
    for y in range(n):
        for x in range(n):
            dx, dy = abs(x + 0.5 - cx) / r, abs(y + 0.5 - cy) / r
            v, e = dx ** 0.62 + dy ** 0.62, math.hypot(dx, dy)
            if e < 0.2:
                px[x, y] = (150, 246, 255, 255) if e < 0.08 else (46, 34, 96, 255) if e < 0.16 else (120, 62, 70, 255)
            elif v < 1:
                k = min(1, (1 - v) * 2.4) * (1 if x - cx < cy - y or v < 0.6 else 0.7)
                px[x, y] = (255, int(176 + 70 * k), int(80 + 130 * k), 255)
            elif v < 1.12:
                q = px[x, y]
                px[x, y] = (*(int(q[i] * 0.5 + (255, 160, 90)[i] * 0.5) for i in range(3)), 255)
    d = ImageDraw.Draw(im)                                               # the hill
    g = n * (0.99 - pad * 0.45)
    d.ellipse((-n * 0.3, g - n * 0.13, n * 1.3, g + n * 0.9), fill=(34, 24, 74, 255))
    d.ellipse((-n * 0.3, g - n * 0.115, n * 1.3, g + n * 0.9), fill=(47, 104, 84, 255))
    for name, key, ox, oy in (("minstrel1_f", "idle10", 0.29, 0.03), ("acolyte1_m", "idle30", 0.71, 0.03), ("vanguard2_f", "idle20", 0.5, 0.075)):
        try:
            h = hero(name, key)
        except (FileNotFoundError, KeyError):
            print("no", name, key)
            continue
        im.alpha_composite(h, (int(n * (0.5 + (ox - 0.5) * (1 - pad)) - h.width / 2), int(g + n * oy - h.height)))
    return im


if __name__ == "__main__":
    out = A / "app"
    out.mkdir(exist_ok=True)
    full, mask = icon(128, 0), Image.new("L", (128, 128))
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, 127, 127), 24, fill=255)
    r = full.copy()
    r.putalpha(mask)
    r.resize((512, 512), 0).save(out / "icon-512.png", optimize=True)
    r.resize((192, 192), Image.LANCZOS).save(out / "icon-192.png", optimize=True)
    icon(152, 0.3).resize((512, 512), 0).save(out / "icon-mask.png", optimize=True)
    full.resize((180, 180), Image.LANCZOS).convert("RGB").save(out / "icon-180.png", optimize=True)
