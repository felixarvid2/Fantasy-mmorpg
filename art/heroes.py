"""The 24 playable looks: eight classes, three forms each, two body types."""
import sys

import kit
from kit import _camera_basis

from chibi import *

W = dict  # shorthand
BARE = "bare" in sys.argv                  # a second set without headgear, for costumes (python heroes.py bare)
DIR = "bare" if BARE else "heroes"
LOOKS = {
    # ---- Vanguard line: sword and shield, cyan runes
    "vanguard1": W(style="slash", outfit="tunic", c1=(255, (0.27, 0.72), 0.13), c2=(250, (0.25, 0.55), 0.03), glow=205, hat="band", pads="small",
                   weapon="sword", off="buckler", strap="leather", bootcuff="metal", trim="white", fhair="tail"),
    "vanguard2": W(style="slash", outfit="plate", c1=(20, (0.27, 0.68), 0.16), c2=(255, (0.25, 0.55), 0.05), glow=205, hat="winghelm", pads="plate",
                   weapon="runesword", off="kite", tabard="c1", back="cape", boot="metal", glove="metal", trim="gold"),
    "vanguard3": W(style="slash", outfit="plate", c1=(262, (0.27, 0.7), 0.17), c2=(262, (0.2, 0.5), 0.08), glow=205, metal=85, mlight=(0.45, 0.99), hat="crownhelm",
                   pads="grand", weapon="starblade", off="tower", tabard="c1", back="longcape", boot="metal", glove="metal", trim="gold", core=True),
    # ---- Arcanist line: staves, violet void light
    "arcanist1": W(style="staff", outfit="robe", c1=(305, (0.25, 0.66), 0.14), c2=(300, (0.6, 0.95), 0.03), glow=320, hat="witch", sleeve="c1",
                   weapon="staff", bare=True, fhair="long"),
    "arcanist2": W(style="staff", outfit="robe", c1=(285, (0.2, 0.55), 0.13), c2=(330, (0.28, 0.68), 0.16), glow=320, metal=300, mlight=(0.2, 0.75), hat="hornhat",
                   sleeve="c1", pads="mantle", weapon="voidstaff", back="cape", cape="c2", bare=True, core=True),
    "arcanist3": W(style="staff", outfit="robe", c1=(290, (0.42, 0.97), 0.05), c2=(290, (0.16, 0.5), 0.13), glow=320, hat="halocrown", sleeve="c2", hem_w=0.22,
                   pads="mantle", weapon="singularity", off="orbs", back="longcape", cape="c2", bare=True, core=True),
    # ---- Strider line: bows, green photon light
    "strider1": W(style="bow", outfit="tunic", c1=(145, (0.27, 0.68), 0.12), c2=(75, (0.35, 0.72), 0.06), glow=150, hat="hood", weapon="bow", back="quiver",
                  trim="gold", strap="leather", bootcuff="leather"),
    "strider2": W(style="bow", outfit="coat", c1=(170, (0.25, 0.64), 0.1), c2=(60, (0.25, 0.5), 0.04), glow=150, hat="visor", weapon="railbow", back="railpack",
                  trim="gold", strap="leather", pads="small", fhair="tail", bootcuff="metal"),
    "strider3": W(style="bow", outfit="coat", c1=(150, (0.4, 0.95), 0.06), c2=(155, (0.22, 0.55), 0.09), glow=150, hat="featherhelm", weapon="starbow",
                  back="mechwings", trim="gold", pads="plate", skirt="c1", arm="c2", core=True, fhair="long", boot="metal"),
    # ---- Shade line: twin blades, crimson phase light
    "shade1": W(style="dual", outfit="tunic", c1=(10, (0.24, 0.6), 0.15), c2=(280, (0.2, 0.46), 0.03), glow=5, hat="bandana", mask="c1", weapon="daggers",
                arm="c2", top="c2", skirt="c2", strap="leather", trim=None, fhair="tail"),
    "shade2": W(style="dual", outfit="coat", c1=(285, (0.2, 0.5), 0.08), c2=(5, (0.3, 0.66), 0.17), glow=350, hat="phasehood", mask="c1", weapon="phase",
                back="cape", cape="c2", trim="c2", pads="small", metal=300, mlight=(0.2, 0.75)),
    "shade3": W(style="dual", outfit="coat", c1=(300, (0.14, 0.42), 0.06), c2=(10, (0.3, 0.68), 0.19), glow=20, hat="reaper", mask="metal", weapon="eclipse",
                back="ragged", cape="c2", trim="gold", pads="grand", metal=300, mlight=(0.25, 0.9), core=True),
    # ---- Acolyte line: holy light
    "acolyte1": W(style="staff", outfit="robe", c1=(240, (0.5, 0.98), 0.03), c2=(250, (0.32, 0.72), 0.12), glow=95, hat="veil", sleeve="c1", weapon="cross",
                  off="tome", bare=True, belt="c2", fhair="bob"),
    "acolyte2": W(style="staff", outfit="robe", c1=(75, (0.5, 0.99), 0.04), c2=(25, (0.32, 0.68), 0.15), glow=95, hat="mitre", sleeve="c1", pads="mantle",
                  weapon="sunstaff", off="relic", back="cape", cape="c2", bare=True, core=True),
    "acolyte3": W(style="staff", outfit="robe", c1=(90, (0.55, 0.995), 0.03), c2=(240, (0.35, 0.8), 0.12), glow=95, hat="halo", sleeve="c1", pads="plate",
                  weapon="archstaff", off="relic", back="wings", bare=True, core=True, hem_w=0.22),
    # ---- Tinker line: hammers and machines, amber reactors
    "tinker1": W(style="hammer", outfit="tunic", c1=(55, (0.32, 0.76), 0.15), c2=(245, (0.28, 0.6), 0.07), glow=65, hat="goggles", weapon="wrench", back="pack",
                 strap="leather", arm="white", trim=None, fhair="twin", top="c1", skirt="c1", leg="c1"),
    "tinker2": W(style="hammer", outfit="tunic", c1=(80, (0.36, 0.82), 0.15), c2=(40, (0.25, 0.55), 0.06), glow=55, hat="hardhat", weapon="hammer", off="gauntlet",
                 back="boiler", pads="small", bootcuff="metal", boot="metal", trim="c2", core=True, fhair="twin"),
    "tinker3": W(style="hammer", outfit="exo", c1=(35, (0.3, 0.74), 0.17), c2=(250, (0.2, 0.5), 0.04), glow=70, hat="mechhelm", weapon="titanhammer", off="gauntlet",
                 back="titan", pads="exo", boot="metal", glove="metal", arm="c2", top="c2", core=True, fhair="long"),
    # ---- Minstrel line: strings, pink and gold stage light
    "minstrel1": W(style="lute", outfit="tunic", c1=(350, (0.32, 0.78), 0.16), c2=(285, (0.25, 0.56), 0.08), glow=95, hat="plume", weapon="lute", back="cape", cape="c2",
                   trim="gold", strap="leather", bootcuff="gold", fhair="long"),
    "minstrel2": W(style="lute", outfit="coat", c1=(290, (0.2, 0.52), 0.1), c2=(350, (0.36, 0.8), 0.19), glow=350, hat="headset", weapon="resonator", back="cape", cape="c1",
                   trim="c2", pads="small", metal=290, mlight=(0.25, 0.9), boot="metal", fhair="twin"),
    "minstrel3": W(style="lute", outfit="coat", c1=(335, (0.45, 0.97), 0.07), c2=(265, (0.22, 0.58), 0.14), glow=85, hat="starcrown", weapon="starlyre", back="longcape", cape="c2",
                   trim="gold", pads="plate", metal=80, mlight=(0.45, 0.98), core=True, fhair="long", boot="metal"),
    # ---- Wildcaller line: bells, spirits and living green
    "caller1": W(style="staff", outfit="robe", c1=(60, (0.3, 0.72), 0.1), c2=(160, (0.3, 0.66), 0.1), glow=165, hat="foxhood", sleeve="c1", weapon="bellcrook", off="wisp",
                 bare=True, strap="leather", fhair="twin"),
    "caller2": W(style="staff", outfit="robe", c1=(165, (0.24, 0.6), 0.1), c2=(80, (0.38, 0.8), 0.12), glow=165, hat="antlers", sleeve="c2", pads="mantle", weapon="spiritbell",
                 off="wisp", back="ragged", cape="c1", bare=True, core=True, fhair="long"),
    "caller3": W(style="staff", outfit="robe", c1=(230, (0.24, 0.66), 0.12), c2=(175, (0.45, 0.93), 0.1), glow=175, hat="astralhorns", sleeve="c1", pads="mantle", weapon="astralcrook",
                 off="wisps", back="longcape", cape="c2", bare=True, core=True, hem_w=0.22, metal=80, mlight=(0.4, 0.96)),
}
ANIMS = {"idle": 4, "walk": 8, "attack": 6, "cast": 2, "hurt": 1, "sit": 1, "dead": 1}
CELL, FOOT = (124, 124), 34
HAIR = {"Chestnut": (50, (0.27, 0.7), 0.1), "Gold": (85, (0.42, 0.93), 0.13), "Raven": (280, (0.16, 0.5), 0.03), "Crimson": (22, (0.27, 0.68), 0.18),
        "Silver": (255, (0.42, 0.96), 0.02), "Azure": (245, (0.3, 0.78), 0.14), "Mint": (165, (0.36, 0.86), 0.12), "Violet": (310, (0.28, 0.74), 0.16)}
