"""The Long Way Round: planks, mousetraps, a bread knife, a cat, and a marble. Registers into props.P after errprops.py."""
import sys

from errprops import *
from errprops import base, KModel, math, np, C_, bx, cy, cp, el, to, fl, FC, at, disc, rot, Material

base.RAMP.update(oakl=(65, 7, (0.52, 0.9), 0.08), oakd=(55, 7, (0.4, 0.78), 0.08), marb=(200, 7, (0.46, 0.96), 0.13), ging=(58, 6, (0.46, 0.9), 0.14), tin=(230, 6, (0.5, 0.97), 0.02), pinkk=(355, 6, (0.56, 0.93), 0.12), mint=(165, 6, (0.5, 0.93), 0.1), inky=(270, 5, (0.16, 0.42), 0.05), brs=(82, 6, (0.44, 0.93), 0.12), cobl=(255, 6, (0.38, 0.8), 0.15), poppy=(28, 6, (0.44, 0.84), 0.19), mous=(320, 6, (0.56, 0.9), 0.03))
base.MATS.update({k: Material(k, gain=0.9, bias=0.08, spec=0.3) for k in ("oakl", "oakd", "ging", "tin", "pinkk", "mint", "inky", "brs", "cobl", "poppy", "mous")}); base.MATS.update(marb=Material("marb", gain=0.75, bias=0.2, spec=0.9))
Y = lambda q: rot(yaw=q * math.pi / 2)
def turned(q, *parts): # a quarter turn clockwise, seen from above, for every q: 0 is east
    c, s = [(1, 0), (0, 1), (-1, 0), (0, -1)][q]
    return [f(lambda x, y, z: (x * c - z * s, y, x * s + z * c)) for f in parts]
ball = C_(el((0, 0.2, 0), (0.2, 0.2, 0.2), "marb"), el((-0.03, 0.3, 0.06), (0.09, 0.09, 0.09), "clothw"))
def plank(r): a = math.pi / 4 * (1 if r else -1); d = (math.cos(a), math.sin(a)); return C_(cp((-0.5 * d[0], 0.1, -0.5 * d[1]), (0.5 * d[0], 0.1, 0.5 * d[1]), 0.1, "oakd"), cp((-0.52 * d[0], 0.3, -0.52 * d[1]), (0.52 * d[0], 0.3, 0.52 * d[1]), 0.1, "oakl"), *[cy((q * 0.5 * d[0], 0, q * 0.5 * d[1]), (q * 0.5 * d[0], 0.52, q * 0.5 * d[1]), 0.07, "brs") for q in (-1, 1)])
def stile(r): a = math.pi / 4 * (1 if r else -1); d = (math.cos(a), math.sin(a)); return C_(cy((0, 0, 0), (0, 0.07, 0), 0.42, "tin"), cy((0, 0, 0), (0, 0.62, 0), 0.08, "brs"), el((0, 0.66, 0), (0.1, 0.1, 0.1), "poppy"), cp((-0.5 * d[0], 0.3, -0.5 * d[1]), (0.5 * d[0], 0.3, 0.5 * d[1]), 0.1, "mint"), *[el((q * 0.52 * d[0], 0.3, q * 0.52 * d[1]), (0.12, 0.12, 0.12), "poppy") for q in (-1, 1)])
trap = C_(bx((0, 0.05, 0), (0.42, 0.05, 0.42), "oakl", r=0.02), *[to((0, 0.1 + 0.07 * q, 0), 0.2, 0.03, "tin", (0, 1, 0)) for q in range(5)], cy((0, 0.44, 0), (0, 0.5, 0), 0.3, "poppy"))
knife = C_(bx((0, 0.05, 0), (0.42, 0.05, 0.42), "oakd", r=0.02), bx((0, 0.4, 0), (0.05, 0.3, 0.3), "tin", R=rot(yaw=math.pi / 4), r=0.01), cp((0, 0.74, 0), (0, 1.02, 0), 0.07, "poppy"))
def fan(q):
    c, s = [(1, 0), (0, 1), (-1, 0), (0, -1)][q]; P = lambda f, y, w: (f * c - w * s, y, f * s + w * c)
    return C_(cy((0, 0, 0), (0, 0.06, 0), 0.26, "mint"), cp((0, 0.05, 0), (0, 0.36, 0), 0.05, "tin"), el(P(-0.12, 0.52, 0), (0.15, 0.15, 0.15), "mint"), to(P(0.1, 0.52, 0), 0.34, 0.035, "tin", (c, 0, s)), *[cp(P(0.1, 0.52, 0), P(0.12, 0.52 + 0.27 * math.sin(t), 0.27 * math.cos(t)), 0.07, "pinkk") for t in (0.5, 2.6, 4.7)], el(P(0.16, 0.52, 0), (0.08, 0.08, 0.08), "brs"), *[cp(P(0.5 - abs(w) * 1.4, 0.04, w), P(0.64 - abs(w) * 1.4, 0.04, w * 0.9), 0.035, "clothw") for w in (-0.18, 0, 0.18)])
