"""Five more errands: a grand piano on skates, stars on a string, wet paint, and rocks frozen into a lake. Registers into props.P after longprops.py."""
import sys

from longprops import *
from longprops import base, KModel, math, np, C_, bx, cy, cp, el, to, fl, FC, at, disc, rot, Material

base.RAMP.update(icea=(225, 6, (0.5, 0.9), 0.05), iceb=(232, 6, (0.44, 0.82), 0.07), blk=(280, 6, (0.12, 0.5), 0.03), icer=(225, 6, (0.5, 0.97), 0.06), starg=(92, 6, (0.6, 0.99), 0.14), stark=(300, 6, (0.5, 0.95), 0.12), wetr=(25, 6, (0.5, 0.86), 0.18), wetb=(240, 6, (0.44, 0.84), 0.15), wetg=(150, 6, (0.5, 0.88), 0.14), primer=(85, 6, (0.66, 0.98), 0.02))
base.MATS.update({k: Material(k, gain=0.9, bias=0.08, spec=0.4) for k in ("blk", "icer")}); base.MATS.update({k: Material(k, gain=0.7, bias=0.3, spec=0.5) for k in ("starg", "stark")}); base.MATS.update({k: Material(k, gain=0.6, bias=0.35, spec=0.3) for k in ("icea", "iceb", "wetr", "wetb", "wetg", "primer")})
piano = C_(*[bx((x, 0.05, z), (0.04, 0.05, 0.2), "tin", r=0.02) for x, z in ((-0.5, 0.36), (0.5, 0.36), (0, -0.5))], *[cy((x, 0.08, z), (x, 0.5, z), 0.06, "blk") for x, z in ((-0.5, 0.36), (0.5, 0.36), (0, -0.5))], bx((0, 0.62, 0.2), (0.7, 0.13, 0.4), "blk", r=0.05), el((-0.12, 0.62, -0.22), (0.5, 0.13, 0.52), "blk"), bx((0, 0.72, 0.62), (0.6, 0.04, 0.1), "clothw", r=0.01), *[bx((-0.5 + q * 0.11, 0.77, 0.58), (0.025, 0.02, 0.06), "blk") for q in range(10) if q % 7 not in (2, 6)], bx((-0.26, 1.06, -0.1), (0.05, 0.42, 0.52), "blk", R=rot(roll=0.5), r=0.03), cp((0.2, 0.72, -0.1), (-0.06, 1.1, -0.1), 0.02, "brs"), bx((0, 0.86, 0.34), (0.3, 0.12, 0.02), "clothw", R=rot(pitch=-0.3)))
stool = C_(cy((0, 0.36, 0), (0, 0.46, 0), 0.3, "poppy"), cy((0, 0.06, 0), (0, 0.36, 0), 0.05, "brs"), *[cp((0, 0.14, 0), (0.24 * math.cos(q * 2.1), 0.04, 0.24 * math.sin(q * 2.1)), 0.035, "brs") for q in range(3)])
def star5(c, y=0.7, r=0.4): return [cp((0, y, 0), (r * math.cos(0.5 * math.pi + q * 1.2566) * 0.72, y + r * math.sin(0.5 * math.pi + q * 1.2566), -r * math.cos(0.5 * math.pi + q * 1.2566) * 0.72), 0.13, c) for q in range(5)]
star = C_(*star5("starg"), lambda m: [m.sphere(at(q * 0.08, 0.74, 0.14), 0.035, "crackc") for q in (-1, 1)], cp((0, 0.02, 0), (0, 0.3, 0), 0.02, "tin"), cy((0, 0, 0), (0, 0.04, 0), 0.16, "tin"))
starx = C_(*star5("stark"), cp((0, 0.02, 0), (0, 0.3, 0), 0.02, "tin"), cy((0, 0, 0), (0, 0.04, 0), 0.16, "tin"))
icerock = C_(el((0, 0.3, 0), (0.56, 0.42, 0.54), "icer"), el((0.24, 0.56, -0.12), (0.3, 0.34, 0.3), "icer"), el((-0.26, 0.2, 0.26), (0.32, 0.3, 0.32), "icer"), el((0.02, 0.68, 0.0), (0.24, 0.12, 0.24), "clothw"))
paintpot = C_(cy((0, 0, 0), (0, 0.44, 0), 0.32, "tin"), to((0, 0.44, 0), 0.32, 0.035, "tin", (0, 1, 0)), el((0, 0.43, 0), (0.29, 0.04, 0.29), "wetr"), cp((0.1, 0.4, 0), (0.34, 0.92, 0.1), 0.04, "oakl"), el((-0.3, 0.26, 0.2), (0.05, 0.16, 0.05), "wetr"))
basket = C_(cy((0, 0, 0), (0, 0.36, 0), 0.3, "oakl", r2=0.44), to((0, 0.36, 0), 0.44, 0.05, "oakd", (0, 1, 0)), el((-0.16, 0.44, 0), (0.22, 0.2, 0.22), "wetb"), el((0.18, 0.42, 0.1), (0.2, 0.18, 0.2), "wetr"), el((0.04, 0.46, -0.2), (0.2, 0.18, 0.2), "starg"), cp((0.0, 0.5, 0.0), (0.42, 1.0, 0.16), 0.03, "tin"), cp((-0.1, 0.5, 0.1), (-0.36, 1.0, 0.3), 0.03, "tin"))
clock3 = C_(cy((0, 0, 0), (0, 0.1, 0), 0.5, "brs"), cy((0, 0.1, 0), (0, 1.1, 0), 0.1, "brs"), bx((0, 1.44, 0), (0.42, 0.42, 0.12), "oakd", R=rot(yaw=0.78), r=0.1), cp((0.1, 1.44, 0.1), (0.13, 1.44, 0.13), 0.33, "clothw"), cp((0.38, 1.5, 0.38), (0.38, 1.76, 0.38), 0.03, "blk"), cp((0.38, 1.5, 0.38), (0.5, 1.44, 0.26), 0.03, "blk"), el((0, 1.94, 0), (0.09, 0.12, 0.09), "poppy"))
F5 = {"fm_piano_p": (piano, 150, 160, 50), "fm_stool": (stool, 80, 80, 28), "fm_star": (star, 90, 110, 30), "fm_starx": (starx, 90, 110, 30), "fm_ice": (icerock, 120, 110, 38), "fm_pot": (paintpot, 80, 100, 28), "fm_wool": (basket, 100, 110, 32), "fm_clock": (clock3, 100, 150, 34)}
base.P.update(F5)
def sq2(c): return C_(bx((0, 0.0, 0), (0.95, 0.02, 0.95), c, r=0.02))
S5 = {f"f_fm{q}": (sq2(c), 144, 84, 42) for q, c in enumerate(("primer", "wetr", "wetb", "wetg"))}
S5.update({f"f_fmi{q}": (C_(bx((0, 0.0, 0), (0.79, 0.02, 0.79), c, r=0.02)), 124, 72, 36) for q, c in enumerate(("icea", "iceb"))})
base.P.update(S5); base.FLATS.update(S5)

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main([*F5, *S5] if a[:1] == ["all"] else a)
