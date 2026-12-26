"""Nineteenth book: the Palace of Nearly. An impresario, the people who are on, and the one who used to be.
`python hallfolk.py [names]` renders, `python hallfolk.py preview out.png np:mh_vane:idle:0:1 ...` shows a few frames."""
import sys

import gatefolk  # noqa: F401  registers everything before it
import monsters as M
from folk import one, GREY, STRAW, RUST, INK, PLUM  # noqa: F401

FOLK = {
    "mh_vane": one((345, (0.3, 0.62), 0.14), (45, (0.66, 0.98), 0.15), INK, sex="m", hat="tophat", outfit="coat", back="cape", glow=45),
    "mh_clay": one((55, (0.6, 0.95), 0.13), (300, (0.4, 0.72), 0.12), GREY, sex="m", hat="bowler", outfit="coat", glow=25),
    "mh_ploom": one((195, (0.4, 0.76), 0.08), (90, (0.76, 0.99), 0.02), RUST, hat="bandana", fhair="bun", outfit="robe", glow=195),
    "mh_strong": one((25, (0.4, 0.74), 0.16), (85, (0.6, 0.95), 0.14), STRAW, fhair="twin", outfit="tunic", glow=25),
    "mh_type": one((160, (0.36, 0.7), 0.08), (330, (0.6, 0.92), 0.1), PLUM, hat="scholar", fhair="long", outfit="robe", glow=160),
    "mh_sneeze": one((265, (0.4, 0.74), 0.12), (90, (0.76, 0.99), 0.03), STRAW, sex="m", outfit="coat", glow=265),
}
M.NPCS.update(FOLK)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*FOLK])