cuckoo = C_(bx((0, 0.44, 0), (0.24, 0.26, 0.24), "oakd", r=0.03), *[bx((q * 0.15, 0.8, 0), (0.24, 0.04, 0.32), "poppy", R=rot(roll=-q * 0.6), r=0.02) for q in (-1, 1)], lambda m: disc(m, 0.13, 0.42, 0.15, "clothw", 0.26), cp((0, 0.18, 0), (0, 0.03, 0), 0.02, "brs"), el((0, 0.05, 0), (0.07, 0.05, 0.07), "brs"), el((0.2, 0.66, 0.2), (0.08, 0.08, 0.08), "cobl"))
bell3 = C_(cy((0, 0, 0), (0, 0.06, 0), 0.34, "oakd"), el((0, 0.2, 0), (0.29, 0.26, 0.29), "brs"), cy((0, 0.06, 0), (0, 0.13, 0), 0.33, "brs"), el((0, 0.5, 0), (0.06, 0.08, 0.06), "poppy"))
def cup_(full): return C_(cy((0, 0, 0), (0, 0.03, 0), 0.4, "clothw"), cy((0, 0.04, 0), (0, 0.4, 0), 0.2, "cobl", r2=0.3), to((0, 0.4, 0), 0.29, 0.03, "clothw", (0, 1, 0)), to((0.36, 0.24, -0.1), 0.12, 0.035, "cobl", (0, 0.2, 1)), el((0, 0.38, 0), (0.24, 0.03, 0.24), "inky"), *([el((0, 0.44, 0), (0.17, 0.17, 0.17), "marb")] if full else []))
def drain_(c): return C_(cy((0, 0, 0), (0, 0.05, 0), 0.42, "tin"), to((0, 0.06, 0), 0.38, 0.06, c, (0, 1, 0)), el((0, 0.05, 0), (0.3, 0.02, 0.3), "inky"), *[cp((-0.26, 0.09, w), (0.26, 0.09, w), 0.02, "tin") for w in (-0.13, 0, 0.13)])
def gate_(c, opened): return C_(*[cy((x, 0, z), (x, 0.62, z), 0.07, c) for x, z in ((-0.42, 0.42), (0.42, -0.42), (0.42, 0.42), (-0.42, -0.42))], *[el((x, 0.66, z), (0.09, 0.09, 0.09), "brs") for x, z in ((-0.42, 0.42), (0.42, -0.42), (0.42, 0.42), (-0.42, -0.42))], *([] if opened else [bx((0, 0.3, 0), (0.36, 0.26, 0.36), c, r=0.04), bx((0, 0.57, 0), (0.24, 0.02, 0.05), "clothw", R=rot(yaw=math.pi / 4)), bx((0, 0.57, 0), (0.24, 0.02, 0.05), "clothw", R=rot(yaw=-math.pi / 4))]))
def plate_(c, down): return C_(cy((0, 0, 0), (0, 0.05, 0), 0.42, "tin"), cy((0, 0.04, 0), (0, 0.07 if down else 0.18, 0), 0.3, c))
def cat_(asleep):
    if asleep: return C_(el((0, 0.17, 0), (0.42, 0.18, 0.34), "ging"), el((0.26, 0.24, 0.18), (0.17, 0.14, 0.16), "ging"), *[el((0.2 + q * 0.09, 0.38, 0.14 - q * 0.09), (0.05, 0.08, 0.05), "ging") for q in (-1, 1)], cp((-0.3, 0.12, 0.24), (0.1, 0.12, 0.38), 0.07, "clothw"), *[el((-0.16 + q * 0.14, 0.31, -0.02), (0.04, 0.05, 0.22), "poppy") for q in range(3)])
    return C_(el((0, 0.26, 0), (0.25, 0.28, 0.24), "ging"), el((0.08, 0.62, 0.08), (0.22, 0.19, 0.22), "ging"), *[el((0.08 + q * 0.13, 0.82, 0.08 - q * 0.13), (0.06, 0.11, 0.06), "ging") for q in (-1, 1)], lambda m: [m.sphere(at(q * 0.085, 0.66, 0.27), 0.045, "crackc") for q in (-1, 1)], lambda m: m.sphere(at(0, 0.58, 0.31), 0.035, "pinkk"), el((0.2, 0.3, 0.2), (0.11, 0.16, 0.11), "clothw"), cp((-0.2, 0.08, -0.1), (-0.36, 0.5, -0.2), 0.06, "ging"), cp((0.2, 0.14, 0.0), (0.4, 0.34, 0.0), 0.06, "clothw"))
