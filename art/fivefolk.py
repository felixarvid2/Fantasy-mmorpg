"""Sixteenth book: five more errands. A night nurse, three sleepers, a painter, a lady who knits, a pianist and a clockmaker.
`python fivefolk.py [names]` renders, `python fivefolk.py preview out.png np:fm_nurse:idle:0:1 ...` shows a few frames."""
import sys

import longfolk  # noqa: F401  registers everything before it
import monsters as M
from folk import one, GREY, STRAW, RUST, INK, PLUM  # noqa: F401

FOLK = {
    "fm_nurse": one((255, (0.3, 0.7), 0.09), (90, (0.7, 0.99), 0.03), INK, fhair="bun", hat="cap", outfit="robe", glow=250),
    "fm_sleep1": one((85, (0.66, 0.98), 0.02), (230, (0.5, 0.9), 0.1), STRAW, sex="m", hat="cap", outfit="robe", glow=230),
    "fm_sleep2": one((350, (0.6, 0.95), 0.08), (85, (0.66, 0.98), 0.02), PLUM, fhair="long", outfit="robe", glow=350),
    "fm_sleep3": one((160, (0.6, 0.94), 0.07), (85, (0.66, 0.98), 0.02), GREY, sex="m", outfit="robe", glow=160),
    "fm_paint": one((85, (0.6, 0.97), 0.03), (28, (0.46, 0.88), 0.19), RUST, sex="m", hat="cap", outfit="coat", glow=30),
    "fm_knit": one((285, (0.36, 0.78), 0.14), (190, (0.5, 0.94), 0.12), GREY, fhair="bun", outfit="robe", back="pack", glow=190),
    "fm_piano": one((20, (0.16, 0.46), 0.02), (90, (0.7, 0.99), 0.02), INK, sex="m", fhair="long", outfit="coat", glow=70),
    "fm_tock": one((60, (0.36, 0.76), 0.08), (190, (0.44, 0.84), 0.09), GREY, hat="goggles", fhair="bun", outfit="coat", glow=80),
}
M.NPCS.update(FOLK)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*FOLK])
