"""Everybody who has moved to the island that was not on the map: a registrar, twelve households, and the Mayor, who was there first."""
import sys
import tenants  # noqa: F401  registers everything before it
import monsters as M
from monsters import *
from bestiary import *
from folk import one, GREY, STRAW, RUST, INK, TEAL, PLUM
from masters import SNOW, FLAME, MOSS

NEW = {
    "vl_penny": one((250, (0.24, 0.6), 0.1), (88, (0.62, 0.99), 0.05), RUST, hat="bowler", outfit="coat", fhair="bun", back="scrolls"),
    "vl_baker": one((82, (0.62, 0.99), 0.05), (28, (0.42, 0.84), 0.15), STRAW, sex="m", hat="tallcook", outfit="tunic"),
    "vl_corm": one((205, (0.26, 0.64), 0.09), (72, (0.52, 0.95), 0.15), SNOW, sex="m", hat="souwester", outfit="coat", back="scarf"),
    "vl_thistle": one((305, (0.34, 0.76), 0.13), (145, (0.4, 0.82), 0.12), PLUM, hat="strawhat", outfit="tunic", fhair="twin"),
    "vl_thorn": one((195, (0.32, 0.74), 0.09), (92, (0.54, 0.96), 0.15), PLUM, hat="strawhat", outfit="tunic", fhair="twin"),
    "vl_nock": dict(style="none", outfit="plate", c1=(240, (0.24, 0.56), 0.06), c2=(80, (0.5, 0.94), 0.14), glow=85, hat="hardhat", trim="c2", skirt="c1", sex="m", skinhue=80, hair=(80, (0.4, 0.8), 0.06), metal=85, mlight=(0.34, 0.92), back="lanterns"),
    "vl_thrum": one((20, (0.34, 0.76), 0.17), (86, (0.56, 0.98), 0.14), INK, hat="plume", outfit="coat", fhair="long", back="speakers"),
    "vl_quell": one((280, (0.18, 0.5), 0.12), (92, (0.58, 0.98), 0.14), GREY, sex="m", hat="constellation", outfit="robe", back="starcape", glow=95),
    "vl_koll": one((45, (0.26, 0.6), 0.09), (240, (0.42, 0.86), 0.03), FLAME, hat="goggles", outfit="tunic", fhair="tail"),
    "vl_marrow": one((290, (0.4, 0.92), 0.06), (215, (0.7, 1.0), 0.05), SNOW, hat="veil", outfit="gown", fhair="long", glow=220, skinhue=230),
    "vl_tansy": one((130, (0.38, 0.82), 0.15), (28, (0.46, 0.9), 0.18), RUST, hat="strawhat", outfit="gown", fhair="twin", back="tinywings"),
    "vl_oren": one((60, (0.24, 0.58), 0.08), (20, (0.36, 0.76), 0.15), GREY, sex="m", hat="scholar", outfit="robe", back="bookwheel"),
    "vl_brisk": one((230, (0.28, 0.68), 0.13), (22, (0.42, 0.88), 0.18), TEAL, hat="cap", outfit="coat", fhair="tail", back="scarf"),
    # and the three who run the Cheese War. Neither reeve has spoken to the other since the ladder
    "cw_magda": one((20, (0.32, 0.74), 0.13), (86, (0.6, 0.98), 0.12), SNOW, hat="bowler", outfit="gown", fhair="bun", back="speakers"),
    "cw_reeve0": one((245, (0.3, 0.72), 0.13), (90, (0.62, 0.98), 0.08), GREY, sex="m", hat="tallcook", outfit="coat", back="scarf"),
    "cw_reeve1": one((25, (0.32, 0.72), 0.15), (90, (0.62, 0.98), 0.08), GREY, sex="m", hat="tallcook", outfit="coat", back="scarf"),
    # and two who look into holes: one from above, and one who holds the rope
    "va_odile": one((70, (0.3, 0.72), 0.1), (200, (0.36, 0.8), 0.12), SNOW, hat="goggles", outfit="coat", fhair="bun", back="scrolls"),
    "va_gull": one((235, (0.36, 0.8), 0.1), (62, (0.5, 0.94), 0.13), STRAW, sex="m", hat="beanie", outfit="tunic", back="scarf"),
    # and one who works a single night in the year
    "xm_ambrose": one((262, (0.22, 0.56), 0.1), (62, (0.5, 0.94), 0.15), SNOW, sex="m", hat="cap", outfit="coat", back="lanterns", glow=80),
    # and two who wait for things to come up
    "rk_fuse": one((28, (0.34, 0.76), 0.16), (255, (0.4, 0.86), 0.13), (12, (0.26, 0.66), 0.19), hat="goggles", outfit="coat", fhair="twin", back="scarf", glow=70),
    "gd_loam": one((140, (0.3, 0.7), 0.1), (75, (0.5, 0.92), 0.12), SNOW, sex="m", hat="strawhat", outfit="tunic", back="scarf"),
    # and one who measures everybody he meets
    # the Guild of Hatters sends somebody, with a hat and, for a while, without one
    "ht_brimm": one((165, (0.2, 0.52), 0.08), (85, (0.5, 0.94), 0.14), (80, (0.6, 0.94), 0.02), sex="f", hat="opera", outfit="gown", fhair="bun"),
    "ht_brimm2": one((165, (0.2, 0.52), 0.08), (85, (0.5, 0.94), 0.14), (80, (0.6, 0.94), 0.02), sex="f", outfit="gown", fhair="bun"),
    "ht_felt": one((318, (0.26, 0.62), 0.12), (85, (0.55, 0.96), 0.14), (45, (0.3, 0.68), 0.12), sex="m", hat="tophat", outfit="coat", fhair="tail", back="scrolls"),
    # the quays of the Open Sky, and whoever stands on them
    "sk_orla": one((215, (0.28, 0.66), 0.1), (82, (0.56, 0.96), 0.14), RUST, hat="cap", outfit="coat", fhair="bun", back="scrolls"),
    "sk_vael": one((262, (0.3, 0.7), 0.13), (88, (0.6, 0.97), 0.13), SNOW, sex="m", hat="plume", outfit="coat", back="cape"),
    "sk_coast": one((230, (0.18, 0.5), 0.05), (62, (0.5, 0.92), 0.13), GREY, hat="souwester", outfit="coat", fhair="long"),
    "sk_isles": one((150, (0.36, 0.78), 0.11), (30, (0.46, 0.9), 0.17), STRAW, sex="m", hat="bandana", outfit="tunic", back="rolled"),
    "sk_yule": one((22, (0.36, 0.78), 0.18), (140, (0.36, 0.76), 0.13), SNOW, hat="nightcap", outfit="coat", fhair="twin", back="scarf"),
    "sk_dome": one((140, (0.32, 0.74), 0.14), (55, (0.5, 0.92), 0.13), INK, hat="strawhat", outfit="robe", fhair="bun", back="flasks"),
    "sk_frost": one((225, (0.5, 0.95), 0.06), (345, (0.36, 0.76), 0.13), SNOW, hat="nightcap", outfit="gown", fhair="long", back="cape"),
    "sk_gloam": one((300, (0.14, 0.42), 0.07), (85, (0.56, 0.96), 0.12), GREY, sex="m", hat="tophat", outfit="coat", back="lanterns", glow=80),
    "sk_orbit": dict(style="none", outfit="plate", c1=(255, (0.3, 0.72), 0.03), c2=(195, (0.5, 0.94), 0.12), glow=190, hat="headset", trim="c2", skirt="c1", sex="m", skinhue=240, hair=(195, (0.5, 0.9), 0.08), metal=240, mlight=(0.4, 0.96), back="satellite"),
    "sk_free": one((12, (0.3, 0.7), 0.15), (285, (0.26, 0.62), 0.1), PLUM, hat="gambler", outfit="coat", fhair="long", back="ragged"),
    "sk_tax": one((240, (0.24, 0.6), 0.03), (85, (0.55, 0.96), 0.13), GREY, sex="m", hat="bowler", outfit="coat", back="pack"),
    # and one behind a counter, with everything that nobody has come for
    "lp_clerk": one((95, (0.3, 0.72), 0.08), (330, (0.42, 0.84), 0.13), (70, (0.62, 0.94), 0.05), sex="m", hat="flatcap", outfit="coat", fhair="bob", back="rolled"),
    # the Rumpus League: its president, secretary and only member, and a man who is not allowed in
    "rp_dame": one((8, (0.32, 0.76), 0.16), (88, (0.6, 0.98), 0.1), SNOW, hat="plume", outfit="gown", fhair="bun", back="cape"),
    "rp_anvil": one((150, (0.5, 0.95), 0.05), (140, (0.4, 0.86), 0.17), (320, (0.24, 0.6), 0.1), sex="m", hat="goggles", outfit="coat", back="flasks", glow=140),
    # a cook whose guests come after midnight, and somebody who writes about it
    "nk_crumb": one((200, (0.56, 0.96), 0.05), (12, (0.36, 0.8), 0.17), (28, (0.3, 0.7), 0.12), sex="m", hat="tallcook", outfit="tunic", fhair="bob", back="rolled"),
    "nk_critic": one((285, (0.16, 0.46), 0.09), (48, (0.55, 0.96), 0.13), GREY, hat="opera", outfit="coat", fhair="long", back="scarf"),
    "hb_magnus": one((255, (0.22, 0.54), 0.1), (18, (0.36, 0.82), 0.13), SNOW, sex="m", hat="flatcap", outfit="coat", back="scarf"),
    "hb_bo": one((262, (0.2, 0.52), 0.12), (82, (0.55, 0.97), 0.12), GREY, sex="m", hat="cap", outfit="coat", back="lanterns"),
    "hb_aunt": one((320, (0.34, 0.76), 0.1), (75, (0.62, 0.99), 0.06), SNOW, hat="none", outfit="gown", fhair="bun", back="scarf"),
    "hb_water": one((145, (0.3, 0.7), 0.11), (30, (0.42, 0.88), 0.14), RUST, sex="m", hat="strawhat", outfit="tunic", back="flasks"),
    "hb_count": one((280, (0.16, 0.48), 0.07), (195, (0.6, 0.98), 0.1), INK, hat="scholar", outfit="coat", fhair="bun", back="scrolls"),
    "hb_dust": one((210, (0.6, 0.97), 0.05), (330, (0.4, 0.86), 0.12), STRAW, hat="bandana", outfit="gown", fhair="twin", back="rolled"),
    "hb_rival": one((270, (0.12, 0.38), 0.05), (12, (0.42, 0.88), 0.17), INK, hat="opera", outfit="tunic", fhair="tail", back="cape"),
    "hb_director": one((345, (0.24, 0.6), 0.1), (88, (0.6, 0.99), 0.12), GREY, sex="m", hat="tophat", outfit="coat", back="cape"),
    "sb_halla": one((8, (0.3, 0.72), 0.14), (48, (0.6, 0.99), 0.12), SNOW, hat="bandana", outfit="coat", fhair="twin", back="scarf"),
    # the Royal and Ancient Muddle: whoever mows it, whoever laid it out, and whoever prays for his ball
    # the Kitchen Table War: her side of the table, and his
    "tw_ottilie": one((258, (0.24, 0.58), 0.12), (85, (0.6, 0.99), 0.12), SNOW, hat="none", outfit="coat", fhair="bun", back="scarf"),
    "tw_hubert": one((25, (0.26, 0.62), 0.13), (88, (0.6, 0.99), 0.12), SNOW, sex="m", hat="flatcap", outfit="coat", back="scarf"),
    # Relief & Daughter, Temporary Monsters
    "bs_ada": one((22, (0.32, 0.72), 0.13), (190, (0.55, 0.97), 0.08), RUST, hat="scholar", outfit="coat", fhair="bun", back="rolled"),
    "gf_rough": one((128, (0.26, 0.62), 0.1), (72, (0.55, 0.95), 0.13), RUST, hat="flatcap", outfit="tunic", fhair="tail", back="rolled"),
    "gf_bunker": one((205, (0.55, 0.97), 0.05), (340, (0.5, 0.92), 0.08), SNOW, sex="m", hat="tophat", outfit="coat", back="cape", glow=190, skinhue=210),
    "gf_vicar": one((285, (0.12, 0.4), 0.04), (95, (0.66, 0.99), 0.03), GREY, sex="m", hat="bowler", outfit="robe", back="scrolls"),
    "gf_dot": one((345, (0.42, 0.86), 0.13), (205, (0.55, 0.96), 0.09), FLAME, hat="cap", outfit="tunic", fhair="twin", back="scarf"),
    "sb_edvin": one((200, (0.28, 0.7), 0.11), (62, (0.62, 0.99), 0.1), GREY, sex="m", hat="cap", outfit="coat", back="scarf"),
    # and the crew
    "sk_bosun": one((35, (0.32, 0.74), 0.13), (205, (0.36, 0.78), 0.1), FLAME, hat="bandana", outfit="tunic", fhair="tail", back="pack"),
    "sk_gun": one((255, (0.18, 0.5), 0.05), (28, (0.4, 0.84), 0.16), GREY, sex="m", hat="flatcap", outfit="coat", back="gunbelt"),
    "sk_nav": one((175, (0.34, 0.78), 0.11), (78, (0.56, 0.97), 0.15), TEAL, hat="goggles", outfit="robe", fhair="bob", back="scrolls"),
    "sk_cook": one((82, (0.64, 0.99), 0.03), (18, (0.4, 0.84), 0.18), SNOW, hat="tallcook", outfit="gown", fhair="bun"),
    "sk_purse": one((290, (0.24, 0.58), 0.1), (88, (0.6, 0.98), 0.15), INK, sex="m", hat="bowler", outfit="coat", back="bookwheel"),
    "sk_gull": one((240, (0.6, 1.0), 0.015), (75, (0.5, 0.94), 0.15), SNOW, sex="m", hat="beakmask", outfit="coat", back="featherwings"),
    "sk_stoke": one((25, (0.2, 0.52), 0.09), (48, (0.5, 0.96), 0.18), FLAME, hat="hardhat", outfit="tunic", fhair="twin", back="boiler", glow=45),
    "sk_ghost": one((205, (0.55, 0.97), 0.06), (195, (0.62, 0.99), 0.08), SNOW, sex="m", hat="plume", outfit="coat", back="ragged", glow=200, skinhue=210),
    "sk_stow": one((65, (0.34, 0.74), 0.08), (120, (0.4, 0.82), 0.12), RUST, hat="beanie", outfit="tunic", fhair="bob", back="ragged"),
}
M.NPCS.update(NEW)


