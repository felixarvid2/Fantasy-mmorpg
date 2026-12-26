"""Fourteenth book: eight small errands, and who is in them.
`python errfolk.py [names]` renders, `python errfolk.py preview out.png sp:shyone:idle:0:2 ...` shows a few frames."""
import sys

import busfolk  # noqa: F401  registers everything before it
import monsters as M
from bestiary import *
from folk import one, GREY, STRAW, RUST, INK, PLUM


def shyone(s):
    """It is three metres tall, and it is made of marble, and it does not know where to look."""
    m = KModel(); up = max(s.atk, 0); y = 0.72 - 0.3 * s.dead; R = rot(pitch=0.1 + 0.2 * s.atk, roll=0.9 * s.dead); P = frame(V(0.1 * up, y, 0), R)
    m.cyl(P(0, -0.66, 0), P(0, 0.0, 0), 0.4, "a", r2=0.27)
    for q in range(10): t = q * TAU / 10; m.capsule(P(0.38 * math.cos(t), -0.64, 0.38 * math.sin(t)), P(0.26 * math.cos(t), 0.0, 0.26 * math.sin(t)), 0.05, 0.03, "c", k=0.02)
    m.ellipsoid(P(0, 0.26, 0), (0.25, 0.36, 0.33), "a", R=R, k=0.06); m.capsule(P(0.02, 0.5, 0), P(0.06, 0.68, 0), 0.09, 0.08, "a"); H = P(0.1, 0.84 - 0.05 * (1 - up), 0); Q = frame(H, R)
    m.sphere(H, 0.21, "a"); m.ellipsoid(Q(-0.08, 0.06, 0), (0.2, 0.2, 0.22), "c", R=R, k=0.03); m.sphere(Q(-0.2, 0.12, 0), 0.09, "c")
    for z in (-1, 1):
        if up < 0.2: el = P(0.34, 0.4, 0.34 * z); ha = Q(0.21, 0.0, 0.08 * z)                                 # both hands over the face, and one finger open
        else: el = P(0.2, 0.62, 0.46 * z); ha = P(0.52, 0.95 * up + 0.3, 0.4 * z)
        m.capsule(P(0, 0.42, 0.3 * z), el, 0.085, 0.07, "a", k=0.02); m.capsule(el, ha, 0.07, 0.055, "a", k=0.02); m.ellipsoid(ha, (0.06, 0.1, 0.09), "a", R=R)
        if up >= 0.2: m.sphere(Q(0.18, 0.02, 0.08 * z), 0.04, "eye")
        m.ellipsoid(Q(0.17, -0.09, 0.12 * z), (0.05, 0.04, 0.05), "b")
        f = V(0.12 + 0.1 * s.s * z * s.walk, 0.06, 0.13 * z); m.ellipsoid(f, (0.15, 0.06, 0.09), "a")
    for q in range(4): m.sphere(P(-0.18 + 0.1 * q, -0.4 + 0.25 * q, 0.3 - 0.02 * q), 0.05, "glow")                   # moss
    m.hd, m.bk = (Q(0, 0.24, 0), R, 0.2), (P(-0.26, 0.3, 0), R, 0.28)
    return m


def anoise(s):
    """Nobody has seen it. This is what it would look like."""
    m = KModel(); y = 0.46 + 0.09 * abs(s.s) - 0.25 * s.dead; R = rot(pitch=0.2 * s.atk, roll=0.12 * s.s); P = frame(V(0.2 * s.atk, y, 0), R)
    m.sphere(P(0, 0, 0), 0.27, "a")
    for q in range(11):
        t = q * 2.4; h = -0.8 + 1.6 * q / 10; r = math.sqrt(max(0, 1 - h * h)); L = 0.36 + 0.09 * math.sin(TAU * s.t * 2 + q * 2); d = V(r * math.cos(t), h, r * math.sin(t)); m.capsule(P(*(d * 0.22)), P(*(d * L)), 0.085, 0.02, "b" if q % 2 else "c", k=0.03)
    for z in (-1, 1): m.sphere(P(0.23, 0.08, 0.1 * z), 0.075, "c"); m.sphere(P(0.29, 0.08, 0.1 * z), 0.036, "eye"); st = 0.12 * s.s * z * s.walk; m.capsule(P(0, -0.2, 0.1 * z), V(0.02 + st, 0.05, 0.12 * z), 0.03, 0.028, "eye"); m.ellipsoid((0.07 + st, 0.045, 0.12 * z), (0.09, 0.045, 0.06), "eye")
    m.ellipsoid(P(0.25, -0.09, 0), (0.05, 0.05 + 0.06 * max(s.atk, 0), 0.08), "eye"); m.torus(P(0, 0.02, 0), 0.5 + 0.05 * s.s, 0.014, "glow", axis=V(0.2, 1, 0.1))
    m.hd, m.bk = (P(0, 0.3, 0), R, 0.2), (P(-0.26, 0, 0), R, 0.24); return m


NEW = {
    "shyone": sp(shyone, (250, (0.5, 0.97), 0.02), (10, (0.62, 0.9), 0.1), (240, (0.42, 0.88), 0.03), glow=140, k=1.2),
    "anoise": sp(anoise, (320, (0.4, 0.82), 0.16), (55, (0.5, 0.92), 0.15), (85, (0.66, 0.98), 0.08), glow=50, k=0.95),
}
M.SPECIES.update(NEW)
FOLK = {
    "se_osric": one((235, (0.46, 0.86), 0.03), (25, (0.36, 0.78), 0.16), GREY, sex="m", outfit="coat", hat="plume", glow=60),
    "se_whisper": one((355, (0.44, 0.84), 0.12), (85, (0.6, 0.97), 0.06), RUST, hat="hood", fhair="bob", outfit="coat", glow=60),
    "se_plumb": one((205, (0.36, 0.74), 0.1), (60, (0.48, 0.9), 0.13), INK, hat="bandana", fhair="bun", outfit="tunic", back="pack", glow=60),
    "se_level": one((55, (0.44, 0.84), 0.1), (190, (0.44, 0.84), 0.09), STRAW, sex="m", hat="goggles", outfit="coat", glow=190),
    "se_nurse": one((225, (0.66, 0.98), 0.04), (15, (0.44, 0.84), 0.15), PLUM, sex="m", hat="cap", outfit="robe", glow=230),
    "se_gran": one((330, (0.4, 0.8), 0.09), (120, (0.5, 0.88), 0.09), GREY, fhair="bun", outfit="robe", glow=330),
}
M.NPCS.update(FOLK)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*NEW, *FOLK])
