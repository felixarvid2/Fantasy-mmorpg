"""The Night Bus: where it stops, and what stands in its way. Registers into props.P after digprops.py.
`python busprops.py sheet out.png [names]` writes a contact sheet."""
import sys

from digprops import *
from digprops import base, KModel, math, np, C_, bx, cy, cp, el, to, fl, FC, at, disc, rot, Material

base.RAMP.update(busr=(22, 7, (0.36, 0.8), 0.17), busy=(88, 6, (0.54, 0.95), 0.14), busw=(85, 6, (0.66, 0.98), 0.03), busg=(150, 6, (0.3, 0.66), 0.09), blueg=(230, 6, (0.5, 0.95), 0.09))
base.MATS.update({k: Material(k, gain=0.9, bias=0.08, spec=0.3) for k in ("busr", "busy", "busw", "busg")}); base.MATS.update(blueg=Material("blueg", gain=0.4, bias=0.55))


def sign(face, post="dstone", y=1.36): return [cp((0, 0, 0), (0, y, 0), 0.045, post), cy((0, 0, 0), (0, 0.08, 0), 0.17, post), lambda m: (disc(m, 0, y, 0.27, "busw", 0.02), disc(m, 0, y, 0.21, face, 0.05)), bx((0, y - 0.46, 0), (0.03, 0.13, 0.2), "busw", R=rot(yaw=-math.pi / 4), r=0.01), *[cp(fl(-0.13, y - 0.4 - 0.08 * q, 0.05), fl(0.13 - 0.06 * q, y - 0.4 - 0.08 * q, 0.05), 0.012, "crackc") for q in range(3)]]
def little(y): return [bx(fl(0, y + 0.02, 0.09), (0.02, 0.07, 0.13), "busw", R=rot(yaw=-math.pi / 4), r=0.02), *[lambda m, z=z: m.sphere(at(z, y - 0.07, 0.11), 0.035, "crackc") for z in (-0.08, 0.08)]]


stop = C_(*sign("busr"), *little(1.36), cy((0, 1.62, 0), (0, 1.68, 0), 0.05, "dstone"), el((0, 1.74, 0), (0.075, 0.075, 0.075), "busy"))
stop2 = C_(*sign("blueg"), *little(1.36), *[el((0.05 * (-1) ** q, 0.12 + 0.14 * q, 0.04), (0.08, 0.06, 0.08), "busg") for q in range(6)], el((0, 1.74, 0), (0.075, 0.075, 0.075), "blueg"))
shelter = C_(bx((0, 0.05, 0), (0.42, 0.05, 0.86), "dstone", r=0.02), bx((-0.36, 0.72, 0), (0.03, 0.66, 0.82), "blueg", r=0.02), *[cp((x, 0, z), (x, 1.42, z), 0.045, "busr") for x in (-0.36, 0.34) for z in (-0.8, 0.8)], bx((0, 1.48, 0), (0.5, 0.06, 0.94), "busr", r=0.03), bx((0, 1.55, 0), (0.44, 0.03, 0.88), "busy", r=0.02), bx((-0.12, 0.42, 0), (0.15, 0.035, 0.64), "wood", r=0.02), *[cp((-0.12, 0, z), (-0.12, 0.42, z), 0.03, "crackc") for z in (-0.5, 0.5)])
barrier = C_(*[cp((x, 0, z), (0, 0.72, z), 0.035, "wood") for x in (-0.2, 0.2) for z in (-0.72, 0.72)], bx((0, 0.62, 0), (0.035, 0.11, 0.92), "busw", r=0.02), *[bx((0.02, 0.62, -0.72 + 0.36 * q), (0.034, 0.112, 0.085), "busr", r=0.01, R=rot(roll=0.4)) for q in range(5)], el((0, 0.84, 0.72), (0.09, 0.1, 0.09), "busy"), el((0, 0.84, -0.72), (0.09, 0.1, 0.09), "busy"))
barrier2 = C_(*[cp((z, 0, x), (z, 0.72, 0), 0.035, "wood") for x in (-0.2, 0.2) for z in (-0.72, 0.72)], bx((0, 0.62, 0), (0.92, 0.11, 0.035), "busw", r=0.02), *[bx((-0.72 + 0.36 * q, 0.62, 0.02), (0.085, 0.112, 0.034), "busr", r=0.01) for q in range(5)], el((0.72, 0.84, 0), (0.09, 0.1, 0.09), "busy"), el((-0.72, 0.84, 0), (0.09, 0.1, 0.09), "busy"))
gate = C_(*[cy(fl(z, 0), fl(z, 1.0), 0.1, "dstone") for z in (-0.62, 0.62)], *[el(fl(z, 1.06), (0.12, 0.12, 0.12), "dstone") for z in (-0.62, 0.62)], *[cp(fl(-0.46 + 0.17 * q, 0.14, 0.1 + 0.05 * q), fl(-0.46 + 0.17 * q, 0.72 + 0.12 * math.sin(q * 0.63), 0.1 + 0.05 * q), 0.03, "busw") for q in range(6)], *[cp(fl(-0.5, y, 0.1), fl(0.42, y, 0.36), 0.026, "busw") for y in (0.3, 0.62)], *[el(fl(0.64 + 0.05 * (-1) ** q, 0.2 + 0.22 * q, 0.08), (0.1, 0.1, 0.1), "busg") for q in range(4)], *[el(fl(0.66, 0.3 + 0.24 * q, 0.17), (0.05, 0.05, 0.05), "busr") for q in range(3)])
case = C_(bx((0, 0.22, 0), (0.12, 0.2, 0.3), "wood", r=0.04), bx((0, 0.22, 0.18), (0.13, 0.21, 0.03), "busy", r=0.01), bx((0, 0.22, -0.18), (0.13, 0.21, 0.03), "busy", r=0.01), to((0, 0.45, 0), 0.08, 0.022, "crackc", (1, 0, 0)))
B3 = {"nb_stop": (stop, 60, 130, 24), "nb_stop2": (stop2, 60, 130, 24), "nb_shelter": (shelter, 130, 140, 44), "nb_bar": (barrier, 110, 100, 38), "nb_bar2": (barrier2, 110, 100, 38), "nb_gate": (gate, 100, 110, 38), "nb_case": (case, 60, 60, 22)}
base.P.update(B3)

if __name__ == "__main__":
    base.main(sys.argv[3:], None) if False else None
    import shutil
    base.main(sys.argv[3:]); shutil.move("preview.png", sys.argv[2])
