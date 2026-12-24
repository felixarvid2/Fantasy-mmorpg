"""Everybody who lives in the house with twelve windows, the one who lives under the bed, and the woman with the long pole outside."""
import sys
import sleuths  # noqa: F401  registers everything before it
import kin  # noqa: F401
import monsters as M
from monsters import *
from bestiary import *
from folk import one, GREY, STRAW, RUST, INK, TEAL, PLUM
from masters import SNOW, FLAME, MOSS

NEW = {
    "tw_wick": one((300, (0.24, 0.62), 0.1), (75, (0.52, 0.96), 0.14), SNOW, hat="bowler", outfit="coat", fhair="bun", back="scarf", glow=75),
    "tw_osvald": one((25, (0.36, 0.78), 0.13), (90, (0.6, 0.98), 0.06), SNOW, sex="m", outfit="coat"),
    "tw_edda": one((205, (0.4, 0.86), 0.12), (350, (0.52, 0.94), 0.13), SNOW, outfit="gown", fhair="bun", hat="souwester"),
    "tw_pim": one((225, (0.52, 0.95), 0.1), (85, (0.62, 0.99), 0.08), RUST, sex="m", outfit="gown", hat="nightcap"),
    "tw_tack": one((60, (0.34, 0.76), 0.12), (30, (0.3, 0.7), 0.13), INK, sex="m", outfit="tunic", back="scarf"),
    "tw_reed": one((165, (0.36, 0.8), 0.11), (325, (0.5, 0.93), 0.13), FLAME, outfit="coat", fhair="bob"),
    "tw_nan": one((330, (0.44, 0.88), 0.11), (230, (0.56, 0.96), 0.08), SNOW, outfit="gown", hat="nightcap", fhair="bun"),
    "tw_bobbin": one((15, (0.42, 0.86), 0.17), (180, (0.5, 0.94), 0.12), GREY, outfit="gown", hat="bandana", fhair="bun", back="pack"),
    "tw_hobson": dict(style="none", outfit="coat", c1=(265, (0.2, 0.5), 0.03), c2=(85, (0.62, 0.99), 0.03), glow=60, hat="mechhelm", trim="white", skirt="c1", sex="m", skinhue=72, hair=(70, (0.4, 0.8), 0.08), metal=75, mlight=(0.36, 0.94)),
    "tw_quire": one((245, (0.26, 0.62), 0.08), (55, (0.5, 0.92), 0.13), STRAW, sex="m", outfit="coat", back="scrolls", hat="goggles"),
    "tw_mira": one((310, (0.44, 0.9), 0.17), (95, (0.6, 0.99), 0.15), PLUM, outfit="gown", fhair="twin", hat="starcrown", glow=95),
    "tw_juno": one((145, (0.4, 0.86), 0.13), (55, (0.5, 0.94), 0.15), INK, outfit="tunic", hat="bandana", fhair="tail"),
    "tw_bert": one((40, (0.44, 0.88), 0.15), (215, (0.36, 0.78), 0.11), RUST, sex="m", outfit="tunic", hat="cap"),
    "tw_dorrit": one((195, (0.5, 0.94), 0.07), (90, (0.68, 1.0), 0.02), TEAL, outfit="gown", hat="mitre", fhair="bob"),
    "tw_otti": one((95, (0.56, 0.98), 0.15), (20, (0.42, 0.86), 0.19), FLAME, outfit="gown", fhair="twin"),
}
M.NPCS.update(NEW)


def under(s):
    """It is very big, it is very soft, and it has got its slippers on the wrong feet."""
    m = KModel()
    c, q, w, step = V(lunge(s), 0.52 + 0.03 * s.s - 0.2 * s.dead, 0), 1 + 0.05 * s.s - 0.3 * s.dead, 1 - 0.04 * s.s + 0.12 * s.dead, s.s if s.walk else 0
    m.ellipsoid(c + V(0, 0, 0), (0.44, 0.46 * q, 0.5 * w), "a")
    m.ellipsoid(c + V(-0.05, 0.3 * q, 0), (0.34, 0.26, 0.4), "a", k=0.12)
    g = np.random.default_rng(5)
    for i in range(34):                                          # fur, brushed the wrong way
        t, u = g.uniform(0, 6.283), g.uniform(-0.5, 0.95)
        r = math.sqrt(max(0.0, 1 - u * u))
        d = V(math.cos(t) * r, u, math.sin(t) * r)
        if d[0] > 0.72:
            continue
        p = c + V(d[0] * 0.42, d[1] * 0.44 * q + 0.08, d[2] * 0.48 * w)
        m.capsule(p, p + V(d[0] * 0.12, d[1] * 0.06 - 0.09, d[2] * 0.12), 0.07, 0.014, "a" if i % 3 else "b", k=0.03)
    for i, (y, z, r) in enumerate(((0.33, 0.0, 0.125), (0.24, 0.24, 0.09), (0.25, -0.25, 0.085), (0.46, 0.15, 0.06), (0.45, -0.17, 0.065))):   # five eyes, all of them worried
        e = c + V(0.3 - 0.35 * z * z, y * q, z)
        m.sphere(e, r, "white")
        m.sphere(e + V(r * 0.62, -0.01, 0.0), r * 0.58, "eye")
        m.sphere(e + V(r * 0.98, r * 0.3, r * 0.2), r * 0.2, "white")
        m.capsule(e + V(r * 0.3, r * 1.05, -r * 0.8), e + V(r * 0.3, r * (1.5 if z >= 0 else 0.8), r * 0.8), 0.02, None, "b")
    m.torus(c + V(0.42, 0.0, 0), 0.075, 0.024, "eye", axis=(1, 0.1, 0))   # a very small mouth
    for z in (-1, 1):
        a = c + V(0.05, 0.05, 0.44 * z * w)
        h = a + V(0.26 + 0.2 * max(s.atk, 0), -0.12 + 0.34 * max(s.atk, 0), -0.12 * z)
        m.capsule(a, h, 0.1, 0.085, "a", k=0.05)
        for f in (-1, 0, 1):
            m.sphere(h + V(0.06, 0.01, 0.05 * f), 0.035, "b")
        m.capsule(c + V(-0.05, 0.5 * q, 0.19 * z), c + V(-0.1, 0.72 * q, 0.27 * z), 0.06, 0.02, "c")
        f = V(0.08 + step * 0.12 * z, 0.09, 0.2 * z)
        m.capsule(V(0, 0.3, 0.2 * z), f, 0.1, None, "a", k=0.04)
        m.ellipsoid(f + V(0.08, -0.01, -0.03 * z), (0.17, 0.075, 0.1), "c")
        m.sphere(f + V(0.2, 0.05, -0.03 * z), 0.04, "white")
    return m


BEASTS = {"tw_under": sp(under, (290, (0.28, 0.72), 0.13), (320, (0.4, 0.86), 0.14), (25, (0.42, 0.84), 0.17), k=1.12)}
M.SPECIES.update(BEASTS)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*NEW, *BEASTS])
