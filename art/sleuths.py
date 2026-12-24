"""Everybody who is in the notebook of Inspector Moth: ten cases, and the ones who did it."""
import sys
import lastfolk  # noqa: F401  registers everything before it
import monsters as M
from folk import one, GREY, STRAW, RUST, INK, TEAL, PLUM
from masters import SNOW, FLAME, MOSS

CREAM = (80, (0.46, 0.95), 0.045)
NEW = {
    # ---- the firm
    "ca_moth": dict(style="none", outfit="coat", c1=(62, (0.34, 0.74), 0.065), c2=(48, (0.24, 0.58), 0.075), glow=85, hat="deerstalkerm", trim="c2", skirt="c1", sex="m", skinhue=88, hair=(82, (0.62, 0.99), 0.03), back="paperwings", eyes=40),
    "ca_moth2": dict(style="none", outfit="coat", c1=(265, (0.28, 0.7), 0.09), c2=(205, (0.5, 0.96), 0.09), glow=190, hat="mothcrown", trim="white", skirt="c1", sex="m", skinhue=235, hair=(230, (0.7, 1.0), 0.02), back="moonwings", eyes=190),
    # ---- the empty jar
    "ca_potts": one((350, (0.42, 0.86), 0.15), CREAM, RUST, outfit="gown", hat="bandana", fhair="bun"),
    "ca_basil": one((100, (0.36, 0.78), 0.12), (75, (0.5, 0.94), 0.14), STRAW, sex="m", hat="strawhat", outfit="tunic", back="pack"),
    "ca_gran": one((300, (0.4, 0.82), 0.08), (330, (0.6, 0.97), 0.06), SNOW, hat="nightcap", outfit="gown", fhair="bun"),
    # ---- the tree that walked out
    "ca_lind": one((148, (0.26, 0.64), 0.1), (60, (0.44, 0.84), 0.11), FLAME, hat="featherhelm", outfit="coat", fhair="tail", metal=140, mlight=(0.24, 0.72)),
    "ca_saw": one((25, (0.34, 0.76), 0.16), (250, (0.24, 0.6), 0.06), INK, sex="m", hat="hardhat", outfit="tunic", pads="small", metal=70, mlight=(0.4, 0.94)),
    # ---- the ferry that sank twice
    "ca_osk": one((90, (0.52, 0.96), 0.15), (225, (0.3, 0.68), 0.1), TEAL, hat="souwester", outfit="coat", fhair="twin"),
    "ca_pell": one((320, (0.26, 0.64), 0.11), (85, (0.56, 0.97), 0.13), INK, sex="m", hat="tophat", outfit="coat", back="scarf"),
    "ca_nils": one((205, (0.3, 0.7), 0.1), (40, (0.46, 0.86), 0.14), STRAW, sex="m", hat="goggles", outfit="exo", back="tank", metal=60, mlight=(0.32, 0.9)),
    # ---- who turned out the light
    "ca_agaric": one((335, (0.3, 0.72), 0.15), (90, (0.6, 0.98), 0.08), SNOW, hat="circlet", outfit="gown", back="longcape", cape="c1", fhair="bun", metal=80),
    "ca_umbra": one((20, (0.66, 1.0), 0.015), (15, (0.4, 0.84), 0.18), PLUM, hat="tallcook", outfit="coat", fhair="bob"),
    "ca_spore": one((260, (0.26, 0.62), 0.09), (165, (0.44, 0.9), 0.11), GREY, sex="m", hat="bowler", outfit="coat", back="scarf"),
    # ---- the statue took a step
    "ca_zahra": one((200, (0.38, 0.84), 0.12), (75, (0.54, 0.96), 0.13), INK, hat="moontiara", outfit="gown", fhair="long"),
    "ca_silas": one((85, (0.62, 0.99), 0.03), (25, (0.36, 0.78), 0.16), RUST, sex="m", hat="tophat", outfit="coat"),
    # ---- the guest in the ice
    "ca_isidor": dict(style="none", outfit="coat", c1=(250, (0.24, 0.62), 0.1), c2=(215, (0.62, 0.99), 0.05), glow=205, hat=None, trim="c2", skirt="c1", sex="m", skinhue=225, hair=(215, (0.66, 0.99), 0.03), back="longcape", cape="c1"),
    "ca_runa": one((15, (0.38, 0.8), 0.15), (240, (0.62, 0.98), 0.02), STRAW, hat="foxhood", outfit="coat", fhair="twin"),
    # ---- the bell with two voices
    "ca_klang1": one((40, (0.3, 0.72), 0.13), (70, (0.5, 0.96), 0.15), FLAME, hat="goggles", outfit="tunic", fhair="tail", pads="small", metal=60),
    "ca_klang2": one((215, (0.28, 0.68), 0.11), (55, (0.48, 0.92), 0.13), FLAME, hat="goggles", outfit="tunic", fhair="bob", pads="small", metal=230),
    # ---- somebody has moved the north star
    "ca_stella": one((280, (0.22, 0.6), 0.14), (95, (0.6, 0.99), 0.12), SNOW, hat="starcrown", outfit="robe", fhair="long", glow=95),
    "ca_clerk": one((190, (0.4, 0.84), 0.08), (270, (0.26, 0.62), 0.08), PLUM, sex="m", hat="headset", outfit="coat", back="scrolls", glow=190),
}
M.NPCS.update(NEW)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*NEW])