DYES = {"Class": None, "Scarlet": 22, "Amber": 70, "Moss": 135, "Teal": 195, "Cobalt": 258, "Violet": 305, "Rose": 350}


def frame_job(job):
    name, sex, anim, i, d, yaw = job
    L = LOOKS[name] if not BARE else {**LOOKS[name], "hat": None}
    pal = palette(L)
    m = build(L, sex, pose_for(L["style"], anim, i, ANIMS[anim]))
    return job, sprite(m, MATS, pal, CELL, FOOT, yaw=yaw, ss=3)


def meta_for(L, pal):
    ramps = {k: hexes(v) for k, v in pal.ramps.items()}
    hue, light, ch = L["c1"]
    return dict(ramps={"hair": ramps["hair"], "c1": ramps["c1"]},
                hair=[hexes(make(dict(hue=h, n=6, light=l, chroma=c, shift_dark=20))) for h, l, c in HAIR.values()],
                dye=[ramps["c1"] if h is None else hexes(make(dict(hue=h, n=7, light=light, chroma=max(ch, 0.12), shift_dark=25))) for h in DYES.values()])


def make(spec):
    return Palette.generated({"x": spec}).ramps["x"]


def heads(L, ys):
    """Where the head sits in every frame, and which of the 8 headgear views matches the way it is turned."""
    out = {}
    face = V(1, 0, 0)
    axes = [np.stack(_camera_basis(camera(CELL, FOOT, y))[1:4]) for y in ys]
    for a, n in ANIMS.items():
        for i in range(n):
            J = solve(pose_for(L["style"], a, i, n))
            for d in range(8):
                p = axes[d] @ J["head"]
                f = axes[d] @ (J["Rh"] @ face)
                out[f"{a}{d}{i}"] = [round(float(p[1]) * kit.PPU), -round(float(p[2]) * kit.PPU), int(np.argmax([(axes[q] @ face) @ f for q in range(8)]))]
    return out


def main(only=None):
    ys = yaws()
    names = [n for n in LOOKS if not only or n in only]
    jobs = [(n, s, a, i, d, ys[d]) for n in names for s in "mf" for a, c in ANIMS.items() for d in range(8) for i in range(c)]
    acc, need = {}, 8 * sum(ANIMS.values())
    with ProcessPoolExecutor(os.cpu_count()) as ex:
        for (n, s, a, i, d, _), im in ex.map(frame_job, jobs, chunksize=8):
            fr = acc.setdefault((n, s), {})
            fr[f"{a}{d}{i}"] = im
            if len(fr) == need:
                L = LOOKS[n]
                pal = palette(L)
                rects = pack_atlas(fr, pal, OUT / DIR / f"{n}_{s}.png", CELL[0] // 2, CELL[1] - FOOT)
                write_json(OUT / DIR / f"{n}_{s}.json", dict(anims=ANIMS, frames=rects, **({"head": heads(L, ys)} if BARE else {}), **meta_for(L, pal)))
                print("hero", n, s, flush=True)
                del acc[(n, s)]


if __name__ == "__main__":
    main([a for a in sys.argv[1:] if a != "bare"])
