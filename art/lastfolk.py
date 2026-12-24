"""The people of Lastlight, and those who were found on the days that nobody used."""
import sys
import pioneers  # noqa: F401  registers everything before it
import monsters as M
from folk import one, GREY, STRAW, RUST, INK, TEAL, PLUM
from masters import SNOW, FLAME, MOSS

NEW = {
    # ---- Lastlight
    "ll_keeper": one((245, (0.24, 0.6), 0.08), (75, (0.54, 0.97), 0.13), GREY, sex="m", hat="flatcap", outfit="coat", back="longcape", glow=75),
    "ll_curator": one((345, (0.26, 0.62), 0.13), (80, (0.58, 0.98), 0.1), SNOW, hat=None, fhair="bun", outfit="robe", off="bigbook", glow=80),
    "ll_astronomer": one((285, (0.18, 0.54), 0.13), (195, (0.54, 0.98), 0.1), INK, hat="nebulahat", fhair="long", outfit="robe", back="starcape", cape="c1", glow=195),
    "ll_prompter": one((285, (0.12, 0.38), 0.03), (15, (0.4, 0.84), 0.19), GREY, sex="m", hat="opera", outfit="coat", back="scrolls", glow=20),
    "ll_glazier": one((185, (0.32, 0.76), 0.1), (35, (0.36, 0.76), 0.12), RUST, sex="m", hat="goggles", outfit="tunic", back="shards", glow=185),
    "ll_bailiff": one((150, (0.22, 0.54), 0.07), (85, (0.52, 0.94), 0.12), INK, hat="gambler", fhair="tail", outfit="coat", back="scarf", mask=None, glow=150),
    "ll_nan": one((20, (0.44, 0.88), 0.12), (210, (0.56, 0.97), 0.06), SNOW, hat="strawhat", fhair="bun", outfit="gown", back="pack", glow=30),
    "ll_kestrel": dict(style="none", outfit="exo", c1=(40, (0.4, 0.84), 0.15), c2=(235, (0.5, 0.96), 0.03), glow=190, hat="visor", trim="gold", pads="small", sex="m", skinhue=230, back="satellite", metal=235, mlight=(0.34, 0.94)),
    # ---- the Leftover Days
    "lo_applegarth": one((135, (0.34, 0.76), 0.1), (15, (0.42, 0.86), 0.18), GREY, sex="m", hat="paperhat", outfit="coat", glow=15),
    "lo_magician": one((285, (0.16, 0.5), 0.12), (350, (0.42, 0.84), 0.19), INK, hat="wonder", fhair="bob", outfit="coat", back="cape", cape="c2", glow=330),
    # ---- the Nightglass Sea
    "ng_sanna": one((45, (0.36, 0.8), 0.14), (215, (0.36, 0.8), 0.1), STRAW, hat="goggles", fhair="twin", outfit="exo", back="tank", metal=55, mlight=(0.34, 0.92), glow=200),
    "ng_captain": dict(style="none", outfit="coat", c1=(225, (0.34, 0.84), 0.08), c2=(205, (0.56, 0.98), 0.06), glow=195, hat="ferry", trim="c2", skirt="c1", sex="m", skinhue=215, hair=(220, (0.5, 0.96), 0.04), back="ragged", cape="c1"),
    # ---- the Hush
    "hu_mime": one((270, (0.12, 0.36), 0.02), (270, (0.72, 1.0), 0.005), INK, sex="m", hat="beret", outfit="tunic", trim="white", glow=300),
    "hu_echo": dict(style="none", outfit="robe", c1=(300, (0.56, 0.97), 0.05), c2=(200, (0.54, 0.96), 0.08), glow=300, hat="veil", trim="c2", sleeve="c1", sex="f", fhair="long", skinhue=290, hair=(300, (0.6, 0.99), 0.03)),
    # ---- and in the stories
    "ov_dentist": one((200, (0.7, 1.0), 0.02), (185, (0.44, 0.88), 0.11), INK, sex="m", outfit="robe", hat="visor", mask="c2", glow=190),
    "ov_bride": one((90, (0.72, 1.0), 0.02), (350, (0.54, 0.94), 0.1), FLAME, outfit="gown", hat="veilband", fhair="long", glow=350),
    "ov_groom": one((262, (0.16, 0.48), 0.07), (90, (0.68, 1.0), 0.03), MOSS, sex="m", outfit="coat", hat=None, glow=90),
    "ov_judge": one((10, (0.26, 0.62), 0.17), (90, (0.68, 1.0), 0.03), SNOW, outfit="robe", hat="mitre", pads="mantle", fhair="long", glow=80),
    "ov_boy": one((210, (0.4, 0.84), 0.12), (60, (0.54, 0.96), 0.14), RUST, sex="m", outfit="tunic", hat="cap", glow=60),
    "ov_tomorrow": dict(style="none", outfit="gown", c1=(65, (0.56, 0.98), 0.12), c2=(20, (0.56, 0.96), 0.13), glow=75, hat="sunburst", trim="gold", sex="f", fhair="long", skinhue=60, hair=(75, (0.6, 0.99), 0.12), back="solarwings"),
}
M.NPCS.update(NEW)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*NEW])