def mayor(s):
    """A goat with a chain of office. The chain came with the island. Or the other way round."""
    m = KModel()
    x = 0.24 * max(s.atk, 0) + 0.08 * min(s.atk, 0) - 0.08 * s.hurt
    R = rot(pitch=(0.05 * s.s if s.walk else 0) - 0.18 * max(s.atk, 0), roll=1.45 * s.dead)
    c = V(x, 0.5 + (0.03 * s.c if s.walk else 0.008 * s.s) - 0.28 * s.dead, 0)
    P = lambda *o: c + R @ V(*o)
    m.capsule(P(-0.2, 0, 0), P(0.16, 0.02, 0), 0.175, 0.185, "a")
    m.ellipsoid(P(-0.02, -0.08, 0), (0.24, 0.13, 0.17), "white", k=0.06, R=R)
    g = np.random.default_rng(4)
    for i in range(22):                                     # a coat that hangs
        a, z = -0.28 + 0.028 * i, (-1 if i % 2 else 1)
        m.capsule(P(a, 0.02, 0.14 * z), P(a - 0.02, -0.16 - 0.05 * g.random(), 0.17 * z), 0.045, 0.012, "a", k=0.02)
    for i in range(6):                                      # and one that stands up along the back
        m.capsule(P(-0.3 + 0.09 * i, 0.15, 0), P(-0.34 + 0.09 * i, 0.23, 0), 0.04, 0.012, "b", k=0.015)
    n = P(0.2, 0.08, 0)
    hd = P(0.36 + 0.03 * (s.s if s.idle else 0), 0.34 - 0.22 * max(s.atk, 0), 0)
    m.capsule(n, hd, 0.13, 0.095, "a", k=0.03)
    m.ellipsoid(hd, (0.12, 0.11, 0.095), "a", R=R)
    mz = hd + R @ V(0.16, -0.07, 0)
    m.capsule(hd, mz, 0.09, 0.066, "a", k=0.02)
    m.ellipsoid(mz + R @ V(0.03, 0, 0), (0.045, 0.045, 0.055), "white", k=0.02)
    m.sphere(mz + R @ V(0.07, 0.02, 0.022), 0.012, "eye")
    m.sphere(mz + R @ V(0.07, 0.02, -0.022), 0.012, "eye")
    m.capsule(mz + R @ V(-0.02, -0.05, 0), mz + R @ V(-0.05, -0.24, 0), 0.045, 0.01, "b")
    for z in (-1, 1):
        m.sphere(hd + R @ V(0.07, 0.03, 0.075 * z), 0.03, "gold")
        m.box(hd + R @ V(0.092, 0.03, 0.083 * z), (0.012, 0.007, 0.02), "eye", R=R, r=0.003)
        m.capsule(hd + R @ V(0.05, 0.085, 0.05 * z), hd + R @ V(0.09, 0.07, 0.1 * z), 0.016, None, "b")      # eyebrows. He is in office
        m.capsule(hd + R @ V(-0.03, 0.02, 0.09 * z), hd + R @ V(-0.1, -0.02, 0.21 * z), 0.035, 0.012, "a")
        p = hd + R @ V(-0.01, 0.09, 0.045 * z)
        for i in range(6):
            a = 0.35 + i * 0.36
            q = hd + R @ V(0.02 - 0.24 * math.sin(a) * (0.6 + 0.08 * i), 0.09 + 0.24 * (1 - math.cos(a)) * 0.9 if i < 4 else 0.09 + 0.235 - 0.05 * (i - 3), (0.05 + 0.028 * i) * z)
            m.capsule(p, q, 0.042 - 0.005 * i, 0.037 - 0.005 * i, "c")
            p = q
        for fx, ph in ((0.13, 0), (-0.2, 0.5)):
            u = TAU * (s.t + ph + (0.5 if z > 0 else 0))
            st = 0.12 * math.sin(u) if s.walk else 0
            k_ = P(fx + st * 0.4, -0.22, 0.1 * z)
            m.capsule(P(fx, -0.08, 0.1 * z), k_, 0.062, 0.045, "a")
            m.capsule(k_, P(fx + st, -0.45, 0.1 * z), 0.04, 0.034, "a")
            m.box(P(fx + st + 0.015, -0.47, 0.1 * z), (0.045, 0.03, 0.036), "eye", R=R, r=0.01)
    m.capsule(P(-0.36, 0.08, 0), P(-0.46, 0.2 + 0.02 * s.s, 0), 0.05, 0.02, "white")
    ax = unit(hd - n)
    m.torus(n + ax * 0.09, 0.145, 0.026, "gold", axis=tuple(ax))
    for t in (-0.9, -0.45, 0.45, 0.9):
        m.sphere(n + ax * 0.08 + R @ V(0.14 * math.cos(t) * 0.8, -0.1 * math.cos(t), 0.15 * math.sin(t)), 0.028, "gold")
    m.cyl(n + R @ V(0.17, -0.07, 0), n + R @ V(0.195, -0.075, 0), 0.062, "gold")
    m.sphere(n + R @ V(0.2, -0.075, 0), 0.03, "glow")
    m.hd, m.bk = (hd, R, 0.12), (P(-0.1, 0.12, 0), R, 0.24)
    return m


