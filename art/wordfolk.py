"""Twenty-second book: Miss Inka Blott, who sells words by weight.
`python wordfolk.py [names]` renders, `python wordfolk.py preview out.png np:wd_blott:idle:0:1 ...` shows a few frames."""
import sys

import clubfolk  # noqa: F401  registers everything before it
import monsters as M
from folk import one, GREY, STRAW, RUST, INK, PLUM  # noqa: F401

FOLK = {
    "wd_blott": one((262, (0.3, 0.62), 0.16), (42, (0.72, 0.98), 0.1), INK, hat="beret", fhair="bun", outfit="robe", glow=205),
    "wd_winter": one((205, (0.42, 0.9), 0.12), (200, (0.7, 0.98), 0.12), GREY, hat="hood", fhair="long", outfit="coat", glow=195),
}
M.NPCS.update(FOLK)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*FOLK])
