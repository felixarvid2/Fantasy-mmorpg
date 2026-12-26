"""The painted map of the known world: one small picture that the world window shows at double size.

Every area is a patch of land around its own point (client/js/data.js, MAP_POS), painted in PixelForge
ramps, with the real props of the game standing on it, rendered small. `python worldmap.py`"""
import re

import kit
from digprops import base
from terrain import ramp
from kit import *
from scipy import ndimage

SRC = (Path(__file__).resolve().parent.parent / "client/js/data.js").read_text()
POS = {k: (int(x), int(y)) for k, x, y in re.findall(r"(\w+): \[(\d+), (\d+)\]", re.search(r"MAP_POS = \{(.*?)\};", SRC, re.S)[1])}
W, H = 540, 320
SKY = ("dream", "core", "orbit", "morrow")
FLOAT = SKY + ("isles",)
NAMES = list(POS)
Y, X = np.mgrid[0:H, 0:W].astype(f32)

# hue, light (dark..bright), chroma of the ground; what grows there: (prop, scale) ; the landmark(s): (prop, scale, dx, dy)
G, B = 0.17, 0.3
LAND = {
    "haven": ((120, (0.42, 0.78), 0.1), [("tree_a", G), ("tree_b", G), ("bush_a", G)], [("house_a", 0.2, -19, 2), ("tower_a", 0.2, 17, -3), ("house_b", 0.2, 20, 9), ("fountain", 0.24, 0, 3)]),
    "meadow": ((138, (0.42, 0.8), 0.13), [("tree_a", G), ("shroom_a", 0.16), ("bush_b", G), ("tree_c", G)], [("shroom_a", 0.3, 0, 0), ("tree_c", 0.24, -14, 5)]),
    "coast": ((112, (0.52, 0.86), 0.09), [("palm", 0.16), ("shells", 0.2), ("palm_b", 0.16)], [("lighthouse", 0.2, 0, 0), ("shipwreck", 0.17, 20, 9)]),
    "choir": ((205, (0.44, 0.72), 0.07), [("coral_a", 0.2), ("kelp", 0.18)], [("seaarch", 0.24, 0, 0), ("coral_b", 0.24, 16, 5)]),
    "rustwood": ((48, (0.36, 0.7), 0.11), [("rust_a", G), ("rust_b", G), ("tree_b", G)], [("rust_a", 0.27, -4, 0), ("wreck", 0.22, 14, 6)]),
    "orchard": ((146, (0.44, 0.82), 0.12), [("wo_cloud2", 0.17), ("wo_sun2", 0.16)], [("wo_works", 0.18, -4, 0), ("wo_bow", 0.17, 16, 7)]),
    "copper": ((42, (0.4, 0.76), 0.11), [("cp_cactus", 0.18), ("cp_mesa2", 0.16), ("rock_a", 0.18)], [("cp_mesa", 0.24, -8, -2), ("cp_tower", 0.2, 13, 4)]),
    "comb": ((72, (0.48, 0.82), 0.13), [("cb_pot", 0.18), ("cb_bloom", 0.2)], [("cb_pillar", 0.27, -4, 0), ("cb_bloom2", 0.26, 12, 5)]),
    "glowcap": ((268, (0.3, 0.6), 0.09), [("shroom_b", 0.16), ("stalag_g", 0.18), ("cry_c", 0.18)], [("shroom_b", 0.3, 0, 0), ("stalag", 0.24, 15, 5)]),
    "mire": ((168, (0.3, 0.62), 0.07), [("reed", 0.2), ("dead", G), ("cry_v", 0.17)], [("dead", 0.25, -6, 0), ("obelisk", 0.21, 12, 4)]),
    "dunes": ((74, (0.56, 0.9), 0.09), [("cp_cactus2", 0.16), ("rock_s", 0.18), ("ribs", 0.14)], [("ribs", 0.24, -7, 3), ("st_skiff", 0.24, 13, 3)]),
    "underhull": ((262, (0.32, 0.62), 0.02), [("crate", 0.18), ("barrel", 0.18), ("pillar_b", 0.14)], [("core", 0.18, 0, 0), ("console", 0.2, 17, 6)]),
    "salt": ((20, (0.72, 0.98), 0.03), [("sl_heap", 0.2), ("sl_spire2", 0.16)], [("sl_mill", 0.2, -8, 0), ("sl_boat", 0.2, 14, 6)]),
    "frost": ((232, (0.68, 0.99), 0.035), [("pine_a", G), ("pine_b", G), ("rock_i", 0.17)], [("pine_a", 0.26, -10, 2), ("cry_big", 0.22, 10, 3)]),
    "foundry": ((30, (0.2, 0.5), 0.06), [("rock_v", 0.18), ("brazier", 0.18), ("cry_r", 0.16)], [("forge", 0.25, -8, 3), ("tower_b", 0.2, 11, 0)]),
    "ebb": ((75, (0.5, 0.86), 0.05), [("eb_kelp", 0.17), ("eb_tree", 0.17), ("eb_tree2", 0.16)], [("eb_light", 0.2, -11, 1), ("eb_house2", 0.22, 9, 1)]),
    "backstage": ((330, (0.3, 0.62), 0.05), [("bk_tree", 0.17), ("bk_tree2", 0.17), ("bk_back", 0.17)], [("bk_curtain", 0.22, -9, 2), ("bk_sun", 0.24, 11, 3)]),
    "willow": ((258, (0.7, 0.98), 0.03), [("wl_tree", 0.17), ("wl_tree2", 0.17), ("wl_bush", 0.2)], [("wl_house", 0.24, -9, 1), ("wl_pagoda", 0.21, 12, 2)]),
    "verdigris": ((172, (0.36, 0.7), 0.07), [("vd_tree", 0.15), ("fern", 0.18), ("jungle_a", 0.15)], [("vd_arch", 0.22, -6, 0), ("vd_stela", 0.22, 14, 5)]),
    "gloam": ((312, (0.26, 0.56), 0.08), [("gl_tree", 0.16), ("gl_cross", 0.18), ("gl_hay", 0.17)], [("gl_house", 0.2, -10, 2), ("gl_mill", 0.18, 12, 0)]),
    "vael": ((225, (0.6, 0.9), 0.035), [("planter", 0.18), ("blossom_a", 0.16)], [("tower_a", 0.23, -12, 0), ("spire", 0.24, 4, -3), ("airship", 0.2, 22, -16), ("house_d", 0.2, 17, 7)]),
    "dome": ((148, (0.34, 0.68), 0.12), [("jungle_a", G), ("jungle_b", G), ("bigleaf", 0.18), ("blossom_b", 0.16)], [("greenhouse", 0.24, 0, 2)]),
    "inkwood": ((86, (0.66, 0.95), 0.025), [("ik_tree", 0.16), ("ik_tree2", 0.16), ("ik_stack", 0.17)], [("ik_tree3", 0.23, -8, 0), ("ik_book", 0.24, 11, 6)]),
    "reliquary": ((74, (0.38, 0.74), 0.07), [("gears", 0.18), ("pillar", 0.15)], [("clock", 0.24, 0, 0), ("gears", 0.24, 15, 6)]),
    "yule": ((250, (0.74, 0.99), 0.025), [("yl_pine", G), ("yl_pine2", G), ("yl_gift", 0.2)], [("yl_tree", 0.15, -10, 1), ("yl_house", 0.2, 12, 4)]),
    "warrens": ((290, (0.2, 0.46), 0.07), [("dumpster", 0.16), ("cablepole", 0.14)], [("wall_n", 0.2, -11, 0), ("vend_a", 0.24, 4, 6), ("billboard", 0.2, 13, 1)]),
    "derby": ((130, (0.5, 0.84), 0.12), [("bush_a", 0.16), ("blossom_a", 0.16)], [("dr_stand", 0.2, -6, 0), ("dr_cup", 0.24, 14, 7)]),
    "keep": ((270, (0.4, 0.7), 0.02), [("pine_a", 0.16), ("rock_a", 0.18)], [("tower_b", 0.22, -8, 0), ("tower_b", 0.22, 9, 3), ("banner", 0.24, 0, 7)]),
    "hall8": ((290, (0.52, 0.84), 0.06), [("pillar_v", 0.15)], [("arch", 0.24, 0, 0), ("st_bell", 0.22, 14, 6)]),
    "crucible": ((28, (0.42, 0.74), 0.1), [("rock_a", 0.18), ("brazier", 0.18)], [("arch", 0.22, 0, 0), ("brazier", 0.22, -14, 5), ("brazier", 0.22, 14, 5)]),
    "lastlight": ((255, (0.34, 0.62), 0.05), [("ll_lamp", 0.17), ("bush_a", 0.14)], [("ll_light", 0.2, 0, -2), ("ll_house", 0.18, -17, 5), ("ll_house2", 0.18, 17, 6)]),
    "leftover": ((345, (0.62, 0.92), 0.07), [("lo_ball2", 0.18), ("lo_chair", 0.18), ("lo_candle", 0.18)], [("lo_cake", 0.23, -6, 0), ("lo_ball", 0.24, 13, 2)]),
    "nightglass": ((262, (0.16, 0.44), 0.08), [("ng_wave2", 0.17), ("ng_bottle", 0.18)], [("ng_ship", 0.18, -4, 0), ("ng_wave", 0.2, 17, 6)]),
    "hush": ((280, (0.84, 1.0), 0.008), [("hu_tree2", 0.16), ("hu_block", 0.17)], [("hu_door", 0.23, 0, 0), ("hu_tree", 0.2, -15, 4)]),
    "isles": ((140, (0.46, 0.82), 0.12), [("is_tree", 0.15)], [("is_mill", 0.18, -3, 0), ("is_kite", 0.2, 14, -9)]),
    "dream": ((300, (0.5, 0.86), 0.09), [("dream_a", 0.16)], [("meltclock", 0.24, 0, 0), ("dream_a", 0.22, -14, 3)]),
    "core": ((215, (0.42, 0.78), 0.07), [("cry_c", 0.16)], [("core", 0.2, 0, 0)]),
    "orbit": ((268, (0.3, 0.6), 0.04), [("asteroid", 0.14)], [("hull", 0.2, -8, 2), ("antenna", 0.22, 11, 1)]),
    "morrow": ((40, (0.46, 0.82), 0.09), [("mo_palm", 0.17)], [("mo_clock", 0.24, 0, 0), ("mo_pod0", 0.2, 14, 4)]),
}


