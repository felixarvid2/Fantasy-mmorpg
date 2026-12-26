"""The 104 playable looks, two body types each: the Wakeling and its four evolutions, and eleven classes with one first form and two roads of four evolutions.

`vanguard4` is the fourth form on the first road, `vanguard4b` the fourth form on the second.
"""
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
LOOKS.update({
    # ---- Wakeling: everybody starts here, and some stay
    "novice1": W(style="slash", outfit="tunic", c1=(230, (0.4, 0.88), 0.06), c2=(60, (0.35, 0.75), 0.07), glow=190, hat="cowlick", weapon="stick", off="potlid", back="bedroll",
                 strap="leather", trim="white", fhair="bob"),
    "novice2": W(style="slash", outfit="tunic", c1=(150, (0.32, 0.76), 0.09), c2=(55, (0.32, 0.7), 0.08), glow=85, hat="flatcap", weapon="broom", off="potlid", back="pack", extra=("toolbelt",),
                 strap="leather", bootcuff="leather", trim="c2", fhair="tail"),
    "novice3": W(style="slash", outfit="coat", c1=(195, (0.3, 0.74), 0.1), c2=(40, (0.36, 0.78), 0.13), glow=85, hat="saucepan", weapon="ladle", off="potlid", back="everything", extra=("toolbelt",),
                 pads="small", strap="leather", bootcuff="metal", arm="c2", trim="c2", fhair="twin"),
    "novice4": W(style="slash", outfit="tunic", c1=(25, (0.34, 0.76), 0.18), c2=(255, (0.3, 0.68), 0.13), glow=85, hat="herocap", weapon="herosword", off="goldlid", back="herocape", cape="c1",
                 pads="small", arm="c2", top="c2", skirt="c2", boot="c1", glove="c1", trim="gold", core=True, fhair="long"),
    "novice5": W(style="slash", outfit="coat", c1=(90, (0.52, 0.99), 0.05), c2=(235, (0.36, 0.8), 0.12), glow=85, hat="wonder", weapon="wonderstick", off="goldlid", back="tinywings", extra=("stars",),
                 pads="plate", arm="c2", trim="gold", metal=85, mlight=(0.45, 0.99), core=True, boot="c2", fhair="long"),
    # ---- Vanguard: the wall
    "vanguard4": W(style="slash", outfit="plate", c1=(240, (0.24, 0.66), 0.17), c2=(262, (0.2, 0.5), 0.08), glow=195, metal=250, mlight=(0.42, 0.99), hat="castlehelm", pads="wall", weapon="starblade", off="gate",
                   tabard="c1", back="banners", boot="metal", glove="metal", trim="gold", core=True),
    "vanguard5": W(style="slash", outfit="plate", c1=(228, (0.3, 0.82), 0.15), c2=(255, (0.24, 0.58), 0.09), glow=195, metal=88, mlight=(0.5, 0.995), hat="worldhelm", pads="wall", weapon="sunblade",
                   off="worldshield", tabard="c1", back="hexwall", boot="metal", glove="metal", trim="gold", core=True),
    # ---- Vanguard: the storm
    "vanguard2b": W(style="hammer", outfit="coat", c1=(28, (0.3, 0.72), 0.17), c2=(262, (0.22, 0.52), 0.05), glow=60, hat="cometband", pads="small", weapon="greatsword", back="scarf", trim="gold",
                    boot="metal", glove="metal", arm="c2", strap="leather", fhair="tail"),
    "vanguard3b": W(style="hammer", outfit="plate", c1=(268, (0.22, 0.6), 0.15), c2=(90, (0.4, 0.88), 0.14), glow=98, hat="stormhelm", pads="spike", weapon="boltsword", back="ragged", trim="c2",
                    boot="metal", glove="metal", core=True, fhair="long"),
    "vanguard4b": W(style="hammer", outfit="plate", c1=(18, (0.25, 0.66), 0.19), c2=(280, (0.16, 0.42), 0.03), glow=40, metal=285, mlight=(0.2, 0.78), hat="warhorns", pads="spike", weapon="slab",
                    back="ragged", tabard="c1", trim="gold", boot="metal", glove="metal", core=True),
    "vanguard5b": W(style="hammer", outfit="plate", c1=(300, (0.14, 0.44), 0.03), c2=(25, (0.3, 0.68), 0.19), glow=52, metal=290, mlight=(0.16, 0.7), hat="brokencrown", pads="spike", weapon="worldsplitter",
                    back="shards", tabard="c2", trim="c2", boot="metal", glove="metal", core=True, fhair="long"),
    # ---- Arcanist: the dark between
    "arcanist4": W(style="staff", outfit="robe", c1=(278, (0.18, 0.54), 0.15), c2=(345, (0.36, 0.8), 0.17), glow=330, hat="nebulahat", sleeve="c1", hem_w=0.22, pads="mantle", weapon="nebulastaff", off="orbs",
                   back="starcape", cape="c1", bare=True, core=True, fhair="long"),
    "arcanist5": W(style="staff", outfit="robe", c1=(292, (0.12, 0.4), 0.07), c2=(300, (0.55, 0.98), 0.05), glow=315, hat="voidcrown", sleeve="c2", hem_w=0.23, pads="mantle", weapon="blackstar", off="orbs",
                   back="riftwings", bare=True, core=True, metal=300, mlight=(0.2, 0.8), fhair="long"),
    # ---- Arcanist: the elements
    "arcanist2b": W(style="staff", outfit="robe", c1=(32, (0.3, 0.72), 0.18), c2=(60, (0.4, 0.86), 0.14), glow=55, hat="emberhood", sleeve="c1", weapon="emberstaff", bare=True, core=True, belt="c2", fhair="twin"),
    "arcanist3b": W(style="staff", outfit="robe", c1=(222, (0.26, 0.68), 0.12), c2=(95, (0.45, 0.92), 0.13), glow=98, hat="stormhat", sleeve="c1", pads="mantle", mantle="c1", weapon="tempeststaff", back="cape",
                    bare=True, core=True, fhair="long"),
    "arcanist4b": W(style="staff", outfit="robe", c1=(250, (0.5, 0.98), 0.04), c2=(340, (0.42, 0.86), 0.17), glow=200, hat="prismcrown", sleeve="c1", hem_w=0.22, pads="mantle", weapon="prismstaff", off="prisms",
                    back="longcape", cape="c2", bare=True, core=True, fhair="long"),
    "arcanist5b": W(style="staff", outfit="robe", c1=(200, (0.22, 0.62), 0.12), c2=(75, (0.44, 0.92), 0.15), glow=205, hat="elderhat", sleeve="c1", hem_w=0.23, pads="mantle", weapon="elderstaff", off="prisms",
                    back="elementwheel", bare=True, core=True, fhair="long"),
    # ---- Strider: the long shot
    "strider4": W(style="bow", outfit="coat", c1=(180, (0.45, 0.96), 0.06), c2=(250, (0.24, 0.58), 0.08), glow=170, hat="scope", weapon="orbitbow", back="satellite", trim="c2", pads="plate", skirt="c1", arm="c2",
                  core=True, fhair="tail", boot="metal"),
    "strider5": W(style="bow", outfit="coat", c1=(160, (0.24, 0.62), 0.12), c2=(90, (0.48, 0.96), 0.08), glow=155, metal=88, mlight=(0.45, 0.98), hat="eyehelm", weapon="horizonbow", back="solarwings", trim="gold",
                  pads="plate", arm="c2", core=True, fhair="long", boot="metal", glove="metal"),
    # ---- Strider: the sky hunt
    "strider2b": W(style="bow", outfit="tunic", c1=(245, (0.3, 0.7), 0.1), c2=(55, (0.32, 0.72), 0.09), glow=85, hat="falconcap", weapon="bow", back="quiver", extra=("falcon",), trim="c2", strap="leather",
                   bootcuff="leather", glove="leather", fhair="tail"),
    "strider3b": W(style="bow", outfit="coat", c1=(215, (0.36, 0.84), 0.1), c2=(250, (0.24, 0.56), 0.1), glow=190, hat="galehood", weapon="galebow", back="feathercape", cape="c1", extra=("falcon",), trim="white",
                   strap="leather", pads="small", arm="c2", core=True, bootcuff="metal"),
    "strider4b": W(style="bow", outfit="coat", c1=(270, (0.2, 0.56), 0.13), c2=(88, (0.42, 0.92), 0.15), glow=95, hat="beakhelm", weapon="talonbow", back="featherwings", extra=("falcon",), trim="c2", pads="talon",
                   core=True, boot="metal", fhair="long"),
    "strider5b": W(style="bow", outfit="coat", c1=(230, (0.4, 0.92), 0.12), c2=(260, (0.24, 0.6), 0.13), glow=85, metal=88, mlight=(0.5, 0.99), hat="skycrown", weapon="skybow", back="grandwings", extra=("falcon",),
                   trim="gold", pads="talon", core=True, boot="metal", glove="metal", fhair="long"),
    # ---- Shade: the blade
    "shade4": W(style="dual", outfit="coat", c1=(285, (0.12, 0.38), 0.05), c2=(355, (0.28, 0.62), 0.17), glow=10, hat="moonhood", mask="c2", weapon="harvest", back="ragged", cape="c1", trim="c2", pads="grand",
                metal=300, mlight=(0.18, 0.72), core=True),
    "shade5": W(style="dual", outfit="coat", c1=(275, (0.1, 0.36), 0.07), c2=(85, (0.4, 0.9), 0.12), glow=280, hat="midnight", mask="metal", weapon="clockhands", back="riftwings", trim="gold", pads="grand", tabard="c1",
                metal=285, mlight=(0.22, 0.86), core=True, boot="metal"),
    # ---- Shade: the trick
    "shade2b": W(style="dual", outfit="coat", c1=(320, (0.24, 0.58), 0.1), c2=(85, (0.4, 0.86), 0.14), glow=145, hat="gambler", weapon="daggers", trim="c2", strap="leather", arm="white", extra=("cards",), fhair="long",
                 bootcuff="gold"),
    "shade3b": W(style="dual", outfit="coat", c1=(185, (0.22, 0.58), 0.1), c2=(350, (0.38, 0.82), 0.18), glow=350, hat="opera", weapon="stilettos", back="cape", cape="c2", trim="c2", arm="c2", extra=("cards",),
                 fhair="tail", bootcuff="gold"),
    "shade4b": W(style="dual", outfit="coat", c1=(280, (0.14, 0.42), 0.04), c2=(250, (0.55, 0.98), 0.02), glow=205, hat="phantom", weapon="stilettos", back="longcape", cape="c1", trim="c2", pads="small", core=True,
                 extra=("cards",), glove="white", fhair="long", bootcuff="metal"),
    "shade5b": W(style="dual", outfit="coat", c1=(265, (0.4, 0.84), 0.03), c2=(300, (0.2, 0.52), 0.1), glow=300, hat="noface", weapon="mirrors", back="ragged", cape="c1", trim="c2", extra=("masks",), core=True,
                 metal=290, mlight=(0.4, 0.98), boot="metal"),
    # ---- Acolyte: the light
    "acolyte4": W(style="staff", outfit="robe", c1=(70, (0.52, 0.99), 0.06), c2=(35, (0.36, 0.76), 0.17), glow=80, hat="sunmitre", sleeve="c1", pads="plate", metal=85, mlight=(0.5, 0.99), weapon="dawnstaff", off="relic",
                  back="grandwings", bare=True, core=True, hem_w=0.22, fhair="long"),
    "acolyte5": W(style="staff", outfit="robe", c1=(95, (0.6, 0.998), 0.02), c2=(85, (0.46, 0.94), 0.13), glow=92, hat="trihalo", sleeve="c1", pads="plate", metal=85, mlight=(0.5, 0.99), weapon="halostaff", off="relic",
                  back="sixwings", bare=True, core=True, hem_w=0.24, fhair="long"),
    # ---- Acolyte: the fist
    "acolyte2b": W(style="dual", outfit="tunic", c1=(55, (0.36, 0.84), 0.17), c2=(35, (0.28, 0.64), 0.13), glow=85, hat="band", weapon="sunfists", extra=("beads",), arm="skin", trim="c2", belt="c2", fhair="tail",
                   bootcuff="gold"),
    "acolyte3b": W(style="dual", outfit="coat", c1=(20, (0.28, 0.68), 0.17), c2=(75, (0.44, 0.92), 0.12), glow=85, hat="strawhat", weapon="starfists", extra=("beads",), arm="skin", trim="gold", belt="c2", back="scarf",
                   fhair="long", bootcuff="gold"),
    "acolyte4b": W(style="dual", outfit="coat", c1=(85, (0.55, 0.99), 0.03), c2=(22, (0.32, 0.72), 0.19), glow=65, hat="sunburst", weapon="cometfists", extra=("beads",), back="twinscarf", trim="c2", belt="c2", pads="small",
                   metal=85, mlight=(0.45, 0.98), core=True, fhair="tail", boot="metal"),
    "acolyte5b": W(style="dual", outfit="coat", c1=(40, (0.34, 0.8), 0.18), c2=(90, (0.55, 0.99), 0.06), glow=78, hat="sunmane", weapon="morningfists", extra=("beads",), back="sunhands", trim="gold", belt="gold", pads="plate",
                   metal=82, mlight=(0.45, 0.99), core=True, fhair="long", boot="metal"),
    # ---- Tinker: the machine
    "tinker4": W(style="hammer", outfit="exo", c1=(70, (0.36, 0.86), 0.16), c2=(250, (0.2, 0.5), 0.05), glow=200, hat="cranehelm", weapon="rockethammer", off="gauntlet", back="cannons", pads="exo", boot="metal",
                 glove="metal", arm="c2", top="c2", core=True, fhair="twin"),
    "tinker5": W(style="hammer", outfit="exo", c1=(22, (0.28, 0.68), 0.17), c2=(265, (0.2, 0.5), 0.05), glow=62, metal=80, mlight=(0.36, 0.95), hat="keep", weapon="worldhammer", off="gauntlet", back="fortress", pads="wall",
                 boot="metal", glove="metal", arm="c2", top="c2", core=True, fhair="long"),
    # ---- Tinker: the flask
    "tinker2b": W(style="hammer", outfit="tunic", c1=(130, (0.32, 0.76), 0.13), c2=(330, (0.36, 0.8), 0.16), glow=140, hat="brewcap", weapon="flaskmace", back="flasks", strap="leather", arm="white", trim="c1", glove="leather",
                  fhair="twin", bootcuff="leather"),
    "tinker3b": W(style="hammer", outfit="coat", c1=(155, (0.2, 0.54), 0.08), c2=(100, (0.4, 0.86), 0.12), glow=135, hat="beakmask", weapon="flaskmace", back="tank", trim="gold", pads="small", glove="leather", fhair="twin",
                  boot="leather", core=True),
    "tinker4b": W(style="hammer", outfit="coat", c1=(310, (0.24, 0.62), 0.14), c2=(85, (0.44, 0.92), 0.13), glow=165, hat="stillhat", weapon="canestill", back="flasks", trim="gold", pads="plate", arm="c2", metal=80,
                  mlight=(0.42, 0.97), core=True, fhair="tail", boot="metal"),
    "tinker5b": W(style="hammer", outfit="coat", c1=(165, (0.42, 0.94), 0.12), c2=(300, (0.3, 0.72), 0.16), glow=150, hat="catalyst", weapon="catalysthammer", back="alembic", trim="gold", pads="plate", arm="white", metal=85,
                  mlight=(0.48, 0.99), core=True, fhair="long", boot="metal"),
    # ---- Minstrel: the song
    "minstrel4": W(style="lute", outfit="coat", c1=(330, (0.34, 0.8), 0.2), c2=(270, (0.18, 0.5), 0.1), glow=200, hat="novacrest", weapon="novaguitar", back="speakers", trim="gold", pads="spike", metal=290, mlight=(0.25, 0.92),
                   core=True, fhair="twin", boot="metal"),
    "minstrel5": W(style="lute", outfit="robe", c1=(285, (0.24, 0.66), 0.15), c2=(345, (0.46, 0.94), 0.1), glow=88, hat="spheres", weapon="sphereharp", back="organ", trim="gold", pads="plate", metal=85, mlight=(0.48, 0.99),
                   core=True, fhair="long", hem_w=0.22),
    # ---- Minstrel: the dance
    "minstrel2b": W(style="dual", outfit="gown", c1=(355, (0.42, 0.9), 0.15), c2=(190, (0.4, 0.84), 0.11), glow=350, hat="veilband", weapon="fans", back="ribbons", trim="gold", arm="skin", bare=True, belt="gold", fhair="long",
                    panel="c2", hem_w=0.19),
    "minstrel3b": W(style="dual", outfit="gown", c1=(265, (0.36, 0.86), 0.12), c2=(230, (0.55, 0.98), 0.05), glow=220, hat="moontiara", weapon="moonfans", back="ribbons", trim="white", arm="white", bare=True, belt="gold",
                    fhair="tail", panel="c2", hem_w=0.2, core=True),
    "minstrel4b": W(style="dual", outfit="coat", c1=(8, (0.32, 0.74), 0.2), c2=(175, (0.34, 0.78), 0.12), glow=95, hat="harlequin", weapon="chakrams", back="ribbons", trim="gold", arm="c2", glove="white", belt="gold",
                    fhair="twin", core=True, pads="small"),
    "minstrel5b": W(style="dual", outfit="gown", c1=(185, (0.32, 0.8), 0.13), c2=(320, (0.34, 0.76), 0.2), glow=90, hat="peacock", weapon="starfans", back="tail", trim="gold", arm="c2", bare=True, belt="gold", fhair="long",
                    panel="gold", hem_w=0.21, core=True, pads="talon"),
    # ---- Wildcaller: the pack
    "caller4": W(style="staff", outfit="robe", c1=(70, (0.24, 0.62), 0.09), c2=(150, (0.28, 0.66), 0.12), glow=150, hat="elkcrown", sleeve="c2", weapon="herdcrook", off="wisps", back="furmantle", cape="c1", bare=True, core=True,
                 fhair="twin", hem_w=0.22, strap="leather"),
    "caller5": W(style="staff", outfit="robe", c1=(262, (0.18, 0.56), 0.14), c2=(200, (0.55, 0.97), 0.08), glow=200, hat="constellation", sleeve="c1", pads="mantle", weapon="starcrook", off="wisps", back="starcape", cape="c1",
                 bare=True, core=True, fhair="long", hem_w=0.23, extra=("stars",)),
    # ---- Wildcaller: the lantern
    "caller2b": W(style="staff", outfit="robe", c1=(190, (0.18, 0.48), 0.05), c2=(130, (0.32, 0.7), 0.1), glow=145, hat="skullhood", sleeve="c1", weapon="gravelantern", off="wisp", back="ragged", cape="c1", bare=True, trim="c2",
                  fhair="long"),
    "caller3b": W(style="staff", outfit="robe", c1=(285, (0.2, 0.52), 0.09), c2=(175, (0.4, 0.86), 0.1), glow=180, hat="bonecrown", sleeve="c1", pads="mantle", mantle="white", weapon="gravelantern", back="ragged", cape="c1",
                  bare=True, core=True, extra=("wraiths",), fhair="long"),
    "caller4b": W(style="staff", outfit="robe", c1=(25, (0.24, 0.6), 0.14), c2=(280, (0.18, 0.48), 0.06), glow=72, hat="paperlantern", sleeve="c2", pads="mantle", weapon="soulcage", back="lanterns", bare=True, core=True,
                  fhair="twin", hem_w=0.21),
    "caller5b": W(style="staff", outfit="robe", c1=(210, (0.16, 0.48), 0.07), c2=(170, (0.36, 0.82), 0.1), glow=172, hat="ferry", sleeve="c1", pads="mantle", weapon="oar", off="wisps", back="longcape", cape="c1", bare=True,
                  core=True, extra=("wraiths",), fhair="long", hem_w=0.23),
    # ---- Gunhand: the two irons
    "gunner1": W(style="guns", outfit="tunic", c1=(38, (0.32, 0.74), 0.13), c2=(65, (0.4, 0.82), 0.08), glow=70, hat="ranchhat", weapon="sixgun", extra=("holsters",), back="gunbelt", trim="leather", strap="leather",
                 bootcuff="leather", arm="c2", fhair="tail"),
    "gunner2": W(style="guns", outfit="coat", c1=(20, (0.3, 0.7), 0.16), c2=(58, (0.34, 0.74), 0.08), glow=85, hat="stetson", weapon="longirons", extra=("holsters", "bandolier"), trim="c2", arm="c1", strap="leather",
                 bootcuff="metal", fhair="tail"),
    "gunner3": W(style="guns", outfit="coat", c1=(8, (0.32, 0.72), 0.19), c2=(280, (0.18, 0.46), 0.04), glow=35, hat="gaucho", weapon="dancers", extra=("holsters",), back="scarf", trim="gold", arm="c2", top="c2",
                 pads="small", bootcuff="gold", fhair="long"),
    "gunner4": W(style="guns", outfit="coat", c1=(240, (0.22, 0.58), 0.07), c2=(62, (0.4, 0.86), 0.12), glow=195, hat="deadeye", weapon="deadirons", extra=("holsters", "bandolier"), back="ragged", cape="c1", trim="c2",
                 pads="plate", metal=250, mlight=(0.35, 0.95), core=True, boot="metal", fhair="long"),
    "gunner5": W(style="guns", outfit="coat", c1=(75, (0.5, 0.98), 0.07), c2=(30, (0.3, 0.7), 0.17), glow=88, hat="noonhat", weapon="noonirons", extra=("holsters",), back="sundial", trim="gold", pads="grand", arm="c1",
                 metal=80, mlight=(0.45, 0.98), core=True, boot="metal", glove="metal", tabard="c2", fhair="long"),
    # ---- Gunhand: the long barrel
    "gunner2b": W(style="rifle", outfit="coat", c1=(120, (0.28, 0.64), 0.07), c2=(65, (0.36, 0.78), 0.07), glow=140, hat="huntcap", weapon="carbine", extra=("bandolier",), back="rolled", trim="leather", arm="c1",
                  strap="leather", bootcuff="leather", fhair="tail"),
    "gunner3b": W(style="rifle", outfit="coat", c1=(262, (0.16, 0.48), 0.07), c2=(165, (0.28, 0.66), 0.1), glow=155, hat="nightscope", weapon="nightrifle", back="ragged", cape="c1", trim="c2", pads="small", metal=265,
                  mlight=(0.22, 0.8), core=True, bootcuff="metal"),
    "gunner4b": W(style="rifle", outfit="exo", c1=(48, (0.36, 0.8), 0.15), c2=(255, (0.22, 0.54), 0.04), glow=55, hat="siegehelm", weapon="siegecannon", extra=("bandolier",), back="battery", pads="exo", arm="c2", top="c2",
                  core=True, boot="metal", glove="metal"),
    "gunner5b": W(style="rifle", outfit="coat", c1=(285, (0.12, 0.42), 0.04), c2=(15, (0.28, 0.66), 0.18), glow=58, hat="lasthat", weapon="lastrifle", back="longcape", cape="c2", trim="gold", pads="grand", tabard="c1",
                  metal=280, mlight=(0.2, 0.84), core=True, boot="metal", glove="metal", fhair="long"),
    # ---- Summoner: the contract
    "summoner1": W(style="tome", outfit="robe", c1=(275, (0.28, 0.7), 0.13), c2=(245, (0.5, 0.95), 0.06), glow=280, hat="scholar", sleeve="c1", off="bigbook", bare=True, trim="gold", fhair="bob"),
    "summoner2": W(style="tome", outfit="robe", c1=(18, (0.28, 0.68), 0.16), c2=(290, (0.24, 0.6), 0.1), glow=45, hat="pactband", sleeve="c2", off="pactbook", weapon="seal", back="scrolls", bare=True, trim="gold",
                   strap="leather", fhair="long"),
    "summoner3": W(style="tome", outfit="robe", c1=(178, (0.26, 0.66), 0.1), c2=(30, (0.38, 0.82), 0.17), glow=60, hat="drakehood", sleeve="c1", off="drakebook", weapon="drakeseal", back="drakewings", extra=("drake",),
                   pads="mantle", bare=True, trim="gold", core=True, fhair="twin"),
    "summoner4": W(style="tome", outfit="robe", c1=(265, (0.5, 0.98), 0.05), c2=(270, (0.24, 0.62), 0.15), glow=275, hat="eidolon", sleeve="c2", off="eidolonbook", weapon="eidolonkey", back="eidolonhands", pads="mantle",
                   bare=True, trim="gold", core=True, hem_w=0.22, fhair="long"),
    "summoner5": W(style="tome", outfit="robe", c1=(290, (0.18, 0.54), 0.14), c2=(75, (0.5, 0.98), 0.09), glow=88, hat="opendoor", sleeve="c1", off="doorbook", weapon="doorkey", back="starcape", cape="c1", extra=("seals",),
                   pads="mantle", bare=True, trim="gold", core=True, hem_w=0.23, fhair="long"),
    # ---- Summoner: the page
    "summoner2b": W(style="tome", outfit="robe", c1=(255, (0.24, 0.6), 0.09), c2=(330, (0.3, 0.7), 0.15), glow=300, hat="beret", sleeve="white", off="inkbook", weapon="quill", back="inkpots", bare=True, trim="white",
                    strap="leather", fhair="bob"),
    "summoner3b": W(style="tome", outfit="coat", c1=(28, (0.36, 0.78), 0.16), c2=(255, (0.26, 0.62), 0.12), glow=85, hat="paperhat", off="warbook", weapon="warquill", back="standard", extra=("paperbirds",), trim="white",
                    pads="small", arm="c1", boot="metal", core=True, fhair="tail"),
    "summoner4b": W(style="tome", outfit="robe", c1=(85, (0.58, 0.99), 0.04), c2=(270, (0.18, 0.5), 0.11), glow=290, hat="quillcrown", sleeve="c1", off="grandbook", weapon="grandquill", back="paperwings", extra=("paperbirds",),
                    pads="mantle", bare=True, trim="c2", core=True, hem_w=0.22, fhair="long"),
    "summoner5b": W(style="tome", outfit="robe", c1=(232, (0.24, 0.66), 0.13), c2=(20, (0.32, 0.72), 0.16), glow=200, hat="library", sleeve="c1", off="lastbook", weapon="grandquill", back="bookwheel", extra=("paperbirds",),
                    pads="mantle", bare=True, trim="gold", core=True, hem_w=0.23, metal=80, mlight=(0.4, 0.96), fhair="long"),
    # ---- Changeling: the big shapes
    "changer1": W(style="dual", outfit="tunic", c1=(48, (0.36, 0.84), 0.16), c2=(165, (0.24, 0.56), 0.07), glow=150, hat="foxhood", weapon="mitts", extra=("foxtail", "redscarf"), arm="c2", trim=None, strap="leather",
                  bootcuff="leather", fhair="bob"),
    "changer2": W(style="dual", outfit="coat", c1=(262, (0.27, 0.72), 0.04), c2=(262, (0.2, 0.5), 0.09), glow=205, hat="wolfhood", weapon="wolfclaws", back="pelt", extra=("redscarf",), arm="c2", trim="leather", strap="leather",
                  bootcuff="leather", fhair="tail"),
    "changer3": W(style="dual", outfit="tunic", c1=(45, (0.26, 0.64), 0.09), c2=(28, (0.3, 0.66), 0.14), glow=75, hat="bearhood", weapon="bearclaws", back="pelt", extra=("redscarf",), pads="mantle", arm="skin", trim="gold", strap="leather",
                  bootcuff="gold", fhair="twin"),
    "changer4": W(style="dual", outfit="coat", c1=(245, (0.26, 0.74), 0.12), c2=(258, (0.18, 0.48), 0.09), glow=95, hat="staghood", weapon="stormclaws", back="stormmane", extra=("redscarf",), pads="small", trim="gold", metal=240,
                  mlight=(0.35, 0.97), core=True, boot="metal", fhair="long"),
    "changer5": W(style="dual", outfit="coat", c1=(75, (0.44, 0.96), 0.08), c2=(165, (0.2, 0.52), 0.07), glow=165, hat="oldmask", weapon="oldclaws", back="oldtails", extra=("redscarf",), pads="mantle", trim="gold", core=True, boot="metal",
                  fhair="long"),
    # ---- Changeling: somebody else's face
    "changer2b": W(style="dual", outfit="tunic", c1=(320, (0.28, 0.7), 0.13), c2=(85, (0.5, 0.92), 0.12), glow=330, hat="halfmask", weapon="sleevepins", extra=("redscarf",), back="cape", cape="c1", trim="c2", bootcuff="c2", fhair="bob"),
    "changer3b": W(style="dual", outfit="coat", c1=(170, (0.24, 0.62), 0.09), c2=(330, (0.24, 0.58), 0.12), glow=85, hat="brokerhat", weapon="brokerhooks", extra=("redscarf",), back="coatrack", trim="gold", strap="leather", boot="metal",
                   metal=85, mlight=(0.4, 0.95), fhair="tail"),
    "changer4b": W(style="dual", outfit="coat", c1=(300, (0.22, 0.6), 0.14), c2=(80, (0.46, 0.94), 0.12), glow=330, hat="maskcrown", weapon="manyhands", extra=("redscarf",), back="facecape", trim="gold", pads="small", core=True, boot="metal",
                   metal=82, mlight=(0.45, 0.98), fhair="twin"),
    "changer5b": W(style="dual", outfit="coat", c1=(280, (0.16, 0.5), 0.06), c2=(250, (0.6, 0.99), 0.02), glow=200, hat="noface", weapon="mirrorclaws", extra=("redscarf",), back="facecape", trim="gold", pads="grand", core=True, boot="metal",
                   metal=250, mlight=(0.42, 0.99), fhair="long"),
})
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
