"""Things that lie about where the Forty are hunted: molehills, a sack of salt, a lamp on the bottom of a lake, a hand through the floor. Registers into props.P after fiveprops.py."""
import sys

from fiveprops import *
from fiveprops import base, math, C_, bx, cy, cp, el, to, rot, Material

base.RAMP.update(soil=(60, 6, (0.24, 0.62), 0.07), soild=(55, 6, (0.08, 0.2), 0.03), turf=(140, 6, (0.36, 0.76), 0.13), saltw=(230, 6, (0.72, 0.99), 0.02), sackb=(80, 6, (0.44, 0.84), 0.07), iron5=(270, 6, (0.18, 0.56), 0.03), glowg=(88, 6, (0.8, 0.99), 0.13), glass5=(230, 6, (0.26, 0.54), 0.04), handp=(305, 6, (0.26, 0.68), 0.13), ember5=(35, 6, (0.18, 0.46), 0.05))
base.MATS.update({k: Material(k, gain=0.8, bias=0.14, spec=0.05) for k in ("soil", "turf", "sackb", "handp", "ember5")}); base.MATS.update({k: Material(k, gain=0.6, bias=0.4, spec=0.1) for k in ("saltw", "glowg")}); base.MATS.update({k: Material(k, gain=0.8, bias=0.1, spec=0.4) for k in ("iron5", "glass5", "soild")})
ring = [(math.cos(q * 0.524), math.sin(q * 0.524)) for q in range(12)]
hole = C_(cy((0, 0, 0), (0, 0.05, 0), 0.62, "soil"), *[el((x * 0.66, 0.07 + 0.03 * (q % 3), z * 0.66), (0.22, 0.17 + 0.03 * (q % 2), 0.22), "soil") for q, (x, z) in enumerate(ring)], cy((0, 0.05, 0), (0, 0.075, 0), 0.5, "soild"), *[cp((x * 0.86, 0.02, z * 0.86), (x * 0.95, 0.2, z * 0.95), 0.03, "turf") for x, z in ring[::2]])
shut = C_(el((0, 0.0, 0), (0.7, 0.2, 0.7), "soil"), el((-0.12, 0.17, 0.06), (0.1, 0.03, 0.2), "soild"), el((-0.12, 0.15, 0.36), (0.09, 0.03, 0.09), "soild"), *[cp((x * 0.66, 0.02, z * 0.66), (x * 0.78, 0.2, z * 0.78), 0.03, "turf") for x, z in ring[::2]])
salt = C_(el((0, 0.0, 0), (0.62, 0.34, 0.62), "saltw"), el((0.1, 0.2, 0.04), (0.34, 0.32, 0.34), "saltw"), el((-0.36, 0.3, -0.2), (0.3, 0.38, 0.28), "sackb"), to((-0.24, 0.56, -0.06), 0.18, 0.05, "sackb", (0.5, 1, 0.5)), cp((0.3, 0.2, 0.24), (0.56, 0.86, 0.2), 0.035, "oakl"))
spilt = C_(*[el((x * r, 0.01, z * r), (0.16, 0.05, 0.16), "saltw") for (x, z), r in zip(ring, (0.5, 0.2, 0.6, 0.4, 0.66, 0.3, 0.5, 0.62, 0.24, 0.56, 0.4, 0.64))], el((-0.36, 0.08, -0.2), (0.32, 0.1, 0.26), "sackb"))
def lamp5(g): return C_(cy((0, 0, 0), (0, 0.12, 0), 0.24, "iron5"), cy((0, 0.12, 0), (0, 1.36, 0), 0.055, "iron5"), to((0, 0.9, 0), 0.08, 0.035, "iron5", (0, 1, 0)), el((0, 1.6, 0), (0.24, 0.27, 0.24), g), cy((0, 1.34, 0), (0, 1.42, 0), 0.2, "iron5"), cy((0, 1.82, 0), (0, 2.0, 0), 0.28, "iron5", r2=0.04), *[cp((x * 0.23, 1.4, z * 0.23), (x * 0.23, 1.84, z * 0.23), 0.022, "iron5") for x, z in ring[::3]])
hand = C_(cp((0, -0.05, 0), (0.02, 0.5, 0), 0.15, "handp"), el((0.02, 0.62, 0), (0.24, 0.2, 0.15), "handp"), *[cp((0.02 + q * 0.13, 0.72, 0), (0.02 + q * 0.2, 1.02 - abs(q) * 0.05, 0.1), 0.06, "handp") for q in (-1.4, -0.5, 0.5, 1.4)], cp((0.2, 0.56, 0), (0.4, 0.68, 0.14), 0.06, "handp"), cy((0, 0, 0), (0, 0.03, 0), 0.34, "soild"))
fire0 = C_(*[cp((math.cos(q * 2.09) * 0.34, 0, math.sin(q * 2.09) * 0.34), (math.cos(q * 2.09) * 0.14, 0.62, math.sin(q * 2.09) * 0.14), 0.04, "iron5") for q in range(3)], cy((0, 0.6, 0), (0, 0.8, 0), 0.24, "iron5", r2=0.4), el((0, 0.8, 0), (0.34, 0.08, 0.34), "ember5"), el((0.1, 0.86, 0.05), (0.16, 0.05, 0.14), "saltw"))
crumbs = C_(*[bx((x * r, 0.03, z * r), (0.09, 0.03, 0.05), "oakl", R=rot(yaw=q)) for q, ((x, z), r) in enumerate(zip(ring[::2], (0.3, 0.5, 0.2, 0.54, 0.4, 0.5)))])
H5 = {"hu_hole": (hole, 130, 90, 38), "hu_shut": (shut, 120, 80, 34), "hu_salt": (salt, 110, 110, 34), "hu_salt0": (spilt, 110, 70, 32), "hu_lamp0": (lamp5("glass5"), 80, 170, 26), "hu_lamp1": (lamp5("glowg"), 80, 170, 26), "hu_hand": (hand, 80, 110, 24), "hu_fire0": (fire0, 80, 100, 26), "hu_crumbs": (crumbs, 90, 60, 28)}
base.P.update(H5)

if __name__ == "__main__":
    a = sys.argv[1:]
    base.main([*H5] if a[:1] == ["all"] else a)
