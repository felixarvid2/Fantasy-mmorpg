"""Ordinary people. They live here; you are only passing through. Run without arguments to draw every face in the game again."""
import sys
import cast  # noqa: F401  registers everything before it
import depths  # noqa: F401
import gloam  # noqa: F401
import kites  # noqa: F401
import farm  # noqa: F401
import monsters as M


def one(c1, c2, hair, **k):
    return dict(dict(style="none", outfit="coat", c1=c1, c2=c2, glow=c2[0], trim="c2", skirt="c1", strap="leather", sex="f", bare=True, hair=hair), **k)


GREY, STRAW, RUST, INK, TEAL, PLUM = (265, (0.56, 0.95), 0.01), (85, (0.5, 0.94), 0.12), (38, (0.32, 0.78), 0.15), (285, (0.16, 0.52), 0.05), (195, (0.36, 0.84), 0.11), (335, (0.36, 0.84), 0.15)
FOLK = {
    "fk_weaver": one((25, (0.4, 0.82), 0.13), (90, (0.6, 0.97), 0.09), STRAW, hat="bandana", fhair="tail"),
    "fk_porter": one((235, (0.28, 0.64), 0.09), (60, (0.5, 0.9), 0.13), RUST, sex="m", hat="cap", outfit="tunic"),
    "fk_gardener": one((140, (0.32, 0.72), 0.12), (45, (0.5, 0.88), 0.12), PLUM, fhair="twin", outfit="tunic"),
    "fk_welder": one((70, (0.38, 0.78), 0.13), (215, (0.4, 0.86), 0.1), INK, hat="goggles", fhair="bob", outfit="tunic"),
    "fk_elder": one((300, (0.28, 0.6), 0.08), (270, (0.6, 0.96), 0.03), GREY, sex="m", outfit="robe"),
    "fk_dandy": one((350, (0.32, 0.74), 0.17), (90, (0.62, 0.98), 0.1), STRAW, sex="m", hat="plume"),
    "fk_nurse": one((230, (0.62, 0.99), 0.02), (15, (0.42, 0.84), 0.17), RUST, fhair="bob", outfit="robe"),
    "fk_star": one((275, (0.22, 0.58), 0.13), (200, (0.5, 0.95), 0.1), TEAL, fhair="long", outfit="robe"),
    "fk_sailor": one((220, (0.55, 0.97), 0.04), (250, (0.26, 0.62), 0.13), GREY, sex="m", hat="bandana", outfit="tunic"),
    "fk_student": one((200, (0.32, 0.7), 0.1), (240, (0.6, 0.98), 0.02), INK, sex="m"),
    "fk_baker": one((60, (0.6, 0.98), 0.05), (30, (0.46, 0.86), 0.13), STRAW, fhair="tail", hat="cap"),
    "fk_mystic": one((165, (0.3, 0.68), 0.09), (330, (0.5, 0.94), 0.14), PLUM, hat="veil", fhair="long", outfit="robe"),
}
M.NPCS.update(FOLK)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or list(M.NPCS))