def dollop(s):
    """A slime who keeps a tea house. The hat is a cup. It is always full."""
    m = KModel()
    hop = abs(s.s) * 0.13 if s.walk else 0
    sq = 1 + (0.05 * s.s if s.idle else 0) + (0.14 * (hop / 0.13 - 0.5) if s.walk else 0) + 0.12 * s.atk - 0.55 * s.dead - 0.12 * s.hurt
    w = 1 / math.sqrt(max(sq, 0.3))
    c = V(0.14 * max(s.atk, 0) - 0.08 * s.hurt, 0.36 * sq + hop, 0)
    m.ellipsoid(c, (0.37 * w, 0.37 * sq, 0.37 * w), "a")
    m.ellipsoid(c - V(0, 0.2 * sq, 0), (0.46 * w, 0.17 * sq, 0.46 * w), "a", k=0.12)
    m.ellipsoid(c + V(0.02, 0.24 * sq, 0), (0.24, 0.17 * sq, 0.24), "a", k=0.1)
    m.ellipsoid(c + V(0.13 * w, -0.2 * sq, 0), (0.355 * w, 0.165 * sq, 0.3 * w), "c", k=0.0)          # the apron
    m.ellipsoid(c + V(0.1 * w, -0.05 * sq, 0), (0.3 * w, 0.045 * sq, 0.27 * w), "b", k=0.0)           # and its band
    for z in (-1, 1):
        m.capsule(c + V(0.22 * w, 0.02, 0.22 * w * z), c + V(-0.02, 0.0, 0.38 * w * z), 0.03, None, "b")
        m.sphere(c + V(-0.36 * w, 0.0, 0.07 * z), 0.065, "white")                                     # and its bow
        m.capsule(c + V(-0.36 * w, -0.02, 0.03 * z), c + V(-0.42 * w, -0.2, 0.1 * z), 0.03, 0.02, "white")
        m.sphere(c + V(0.3 * w, 0.04 * sq, 0.22 * w * z), 0.045, "b")                                # cheeks
        a = c + V(0.12, -0.03 * sq, 0.35 * w * z)
        h = a + V(0.2 + 0.1 * max(s.atk, 0), 0.02 + (0.1 if z > 0 else 0) + 0.2 * max(s.atk, 0), 0.0)
        m.capsule(a, h, 0.085, 0.07, "a", k=0.06)
        if z > 0 and s.dead < 0.5:                                                                    # a small tray
            m.cyl(h + V(0.05, 0.06, 0), h + V(0.05, 0.085, 0), 0.15, "gold")
            m.cyl(h + V(0.08, 0.085, 0.04), h + V(0.08, 0.16, 0.04), 0.035, "b", r2=0.052)
            m.ellipsoid(h + V(0.0, 0.11, -0.05), (0.04, 0.035, 0.055), "c")
    if s.dead < 0.9:
        eyes(m, c + V(0.02, 0.14 * sq, 0), 0.3 * w, 0.1, 0.038, 1.6)
        m.ellipsoid(c + V(0.35 * w, 0.06 * sq, 0), (0.02, 0.022, 0.03), "eye")
    t = c + V(-0.02, 0.41 * sq, 0)
    m.cyl(t - V(0, 0.03, 0), t, 0.24, "c")                                                            # saucer, cup, tea
    m.cyl(t, t + V(0, 0.17, 0), 0.1, "c", r2=0.165)
    m.cyl(t + V(0, 0.155, 0), t + V(0, 0.172, 0), 0.145, "b")
    m.torus(t + V(-0.01, 0.09, 0.18), 0.05, 0.02, "c", axis=(1, 0, 0))
    m.torus(t + V(0, 0.165, 0), 0.16, 0.016, "gold")
    m.hd, m.bk = (t, np.eye(3), 0.22), (c + V(-0.12, 0.1 * sq, 0), np.eye(3), 0.3)
    return m


BEASTS = {
    "vl_goat": sp(mayor, (75, (0.44, 0.92), 0.03), (55, (0.3, 0.66), 0.06), (70, (0.32, 0.74), 0.06), glow=25, k=1.18),
    "vl_dollop": sp(dollop, (155, (0.42, 0.94), 0.1), (25, (0.44, 0.88), 0.13), (85, (0.6, 0.99), 0.05), glow=60, k=1.1),
}
M.SPECIES.update(BEASTS)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*NEW, *BEASTS])
