"""Seventeenth book: the Court of Small Grievances. Fourteen people and things that are cross, a judge, a clerk, and somebody who has been waiting.
`python courtfolk.py [names]` renders, `python courtfolk.py preview out.png np:ct_judge:idle:0:1 ...` shows a few frames."""
import sys

import fivefolk  # noqa: F401  registers everything before it
import monsters as M
from folk import one, GREY, STRAW, RUST, INK, PLUM, TEAL  # noqa: F401

PALE, ICE, SEA, NIGHT = (90, (0.75, 0.99), 0.02), (225, (0.62, 0.98), 0.05), (200, (0.34, 0.8), 0.1), (275, (0.14, 0.44), 0.06)
FOLK = {
    "ct_clerk": one((160, (0.24, 0.56), 0.07), (85, (0.7, 0.98), 0.04), RUST, hat="scholar", fhair="bun", outfit="coat", back="inkpots", glow=160),
    "ct_judge": one((25, (0.3, 0.68), 0.17), (90, (0.76, 0.99), 0.02), GREY, hat="nightcap", fhair="long", outfit="robe", back="cape", glow=30),
    "ct_wait": one((240, (0.24, 0.56), 0.08), (60, (0.5, 0.9), 0.1), GREY, sex="m", hat="bowler", outfit="coat", glow=60),
    "ct_echo": one((215, (0.6, 0.96), 0.05), (300, (0.6, 0.95), 0.07), ICE, hat="veil", fhair="long", outfit="robe", glow=300),
    "ct_gamp": one((90, (0.72, 0.99), 0.02), (250, (0.2, 0.5), 0.06), STRAW, sex="m", hat="tophat", outfit="coat", back="pack", glow=250),
    "ct_weather": one((250, (0.36, 0.74), 0.05), (95, (0.7, 0.98), 0.15), ICE, hat="souwester", fhair="long", outfit="robe", back="cape", glow=95),
    "ct_queue": one((130, (0.36, 0.74), 0.08), (45, (0.5, 0.9), 0.12), INK, sex="m", hat="flatcap", outfit="coat", back="pack", glow=45),
    "ct_grindle": one((110, (0.22, 0.52), 0.07), (85, (0.6, 0.95), 0.15), GREY, sex="m", hat="brokerhat", outfit="coat", glow=85),
    "ct_clause": one((90, (0.7, 0.99), 0.03), (285, (0.16, 0.44), 0.04), PALE, hat="paperhat", fhair="bob", outfit="robe", back="paperwings", glow=280),
    "ct_mirror": one((220, (0.55, 0.99), 0.02), (75, (0.5, 0.94), 0.13), ICE, hat="circlet", fhair="long", outfit="gown", glow=220),
    "ct_fall": one((280, (0.2, 0.5), 0.02), (30, (0.42, 0.84), 0.18), INK, sex="m", hat="visor", outfit="coat", back="inkpots", glow=30),
    "ct_lawyer": one((290, (0.18, 0.46), 0.03), (320, (0.46, 0.9), 0.14), PLUM, hat="goggles", fhair="bob", outfit="coat", back="paperwings", glow=320),
    "ct_tally": one((345, (0.34, 0.72), 0.12), (90, (0.7, 0.98), 0.05), INK, hat="visor", fhair="bun", outfit="coat", back="pack", glow=340),
    "ct_sea": one(SEA, (190, (0.66, 0.99), 0.05), TEAL, hat="wonder", fhair="long", outfit="gown", back="longcape", glow=190),
    "ct_monday": one((260, (0.32, 0.66), 0.03), (60, (0.5, 0.9), 0.14), GREY, sex="m", hat="bowler", outfit="coat", back="ragged", glow=60),
    "ct_secret": one(NIGHT, (320, (0.5, 0.94), 0.14), NIGHT, hat="hood", outfit="robe", back="longcape", glow=320),
    "ct_winter": one((235, (0.6, 0.98), 0.05), (225, (0.78, 0.99), 0.02), PALE, hat="crownhelm", fhair="long", outfit="gown", back="furmantle", glow=230),
    "ct_door": one((45, (0.3, 0.68), 0.1), (85, (0.55, 0.95), 0.14), RUST, sex="m", hat="fullhelm", outfit="plate", glow=85),
}
M.NPCS.update(FOLK)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*FOLK])
