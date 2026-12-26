"""Eighteenth book: the Night Gate. The corporal, who has sat in that window for forty years.
`python gatefolk.py [names]` renders, `python gatefolk.py preview out.png np:gt_latch:idle:0:1 ...` shows a few frames."""
import sys

import courtfolk  # noqa: F401  registers everything before it
import monsters as M
from folk import one, GREY, STRAW, RUST, INK, PLUM  # noqa: F401

FOLK = {
    "gt_latch": one((255, (0.24, 0.6), 0.1), (85, (0.6, 0.97), 0.14), GREY, sex="m", hat="cap", outfit="coat", back="cape", glow=85),
}
M.NPCS.update(FOLK)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*FOLK])
