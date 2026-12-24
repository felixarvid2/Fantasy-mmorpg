"""The eight who come along. People with a name, a trade and an opinion, and unlike the townsfolk they fight:
their sheets hold a hero's blows and spells next to a townsman's talking and cheering. `python fellows.py [names]`"""
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import chibi
import irons
import monsters as M
import regalia
from chibi import *
from kit import *

_hat, _off, _extra = irons.hat, irons.off, irons.extra


def hat(m, J, L, h):
    H, Rh = J["head"], J["Rh"]
    at = lambda *v: H + Rh @ V(*v)
    if h == "bucket":                                      # it was a bucket. Then it had a slit cut in it, and now it is a helmet
        m.cyl(at(0, -0.1, 0), at(0, 0.24, 0), 0.268, "metal")
        m.cyl(at(0, 0.235, 0), at(0, 0.262, 0), 0.24, "metal")
        for y in (-0.1, 0.18):
            m.cyl(at(0, y - 0.016, 0), at(0, y + 0.016, 0), 0.28, "gold")
        m.box(at(0.255, 0.045, 0), (0.03, 0.03, 0.15), "visor", R=Rh, r=0.008)
        for z in (-0.075, 0.075):
            m.ellipsoid(at(0.282, 0.045, z), (0.012, 0.022, 0.026), "glow", R=Rh)
        for y in (-0.03, -0.07):
            for z in (-0.06, 0.0, 0.06):
                m.ellipsoid(at(0.268, y, z), (0.01, 0.01, 0.01), "visor", R=Rh)
        regalia.path(m, [at(0, 0.23, -0.24), at(-0.12, 0.36, -0.13), at(-0.16, 0.4, 0), at(-0.12, 0.36, 0.13), at(0, 0.23, 0.24)], [0.014] * 5, "metal")
        return True
    if h == "vending":                                     # a cabinet with a lit window, and a face in the window
        m.box(at(0, 0.09, 0), (0.2, 0.235, 0.25), "c1", R=Rh, r=0.04)
        m.box(at(0.195, 0.1, -0.03), (0.02, 0.15, 0.17), "visor", R=Rh, r=0.02)
        for z in (-0.1, 0.04):
            m.box(at(0.218, 0.125, z), (0.01, 0.045, 0.022), "glow", R=Rh, r=0.006)
        regalia.path(m, [at(0.222, 0.045, -0.09), at(0.224, 0.025, -0.03), at(0.222, 0.045, 0.03)], [0.01] * 3, "glow")
        m.box(at(0.2, 0.17, 0.2), (0.02, 0.025, 0.025), "gold", R=Rh, r=0.004)
        m.box(at(0.2, 0.09, 0.2), (0.02, 0.035, 0.012), "gold", R=Rh, r=0.004)
        m.box(at(0.2, -0.1, 0), (0.024, 0.026, 0.17), "metal", R=Rh, r=0.006)
        m.box(at(0, 0.335, 0), (0.17, 0.03, 0.22), "glow", R=Rh, r=0.012)
        m.capsule(at(-0.05, 0.36, 0.16), at(-0.09, 0.5, 0.18), 0.009, 0.007, "metal")
        m.ellipsoid(at(-0.09, 0.51, 0.18), (0.022,) * 3, "glow")
        return True
    if h == "earhat":                                      # fur, with two flaps, and one of them never stays down
        m.ellipsoid(at(-0.02, 0.13, 0), (0.262, 0.17, 0.262), "c2", R=Rh)
        for i in range(12):
            a = i / 12 * 2 * math.pi
            m.ellipsoid(at(0.235 * math.cos(a), 0.105, 0.245 * math.sin(a)), (0.058, 0.062, 0.062), "white")
        for z, d in ((-1, 0.0), (1, 0.13)):
            m.ellipsoid(at(-0.02, -0.05 + d, 0.258 * z), (0.09, 0.12, 0.035), "c2", R=Rh)
            m.ellipsoid(at(-0.02, -0.12 + d * 1.5, 0.272 * z), (0.06, 0.05, 0.035), "white", R=Rh)
        return True
    return _hat(m, J, L, h)


def off(m, J, L, o):
    if o == "door":                                        # off its hinges, and none the worse for it
        hl, fc = J["hnl"], unit(J["ld"] + V(0, 0.08, 0))
        c, F = hl + fc * 0.07 + V(0, 0.05, 0), regalia.basis(fc)
        m.box(c, (0.028, 0.35, 0.215), "wood", R=F, r=0.012)
        for z in (-0.14, -0.047, 0.047, 0.14):
            m.box(c + fc * 0.022 + F @ V(0, 0, z), (0.016, 0.335, 0.04), "leather" if abs(z) > 0.1 else "wood", R=F, r=0.006)
        for y in (-0.21, 0.21):
            m.box(c + fc * 0.042 + V(0, y, 0), (0.012, 0.03, 0.21), "metal", R=F, r=0.004)
        m.ellipsoid(c + fc * 0.07 + F @ V(0, -0.02, 0.15), (0.03, 0.03, 0.03), "gold")
        m.box(c + fc * 0.045 + F @ V(0, 0.09, 0), (0.012, 0.05, 0.035), "gold", R=F, r=0.004)
        return True
    if o == "handlamp":
        hl = J["hnl"]
        c = hl + V(0.02, -0.13, 0)
        m.capsule(hl, c + V(0, 0.08, 0), 0.008, 0.008, "metal")
        m.cyl(c + V(0, 0.055, 0), c + V(0, 0.085, 0), 0.05, "gold")
        m.ellipsoid(c, (0.052, 0.062, 0.052), "glow")
        m.cyl(c - V(0, 0.08, 0), c - V(0, 0.05, 0), 0.055, "gold")
        return True
    return _off(m, J, L, o)


