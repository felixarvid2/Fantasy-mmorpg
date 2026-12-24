"""The people of the two new guilds and the six new countries, and whoever is in trouble there."""
import sys
import masters  # noqa: F401  registers everything before it
import monsters as M
from folk import one, GREY, STRAW, RUST, INK, TEAL, PLUM
from masters import ASH, SNOW, FLAME, MOSS

NEW = {
    # ---- the Long Range
    "gm_gunner": one((35, (0.3, 0.72), 0.12), (85, (0.5, 0.94), 0.13), GREY, hat="stetson", back="cape", fhair="tail", glow=85, extra=("holsters",)),
    "rm_irons": one((8, (0.3, 0.7), 0.18), (280, (0.18, 0.5), 0.04), INK, sex="m", hat="gaucho", back="scarf", glow=35, extra=("holsters",)),
    "rm_barrel": one((125, (0.26, 0.6), 0.07), (65, (0.4, 0.82), 0.08), SNOW, outfit="coat", hat="huntcap", back="rolled", fhair="long", glow=140),
    # ---- the Registry of Names
    "gm_summoner": one((280, (0.26, 0.66), 0.12), (85, (0.56, 0.98), 0.12), GREY, sex="m", outfit="robe", hat="scholar", off="bigbook", sleeve="c1", glow=280),
    "rm_pact": one((16, (0.26, 0.64), 0.15), (290, (0.3, 0.72), 0.12), SNOW, outfit="robe", hat="pactband", sleeve="c1", fhair="long", glow=45),
    "rm_page": one((255, (0.24, 0.6), 0.09), (330, (0.36, 0.8), 0.15), RUST, outfit="robe", hat="beret", off="inkbook", sleeve="white", fhair="bob", glow=300),
    # ---- Copperline
    "cp_marshal": one((45, (0.34, 0.76), 0.1), (200, (0.34, 0.76), 0.09), RUST, hat="ranchhat", outfit="coat", fhair="tail", glow=85, extra=("bandolier",)),
    "cp_barkeep": one((345, (0.3, 0.72), 0.14), (85, (0.64, 0.99), 0.05), GREY, sex="m", outfit="tunic", hat=None, trim="white"),
    "cp_engineer": one((230, (0.28, 0.66), 0.09), (20, (0.4, 0.84), 0.18), SNOW, sex="m", hat="cap", outfit="tunic", glow=60),
    # ---- the Comb
    "cb_apiarist": one((88, (0.62, 0.99), 0.05), (55, (0.4, 0.82), 0.13), STRAW, outfit="robe", hat="veil", fhair="tail", glow=80),
    "cb_retired": dict(style="none", outfit="tunic", c1=(80, (0.44, 0.94), 0.15), c2=(45, (0.18, 0.46), 0.06), glow=75, hat="halo", trim="c2", back="tinywings", sex="m", skinhue=75, hair=(45, (0.18, 0.5), 0.05)),
    # ---- the Mirror Flats
    "sl_salter": one((200, (0.4, 0.84), 0.07), (20, (0.5, 0.92), 0.13), INK, outfit="coat", hat="strawhat", fhair="tail", glow=200),
    "sl_under": dict(style="none", outfit="coat", c1=(225, (0.5, 0.98), 0.03), c2=(205, (0.46, 0.94), 0.07), glow=200, hat="strawhat", trim="c2", skirt="c1", sex="f", fhair="tail", skinhue=225, hair=(235, (0.5, 0.98), 0.02)),
    # ---- the Inkwood
    "ik_librarian": one((165, (0.24, 0.6), 0.08), (85, (0.6, 0.98), 0.07), GREY, outfit="robe", hat="circlet", off="tome", fhair="bob", glow=165),
    "ik_author": one((290, (0.2, 0.54), 0.05), (20, (0.44, 0.84), 0.16), STRAW, sex="m", outfit="robe", hat="nightcap", glow=20),
    # ---- Verdigris
    "vd_explorer": one((70, (0.44, 0.84), 0.08), (165, (0.3, 0.7), 0.1), FLAME, hat="strawhat", outfit="tunic", back="pack", fhair="twin", glow=160),
    "vd_understudy": one((170, (0.3, 0.74), 0.1), (85, (0.54, 0.98), 0.14), INK, sex="m", outfit="robe", hat="crownhelm", back="feathercape", cape="c1", glow=85),
    # ---- the Morrow
    "mo_wren": dict(style="none", outfit="coat", c1=(262, (0.24, 0.62), 0.11), c2=(240, (0.64, 1.0), 0.02), glow=195, hat="visor", trim="gold", pads="small", sex="f", fhair="bob", bare=True, hair=(22, (0.3, 0.74), 0.17)),
    "mo_tamsin": one((215, (0.54, 0.97), 0.06), (345, (0.5, 0.92), 0.12), RUST, outfit="gown", hat="nightcap", fhair="twin", glow=230),
    "mo_captain": one((262, (0.18, 0.54), 0.1), (85, (0.52, 0.96), 0.13), GREY, outfit="coat", hat=None, pads="grand", back="longcape", fhair="long", glow=85, tabard="c1"),
    # ---- and on the way
    "qg_black": one((285, (0.12, 0.4), 0.03), (285, (0.2, 0.5), 0.03), SNOW, sex="m", hat="gaucho", back="ragged", mask="c1", glow=20, extra=("holsters",)),
    "qg_nell": one((20, (0.42, 0.86), 0.15), (70, (0.5, 0.92), 0.1), STRAW, hat="ranchhat", fhair="twin", outfit="tunic"),
    "qg_scout": one((150, (0.24, 0.56), 0.07), (45, (0.4, 0.78), 0.12), INK, sex="m", hat="nightscope", outfit="coat", back="ragged", glow=150),
    "qs_notary": one((250, (0.2, 0.5), 0.05), (85, (0.62, 0.98), 0.05), GREY, sex="m", outfit="coat", hat="opera", glow=85),
    "qs_drakemum": one((178, (0.28, 0.7), 0.1), (30, (0.42, 0.86), 0.17), FLAME, outfit="robe", hat="drakehood", fhair="long", glow=60),
    "qs_general": one((28, (0.38, 0.82), 0.17), (250, (0.6, 0.98), 0.02), INK, sex="m", hat="paperhat", outfit="coat", pads="small", glow=85),
    "qs_guest": dict(style="none", outfit="robe", c1=(300, (0.18, 0.58), 0.14), c2=(85, (0.6, 1.0), 0.13), glow=88, hat="eidolon", trim="gold", sleeve="c1", sex="f", back="starcape", cape="c1", skinhue=300, hair=(300, (0.5, 0.95), 0.05)),
}
M.NPCS.update(NEW)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*NEW])
