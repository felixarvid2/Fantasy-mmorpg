"""The Cloakroom: whoever is there today. `python cloakfolk.py names...` or `python cloakfolk.py preview out.png np:gm_changer::0:1`."""
import sys

import ebb  # noqa: F401  registers everything before it
import monsters as M
from folk import one, GREY, INK, RUST
FOLK = {
    "gm_changer": one((25, (0.3, 0.72), 0.14), (180, (0.4, 0.84), 0.09), GREY, outfit="gown", hat="brokerhat", back="coatrack", fhair="bun", glow=85, extra=("redscarf",)),
    "rm_fur": one((50, (0.24, 0.6), 0.07), (40, (0.2, 0.52), 0.08), GREY, sex="m", outfit="coat", hat="bearhood", back="pelt", glow=70, extra=("redscarf",)),
    "rm_face": one((300, (0.18, 0.5), 0.05), (350, (0.44, 0.86), 0.14), INK, sex="m", outfit="coat", hat="halfmask", back="facecape", glow=340, extra=("redscarf",)),
    "cg_painter": one((45, (0.3, 0.66), 0.08), (30, (0.44, 0.82), 0.14), RUST, outfit="tunic", hat="foxhood", back="pelt", fhair="twin", glow=60),
}
M.NPCS.update(FOLK)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview": M.preview(sys.argv[2], sys.argv[3:])
    else: M.main(sys.argv[1:] or [*FOLK])
