"""Those who come into Tallow & Nobody, and the one who lives above it. `python shopfolk.py names...` or `python shopfolk.py preview out.png np:cs_hob::0:1`."""
import sys

import ebb  # noqa: F401  registers everything before it
import monsters as M
from folk import one, GREY, RUST, INK, STRAW, TEAL
FOLK = {
    "cs_hob": one((62, (0.36, 0.74), 0.1), (20, (0.36, 0.76), 0.15), GREY, sex="m", hat="goggles", outfit="robe", glow=62),
    "cs_selma": one((258, (0.42, 0.78), 0.03), (300, (0.5, 0.86), 0.06), GREY, fhair="bun", outfit="coat", glow=300),
    "cs_selma2": one((258, (0.42, 0.78), 0.03), (62, (0.62, 0.98), 0.15), GREY, fhair="bun", outfit="coat", glow=62),
    "cs_pym": one((195, (0.24, 0.54), 0.06), (75, (0.5, 0.88), 0.1), INK, sex="m", hat="cap", outfit="coat", glow=75),
    "cs_magpie": one((275, (0.12, 0.44), 0.06), (250, (0.76, 1.0), 0.02), INK, hat="featherhelm", fhair="tail", outfit="coat", back="long", glow=205),
    "cs_twins": one((350, (0.46, 0.88), 0.14), (60, (0.6, 0.96), 0.1), RUST, fhair="twin", outfit="gown", glow=350),
    "cs_twin2": one((165, (0.42, 0.84), 0.12), (60, (0.6, 0.96), 0.1), RUST, fhair="twin", outfit="gown", glow=165),
    "cs_duke": one((325, (0.24, 0.6), 0.16), (75, (0.54, 0.96), 0.14), STRAW, sex="m", hat="plume", outfit="robe", back="long", glow=75),
}
M.NPCS.update(FOLK)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview": M.preview(sys.argv[2], sys.argv[3:])
    else: M.main(sys.argv[1:] or [*FOLK])
