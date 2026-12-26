"""Fifteenth book: The Long Way Round. Two sisters, and a wall.
`python longfolk.py [names]` renders, `python longfolk.py preview out.png np:lw_hester:idle:0:1 ...` shows a few frames."""
import sys

import errfolk  # noqa: F401  registers everything before it
import monsters as M
from folk import one, GREY, STRAW, RUST, INK, PLUM  # noqa: F401

FOLK = {
    "lw_hester": one((10, (0.5, 0.92), 0.14), (190, (0.5, 0.92), 0.12), RUST, hat="goggles", fhair="bun", outfit="coat", back="pack", glow=30),
    "lw_const": one((250, (0.36, 0.76), 0.05), (85, (0.62, 0.98), 0.02), RUST, fhair="bun", outfit="robe", glow=230),
    "lw_uncle": one((130, (0.44, 0.84), 0.1), (40, (0.46, 0.88), 0.12), GREY, sex="m", hat="cap", outfit="robe", glow=60),
}
M.NPCS.update(FOLK)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*FOLK])