mouse = C_(el((0, 0.14, 0), (0.2, 0.15, 0.16), "mous"), el((0.15, 0.17, 0.1), (0.13, 0.11, 0.12), "mous"), *[el((0.1 + q * 0.09, 0.3, 0.06 - q * 0.09), (0.03, 0.09, 0.09), "pinkk") for q in (-1, 1)], lambda m: [m.sphere(at(q * 0.06, 0.2, 0.28), 0.028, "crackc") for q in (-1, 1)], cp((-0.16, 0.08, -0.06), (-0.44, 0.16, -0.12), 0.025, "pinkk"), el((0.3, 0.07, -0.16), (0.11, 0.09, 0.11), "brs"))
books = C_(bx((0, 0.09, 0), (0.42, 0.09, 0.36), "poppy", R=rot(yaw=0.1), r=0.02), bx((0.02, 0.26, 0), (0.38, 0.08, 0.36), "cobl", R=rot(yaw=-0.15), r=0.02), bx((-0.02, 0.42, 0.01), (0.36, 0.08, 0.3), "mint", R=rot(yaw=0.2), r=0.02), bx((0, 0.56, 0), (0.3, 0.06, 0.26), "brs", R=rot(yaw=-0.05), r=0.02), *[bx((0.03, y, 0.04), (w, 0.05, w * 0.9), "clothw", r=0.01) for y, w in ((0.09, 0.41), (0.26, 0.37), (0.42, 0.34))])
hopper = C_(*[cp((x, 0, z), (x * 0.8, 0.6, z * 0.8), 0.04, "oakd") for x in (-0.36, 0.36) for z in (-0.36, 0.36)], cy((0, 0.4, 0), (0, 0.74, 0), 0.14, "brs", r2=0.38), to((0, 0.74, 0), 0.37, 0.04, "tin", (0, 1, 0)), el((0, 0.7, 0), (0.33, 0.04, 0.33), "inky"), el((0.08, 0.76, 0.05), (0.14, 0.14, 0.14), "marb"))
COL = {"0": "poppy", "1": "cobl", "2": "mint"}
L4 = {"lw_ball": ball, "lw_a0": plank(0), "lw_a1": plank(1), "lw_t0": stile(0), "lw_t1": stile(1), "lw_s": trap, "lw_y": knife, "lw_w": cuckoo, "lw_b": bell3, "lw_c": cup_(False), "lw_c1": cup_(True), "lw_k": cat_(False), "lw_k1": cat_(True), "lw_h": mouse, "lw_x": books, "lw_go": hopper, **{f"lw_f{q}": fan(q) for q in range(4)}, **{f"lw_d{n}": drain_(c) for n, c in COL.items()}, **{f"lw_g{n}": gate_(c, False) for n, c in COL.items()}, **{f"lw_g{n}o": gate_(c, True) for n, c in COL.items()}, **{f"lw_p{n}": plate_(c, False) for n, c in COL.items()}, **{f"lw_p{n}o": plate_(c, True) for n, c in COL.items()}}
base.P.update({k: (v, 100, 104, 34) for k, v in L4.items()})
toaster = C_(bx((0, 0.42, 0), (0.44, 0.36, 0.3), "tin", r=0.14), bx((0, 0.06, 0), (0.42, 0.06, 0.28), "poppy", r=0.03), *[bx((0, 0.84, z), (0.28, 0.14, 0.05), "ging", r=0.04) for z in (-0.12, 0.12)], cp((0.46, 0.5, 0), (0.56, 0.5, 0), 0.05, "poppy"))
wallp = C_(bx((0, 0.7, 0), (0.1, 0.7, 0.98), "brs", r=0.02), *[bx((0.11, 0.7, z), (0.01, 0.62, 0.07), "clothw") for z in (-0.7, -0.35, 0, 0.35, 0.7)], bx((0.02, 0.08, 0), (0.12, 0.08, 1.0), "oakd", r=0.02), bx((0.02, 1.42, 0), (0.12, 0.05, 1.0), "oakd", r=0.02))
door7 = C_(bx((0, 0.86, 0), (0.1, 0.86, 0.56), "mint", r=0.03), *[bx((0.1, y, 0), (0.02, 0.26, 0.34), "clothw", r=0.02) for y in (0.5, 1.16)], el((0.15, 0.82, 0.4), (0.06, 0.06, 0.06), "brs"), bx((0, 1.76, 0), (0.14, 0.07, 0.64), "oakd", r=0.02), *[bx((0, 0.86, z), (0.13, 0.88, 0.07), "oakd", r=0.02) for z in (-0.6, 0.6)])
bed7 = C_(bx((0, 0.26, 0), (0.5, 0.16, 0.9), "oakd", r=0.04), bx((0, 0.46, 0.1), (0.46, 0.12, 0.76), "cobl", r=0.08), bx((0, 0.54, -0.66), (0.36, 0.1, 0.2), "clothw", r=0.08), bx((0, 0.6, -0.92), (0.5, 0.46, 0.05), "oakd", r=0.04))
bath7 = C_(bx((0, 0.4, 0), (0.42, 0.28, 0.8), "clothw", r=0.2), bx((0, 0.66, 0), (0.33, 0.05, 0.68), "blueg", r=0.1), *[el((x, 0.09, z), (0.09, 0.1, 0.09), "brs") for x in (-0.34, 0.34) for z in (-0.6, 0.6)], *[el((0.1 * math.sin(q * 2), 0.76, -0.4 + 0.2 * q), (0.13, 0.1, 0.13), "clothw") for q in range(5)], el((0.1, 0.82, 0.3), (0.11, 0.09, 0.11), "brs"), el((0.17, 0.93, 0.36), (0.07, 0.07, 0.07), "brs"))
M4 = {"lw_toast": (toaster, 90, 90, 30), "lw_wall": (wallp, 110, 130, 40), "lw_door": (door7, 110, 150, 40), "lw_bed": (bed7, 140, 136, 50), "lw_bath": (bath7, 130, 110, 46)}
base.P.update(M4)
def sq(c): return C_(bx((0, 0.0, 0), (0.72, 0.02, 0.72), c, r=0.02))
SQF = {"f_lw0": (sq("oakl"), 118, 66, 33), "f_lw1": (sq("oakd"), 118, 66, 33)}
base.P.update(SQF); base.FLATS.update(SQF)

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main([*L4, *M4, *SQF] if a[:1] == ["all"] else a)
