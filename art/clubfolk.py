"""Twenty-first book: the Argument Club, and two brothers who have been polite for thirty years.
`python clubfolk.py [names]` renders, `python clubfolk.py preview out.png np:ar_quarrel:idle:0:1 ...` shows a few frames."""
import sys

import wildfolk  # noqa: F401  registers everything before it
import monsters as M
from folk import one, GREY, STRAW, RUST, INK, PLUM  # noqa: F401

FOLK = {
    "ar_quarrel": one((352, (0.36, 0.7), 0.14), (48, (0.7, 0.98), 0.14), GREY, hat="scholar", fhair="bun", outfit="robe", glow=352),
    "ar_tobias": one((130, (0.32, 0.62), 0.09), (45, (0.6, 0.95), 0.1), GREY, sex="m", hat="bowler", outfit="coat", glow=130),
    "ar_mathias": one((250, (0.34, 0.66), 0.09), (45, (0.6, 0.95), 0.1), GREY, sex="m", hat="bowler", outfit="coat", glow=250),
}
M.NPCS.update(FOLK)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*FOLK])
