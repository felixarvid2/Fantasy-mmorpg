"""The people of the guilds: whoever opens the doors, whoever teaches the roads, and everybody one meets along them."""
import sys
import folk  # noqa: F401  registers everything before it
import monsters as M
from folk import one, GREY, STRAW, RUST, INK, TEAL, PLUM

ASH, SNOW, FLAME, MOSS = (60, (0.4, 0.82), 0.03), (240, (0.7, 1.0), 0.01), (35, (0.45, 0.92), 0.19), (140, (0.3, 0.72), 0.1)
MASTERS = {
    # the nine who keep the doors
    "gm_vanguard": one((225, (0.3, 0.72), 0.09), (85, (0.5, 0.92), 0.13), GREY, outfit="plate", hat="crownhelm", pads="grand", back="longcape", tabard="c1", fhair="tail", glow=205),
    "gm_arcanist": one((300, (0.24, 0.62), 0.14), (85, (0.55, 0.95), 0.12), SNOW, sex="m", outfit="robe", hat="witch", off="tome", sleeve="c1", glow=300),
    "gm_strider": one((145, (0.26, 0.62), 0.1), (75, (0.5, 0.9), 0.12), RUST, outfit="tunic", hat="featherhelm", back="quiver", fhair="tail", glow=140),
    "gm_shade": one((285, (0.16, 0.46), 0.05), (15, (0.42, 0.82), 0.17), INK, sex="m", hat="plume", mask="c1", back="cape", glow=20),
    "gm_acolyte": one((85, (0.62, 1.0), 0.06), (25, (0.42, 0.84), 0.15), SNOW, outfit="robe", hat="mitre", off="relic", fhair="long", glow=85),
    "gm_tinker": one((60, (0.42, 0.84), 0.14), (230, (0.3, 0.7), 0.08), FLAME, outfit="tunic", hat="hardhat", style="hammer", weapon="hammer", fhair="bob", glow=60),
    "gm_minstrel": one((345, (0.34, 0.8), 0.17), (90, (0.6, 0.98), 0.1), STRAW, sex="m", hat="plume", back="cape", glow=345),
    "gm_caller": one((160, (0.28, 0.68), 0.1), (60, (0.5, 0.9), 0.1), SNOW, outfit="robe", hat="antlers", fhair="long", pads="mantle", glow=160),
    "gm_novice": one((50, (0.46, 0.88), 0.09), (240, (0.4, 0.84), 0.12), RUST, hat="bandana", fhair="twin", glow=90),
    # those who teach the sixteen roads
    "rm_wall": one((240, (0.26, 0.64), 0.07), (200, (0.5, 0.94), 0.12), GREY, sex="m", outfit="plate", hat="fullhelm", pads="grand", tabard="c2", glow=200),
    "rm_storm": one((20, (0.24, 0.62), 0.14), (95, (0.62, 0.98), 0.14), STRAW, outfit="plate", hat="winghelm", pads="plate", back="ragged", fhair="long", glow=95),
    "rm_dark": one((300, (0.12, 0.42), 0.12), (320, (0.5, 0.94), 0.18), SNOW, outfit="robe", hat="veil", fhair="long", glow=310),
    "rm_elem": one((40, (0.4, 0.86), 0.18), (210, (0.5, 0.95), 0.12), FLAME, outfit="robe", hat="witch", fhair="twin", glow=50),
    "rm_long": one((200, (0.24, 0.6), 0.07), (25, (0.5, 0.92), 0.17), INK, sex="m", outfit="tunic", hat="visor", back="quiver", glow=20),
    "rm_sky": one((215, (0.5, 0.96), 0.08), (70, (0.4, 0.8), 0.1), RUST, sex="m", hat="featherhelm", back="cape", glow=215),
    "rm_blade": one((285, (0.1, 0.4), 0.04), (20, (0.44, 0.86), 0.19), SNOW, hat="reaper", back="ragged", fhair="long", glow=20),
    "rm_trick": one((330, (0.26, 0.68), 0.17), (85, (0.55, 0.98), 0.13), INK, hat="plume", fhair="bob", back="cape", glow=330),
    "rm_light": one((95, (0.66, 1.0), 0.05), (225, (0.46, 0.9), 0.1), STRAW, sex="m", outfit="robe", hat="halo", glow=95),
    "rm_fist": one((55, (0.46, 0.9), 0.16), (25, (0.4, 0.8), 0.17), GREY, sex="m", outfit="tunic", hat="band", glow=80),
    "rm_machine": one((70, (0.36, 0.78), 0.12), (215, (0.4, 0.84), 0.09), RUST, sex="m", outfit="exo", hat="mechhelm", pads="exo", glow=65),
    "rm_flask": one((150, (0.4, 0.86), 0.15), (330, (0.5, 0.94), 0.15), SNOW, outfit="robe", hat="goggles", off="relic", fhair="twin", glow=150),
    "rm_song": one((265, (0.28, 0.7), 0.13), (185, (0.5, 0.96), 0.12), GREY, sex="m", hat="headset", glow=185),
    "rm_dance": one((10, (0.46, 0.9), 0.16), (90, (0.62, 1.0), 0.11), INK, outfit="robe", hat="circlet", fhair="tail", glow=10),
    "rm_pack": one((75, (0.34, 0.74), 0.09), (145, (0.4, 0.8), 0.11), RUST, sex="m", outfit="tunic", hat="foxhood", glow=145),
    "rm_lantern": one((275, (0.2, 0.52), 0.05), (175, (0.6, 0.98), 0.1), GREY, outfit="robe", hat="hood", fhair="long", glow=175),
    # and whoever is in trouble on the way
    "qc_goose": one((130, (0.42, 0.82), 0.12), (50, (0.42, 0.8), 0.1), STRAW, sex="m", outfit="tunic", hat="cap"),
    "qc_rune": one((215, (0.3, 0.7), 0.1), (190, (0.55, 0.98), 0.13), FLAME, outfit="tunic", hat="goggles", fhair="tail", glow=195),
    "qc_moll": one((150, (0.26, 0.6), 0.07), (30, (0.42, 0.82), 0.15), INK, outfit="plate", fhair="bob", pads="plate"),
    "qc_plumb": one((85, (0.46, 0.86), 0.1), (20, (0.4, 0.8), 0.17), GREY, sex="m", hat="hardhat"),
    "qc_ilse": one((235, (0.36, 0.82), 0.14), (100, (0.62, 1.0), 0.15), STRAW, hat="cap", fhair="twin", glow=100),
    "qc_ibidem": one((20, (0.3, 0.68), 0.1), (80, (0.62, 0.97), 0.06), GREY, outfit="robe", fhair="bob", off="tome"),
    "qc_crease": one((190, (0.34, 0.76), 0.09), (300, (0.5, 0.92), 0.12), SNOW, sex="m", hat="goggles"),
    "qc_pledge": one((290, (0.16, 0.5), 0.08), (85, (0.58, 1.0), 0.14), SNOW, sex="m", hat="crownhelm", back="longcape", glow=90),
    "qc_rain": one((230, (0.4, 0.84), 0.1), (200, (0.6, 0.98), 0.1), TEAL, outfit="robe", hat="hood", fhair="long", glow=220),
    "qc_snow": one((220, (0.72, 1.0), 0.03), (230, (0.5, 0.92), 0.11), SNOW, sex="m", hat="bandana", glow=210),
    "qc_storm": one((280, (0.3, 0.72), 0.13), (95, (0.62, 1.0), 0.16), INK, sex="m", hat="winghelm", pads="grand", glow=95),
    "qc_twill": one((120, (0.42, 0.84), 0.13), (60, (0.5, 0.88), 0.1), PLUM, outfit="tunic", hat="hood", fhair="twin"),
    "qc_brake": one((250, (0.3, 0.68), 0.09), (45, (0.48, 0.9), 0.16), RUST, sex="m", hat="cap", outfit="tunic"),
    "qc_wick": one((275, (0.22, 0.6), 0.12), (90, (0.6, 0.98), 0.13), STRAW, outfit="robe", hat="circlet", fhair="tail", glow=90),
    "qc_samira": one((60, (0.52, 0.92), 0.12), (190, (0.4, 0.82), 0.11), INK, outfit="robe", hat="bandana", pads="mantle", fhair="long"),
    "qc_swift": one((225, (0.56, 0.98), 0.06), (15, (0.42, 0.86), 0.18), STRAW, sex="m", hat="goggles", back="cape"),
    "qc_harrow": one((75, (0.44, 0.84), 0.11), (40, (0.36, 0.76), 0.13), STRAW, sex="m", hat="witch", mask="c1", glow=50),
    "qc_dogs": one((65, (0.38, 0.74), 0.08), (20, (0.36, 0.76), 0.14), GREY, sex="m", hat="cap"),
    "qc_boiler": dict(style="none", outfit="exo", c1=(40, (0.36, 0.82), 0.15), c2=(60, (0.3, 0.6), 0.08), glow=50, hat="mechhelm", pads="exo", core=True, boot="metal", glove="metal", arm="metal", top="metal", leg="metal", sex="m"),
    "qc_clerk": one((210, (0.32, 0.72), 0.05), (330, (0.4, 0.82), 0.12), INK, hat="visor", fhair="bob", glow=150),
    "qc_moon": one((265, (0.66, 1.0), 0.05), (235, (0.5, 0.96), 0.1), SNOW, outfit="robe", hat="halo", fhair="long", glow=235),
    "qc_king": one((300, (0.24, 0.6), 0.1), (300, (0.6, 0.98), 0.08), SNOW, sex="m", outfit="robe", hat="crownhelm", back="longcape", glow=310),
    "qc_ferry": one((190, (0.22, 0.54), 0.05), (85, (0.5, 0.94), 0.12), GREY, sex="m", hat="hood", back="ragged", glow=85),
    "qc_lost": one((200, (0.56, 0.96), 0.05), (190, (0.7, 1.0), 0.05), (200, (0.7, 1.0), 0.03), hat=None, fhair="twin", glow=190),
    "qc_first": one((95, (0.5, 0.9), 0.1), (215, (0.4, 0.86), 0.11), FLAME, sex="f", fhair="bob", hat=None),
    "qc_hat": one((290, (0.34, 0.8), 0.16), (60, (0.6, 1.0), 0.16), SNOW, sex="m", outfit="robe", hat="witch", mask="c1", back="ragged", glow=95),
}
M.NPCS.update(MASTERS)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*MASTERS])
