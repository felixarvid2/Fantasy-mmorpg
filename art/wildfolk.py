"""Twentieth book: one naturalist, who mostly lies in the grass.
`python wildfolk.py [names]` renders, `python wildfolk.py preview out.png np:sf_quist:idle:0:1 ...` shows a few frames."""
import sys

import hallfolk  # noqa: F401  registers everything before it
import monsters as M
from folk import one, GREY, STRAW, RUST, INK, PLUM  # noqa: F401

FOLK = {
    "sf_quist": one((110, (0.3, 0.6), 0.1), (70, (0.6, 0.95), 0.1), RUST, hat="strawhat", fhair="tail", outfit="tunic", back="pack", glow=70),
}
M.NPCS.update(FOLK)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*FOLK])