irons.hat, irons.off = hat, off
W = dict
FELLOWS = {
    # Bo Thistlewood, who is standing behind something
    "fl_bo": W(style="slash", outfit="plate", c1=(225, (0.34, 0.8), 0.12), c2=(75, (0.42, 0.86), 0.12), glow=95, hat="bucket", pads="plate", weapon="sword", off="door", tabard="c1", boot="metal", glove="metal", trim="gold", sex="m", k=1.1),
    # Ottilie Cogg, bang
    "fl_tilly": W(style="hammer", outfit="tunic", c1=(28, (0.38, 0.86), 0.18), c2=(205, (0.3, 0.66), 0.08), glow=70, hat="goggles", weapon="wrench", off="gauntlet", back="boiler", extra=("toolbelt",), strap="leather", arm="white", trim=None,
                  top="c1", skirt="c1", leg="c2", fhair="twin", sex="f", hair=(345, (0.4, 0.86), 0.17), core=True),
    # Brother Amble, in no hurry
    "fl_amble": W(style="staff", outfit="robe", c1=(70, (0.46, 0.92), 0.08), c2=(140, (0.36, 0.76), 0.11), glow=95, hat=None, sleeve="c1", weapon="stick", off="handlamp", pads="mantle", back="bedroll", bare=True, trim="c2", strap="leather", sex="m",
                  hair=(250, (0.6, 0.97), 0.01)),
    # Vex Halloran, who was somewhere else at the time
    "fl_vex": W(style="dual", outfit="coat", c1=(305, (0.22, 0.6), 0.14), c2=(85, (0.5, 0.94), 0.13), glow=330, hat="plume", weapon="stilettos", back="cape", cape="c1", trim="gold", pads="small", arm="c1", glove="leather", bootcuff="gold",
                fhair="long", sex="f", hair=(15, (0.3, 0.76), 0.17)),
    # Ingrith Nine-Toes, and one owl
    "fl_ingrith": W(style="bow", outfit="coat", c1=(235, (0.42, 0.9), 0.07), c2=(45, (0.28, 0.62), 0.09), glow=200, hat="earhat", weapon="bow", back="quiver", trim="white", strap="leather", pads="mantle", bootcuff="white", skirt="c1", fhair="tail",
                    sex="f", hair=(80, (0.5, 0.96), 0.1)),
    # KD-6, formerly of the third deck
    "fl_kaydee": W(style="guns", outfit="exo", c1=(12, (0.38, 0.82), 0.18), c2=(210, (0.55, 0.96), 0.05), glow=190, hat="vending", weapon="dancers", pads="exo", core=True, boot="metal", glove="metal", arm="metal", top="c1", leg="metal", back="battery",
                   sex="m", k=1.05),
    # Morwen Latch, who does not like the dark
    "fl_morwen": W(style="tome", outfit="robe", c1=(285, (0.18, 0.54), 0.11), c2=(165, (0.5, 0.94), 0.12), glow=165, hat="witch", sleeve="c2", off="bigbook", back="ragged", cape="c1", extra=("bandolier",), bare=True, trim="c2", core=True, fhair="long", sex="f",
                   hair=(165, (0.55, 0.96), 0.06)),
    # Captain Solveig Starr, retired
    "fl_solveig": W(style="slash", outfit="plate", c1=(258, (0.24, 0.66), 0.14), c2=(60, (0.62, 0.99), 0.12), glow=80, hat="circlet", weapon="starblade", pads="grand", back="longcape", cape="c1", tabard="c2", boot="metal", glove="metal", metal=85,
                    mlight=(0.45, 0.99), trim="gold", fhair="long", sex="f", hair=(270, (0.6, 0.99), 0.01), core=True),
}
FA = {"idle": 4, "walk": 6, "attack": 6, "cast": 2, "talk": 4, "cheer": 2, "hurt": 1, "sit": 1, "dead": 1}


def frame(job):
    n, a, i, d, yaw = job
    L = FELLOWS[n]
    return job, sprite(build(L, L["sex"], pose_for(L["style"], a, i, FA[a])), chibi.MATS, M.pal_look(L), (124, 124), 34, yaw=yaw, ss=3)


def main(only=None):
    ys = yaws()
    names = [n for n in FELLOWS if not only or n in only]
    acc, need = {}, 8 * sum(FA.values())
    with ProcessPoolExecutor(os.cpu_count()) as ex:
        for (n, a, i, d, _), im in ex.map(frame, [(n, a, i, d, ys[d]) for n in names for a, c in FA.items() for d in range(8) for i in range(c)], chunksize=6):
            fr = acc.setdefault(n, {})
            fr[f"{a}{d}{i}"] = im
            if len(fr) == need:
                rects = pack_atlas(fr, M.pal_look(FELLOWS[n]), OUT / "npcs" / f"{n}.png", 62, 124 - 34)
                write_json(OUT / "npcs" / f"{n}.json", dict(anims=FA, frames=rects))
                print("fellow", n, flush=True)
                del acc[n]


def preview(out):
    from PIL import Image
    ys = yaws()
    im = Image.new("RGBA", (124 * 8, 124 * 3), (88, 116, 84, 255))
    for r, (a, i, d) in enumerate((("idle", 0, 1), ("attack", 3, 1), ("idle", 0, 3))):
        for q, n in enumerate(FELLOWS):
            im.alpha_composite(to_rgba(frame((n, a, i, d, ys[d]))[1], M.pal_look(FELLOWS[n])), (q * 124, r * 124))
    im.resize((im.width * 2, im.height * 2), Image.NEAREST).save(out)


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "preview":
        preview(sys.argv[2])
    else:
        main(sys.argv[1:])