def noise(cell, seed, octaves=3):
    out, amp, tot = np.zeros((H, W), f32), 1.0, 0.0
    for o in range(octaves):
        c = cell / 2 ** o
        g = np.random.default_rng(seed + o).random((int(H / c) + 3, int(W / c) + 3)).astype(f32)
        out += amp * ndimage.map_coordinates(g, [Y / c + 0.5, X / c + 0.5], order=3, mode="nearest")
        tot, amp = tot + amp, amp * 0.5
    return out / tot


def small(job):
    """A prop of the game at a fraction of its size."""
    name, s = job
    fn, w, h, foot = base.P[name]
    old = kit.PPU
    kit.PPU = old * s
    m = fn()
    pal = base.used_palette(m)
    try:
        idx = sprite(m, base.MATS, pal, (max(14, int(w * s) // 2 * 2 + 6), max(14, int(h * s) // 2 * 2 + 6)), int(foot * s) + 3, ss=6, dither=0.0, edge=1, rules=getattr(m, "rules", None))
    finally:
        kit.PPU = old
    return job, np.array(to_rgba(idx, pal)), int(foot * s) + 3


def main():
    PX = np.array([POS[n] for n in NAMES], f32)
    wx, wy = X + (noise(26, 5) - 0.5) * 34, Y + (noise(26, 9) - 0.5) * 30
    d = np.stack([np.hypot(wx - x, (wy - y) * 1.28) for x, y in PX], -1)
    for i, n in enumerate(NAMES):                                    # sky and land do not share a border
        if n in FLOAT:
            d[..., i] = np.hypot(wx * 0.35 + X * 0.65 - PX[i, 0], (Y - PX[i, 1]) * 1.9)
    near = d.argmin(-1)
    land_d = np.where(np.isin(np.arange(len(NAMES)), [NAMES.index(n) for n in FLOAT + ("choir", "hush", "nightglass")]), 1e9, d)
    lone = {n: d[..., NAMES.index(n)] for n in NAMES}
    f = 40 - land_d.min(-1) + (noise(14, 21) - 0.5) * 16
    owner = land_d.argmin(-1)
    land = f > 0
    for n, r in (("choir", 24), ("hush", 33), ("nightglass", 30)):   # small islands of their own
        m = (lone[n] + (noise(9, 31) - 0.5) * 12 < r) & ~land
        land |= m
        owner[m] = NAMES.index(n)
    land = ndimage.binary_opening(land, iterations=2)
    img = np.zeros((H, W, 3), f32)
    # ---- the sea, getting darker away from the shore, and to the south-east where nobody has been
    off = ndimage.distance_transform_edt(~land)
    sea = ramp(222, 9, (0.2, 0.66), 0.085).astype(f32)
    far = np.clip((X * 0.55 + Y * 1.2 - 470) / 190, 0, 1)
    lv = 0.92 - np.clip(off / 46, 0, 1) * 0.5 - far * 0.42 + (noise(18, 40) - 0.5) * 0.16
    bay = (X.astype(int) + Y.astype(int)) % 2 * 0.045
    img[:] = sea[np.clip((np.clip(lv + bay, 0, 0.999) * 9), 0, 8).astype(int)]
    wave = (np.sin(Y * 1.7 + noise(12, 44) * 9) > 0.985) & (off > 6) & (noise(9, 46) > 0.52)
    img[wave] = img[wave] * 0.72 + np.array([190, 225, 240]) * 0.28
    # ---- the night above the edge of the world
    edge = 76 + (noise(40, 50) - 0.5) * 26
    t = np.clip((edge - Y) / 62, 0, 1)
    night = ramp(285, 9, (0.1, 0.44), 0.075).astype(f32)
    cloud = noise(30, 61)
    a = np.clip((1 - t) * 0.92 + (cloud - 0.5) * 0.4 + bay, 0, 0.999)
    sky = Y < edge
    img[sky & ~land] = night[(a * 9).astype(int)][sky & ~land]
    g = np.random.default_rng(3)
    for _ in range(240):
        x, y = int(g.integers(W)), int(g.integers(70))
        if y < edge[y, x] - 8 and not land[y, x]:
            img[y, x] = [(255, 250, 220), (190, 210, 255), (255, 214, 240)][g.integers(3)] if g.random() < 0.5 else (140, 140, 190)
    mist = sky & (edge - Y < 7) & ~land
    img[mist] = img[mist] * 0.5 + np.array([176, 196, 232]) * 0.5
    # ---- the land
    hgt = noise(22, 70, 4)
    gy, gx = np.gradient(noise(24, 70, 2))
    light = np.clip(0.56 - gx * 7 - gy * 9 + (hgt - 0.5) * 0.7, 0.05, 0.98)
    fine = noise(3.2, 80, 2)

    def cover(mask, own):
        for i, n in enumerate(NAMES):
            m = mask & (own == i)
            if not m.any():
                continue
            hue, li, ch = LAND[n][0]
            cols = ramp(hue, 7, li, ch).astype(f32)
            img[m] = cols[np.clip(((light + (fine - 0.5) * 0.36 + bay * 0.8) * 7), 0, 6).astype(int)][m]

    def cliffs(mask, own, deep, rock):
        for q in range(deep, 0, -1):
            sh = np.zeros_like(mask)
            sh[q:] = mask[:-q]
            m = sh & ~mask
            o = np.roll(own, q, 0)
            for i in np.unique(o[m]):
                w = m & (o == i)
                hue, li, ch = LAND[NAMES[i]][0]
                img[w] = ramp(hue, 5, (li[0] * 0.4, li[0] * 0.95), ch * 0.8).astype(f32)[np.clip(4 - (q * 5 // (deep + 1)) + (((X.astype(int) * 7) % 5) == 0), 0, 4)][w] if rock else (232, 246, 250)

    cover(land, owner)
    shore = ndimage.binary_dilation(land, iterations=1) & ~land
    ring2 = ndimage.binary_dilation(land, iterations=6) & ~ndimage.binary_dilation(land, iterations=5)
    img[ring2 & ~sky & (noise(7, 90) > 0.42)] = np.array([168, 214, 236])
    cliffs(land, owner, 4, True)
    low = np.zeros_like(land)
    low[5:] = land[:-5]
    foam = low & ~land
    foam[4:] &= ~land[:-4]
    img[foam & ~sky] = (226, 244, 250)
    beach = land & ndimage.binary_dilation(~land, iterations=1)
    img[beach] = img[beach] * 0.72 + np.array([255, 250, 225]) * 0.28
    # borders between two areas: a soft darker line, so that the patches read as countries
    b = np.zeros_like(land)
    b[:, 1:] |= owner[:, 1:] != owner[:, :-1]
    b[1:] |= owner[1:] != owner[:-1]
    b &= land & (((X + Y).astype(int) % 4) < 2)
    img[b] *= 0.74
    own = np.where(land, owner, 255).astype(np.uint8)
    # ---- islands that hang in the air
    for n in FLOAT:
        i = NAMES.index(n)
        m = lone[n] + (noise(10, 100 + i) - 0.5) * 9 < (29 if n in SKY else 25)
        deep = 17
        for q in range(deep, 0, -1):                                 # the underside, coming to a point
            sh = np.zeros_like(m)
            inner = ndimage.binary_erosion(m, iterations=max(1, q // 2 + (q > 9) * 3))
            sh[q:] = inner[:-q]
            w = sh & ~m
            hue, li, ch = LAND[n][0]
            img[w] = ramp(hue, 6, (0.14, li[0]), ch * 0.6).astype(f32)[np.clip(5 - q // 3 + (((X.astype(int) * 5 + q) % 7) == 0), 0, 5)][w]
            own[w] = i
        o2 = np.full((H, W), i)
        cover(m, o2)
        rim = m & ~ndimage.binary_erosion(m)
        img[rim] = img[rim] * 0.7 + np.array([255, 255, 240]) * 0.3
        own[m] = i
        for _ in range(5):                                           # crumbs
            x, y = int(PX[i, 0] + g.integers(-40, 40)), int(PX[i, 1] + g.integers(8, 26))
            if 0 <= x < W - 3 and own[y, x] == 255:
                img[y:y + 2, x:x + 3], own[y:y + 2, x:x + 3] = (96, 92, 130), i
    # ---- roads
    roads = [tuple(q.split("-")) for q in """haven-meadow haven-hall8 haven-crucible haven-keep meadow-rustwood meadow-coast rustwood-mire rustwood-glowcap rustwood-copper copper-comb mire-dunes dunes-underhull dunes-frost dunes-vael dunes-salt
        frost-foundry frost-gloam gloam-willow isles-ebb foundry-verdigris vael-reliquary vael-dome vael-warrens vael-yule vael-derby vael-lastlight dome-inkwood lastlight-leftover lastlight-nightglass lastlight-hush nightglass-hush coast-choir
        foundry-orbit orbit-core core-dream dream-backstage orbit-morrow vael-isles""".split()]
    for k, (a_, b_) in enumerate(roads):
        p, q = np.array(POS[a_], f32), np.array(POS[b_], f32)
        n = int(np.hypot(*(q - p)))
        bend = np.array([-(q - p)[1], (q - p)[0]]) / max(n, 1) * (10 if k % 2 else -10) * min(1, n / 70)
        for j in range(n * 2):
            t_ = j / (n * 2)
            x, y = p + (q - p) * t_ + bend * math.sin(math.pi * t_)
            x, y = int(x), int(y) + 4
            if (j // 2) % 5 < 3 and 0 < x < W - 1 and 0 < y < H - 1:
                on = own[y, x] != 255
                img[y, x] = (246, 226, 178) if on else (206, 224, 255)
                if on:
                    img[y + 1, x] = img[y + 1, x] * 0.62
    # ---- what stands there
    want = sorted({(p, s) for q in LAND.values() for p, s in q[1]} | {(p, s) for q in LAND.values() for p, s, *_ in q[2]})
    art = {j: (im, foot) for j, im, foot in parallel(small, want)}
    put = []
    for i, n in enumerate(NAMES):
        x0, y0 = POS[n]
        for p, s, dx, dy in LAND[n][2]:
            put.append((y0 + dy, x0 + dx, (p, s), i))
        r = np.random.default_rng(200 + i)
        got, tries, most = [], 0, 6 if n in FLOAT else 11
        while len(got) < most and tries < 400:
            tries += 1
            x, y = x0 + int(r.integers(-44, 45)), y0 + int(r.integers(-30, 32))
            if not (3 < x < W - 4 and 6 < y < H - 5) or own[y, x] != i or own[min(H - 1, y + 3), x] != i or own[y, x - 3] != i or own[y, min(W - 1, x + 3)] != i:
                continue
            if abs(x - x0) < 25 and -13 < y - y0 < 23 or any(math.hypot(x - u, (y - v) * 1.6) < 9 for u, v in got):
                continue
            got.append((x, y))
            put.append((y, x, LAND[n][1][int(r.integers(len(LAND[n][1])))], i))
    for y, x, key, i in sorted(put, key=lambda q: q[0]):
        im, foot = art[key]
        h, w = im.shape[:2]
        ax, ay = x - w // 2, y - (h - foot)
        for sx in range(-w // 6, w // 6 + 1):                         # a small shadow
            for sy in range(-1, 2):
                if 0 <= x + sx < W and 0 <= y + sy < H and (sx / (w / 6 + 0.1)) ** 2 + (sy / 1.6) ** 2 <= 1:
                    img[y + sy, x + sx] *= 0.66
        u0, v0, u1, v1 = max(0, -ax), max(0, -ay), min(w, W - ax), min(h, H - ay)
        c = im[v0:v1, u0:u1]
        m = c[..., 3] > 0
        img[ay + v0:ay + v1, ax + u0:ax + u1][m] = c[..., :3][m]
        own[ay + v0:ay + v1, ax + u0:ax + u1][m] = i
    out = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).quantize(255, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    (OUT / "world").mkdir(parents=True, exist_ok=True)
    out.save(OUT / "world" / "atlas.png", optimize=True)
    Image.fromarray(own, "L").save(OUT / "world" / "atlasid.png", optimize=True)
    print("atlas", out.size, [(OUT / "world" / n).stat().st_size for n in ("atlas.png", "atlasid.png")])


if __name__ == "__main__":
    main()
