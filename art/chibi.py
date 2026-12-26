"""The chibi humanoid rig used by every player class, NPC and humanoid monster.

Big head, short limbs, readable at about 55 px. Poses are intents (pelvis, foot targets,
hand targets, weapon directions) solved with PixelForge's two-bone IK, and the walk uses
PixelForge's planted-foot targets, so feet never slide.
"""
import math

from kit import *
from pixelforge.rig import ik, walk_feet

import irons
import hides
import regalia

Y = V(0, 1, 0)
THIGH = SHIN = 0.175
UPPER = FORE = 0.155

# ------------------------------------------------------------------ poses
FEET = dict(l=(0.0, 0.0, -0.085), r=(0.0, 0.0, 0.085))
STANCE = dict(l=(0.09, 0.0, -0.1), r=(-0.09, 0.0, 0.1))
LUNGE = dict(l=(-0.13, 0.0, -0.1), r=(0.17, 0.0, 0.09))

# hr / hl: hand targets from the pelvis (x forward, y up, z right); wd / ld: right / left item direction
GUARD = {
    "slash": dict(hr=(0.16, 0.13, 0.22), hl=(0.15, 0.17, -0.2), wd=(0.55, 0.85, 0.1), ld=(1, 0, -0.35), feet=STANCE),
    "staff": dict(hr=(0.17, 0.17, 0.22), hl=(0.07, 0.03, -0.24), wd=(0.05, 1, 0.05), ld=(1, 0, 0), feet=FEET),
    "bow": dict(hr=(0.08, 0.08, 0.23), hl=(0.18, 0.14, -0.2), wd=(1, 0, 0), ld=(0.35, 0.95, 0), feet=STANCE),
    "dual": dict(hr=(0.17, 0.11, 0.23), hl=(0.18, 0.13, -0.23), wd=(0.75, 0.6, -0.25), ld=(0.75, 0.6, 0.25), feet=STANCE),
    "hammer": dict(hr=(0.15, 0.07, 0.17), hl=(0.18, 0.17, -0.09), wd=(0.25, 0.75, -0.6), ld=(1, 0, 0), feet=STANCE),
    "lute": dict(hr=(0.2, 0.05, 0.1), hl=(0.2, 0.2, -0.24), wd=(0.05, 0.4, -0.9), ld=(1, 0, 0), feet=STANCE),
    "guns": dict(hr=(0.2, 0.1, 0.2), hl=(0.2, 0.1, -0.2), wd=(1, 0.12, -0.1), ld=(1, 0.12, 0.1), feet=STANCE),
    "rifle": dict(hr=(0.1, 0.07, 0.15), hl=(0.22, 0.2, -0.05), wd=(1, 0, 0), ld=(1, 0, 0), feet=STANCE),
    "tome": dict(hr=(0.15, 0.17, 0.23), hl=(0.18, 0.13, -0.15), wd=(0.25, 0.95, 0.1), ld=(1, 0, 0), feet=FEET),
    "none": dict(hr=(0.06, 0.03, 0.22), hl=(0.06, 0.03, -0.22), wd=(1, 0, 0), ld=(1, 0, 0), feet=FEET),
}
ATTACK = {
    "slash": [
        dict(hr=(0.0, 0.42, 0.26), wd=(-0.6, 0.8, 0.2), twist=-0.35, lean=-0.06),
        dict(hr=(-0.08, 0.46, 0.22), wd=(-0.9, 0.35, 0.1), twist=-0.5, lean=-0.1),
        dict(hr=(0.22, 0.36, 0.14), wd=(0.7, 0.75, 0.0), twist=0.0, lean=0.12, feet=LUNGE, px=0.04),
        dict(hr=(0.27, 0.13, 0.0), wd=(0.95, -0.2, -0.45), twist=0.4, lean=0.22, feet=LUNGE, px=0.07),
        dict(hr=(0.18, 0.04, -0.08), wd=(0.4, -0.5, -0.8), twist=0.5, lean=0.2, feet=LUNGE, px=0.06),
        dict(hr=(0.18, 0.1, 0.14), wd=(0.7, 0.5, 0.0), twist=0.1, lean=0.06),
    ],
    "staff": [
        dict(hr=(0.08, 0.3, 0.2), wd=(-0.25, 1, 0.1), twist=-0.2, lean=-0.06),
        dict(hr=(0.02, 0.4, 0.2), wd=(-0.5, 0.9, 0.1), hl=(0.12, 0.3, -0.2), twist=-0.3, lean=-0.1),
        dict(hr=(0.24, 0.32, 0.12), wd=(0.5, 0.85, 0.0), hl=(0.22, 0.24, -0.12), twist=0.1, lean=0.1, feet=LUNGE, px=0.03),
        dict(hr=(0.28, 0.2, 0.08), wd=(0.95, 0.35, 0.0), hl=(0.25, 0.2, -0.1), twist=0.25, lean=0.18, feet=LUNGE, px=0.05),
        dict(hr=(0.27, 0.19, 0.1), wd=(0.9, 0.42, 0.0), hl=(0.22, 0.18, -0.12), twist=0.2, lean=0.15, feet=LUNGE, px=0.04),
        dict(hr=(0.2, 0.18, 0.18), wd=(0.35, 0.95, 0.0), twist=0.05, lean=0.05),
    ],
    "bow": [
        dict(hl=(0.27, 0.26, -0.12), ld=(0.1, 1, 0.0), hr=(0.2, 0.24, 0.0), twist=0.45, draw=0.2),
        dict(hl=(0.3, 0.29, -0.08), ld=(0.0, 1, 0.0), hr=(0.08, 0.27, 0.08), twist=0.75, draw=0.6),
        dict(hl=(0.31, 0.3, -0.06), ld=(0.0, 1, 0.0), hr=(-0.06, 0.29, 0.14), twist=0.95, draw=1.0, lean=-0.03),
        dict(hl=(0.32, 0.3, -0.06), ld=(-0.05, 1, 0.0), hr=(-0.12, 0.3, 0.2), twist=0.95, draw=0.0, lean=-0.05),
        dict(hl=(0.3, 0.27, -0.08), ld=(0.1, 1, 0.0), hr=(-0.08, 0.24, 0.24), twist=0.7, draw=0.0),
        dict(hl=(0.24, 0.2, -0.14), ld=(0.2, 1, 0.0), hr=(0.04, 0.14, 0.24), twist=0.3, draw=0.0),
    ],
    "dual": [
        dict(hr=(-0.02, 0.3, 0.28), wd=(-0.3, 0.9, 0.3), hl=(0.22, 0.2, -0.16), twist=-0.45),
        dict(hr=(0.27, 0.26, 0.04), wd=(0.95, 0.0, -0.5), hl=(0.05, 0.24, -0.26), ld=(-0.2, 0.9, -0.3), twist=0.35, lean=0.15, feet=LUNGE, px=0.05),
        dict(hr=(0.2, 0.12, -0.08), wd=(0.5, -0.3, -0.8), hl=(0.0, 0.34, -0.26), ld=(-0.4, 0.9, -0.2), twist=0.5, lean=0.14, feet=LUNGE, px=0.06),
        dict(hr=(0.1, 0.1, 0.2), wd=(0.4, 0.5, 0.6), hl=(0.28, 0.26, -0.03), ld=(0.95, 0.1, 0.5), twist=-0.3, lean=0.2, feet=LUNGE, px=0.09),
        dict(hr=(0.04, 0.14, 0.26), wd=(0.4, 0.5, 0.6), hl=(0.2, 0.08, 0.08), ld=(0.5, -0.4, 0.8), twist=-0.5, lean=0.18, feet=LUNGE, px=0.09),
        dict(twist=-0.1, lean=0.08),
    ],
    "hammer": [
        dict(hr=(0.02, 0.32, 0.2), hl=(0.1, 0.38, 0.06), wd=(-0.45, 0.85, 0.1), twist=-0.3, lean=-0.08),
        dict(hr=(-0.02, 0.46, 0.14), hl=(0.06, 0.5, 0.0), wd=(-0.85, 0.5, 0.1), twist=-0.25, lean=-0.16),
        dict(hr=(0.16, 0.44, 0.08), hl=(0.22, 0.46, -0.04), wd=(0.3, 0.95, 0.0), twist=0.0, lean=0.08, feet=LUNGE, px=0.04),
        dict(hr=(0.25, 0.12, 0.05), hl=(0.3, 0.1, -0.05), wd=(0.93, -0.32, -0.05), twist=0.15, lean=0.36, feet=LUNGE, px=0.08, py=-0.04),
        dict(hr=(0.25, 0.11, 0.05), hl=(0.3, 0.1, -0.05), wd=(0.94, -0.26, -0.05), twist=0.15, lean=0.33, feet=LUNGE, px=0.08, py=-0.04),
        dict(hr=(0.2, 0.12, 0.12), hl=(0.24, 0.18, -0.05), wd=(0.7, 0.6, -0.3), lean=0.12),
    ],
    "lute": [
        dict(hr=(0.22, 0.13, 0.1), hl=(0.2, 0.26, -0.22), twist=-0.15, lean=-0.04),
        dict(hr=(0.2, 0.2, 0.13), hl=(0.2, 0.32, -0.2), twist=-0.3, lean=-0.12, hp=-0.1),
        dict(hr=(0.24, 0.02, 0.08), hl=(0.24, 0.2, -0.24), twist=0.1, lean=0.12, feet=LUNGE, px=0.03),
        dict(hr=(0.23, -0.02, 0.1), hl=(0.26, 0.18, -0.23), twist=0.28, lean=0.2, feet=LUNGE, px=0.05, py=-0.02),
        dict(hr=(0.22, 0.03, 0.1), hl=(0.24, 0.18, -0.24), twist=0.2, lean=0.14, feet=LUNGE, px=0.04),
        dict(hr=(0.21, 0.06, 0.1), hl=(0.21, 0.2, -0.24), twist=0.05, lean=0.06),
    ],
    "guns": [                                            # right, up, left, up: the hands never have to discuss it
        dict(hr=(0.26, 0.24, 0.12), wd=(1, 0.05, -0.05), hl=(0.12, 0.12, -0.22), ld=(0.8, 0.5, 0.0), twist=0.15, lean=0.04),
        dict(hr=(0.31, 0.27, 0.09), wd=(1, 0, 0), hl=(0.12, 0.14, -0.22), ld=(0.7, 0.7, 0.0), twist=0.25, lean=0.06, feet=LUNGE, px=0.02),
        dict(hr=(0.2, 0.36, 0.13), wd=(0.7, 0.75, 0.0), hl=(0.24, 0.22, -0.14), ld=(1, 0.1, 0.0), twist=0.0, lean=-0.04, feet=LUNGE, px=0.01),
        dict(hr=(0.14, 0.3, 0.2), wd=(0.55, 0.85, 0.0), hl=(0.31, 0.27, -0.09), ld=(1, 0, 0), twist=-0.25, lean=0.06, feet=LUNGE, px=0.02),
        dict(hr=(0.16, 0.18, 0.22), wd=(0.8, 0.5, 0.0), hl=(0.2, 0.37, -0.13), ld=(0.7, 0.75, 0.0), twist=-0.1, lean=-0.03),
        dict(hr=(0.19, 0.12, 0.21), hl=(0.18, 0.18, -0.2), ld=(0.9, 0.4, 0.0)),
    ],
    "rifle": [
        dict(hr=(0.04, 0.2, 0.14), hl=(0.28, 0.24, 0.0), twist=0.3),
        dict(hr=(0.03, 0.27, 0.12), hl=(0.31, 0.285, 0.02), twist=0.45, lean=0.05, hyaw=-0.3),
        dict(hr=(0.03, 0.27, 0.12), hl=(0.31, 0.285, 0.02), twist=0.45, lean=0.07, hyaw=-0.3, feet=LUNGE),
        dict(hr=(-0.04, 0.3, 0.13), hl=(0.22, 0.37, 0.02), twist=0.3, lean=-0.12, px=-0.04, hyaw=-0.2),
        dict(hr=(0.0, 0.26, 0.13), hl=(0.26, 0.31, 0.01), twist=0.35, lean=-0.04, px=-0.02, hyaw=-0.2),
        dict(hr=(0.07, 0.14, 0.15), hl=(0.25, 0.24, -0.03), twist=0.15),
    ],
    "tome": [
        dict(hr=(0.06, 0.28, 0.24), wd=(-0.3, 0.95, 0.1), hl=(0.19, 0.17, -0.13), twist=-0.2, lean=-0.04, hp=0.1),
        dict(hr=(0.0, 0.4, 0.2), wd=(-0.55, 0.85, 0.1), hl=(0.2, 0.2, -0.13), twist=-0.3, lean=-0.09, draw=1.0),
        dict(hr=(0.24, 0.36, 0.08), wd=(0.6, 0.8, 0.0), hl=(0.18, 0.19, -0.18), twist=0.1, lean=0.08, feet=LUNGE, px=0.02, draw=1.0),
        dict(hr=(0.3, 0.24, 0.02), wd=(0.95, 0.3, -0.2), hl=(0.14, 0.17, -0.21), twist=0.3, lean=0.15, feet=LUNGE, px=0.04, draw=1.0),
        dict(hr=(0.28, 0.2, 0.06), wd=(0.9, 0.4, -0.1), hl=(0.15, 0.16, -0.2), twist=0.22, lean=0.12, feet=LUNGE, px=0.03),
        dict(hr=(0.2, 0.18, 0.17), wd=(0.5, 0.9, 0.0), twist=0.05, lean=0.05),
    ],
    "none": [dict(hr=(0.0, 0.2, 0.24), twist=-0.3), dict(hr=(-0.04, 0.22, 0.24), twist=-0.4),
             dict(hr=(0.28, 0.24, 0.05), twist=0.3, lean=0.15, feet=LUNGE), dict(hr=(0.3, 0.22, 0.02), twist=0.4, lean=0.2, feet=LUNGE),
             dict(hr=(0.2, 0.15, 0.1), twist=0.2, lean=0.1), dict()],
}
CAST = {
    "slash": dict(hr=(0.1, 0.46, 0.22), wd=(0.1, 1, 0.0), hl=(0.24, 0.26, -0.14)),
    "staff": dict(hr=(0.16, 0.36, 0.2), wd=(0.05, 1, 0.0), hl=(0.24, 0.34, -0.14)),
    "bow": dict(hl=(0.2, 0.4, -0.14), ld=(0.3, 1, 0), hr=(0.18, 0.3, 0.14)),
    "dual": dict(hr=(0.2, 0.28, 0.08), wd=(0.2, 0.9, -0.5), hl=(0.2, 0.28, -0.08), ld=(0.2, 0.9, 0.5)),
    "hammer": dict(hr=(0.08, 0.44, 0.14), hl=(0.14, 0.5, -0.02), wd=(0.05, 1, 0.0)),
    "lute": dict(hr=(0.2, 0.16, 0.12), hl=(0.18, 0.36, -0.2), wd=(0.05, 0.6, -0.8)),
    "guns": dict(hr=(0.16, 0.44, 0.14), wd=(0.35, 1, 0.0), hl=(0.22, 0.24, -0.16), ld=(1, 0.1, 0.0)),
    "rifle": dict(hr=(0.08, 0.24, 0.15), hl=(0.12, 0.46, 0.02)),
    "tome": dict(hr=(0.18, 0.44, 0.16), wd=(0.1, 1, 0.0), hl=(0.22, 0.26, -0.14), draw=1.0),
    "none": dict(hr=(0.14, 0.42, 0.18), hl=(0.14, 0.42, -0.18)),
}


def pose_for(style, anim, i, n):
    p = dict(px=0.0, py=0.0, lean=0.03, twist=0.0, roll=0.0, hyaw=0.0, hp=0.0, draw=0.0, sway=0.0, bob=0.0, **GUARD[style])
    t = i / n
    s, c = math.sin(2 * math.pi * t), math.cos(2 * math.pi * t)
    if anim == "idle":
        p.update(bob=0.012 * s, sway=0.05 * c)
        p["hr"] = tuple(np.add(p["hr"], (0, 0.012 * s, 0)))
        p["hl"] = tuple(np.add(p["hl"], (0, 0.012 * s, 0)))
    elif anim == "walk":
        p.update(feet=walk_feet(t, 0.16, 0.1, 0.55, (("l", 0.0, -0.075), ("r", 0.5, 0.075))), lean=0.1,
                 py=0.02 * math.cos(4 * math.pi * t) - 0.005, twist=0.16 * c, roll=0.04 * s, sway=0.5 + 0.12 * s)
        k = 0.15 if style in ("rifle", "tome") else 0.4 if style in ("staff", "hammer", "bow", "guns") else 0.8
        p["hr"] = tuple(np.add(p["hr"], (-0.12 * c * k, 0.0, 0)))
        p["hl"] = tuple(np.add(p["hl"], (0.12 * c * k, 0.0, 0)))
    elif anim == "attack":
        p.update(ATTACK[style][i])
        p["sway"] = 0.25
    elif anim == "cast":
        p.update(CAST[style])
        p.update(bob=0.015 * (1 if i else -1), hp=0.12, sway=0.25 + 0.1 * i)
    elif anim == "talk":                                                 # both hands help with the explaining
        p.update(hr=(0.24, 0.17 + 0.1 * max(s, 0), 0.2 + 0.05 * c), hl=(0.22, 0.1 + 0.09 * max(-s, 0), -0.18 + 0.03 * c), hp=0.05 * s, twist=0.1 * c, lean=0.06, sway=0.08 * c, bob=0.01 * s)
    elif anim == "cheer":
        p.update(hr=(0.1, 0.44 + 0.05 * i, 0.46), hl=(0.1, 0.44 + 0.05 * (1 - i), -0.46), py=0.05 * i, hp=-0.16, sway=0.3 * i, wd=(0.1, 1, 0.2), ld=(0.1, 1, -0.2))
    elif anim == "hurt":
        p.update(lean=-0.28, px=-0.05, hp=-0.15, twist=-0.2, sway=0.3)
    elif anim == "sit":
        p.update(py=-0.27, lean=-0.02, feet=dict(l=(0.27, 0.0, -0.1), r=(0.27, 0.0, 0.1)), sit=True,
                 hr=(0.14, 0.12, 0.17), hl=(0.14, 0.12, -0.17), wd=(0.8, 0.1, 0.6), ld=(0.8, 0.1, -0.6))
    elif anim == "dead":
        p.update(dead=True, hr=(0.05, 0.2, 0.3), hl=(0.0, 0.25, -0.3), wd=(0.2, 0.9, 0.5), ld=(0.3, 0.9, -0.4), sway=0.0)
    return p


def solve(p):
    J = dict(p=p)
    pel = V(p["px"], 0.4 + p["py"] + p["bob"] * 0.5, 0)
    R = rot(yaw=-p["twist"]) @ rot(pitch=-p["lean"]) @ rot(roll=p["roll"])
    J["R"], J["pel"] = R, pel
    hipR = rot(yaw=-0.4 * p["twist"])
    for s, z in (("l", -0.075), ("r", 0.075)):
        hip = pel + hipR @ V(0, 0, z)
        fx, lift, fz = p["feet"][s]
        knee, ank = ik(hip, V(fx, 0.05 + lift, fz), THIGH, SHIN, pole=(1, 0.3 if p.get("sit") else 0, 0))
        J["hip" + s], J["knee" + s], J["ank" + s] = hip, knee, ank
        J["fp" + s] = -1.8 * lift + (0.5 if p.get("sit") else 0)
    J["T"] = lambda *o: pel + R @ V(*o)
    J["Rh"] = R @ rot(yaw=0.7 * p["twist"] + p["hyaw"]) @ rot(pitch=0.6 * p["lean"] - p["hp"])
    neck = J["T"](0, 0.33 + p["bob"], 0)
    J["head"] = neck + J["Rh"] @ V(0.015, 0.265, 0)
    hd, Rh = J["head"], J["Rh"]
    J["H"] = lambda *o: hd + Rh @ V(*o)
    for s, z in (("l", -1), ("r", 1)):
        sh = J["T"](0, 0.275 + p["bob"], 0.145 * z)
        J["sh" + s] = sh
        J["el" + s], J["hn" + s] = ik(sh, pel + V(*p["h" + s]), UPPER, FORE, pole=(-0.5, -0.6, 0.55 * z))
    J["wd"], J["ld"] = unit(p["wd"]), unit(p["ld"])
    return J


# ------------------------------------------------------------------ parts
def basis(x, up=Y):
    return frame_from(x, up)


def body(m, J, L):
    R, T = J["R"], J["T"]
    fit = L["outfit"]
    leg, boot, arm, glove = L.get("leg", "c2"), L.get("boot", "leather"), L.get("arm", "c1"), L.get("glove", "leather")
    top = L.get("top", "c1")
    for s in "lr":
        hip, knee, ank = J["hip" + s], J["knee" + s], J["ank" + s]
        m.capsule(hip, knee, 0.066, 0.056, leg, k=0.03)
        m.capsule(knee, ank, 0.055, 0.05, boot, k=0.015)
        Rf = rot(pitch=J["fp" + s])
        m.ellipsoid(ank + Rf @ V(0.035, -0.012, 0), (0.088, 0.046, 0.056), boot, k=0.02, R=Rf)
        if fit in ("plate", "exo"):
            m.ellipsoid(knee + V(0.03, 0, 0), (0.05, 0.05, 0.055), "metal")
            m.capsule(knee * 0.7 + ank * 0.3, ank + V(0, 0.03, 0), 0.064, 0.06, "metal")
        elif L.get("bootcuff"):
            m.capsule(knee * 0.6 + ank * 0.4, knee * 0.5 + ank * 0.5, 0.064, None, L["bootcuff"])
    # torso
    m.ellipsoid(T(0, 0.17, 0), (0.108, 0.17, 0.132), top, k=0.05, R=R)
    m.ellipsoid(T(0, 0.02, 0), (0.105, 0.085, 0.125), L.get("hip", top), k=0.05, R=R)
    belt = L.get("belt", "leather")
    if belt:
        m.ellipsoid(T(0, 0.06, 0), (0.122, 0.026, 0.14), belt, R=R)
        m.box(T(0.12, 0.06, 0), (0.014, 0.024, 0.028), L.get("buckle", "gold"), R=R)
    drift = (J["ankl"] + J["ankr"]) / 2
    if fit == "robe" or fit == "gown":
        sit = J["p"].get("sit")
        lo = V(drift[0] * 0.55, 0.075, 0) if not sit else V(0.16, 0.08, 0)
        w = L.get("hem_w", 0.2)
        m.cyl(T(0, 0.07, 0), lo, 0.105, L.get("skirt", top), k=0.04, r2=w)
        for s in "lr":
            m.capsule(J["hip" + s], J["knee" + s] * 0.6 + J["ank" + s] * 0.4, 0.1, 0.115, L.get("skirt", top), k=0.06)
        m.cyl(lo + V(0, 0.028, 0), lo - V(0, 0.012, 0), w - 0.004, L.get("trim", "gold"), r2=w + 0.012)
        # front panel
        m.capsule(T(0.105, 0.05, 0), lo + V(w * 0.93, 0.04, 0), 0.035, 0.05, L.get("panel", "c2"))
    elif fit in ("tunic", "coat", "plate"):
        for s, z in (("l", -1), ("r", 1)):
            hip, knee = J["hip" + s], J["knee" + s]
            th = unit(knee - hip)
            m.ellipsoid(hip + (knee - hip) * 0.35 + V(0, 0, 0.012 * z), (0.115, 0.088, 0.085), L.get("skirt", top), k=0.03, R=basis(th))
            if L.get("trim"):
                m.ellipsoid(hip + (knee - hip) * 0.82 + V(0, 0, 0.012 * z), (0.018, 0.074, 0.074), L["trim"], R=basis(th))
    if fit == "coat":                                     # long split tails behind
        sw = J["p"]["sway"]
        for z in (-1, 1):
            a = T(-0.07, 0.05, 0.065 * z)
            m.capsule(a, a + V(-0.05 - 0.14 * sw, -0.27, 0.035 * z), 0.06, 0.075, L.get("skirt", top), k=0.03)
            m.sphere(a + V(-0.05 - 0.14 * sw, -0.31, 0.035 * z), 0.072, L.get("trim", "gold"))
            m.sphere(a + V(-0.05 - 0.14 * sw, -0.285, 0.035 * z), 0.077, L.get("skirt", top))
    if fit in ("plate", "exo"):
        m.ellipsoid(T(0.02, 0.21, 0), (0.118, 0.115, 0.145), "metal", R=R)
        m.ellipsoid(T(-0.02, 0.21, 0), (0.115, 0.115, 0.14), "metal", R=R)
    if L.get("core"):                                     # a glowing reactor / rune on the chest
        m.sphere(T(0.125, 0.2, 0), 0.034, "glow")
        m.torus(T(0.122, 0.2, 0), 0.042, 0.012, "gold", axis=R @ V(1, 0, 0))
    if L.get("tabard"):
        m.box(T(0.118, 0.12, 0), (0.012, 0.13, 0.055), L["tabard"], R=R @ rot(pitch=0.06), r=0.01)
        m.box(T(0.122, -0.08, 0), (0.012, 0.09, 0.055), L["tabard"], R=R @ rot(pitch=0.1), r=0.01)
    if L.get("strap"):
        m.capsule(T(0.1, 0.27, -0.09), T(0.118, 0.08, 0.09), 0.02, None, L["strap"])
        m.capsule(T(-0.1, 0.27, -0.09), T(-0.118, 0.08, 0.09), 0.02, None, L["strap"])
    # arms
    for s, z in (("l", -1), ("r", 1)):
        sh, el, hn = J["sh" + s], J["el" + s], J["hn" + s]
        fa = unit(hn - el)
        m.capsule(sh, el, 0.053, 0.046, arm, k=0.02)
        if L.get("sleeve"):                              # wide wizard sleeve
            m.cyl(el - fa * 0.02, hn - fa * 0.025, 0.05, L["sleeve"], k=0.02, r2=0.082)
            m.cyl(hn - fa * 0.04, hn - fa * 0.018, 0.084, L.get("trim", "gold"), r2=0.088)
        else:
            m.capsule(el, hn - fa * 0.03, 0.047, 0.043, "metal" if fit in ("plate", "exo") else L.get("fore", glove), k=0.012)
        m.sphere(hn, 0.049, glove if not L.get("bare") else "skin")
    # shoulders
    kind = L.get("pads")
    for s, z in (("l", -1), ("r", 1)):
        sh = J["sh" + s]
        if kind == "small":
            m.ellipsoid(sh + V(0, 0.02, 0.01 * z), (0.072, 0.05, 0.07), "metal", R=R)
        elif kind == "plate":
            for q in range(2):
                m.ellipsoid(sh + R @ V(0, 0.03 - 0.035 * q, (0.02 + 0.012 * q) * z), (0.085, 0.05, 0.08), "metal", R=R @ rot(roll=-0.35 * z))
            m.torus(sh + R @ V(0, 0.012, 0.03 * z), 0.075, 0.012, "gold", axis=R @ V(0, 1, 0.45 * z))
        elif kind == "grand":
            m.ellipsoid(sh + R @ V(0, 0.045, 0.045 * z), (0.115, 0.075, 0.1), "metal", R=R @ rot(roll=-0.3 * z))
            m.torus(sh + R @ V(0, 0.02, 0.05 * z), 0.098, 0.014, "gold", axis=R @ V(0, 1, 0.4 * z))
            m.capsule(sh + R @ V(0, 0.09, 0.06 * z), sh + R @ V(-0.05, 0.21, 0.13 * z), 0.032, 0.006, "gold")
            m.sphere(sh + R @ V(0.07, 0.05, 0.07 * z), 0.028, "glow")
        elif kind == "mantle":
            m.ellipsoid(sh + R @ V(-0.01, 0.01, -0.02 * z), (0.115, 0.055, 0.1), L.get("mantle", "c2"), k=0.03, R=R @ rot(roll=-0.4 * z))
        elif kind == "exo":
            m.box(sh + R @ V(0, 0.06, 0.07 * z), (0.11, 0.075, 0.085), "c1", R=R @ rot(roll=-0.2 * z), r=0.035)
            m.box(sh + R @ V(0, 0.01, 0.075 * z), (0.115, 0.018, 0.09), "metal", R=R @ rot(roll=-0.2 * z), r=0.01)
            m.sphere(sh + R @ V(0.1, 0.06, 0.08 * z), 0.03, "glow")
    if kind == "mantle":
        m.torus(T(0, 0.31, 0), 0.085, 0.03, L.get("mantle", "c2"), k=0.02, axis=R @ Y)
    regalia.pads(m, J, kind)


OPEN = ("goggles", "circlet", "band", "halo", "halocrown", "pactband", "eidolon", "opendoor", "quillcrown", "library", "cowlick", "herocap", "wonder", "cometband", "veilband", "sunburst", "trihalo", "voidcrown", "prismcrown", "spheres", "moontiara",
        "peacock", "catalyst", "visor", "headset", "antlers", "scholar", "opera", "paperhat")


def head(m, J, L, sex):
    H, Rh = J["H"], J["Rh"]
    m.capsule(J["T"](0, 0.29, 0), H(-0.01, -0.2, 0), 0.05, None, "skin")
    m.ellipsoid(H(0, 0, 0), (0.225, 0.225, 0.222), "skin", R=Rh)
    m.ellipsoid(H(0.05, -0.09, 0), (0.17, 0.12, 0.17), "skin", k=0.05, R=Rh)
    mask = L.get("mask")
    for z in (-1, 1):
        m.ellipsoid(H(0.0, -0.03, 0.222 * z), (0.034, 0.045, 0.02), "skin", R=Rh)
    for z in (-1, 1) if not L.get("bust") else ():            # portraits.py paints a face of its own
        m.ellipsoid(H(0.196, -0.035, 0.088 * z), (0.032, 0.056 if sex == "f" else 0.05, 0.034), "eye", R=Rh @ rot(yaw=-0.42 * z))
        m.sphere(H(0.227, -0.012, 0.078 * z), 0.016, "white")
        if sex == "f":
            m.ellipsoid(H(0.186, -0.095, 0.115 * z), (0.02, 0.012, 0.024), "blush", R=Rh)
    if mask:
        m.ellipsoid(H(0.045, -0.115, 0), (0.198, 0.095, 0.185), mask, R=Rh)
    # hair
    hat = L.get("hat")
    if hat not in ("fullhelm",):
        low = 0.075 if L.get("bust") and hat and hat not in OPEN else 0      # from close by one can see whether the hair fits under the hat
        m.ellipsoid(H(-0.035, 0.045 - low * 0.4, 0), (0.232 - low * 0.12, 0.232 - low * 0.12, 0.243 - low * 0.1), "hair", R=Rh)
        # carve the face back out: skin forehead sits in front of the cap, bangs hang over it
        if sex == "m":
            for z, y, x, l in ((-0.14, 0.13, 0.15, 0.09), (-0.05, 0.155, 0.185, 0.1), (0.05, 0.155, 0.185, 0.08), (0.14, 0.13, 0.15, 0.1)):
                m.capsule(H(x - 0.05 + low * 0.7, y + 0.03 - low * 1.5, z * 0.9), H(x + 0.035, y - l + low * 0.12, z * 1.15), 0.06 - low * 0.2, 0.018, "hair", k=0.02)
            if not hat or hat in ("goggles", "circlet", "band", "halo", "pactband", "eidolon", "opendoor", "quillcrown", "library", "cowlick", "herocap", "wonder", "cometband", "veilband", "sunburst", "trihalo", "voidcrown", "prismcrown", "spheres", "moontiara", "peacock", "catalyst"):
                for a, r_, y in ((2.2, 0.17, 0.2), (3.1, 0.2, 0.17), (4.0, 0.17, 0.2), (1.2, 0.12, 0.24), (5.0, 0.12, 0.24), (2.6, 0.12, 0.26), (3.7, 0.12, 0.26), (0.2, 0.09, 0.26)):
                    d = V(math.cos(a), 0.55, math.sin(a))
                    b = V(math.cos(a) * r_ * 0.8 - 0.03, y - 0.02, math.sin(a) * r_)
                    m.capsule(H(*b), H(*(b + d * 0.12)), 0.065, 0.012, "hair", k=0.02)
            for z in (-1, 1):
                m.capsule(H(0.07, 0.03, 0.21 * z), H(0.085, -0.09, 0.215 * z), 0.04, 0.012, "hair")
            m.capsule(H(-0.17, 0.0, 0), H(-0.16, -0.17, 0), 0.12, 0.05, "hair", k=0.03)
        else:
            for z, l in ((-0.13, 0.11), (-0.045, 0.085), (0.045, 0.085), (0.13, 0.11)):
                m.capsule(H(0.13 + low * 0.5, 0.17 - low * 1.5, z * 0.8), H(0.2 - abs(z) * 0.3, 0.14 - l + low * 0.12, z * 1.2), 0.062 - low * 0.2, 0.03, "hair", k=0.02)
            for z in (-1, 1):                              # side locks and long tails
                m.capsule(H(0.075, 0.05, 0.215 * z), H(0.07, -0.21, 0.205 * z), 0.045, 0.022, "hair")
            sw = J["p"]["sway"]
            if L.get("fhair", "long") == "long":
                m.capsule(H(-0.17, 0.02, 0), H(-0.2 - 0.1 * sw, -0.3, 0), 0.155, 0.11, "hair", k=0.04)
                m.capsule(H(-0.2 - 0.1 * sw, -0.3, 0), H(-0.2 - 0.22 * sw, -0.43, 0), 0.1, 0.03, "hair", k=0.04)
            elif L["fhair"] == "twin":
                for z in (-1, 1):
                    m.sphere(H(-0.07, 0.1, 0.23 * z), 0.05, "glow")
                    m.capsule(H(-0.09, 0.1, 0.27 * z), H(-0.15 - 0.1 * sw, -0.18, 0.33 * z), 0.085, 0.07, "hair", k=0.03)
                    m.capsule(H(-0.15 - 0.1 * sw, -0.18, 0.33 * z), H(-0.17 - 0.2 * sw, -0.36, 0.29 * z), 0.07, 0.015, "hair", k=0.03)
            elif L["fhair"] == "tail":
                m.sphere(H(-0.2, 0.16, 0), 0.055, "c1")
                m.capsule(H(-0.25, 0.16, 0), H(-0.36 - 0.05 * sw, -0.05, 0), 0.08, 0.075, "hair", k=0.03)
                m.capsule(H(-0.36 - 0.05 * sw, -0.05, 0), H(-0.33 - 0.2 * sw, -0.3, 0), 0.07, 0.015, "hair", k=0.03)
            else:
                m.capsule(H(-0.12, 0.0, 0), H(-0.12, -0.14, 0), 0.17, 0.14, "hair", k=0.04)
    hats(m, J, L, hat)


def hats(m, J, L, hat):
    H, Rh = J["H"], J["Rh"]
    up, fw = Rh @ Y, Rh @ V(1, 0, 0)
    if hat == "band":
        m.torus(H(-0.02, 0.09, 0), 0.222, 0.024, "c1", axis=Rh @ V(-0.12, 1, 0))
        m.box(H(0.212, 0.115, 0), (0.014, 0.034, 0.05), "metal", R=Rh, r=0.01)
        sw = J["p"]["sway"]
        m.capsule(H(-0.24, 0.06, 0.03), H(-0.36, -0.02 + 0.08 * sw, 0.07), 0.026, 0.018, "c1")
    elif hat == "winghelm":
        m.ellipsoid(H(-0.035, 0.075, 0), (0.25, 0.225, 0.256), "metal", R=Rh)
        m.torus(H(-0.02, 0.09, 0), 0.245, 0.022, "gold", axis=Rh @ V(-0.15, 1, 0))
        m.capsule(H(0.21, 0.12, 0), H(0.12, 0.3, 0), 0.03, 0.02, "gold")
        for z in (-1, 1):
            for q in range(3):
                m.capsule(H(-0.02 - 0.03 * q, 0.1 + 0.01 * q, 0.255 * z), H(-0.17 - 0.02 * q, 0.31 - 0.075 * q, 0.33 * z), 0.034, 0.012, "white", k=0.008)
            m.sphere(H(0.0, 0.1, 0.262 * z), 0.036, "glow")
    elif hat == "crownhelm":
        m.ellipsoid(H(-0.035, 0.075, 0), (0.252, 0.23, 0.258), "metal", R=Rh)
        m.torus(H(-0.02, 0.1, 0), 0.248, 0.026, "gold", axis=Rh @ V(-0.15, 1, 0))
        for a in (-0.9, -0.45, 0, 0.45, 0.9):
            h = 0.17 - 0.07 * abs(a)
            m.capsule(H(0.22 * math.cos(a), 0.13, 0.24 * math.sin(a)), H(0.2 * math.cos(a), 0.16 + h, 0.27 * math.sin(a)), 0.026, 0.006, "gold")
        m.sphere(H(0.235, 0.145, 0), 0.034, "glow")
        m.capsule(H(0.05, 0.3, 0), H(-0.28, 0.24, 0), 0.05, 0.05, "c1", k=0.02)
        m.capsule(H(-0.28, 0.24, 0), H(-0.38, -0.05, 0), 0.05, 0.02, "c1", k=0.02)
    elif hat == "witch":
        m.ellipsoid(H(-0.02, 0.13, 0), (0.37, 0.03, 0.37), "c1", R=Rh @ rot(pitch=0.08))
        m.cyl(H(-0.02, 0.13, 0), H(-0.05, 0.36, 0), 0.225, "c1", k=0.03, r2=0.12)
        m.capsule(H(-0.05, 0.35, 0), H(-0.19, 0.53, 0.02), 0.115, 0.03, "c1", k=0.04)
        m.capsule(H(-0.19, 0.53, 0.02), H(-0.31, 0.5, 0.04), 0.035, 0.015, "c1", k=0.02)
        m.cyl(H(-0.02, 0.145, 0), H(-0.026, 0.195, 0), 0.226, "gold", r2=0.213)
        m.sphere(H(0.205, 0.175, 0), 0.036, "glow")
    elif hat == "hornhat":
        m.ellipsoid(H(-0.02, 0.13, 0), (0.33, 0.032, 0.35), "c2", R=Rh @ rot(pitch=0.1))
        m.cyl(H(-0.02, 0.13, 0), H(-0.03, 0.27, 0), 0.235, "c1", k=0.02, r2=0.19)
        m.ellipsoid(H(-0.03, 0.27, 0), (0.19, 0.06, 0.19), "c1", k=0.02, R=Rh)
        m.cyl(H(-0.02, 0.145, 0), H(-0.024, 0.185, 0), 0.24, "gold", r2=0.232)
        for z in (-1, 1):
            m.capsule(H(0.0, 0.2, 0.2 * z), H(-0.03, 0.3, 0.36 * z), 0.045, 0.035, "metal", k=0.02)
            m.capsule(H(-0.03, 0.3, 0.36 * z), H(0.03, 0.47, 0.35 * z), 0.035, 0.008, "metal", k=0.02)
        m.sphere(H(0.21, 0.185, 0), 0.04, "glow")
    elif hat == "halocrown":
        m.torus(H(-0.02, 0.1, 0), 0.236, 0.02, "gold", axis=Rh @ V(-0.15, 1, 0))
        m.sphere(H(0.225, 0.135, 0), 0.034, "glow")
        m.torus(H(-0.1, 0.33, 0), 0.24, 0.018, "glow", axis=Rh @ V(-0.4, 1, 0))
        for a in range(6):
            t = a * math.pi / 3 + 0.5
            c = V(-0.1, 0.33, 0) + rot(pitch=0.38) @ V(math.cos(t) * 0.24, 0, math.sin(t) * 0.24)
            m.sphere(H(*c), 0.034, "gold")
    elif hat == "hood":
        m.ellipsoid(H(-0.05, 0.04, 0), (0.262, 0.262, 0.27), "c1", R=Rh)
        m.torus(H(0.075, 0.03, 0), 0.215, 0.04, "c1", k=0.03, axis=Rh @ V(1, 0.22, 0))
        m.capsule(H(-0.2, 0.17, 0), H(-0.33, 0.14, 0), 0.12, 0.03, "c1", k=0.05)
        m.torus(J["T"](0, 0.3, 0), 0.1, 0.045, "c1", k=0.03, axis=J["R"] @ Y)
    elif hat == "visor":
        m.torus(H(-0.01, 0.085, 0), 0.224, 0.026, "metal", axis=Rh @ V(-0.1, 1, 0))
        m.box(H(0.2, 0.09, 0), (0.03, 0.036, 0.13), "metal", R=Rh, r=0.02)
        m.box(H(0.222, 0.09, 0.03), (0.018, 0.022, 0.08), "glow", R=Rh, r=0.01)
        m.capsule(H(0.0, 0.09, 0.24), H(-0.06, 0.32, 0.27), 0.022, 0.01, "metal")
        m.sphere(H(-0.06, 0.33, 0.27), 0.024, "glow")
    elif hat == "featherhelm":
        m.ellipsoid(H(-0.04, 0.085, 0), (0.246, 0.215, 0.254), "c1", R=Rh)
        m.torus(H(-0.02, 0.085, 0), 0.24, 0.024, "gold", axis=Rh @ V(-0.15, 1, 0))
        m.box(H(0.215, 0.09, 0), (0.026, 0.03, 0.12), "glow", R=Rh, r=0.015)
        for z in (-1, 1):
            for q in range(3):
                m.capsule(H(-0.06, 0.12 - 0.03 * q, 0.24 * z), H(-0.3 + 0.03 * q, 0.38 - 0.13 * q, 0.33 * z), 0.03, 0.008, "gold" if q == 0 else "white")
    elif hat == "bandana":
        m.ellipsoid(H(-0.035, 0.085, 0), (0.242, 0.205, 0.25), "c1", R=Rh)
        m.capsule(H(-0.25, 0.04, 0), H(-0.36, -0.07, 0.06), 0.035, 0.015, "c1")
        m.capsule(H(-0.25, 0.04, 0), H(-0.37, 0.0, -0.05), 0.035, 0.015, "c1")
    elif hat == "phasehood":
        m.ellipsoid(H(-0.05, 0.045, 0), (0.262, 0.262, 0.27), "c1", R=Rh)
        m.torus(H(0.08, 0.03, 0), 0.215, 0.038, "c2", k=0.02, axis=Rh @ V(1, 0.22, 0))
        for z in (-1, 1):
            m.capsule(H(-0.02, 0.24, 0.13 * z), H(-0.07, 0.4, 0.2 * z), 0.06, 0.01, "c1", k=0.03)
        m.box(H(0.225, 0.13, 0), (0.014, 0.028, 0.028), "glow", R=Rh @ rot(roll=0.78), r=0.005)
    elif hat == "reaper":
        m.ellipsoid(H(-0.05, 0.05, 0), (0.262, 0.265, 0.27), "c1", R=Rh)
        m.torus(H(0.08, 0.03, 0), 0.216, 0.036, "gold", k=0.0, axis=Rh @ V(1, 0.22, 0))
        for z in (-1, 1):
            m.capsule(H(0.05, 0.2, 0.16 * z), H(0.0, 0.36, 0.3 * z), 0.05, 0.036, "metal", k=0.02)
            m.capsule(H(0.0, 0.36, 0.3 * z), H(0.12, 0.52, 0.27 * z), 0.036, 0.006, "metal", k=0.02)
        m.sphere(H(0.215, 0.16, 0), 0.034, "glow")
    elif hat == "veil":
        m.ellipsoid(H(-0.05, 0.07, 0), (0.252, 0.235, 0.262), "c1", R=Rh)
        m.torus(H(-0.02, 0.095, 0), 0.24, 0.022, "gold", axis=Rh @ V(-0.2, 1, 0))
        sw = J["p"]["sway"]
        m.capsule(H(-0.17, 0.02, 0), H(-0.23 - 0.1 * sw, -0.33, 0), 0.17, 0.15, "c1", k=0.05)
        m.box(H(0.215, 0.135, 0), (0.012, 0.045, 0.014), "gold", R=Rh, r=0.004)
        m.box(H(0.215, 0.145, 0), (0.012, 0.014, 0.036), "gold", R=Rh, r=0.004)
    elif hat == "mitre":
        m.cyl(H(-0.03, 0.1, 0), H(-0.03, 0.24, 0), 0.246, "c1", r2=0.225)
        m.ellipsoid(H(-0.03, 0.24, 0), (0.17, 0.22, 0.225), "c1", k=0.03, R=Rh)
        m.cyl(H(-0.03, 0.1, 0), H(-0.03, 0.145, 0), 0.252, "gold", r2=0.249)
        m.box(H(0.165, 0.27, 0), (0.02, 0.095, 0.018), "gold", R=Rh @ rot(pitch=0.25), r=0.004)
        m.box(H(0.168, 0.29, 0), (0.02, 0.018, 0.06), "gold", R=Rh @ rot(pitch=0.25), r=0.004)
        m.torus(H(-0.18, 0.13, 0), 0.32, 0.016, "glow", axis=Rh @ V(1, 0.1, 0))
    elif hat == "halo":
        m.torus(H(-0.02, 0.1, 0), 0.236, 0.022, "gold", axis=Rh @ V(-0.15, 1, 0))
        m.sphere(H(0.225, 0.135, 0), 0.036, "glow")
        for z in (-1, 1):
            m.capsule(H(0.02, 0.12, 0.24 * z), H(-0.12, 0.26, 0.32 * z), 0.034, 0.01, "white")
        m.torus(H(-0.22, 0.12, 0), 0.36, 0.022, "glow", axis=Rh @ V(1, 0.1, 0))
        for a in range(8):
            t = a * math.pi / 4
            m.capsule(H(-0.22, 0.12 + 0.36 * math.sin(t), 0.36 * math.cos(t)), H(-0.225, 0.12 + 0.44 * math.sin(t), 0.44 * math.cos(t)), 0.02, 0.006, "gold")
    elif hat == "goggles":
        m.torus(H(-0.01, 0.13, 0), 0.222, 0.024, "leather", axis=Rh @ V(-0.2, 1, 0))
        for z in (-1, 1):
            m.cyl(H(0.17, 0.155, 0.075 * z), H(0.245, 0.175, 0.08 * z), 0.062, "metal")
            m.cyl(H(0.2, 0.163, 0.076 * z), H(0.252, 0.177, 0.08 * z), 0.042, "glow")
    elif hat == "hardhat":
        m.ellipsoid(H(-0.03, 0.09, 0), (0.256, 0.225, 0.262), "c1", R=Rh)
        m.ellipsoid(H(0.06, 0.1, 0), (0.25, 0.022, 0.24), "c1", R=Rh @ rot(pitch=-0.05))
        m.capsule(H(0.14, 0.25, 0), H(-0.24, 0.2, 0), 0.05, None, "metal")
        m.cyl(H(0.17, 0.2, 0), H(0.245, 0.215, 0), 0.055, "metal")
        m.cyl(H(0.19, 0.2, 0), H(0.252, 0.217, 0), 0.038, "glow")
        for z in (-1, 1):
            m.cyl(H(0, 0.02, 0.23 * z), H(0, 0.02, 0.28 * z), 0.07, "metal")
    elif hat == "mechhelm":
        m.ellipsoid(H(-0.03, 0.085, 0), (0.262, 0.235, 0.268), "c1", R=Rh)
        m.box(H(-0.03, 0.27, 0), (0.17, 0.05, 0.05), "metal", R=Rh, r=0.025)
        m.box(H(0.2, 0.13, 0), (0.05, 0.03, 0.17), "metal", R=Rh, r=0.02)
        m.box(H(0.235, 0.13, 0), (0.025, 0.014, 0.12), "glow", R=Rh, r=0.008)
        for z in (-1, 1):
            m.cyl(H(0, 0.03, 0.235 * z), H(0, 0.03, 0.3 * z), 0.08, "metal")
            m.cyl(H(0, 0.03, 0.25 * z), H(0, 0.03, 0.31 * z), 0.045, "glow")
            m.capsule(H(-0.05, 0.1, 0.28 * z), H(-0.14, 0.42, 0.3 * z), 0.024, 0.01, "metal")
    elif hat == "plume":                                  # a wide troubadour's cap with one long feather
        m.ellipsoid(H(-0.03, 0.12, 0.02), (0.3, 0.05, 0.3), "c1", R=Rh @ rot(roll=0.16))
        m.ellipsoid(H(-0.05, 0.19, 0.03), (0.24, 0.12, 0.25), "c1", k=0.03, R=Rh @ rot(roll=0.12))
        m.torus(H(-0.02, 0.12, 0.01), 0.236, 0.022, "gold", axis=Rh @ V(-0.1, 1, 0.12))
        sw = J["p"]["sway"]
        prev = H(0.1, 0.17, -0.2)
        for q in range(1, 7):
            f = q / 6
            e = H(0.1 - 0.5 * f - 0.08 * sw * f, 0.17 + 0.32 * math.sin(f * 2.1), -0.2 - 0.12 * f)
            m.capsule(prev, e, 0.03 + 0.028 * math.sin(f * 3.0), 0.03 + 0.028 * math.sin(min(1, f + 0.16) * 3.0), "white" if q < 6 else "glow", k=0.01)
            prev = e
        m.sphere(H(0.12, 0.17, -0.2), 0.034, "glow")
    elif hat == "headset":                                # stage headphones with resonator fins
        m.torus(H(-0.02, 0.05, 0), 0.25, 0.028, "metal", axis=Rh @ V(1, 0, 0))
        for z in (-1, 1):
            m.cyl(H(-0.01, 0.0, 0.22 * z), H(-0.01, 0.0, 0.305 * z), 0.095, "c2")
            m.cyl(H(-0.01, 0.0, 0.3 * z), H(-0.01, 0.0, 0.325 * z), 0.066, "glow")
            m.capsule(H(-0.04, 0.09, 0.29 * z), H(-0.17, 0.35, 0.34 * z), 0.036, 0.008, "c1", k=0.01)
            m.capsule(H(-0.08, 0.05, 0.29 * z), H(-0.24, 0.2, 0.35 * z), 0.03, 0.008, "glow", k=0.01)
        m.box(H(0.21, 0.13, 0), (0.02, 0.022, 0.15), "metal", R=Rh, r=0.01)
        m.capsule(H(0.05, -0.05, 0.27), H(0.2, -0.13, 0.13), 0.014, None, "metal")
        m.sphere(H(0.21, -0.135, 0.12), 0.026, "glow")
    elif hat == "starcrown":                              # a ring of singing stars
        m.torus(H(-0.02, 0.11, 0), 0.24, 0.022, "gold", axis=Rh @ V(-0.15, 1, 0))
        t0 = J["p"]["sway"] * 0.6
        for a in range(7):
            t = a * 2 * math.pi / 7 + t0
            c = H(-0.06 + 0.33 * math.cos(t), 0.27 + 0.05 * math.sin(2 * t), 0.33 * math.sin(t))
            m.sphere(c, 0.034, "glow")
            for d_ in (Rh @ Y, Rh @ V(-math.sin(t), 0, math.cos(t))):
                m.capsule(c, c + d_ * 0.075, 0.018, 0.003, "gold")
                m.capsule(c, c - d_ * 0.075, 0.018, 0.003, "gold")
        for z in (-1, 1):
            m.capsule(H(-0.02, 0.1, 0.24 * z), H(-0.2, 0.36, 0.38 * z), 0.05, 0.01, "white", k=0.02)
            m.capsule(H(-0.05, 0.07, 0.24 * z), H(-0.26, 0.22, 0.38 * z), 0.042, 0.01, "white", k=0.02)
        m.sphere(H(0.22, 0.15, 0), 0.036, "glow")
    elif hat == "foxhood":                                # fur hood with ears
        m.ellipsoid(H(-0.05, 0.045, 0), (0.262, 0.262, 0.27), "c1", R=Rh)
        m.torus(H(0.075, 0.03, 0), 0.217, 0.044, "white", k=0.02, axis=Rh @ V(1, 0.22, 0))
        for z in (-1, 1):
            m.cyl(H(-0.02, 0.2, 0.14 * z), H(-0.05, 0.43, 0.2 * z), 0.092, "c1", k=0.02, r2=0.012)
            m.cyl(H(0.025, 0.21, 0.142 * z), H(-0.01, 0.38, 0.19 * z), 0.054, "c2", r2=0.01)
        m.sphere(H(0.235, 0.17, 0), 0.028, "glow")
    elif hat == "antlers":                                # living antlers on a circlet of leaves
        m.torus(H(-0.02, 0.1, 0), 0.24, 0.03, "c1", axis=Rh @ V(-0.12, 1, 0))
        for a in range(9):
            t = a * 2 * math.pi / 9
            m.ellipsoid(H(-0.02 + 0.25 * math.cos(t), 0.12, 0.25 * math.sin(t)), (0.05, 0.022, 0.034), "c1" if a % 2 else "c2", R=Rh @ rot(yaw=-t))
        for z in (-1, 1):
            b = [H(0.0, 0.17, 0.14 * z), H(-0.06, 0.33, 0.26 * z), H(-0.04, 0.5, 0.3 * z)]
            m.capsule(b[0], b[1], 0.034, 0.028, "leather", k=0.01)
            m.capsule(b[1], b[2], 0.028, 0.01, "leather", k=0.01)
            m.capsule(b[1], H(0.08, 0.44, 0.31 * z), 0.022, 0.008, "leather", k=0.01)
            m.capsule(H(-0.05, 0.42, 0.285 * z), H(-0.17, 0.52, 0.34 * z), 0.02, 0.008, "leather", k=0.01)
            m.sphere(b[2], 0.03, "glow")
        m.sphere(H(0.225, 0.13, 0), 0.034, "glow")
    elif hat == "astralhorns":                            # antlers grown out of starlight, and a veil
        m.ellipsoid(H(-0.05, 0.07, 0), (0.252, 0.24, 0.262), "c1", R=Rh)
        m.torus(H(-0.02, 0.1, 0), 0.246, 0.024, "gold", axis=Rh @ V(-0.18, 1, 0))
        sw = J["p"]["sway"]
        m.capsule(H(-0.17, 0.02, 0), H(-0.24 - 0.1 * sw, -0.32, 0), 0.17, 0.16, "c1", k=0.05)
        for z in (-1, 1):
            b = [H(0.0, 0.19, 0.14 * z), H(-0.07, 0.38, 0.29 * z), H(0.0, 0.6, 0.31 * z)]
            m.capsule(b[0], b[1], 0.038, 0.032, "gold", k=0.01)
            m.capsule(b[1], b[2], 0.032, 0.008, "glow", k=0.01)
            for f, dx, dy in ((0.15, 0.15, 0.1), (0.5, -0.14, 0.1), (0.75, 0.11, 0.06)):
                c = b[1] + (b[2] - b[1]) * f
                m.capsule(c, c + Rh @ V(dx, dy, 0.05 * z), 0.022, 0.006, "glow", k=0.01)
        m.sphere(H(0.225, 0.15, 0), 0.038, "glow")
    elif hat == "cap":
        m.ellipsoid(H(-0.03, 0.085, 0), (0.25, 0.22, 0.258), "c1", R=Rh)
        m.ellipsoid(H(0.17, 0.1, 0), (0.14, 0.02, 0.16), "c2", R=Rh @ rot(pitch=-0.1))
        m.box(H(0.21, 0.17, 0), (0.014, 0.034, 0.04), "gold", R=Rh, r=0.01)
    elif hat == "fullhelm":
        m.ellipsoid(H(-0.01, 0.02, 0), (0.262, 0.262, 0.262), "metal", R=Rh)
        m.ellipsoid(H(0.06, 0.0, 0), (0.215, 0.15, 0.215), "visor", R=Rh)
        m.torus(H(-0.01, -0.2, 0), 0.16, 0.035, "c1", axis=Rh @ Y)
    elif hat:
        if not hides.hat(m, J, L, hat) and not irons.hat(m, J, L, hat):
            regalia.hat(m, J, L, hat)


def back(m, J, L):
    R, T = J["R"], J["T"]
    kind, sw = L.get("back"), J["p"]["sway"]
    sit = J["p"].get("sit")
    if kind in ("cape", "longcape", "ragged"):
        n = 6
        ln = {"cape": 0.4, "longcape": 0.52, "ragged": 0.46}[kind]
        bot = 0.06
        prev = T(-0.1, 0.3, 0)
        for i in range(1, n + 1):
            f = i / n
            y = max(bot, prev[1] - ln / n)
            q = V(T(-0.12, 0.3, 0)[0] - 0.05 * f - 0.3 * sw * f ** 1.5 - (0.14 * f if sit else 0), y, T(0, 0.3, 0)[2])
            mid = (prev + q) / 2
            dv = unit(q - prev)
            z = R @ V(0, 0, 1)
            F = np.stack([dv, unit(np.cross(z, dv)), z], 1).astype(f32)
            m.ellipsoid(mid, (ln / n * 0.95, 0.035, 0.13 + 0.07 * f), L.get("cape", "c1"), k=0.03, R=F)
            prev = q
        if kind == "longcape":
            m.ellipsoid(prev + V(0, 0.012, 0), (0.03, 0.022, 0.205), "gold", R=R)
        if kind == "ragged":
            for z in (-0.16, -0.06, 0.05, 0.15):
                m.capsule(prev + V(0, 0.02, z), prev + V(-0.05 - 0.08 * sw, -0.05 + (0.03 if z > 0 else 0), z * 1.25), 0.05, 0.01, L.get("cape", "c1"), k=0.02)
        for z in (-1, 1):
            m.sphere(T(0.06, 0.31, 0.1 * z), 0.03, "gold")
    elif kind == "quiver":
        a, b = T(-0.14, 0.02, -0.08), T(-0.16, 0.34, 0.1)
        m.cyl(a, b, 0.058, "leather", r2=0.066)
        m.torus(b, 0.064, 0.012, "gold", axis=b - a)
        for q in (-0.03, 0.0, 0.03):
            e = b + (b - a) * 0.26 + V(q, 0, q)
            m.capsule(b, e, 0.01, None, "metal")
            m.ellipsoid(e, (0.045, 0.022, 0.012), "glow", R=basis(b - a))
    elif kind == "railpack":
        a, b = T(-0.15, 0.0, -0.09), T(-0.17, 0.38, 0.1)
        m.cyl(a, b, 0.062, "metal")
        for f in (0.2, 0.5, 0.8):
            m.torus(a + (b - a) * f, 0.064, 0.016, "glow", axis=b - a)
        for z in (-1, 1):
            m.capsule(T(-0.12, 0.25, 0.08 * z), T(-0.25 - 0.05 * sw, 0.02, 0.26 * z), 0.05, 0.02, "c1", k=0.02)
    elif kind in ("wings", "mechwings"):
        flap = 0.12 * math.sin(2 * math.pi * sw) + 0.25 * sw
        for z in (-1, 1):
            root = T(-0.12, 0.26, 0.05 * z)
            elbow = T(-0.24, 0.46 + flap * 0.4, 0.26 * z)
            m.capsule(root, elbow, 0.035, 0.03, "gold")
            for q in range(5):
                f = q / 4
                s0 = root + (elbow - root) * (0.35 + 0.65 * f)
                tip = s0 + R @ V(-0.1 - 0.05 * f, -0.36 + 0.36 * f + flap * 0.3, (0.04 + 0.2 * f) * z)
                m.ellipsoid((s0 + tip) / 2, (np.linalg.norm(tip - s0) / 2 + 0.02, 0.018, 0.045), "white" if kind == "wings" else ("c1" if q % 2 else "metal"), R=basis(tip - s0, R @ V(1, 0, 0)))
                m.sphere(tip, 0.02, "glow")
    elif kind == "pack":
        m.box(T(-0.17, 0.17, 0), (0.07, 0.12, 0.11), "leather", R=R, r=0.03)
        m.box(T(-0.17, 0.27, 0), (0.078, 0.03, 0.118), "c1", R=R, r=0.02)
        m.capsule(T(-0.17, 0.33, -0.13), T(-0.17, 0.33, 0.13), 0.04, None, "c2")
        m.sphere(T(-0.245, 0.14, 0), 0.03, "gold")
    elif kind == "boiler":
        m.cyl(T(-0.18, 0.04, 0), T(-0.18, 0.32, 0), 0.105, "c1")
        m.torus(T(-0.18, 0.1, 0), 0.105, 0.018, "metal", axis=R @ Y)
        m.torus(T(-0.18, 0.27, 0), 0.105, 0.018, "metal", axis=R @ Y)
        m.sphere(T(-0.285, 0.18, 0), 0.042, "glow")
        for z in (-1, 1):
            m.cyl(T(-0.19, 0.28, 0.08 * z), T(-0.22, 0.5, 0.11 * z), 0.032, "metal", r2=0.038)
            m.sphere(T(-0.222, 0.5, 0.11 * z), 0.03, "glow")
    elif kind == "titan":
        m.box(T(-0.19, 0.2, 0), (0.09, 0.15, 0.14), "c1", R=R, r=0.04)
        m.sphere(T(-0.28, 0.2, 0), 0.06, "glow")
        m.torus(T(-0.28, 0.2, 0), 0.068, 0.018, "metal", axis=R @ V(1, 0, 0))
        for z in (-1, 1):
            a, b, c = T(-0.2, 0.3, 0.12 * z), T(-0.24, 0.52, 0.3 * z), T(-0.02, 0.6, 0.36 * z)
            m.capsule(a, b, 0.042, 0.036, "metal")
            m.capsule(b, c, 0.036, 0.03, "metal")
            m.sphere(b, 0.052, "c1")
            m.box(c, (0.07, 0.045, 0.045), "c1", R=R, r=0.02)
            m.sphere(c + R @ V(0.075, 0, 0), 0.028, "glow")
    elif kind and not hides.back(m, J, L, kind) and not irons.back(m, J, L, kind):
        regalia.back(m, J, L, kind)
    for e in L.get("extra", ()):
        if not hides.extra(m, J, L, e) and not irons.extra(m, J, L, e):
            regalia.extra(m, J, L, e)


def arms_items(m, J, L):
    w, o = L.get("weapon"), L.get("off")
    hn, d = J["hnr"], J["wd"]
    side = unit(np.cross(d, V(0, 0, 1)) if abs(d[2]) < 0.9 else np.cross(d, Y))
    F = np.stack([d, side, np.cross(d, side)], 1).astype(f32)
    if w == "sword":
        m.capsule(hn - d * 0.06, hn + d * 0.05, 0.02, None, "leather")
        m.box(hn + d * 0.06, (0.016, 0.085, 0.022), "gold", R=F, r=0.008)
        m.box(hn + d * 0.25, (0.19, 0.034, 0.012), "blade", R=F, r=0.006)
        m.ellipsoid(hn + d * 0.43, (0.06, 0.034, 0.012), "blade", R=F)
    elif w == "runesword":
        m.capsule(hn - d * 0.07, hn + d * 0.05, 0.021, None, "leather")
        m.sphere(hn - d * 0.08, 0.03, "gold")
        m.box(hn + d * 0.065, (0.02, 0.105, 0.026), "gold", R=F, r=0.008)
        m.box(hn + d * 0.3, (0.235, 0.044, 0.013), "blade", R=F, r=0.006)
        m.ellipsoid(hn + d * 0.53, (0.08, 0.044, 0.013), "blade", R=F)
        m.box(hn + d * 0.29, (0.2, 0.013, 0.02), "glow", R=F, r=0.005)
    elif w == "starblade":
        m.capsule(hn - d * 0.09, hn + d * 0.05, 0.022, None, "c2")
        m.sphere(hn - d * 0.1, 0.034, "glow")
        m.box(hn + d * 0.07, (0.03, 0.12, 0.03), "gold", R=F, r=0.01)
        for z in (-1, 1):
            m.capsule(hn + d * 0.07 + side * 0.11 * z, hn + d * 0.17 + side * 0.13 * z, 0.022, 0.006, "gold")
        m.box(hn + d * 0.36, (0.28, 0.06, 0.014), "glow", R=F, r=0.006)
        m.ellipsoid(hn + d * 0.63, (0.1, 0.06, 0.014), "glow", R=F)
        m.box(hn + d * 0.34, (0.27, 0.026, 0.022), "blade", R=F, r=0.006)
    elif w == "staff":
        m.capsule(hn - d * 0.3, hn + d * 0.36, 0.019, 0.022, "wood")
        m.torus(hn + d * 0.43, 0.065, 0.018, "wood", axis=np.cross(d, side))
        m.sphere(hn + d * 0.43, 0.048, "glow")
    elif w == "voidstaff":
        m.capsule(hn - d * 0.32, hn + d * 0.38, 0.02, 0.024, "metal")
        m.sphere(hn + d * 0.5, 0.065, "glow")
        for z in (-1, 1):
            m.capsule(hn + d * 0.37, hn + d * 0.45 + side * 0.11 * z, 0.026, 0.02, "gold", k=0.01)
            m.capsule(hn + d * 0.45 + side * 0.11 * z, hn + d * 0.6 + side * 0.06 * z, 0.02, 0.005, "gold", k=0.01)
        m.torus(hn + d * 0.2, 0.026, 0.014, "gold", axis=d)
    elif w == "singularity":
        m.capsule(hn - d * 0.34, hn + d * 0.38, 0.02, 0.026, "c2")
        m.torus(hn + d * 0.2, 0.028, 0.015, "gold", axis=d)
        c = hn + d * 0.53
        m.sphere(c, 0.07, "visor")
        m.torus(c, 0.12, 0.018, "glow", axis=d + side * 0.5)
        m.torus(c, 0.15, 0.01, "gold", axis=np.cross(d, side) + d * 0.3)
    elif w in ("cross", "sunstaff", "archstaff"):
        big = {"cross": 0, "sunstaff": 1, "archstaff": 2}[w]
        m.capsule(hn - d * 0.3, hn + d * (0.36 + 0.03 * big), 0.018 + 0.002 * big, None, "white" if big else "wood")
        c = hn + d * (0.42 + 0.05 * big)
        if big == 0:
            m.box(c, (0.09, 0.02, 0.02), "gold", R=F, r=0.006)
            m.box(c + d * 0.02, (0.02, 0.07, 0.02), "gold", R=F, r=0.006)
            m.sphere(c + d * 0.02, 0.028, "glow")
        else:
            m.torus(c, 0.085 + 0.02 * big, 0.018, "gold", axis=np.cross(d, side))
            m.sphere(c, 0.045 + 0.008 * big, "glow")
            for a in range(4 + 4 * (big - 1)):
                t = a * 2 * math.pi / (4 + 4 * (big - 1))
                e = d * math.cos(t) + side * math.sin(t)
                m.capsule(c + e * 0.1, c + e * (0.16 + 0.03 * big), 0.018, 0.005, "gold")
    elif w in ("wrench", "hammer", "titanhammer"):
        m.capsule(hn - d * 0.12, hn + d * 0.32, 0.021, None, "leather" if w != "titanhammer" else "c2")
        c = hn + d * 0.36
        if w == "wrench":
            m.capsule(hn + d * 0.05, hn + d * 0.32, 0.026, None, "metal")
            m.sphere(c, 0.07, "metal")
            for z in (-1, 1):
                m.box(c + d * 0.065 + side * 0.042 * z, (0.045, 0.02, 0.026), "metal", R=F, r=0.008)
        elif w == "hammer":
            m.box(c, (0.075, 0.13, 0.075), "metal", R=F, r=0.02)
            m.box(c + side * 0.12, (0.085, 0.03, 0.085), "c1", R=F, r=0.015)
            m.box(c - side * 0.12, (0.085, 0.03, 0.085), "c1", R=F, r=0.015)
            m.box(c, (0.08, 0.022, 0.08), "glow", R=F, r=0.008)
        else:
            c = hn + d * 0.4
            m.box(c, (0.105, 0.17, 0.1), "metal", R=F, r=0.03)
            m.box(c + side * 0.17, (0.12, 0.035, 0.115), "gold", R=F, r=0.02)
            m.cyl(c - side * 0.13, c - side * 0.23, 0.08, "c1", r2=0.055)
            m.sphere(c - side * 0.235, 0.05, "glow")
            m.box(c, (0.112, 0.03, 0.107), "glow", R=F, r=0.01)
    if w in ("lute", "resonator", "starlyre"):            # held across the body: right hand on the strings, left on the neck
        hr, hl = J["hnr"], J["hnl"]
        n = unit(hl - hr)
        fw = unit(J["R"] @ V(1, 0.1, 0) - n * float(np.dot(J["R"] @ V(1, 0.1, 0), n)))
        sd = np.cross(n, fw)
        B = np.stack([n, fw, sd], 1).astype(f32)
        c = hr - n * 0.03 - fw * 0.035
        head_ = hl + n * 0.15
        if w == "lute":
            m.ellipsoid(c, (0.15, 0.062, 0.115), "wood", R=B)
            m.ellipsoid(c + fw * 0.026, (0.132, 0.045, 0.098), "leather", R=B)
            m.cyl(c + fw * 0.066 + n * 0.03, c + fw * 0.074 + n * 0.03, 0.034, "visor")
            m.capsule(c + n * 0.12, head_, 0.022, None, "wood")
            m.box(head_ + n * 0.03 - fw * 0.02, (0.05, 0.018, 0.035), "c2", R=B, r=0.008)
        elif w == "resonator":
            for z in (-1, 1):
                m.capsule(c, c + n * 0.13 + sd * 0.1 * z, 0.062, 0.02, "c2", k=0.02)
                m.capsule(c, c - n * 0.13 + sd * 0.11 * z, 0.066, 0.02, "c2", k=0.02)
            m.box(c + fw * 0.05, (0.09, 0.016, 0.03), "metal", R=B, r=0.008)
            m.sphere(c + fw * 0.055, 0.036, "glow")
            m.capsule(c + n * 0.08, head_ + n * 0.02, 0.024, None, "metal")
            m.box(head_ + n * 0.05, (0.06, 0.02, 0.03), "c2", R=B, r=0.008)
            for q in range(4):
                m.sphere(c + n * (0.13 + 0.055 * q) + fw * 0.026, 0.013, "glow")
        else:
            prev = None
            for q in range(13):                           # a crescent moon strung with light
                a = 0.75 + q * 0.4
                e = c + n * (0.02 - 0.19 * math.cos(a)) * -1 + sd * 0.19 * math.sin(a)
                if prev is not None:
                    m.capsule(prev, e, 0.02 + 0.028 * math.sin(max(0, (q - 1) / 12) * 3.14), 0.02 + 0.028 * math.sin(q / 12 * 3.14), "gold", k=0.01)
                prev = e
            m.capsule(c - n * 0.15, head_ + n * 0.04, 0.02, 0.016, "white")
            for z in (-0.05, 0, 0.05):
                m.capsule(c - n * 0.15 + sd * z + fw * 0.02, head_ + sd * z * 0.3 + fw * 0.02, 0.009, None, "glow")
            m.sphere(head_ + n * 0.07, 0.04, "glow")
            for a in range(4):
                e = n * math.cos(a * 1.571) + sd * math.sin(a * 1.571)
                m.capsule(head_ + n * 0.07, head_ + n * 0.07 + e * 0.1, 0.02, 0.003, "gold")
    if w in ("bellcrook", "spiritbell", "astralcrook"):
        big = {"bellcrook": 0, "spiritbell": 1, "astralcrook": 2}[w]
        mat = ("wood", "leather", "gold")[big]
        ln = 0.36 + 0.05 * big
        m.capsule(hn - d * 0.32, hn + d * ln, 0.019 + 0.002 * big, None, mat)
        fwd = unit(J["R"] @ V(0.25, 0, 1) - d * float(np.dot(J["R"] @ V(0.25, 0, 1), d)))  # hooks outwards, clear of the face
        r = 0.09 + 0.02 * big
        o_ = hn + d * ln + fwd * r
        prev = hn + d * ln
        for q in range(1, 9):                             # the crook
            a = math.pi - q * (0.42 + 0.02 * big)
            e = o_ + fwd * r * math.cos(a) + d * r * 1.15 * math.sin(a)
            m.capsule(prev, e, 0.021, 0.02, mat, k=0.004)
            prev = e
        b = prev - V(0, 0.05, 0)
        if big < 2:
            m.capsule(prev, b, 0.009, None, "gold")
            m.cyl(b, b - V(0, 0.085 + 0.02 * big, 0), 0.022, "gold", r2=0.062 + 0.012 * big)
            m.sphere(b - V(0, 0.1 + 0.02 * big, 0), 0.026, "glow")
        if big:
            m.sphere(o_ if big == 2 else hn + d * (ln - 0.05), 0.056 if big == 2 else 0.034, "glow")
            m.torus(o_ if big == 2 else hn + d * (ln - 0.05), 0.085 if big == 2 else 0.05, 0.012, "gold" if big == 1 else "white", axis=d + fwd * 0.6)
        if big == 0:
            m.capsule(hn + d * 0.2, hn + d * 0.1 - fwd * 0.07, 0.024, 0.006, "c1")
    if w in ("bow", "railbow", "starbow"):
        hn, d = J["hnl"], J["ld"]
        fw = unit(V(1, 0, 0) - d * d[0])
        ln, n = {"bow": 0.3, "railbow": 0.35, "starbow": 0.42}[w], 5
        mat = {"bow": "wood", "railbow": "metal", "starbow": "gold"}[w]
        draw = J["p"]["draw"]
        tips = []
        for z in (-1, 1):
            prev = hn + fw * 0.04
            for i in range(1, n + 1):
                f = i / n
                q = hn + d * ln * f * z + fw * (0.04 - (0.13 + 0.05 * draw) * f * f)
                m.capsule(prev, q, 0.024 - 0.008 * f, None, mat)
                prev = q
            tips.append(prev)
            if w != "bow":
                m.box(hn + d * ln * 0.45 * z + fw * 0.045, (0.075, 0.03, 0.026), "c1", R=basis(d, fw), r=0.012)
                m.sphere(hn + d * ln * 0.75 * z + fw * 0.01, 0.026, "glow")
            if w == "starbow":
                m.capsule(prev, prev + d * 0.12 * z + fw * 0.09, 0.022, 0.005, "white")
        nock = (tips[0] + tips[1]) / 2 if draw <= 0 else J["hnr"]
        for t in tips:
            m.capsule(t, nock, 0.008, None, "white" if w == "bow" else "glow")
        if draw > 0:
            tip = hn + fw * 0.2
            m.capsule(nock, tip, 0.011, None, "wood" if w == "bow" else "glow")
            m.sphere(tip, 0.026, "metal" if w == "bow" else "glow")
    if w in ("daggers", "phase", "eclipse"):
        for hn, d in ((J["hnr"], J["wd"]), (J["hnl"], J["ld"])):
            side = unit(np.cross(d, V(0, 0, 1)) if abs(d[2]) < 0.9 else np.cross(d, Y))
            F = np.stack([d, side, np.cross(d, side)], 1).astype(f32)
            m.capsule(hn - d * 0.05, hn + d * 0.04, 0.02, None, "leather")
            m.box(hn + d * 0.05, (0.014, 0.05, 0.02), "gold", R=F, r=0.006)
            if w == "daggers":
                m.ellipsoid(hn + d * 0.16, (0.13, 0.03, 0.011), "blade", R=F)
            elif w == "phase":
                m.ellipsoid(hn + d * 0.2, (0.17, 0.034, 0.012), "glow", R=F)
                m.box(hn + d * 0.12, (0.07, 0.014, 0.018), "blade", R=F, r=0.005)
            else:
                prev = hn + d * 0.05
                for i in range(1, 7):
                    f = i / 6
                    q = hn + d * (0.05 + 0.36 * f - 0.08 * f * f) + side * (0.2 * f * f)
                    m.capsule(prev, q, 0.036 * (1.1 - f) + 0.006, 0.036 * (1.1 - f), "glow" if i > 1 else "metal", k=0.01)
                    prev = q
    hl = J["hnl"]
    if o in ("buckler", "kite", "tower"):
        fc = unit(J["ld"] + V(0, 0.1, 0))
        c = hl + fc * 0.06
        Fs = basis(fc)
        if o == "buckler":
            m.ellipsoid(c - fc * 0.006, (0.02, 0.165, 0.165), "metal", R=Fs)
            m.ellipsoid(c, (0.026, 0.14, 0.14), "c1", R=Fs)
            m.sphere(c + fc * 0.018, 0.045, "glow")
        elif o == "kite":
            m.ellipsoid(c + V(0, 0.03, 0), (0.028, 0.17, 0.165), "gold", R=Fs)
            m.capsule(c + V(0, 0.02, 0), c - V(0, 0.2, 0), 0.05, 0.01, "gold", k=0.1)
            m.ellipsoid(c + fc * 0.012 + V(0, 0.03, 0), (0.03, 0.145, 0.138), "metal", R=Fs)
            m.box(c + fc * 0.036 + V(0, 0.0, 0), (0.012, 0.14, 0.02), "c1", R=Fs, r=0.005)
            m.box(c + fc * 0.036 + V(0, 0.05, 0), (0.012, 0.02, 0.1), "c1", R=Fs, r=0.005)
            m.sphere(c + fc * 0.045 + V(0, 0.05, 0), 0.034, "glow")
        else:
            m.box(c, (0.022, 0.25, 0.165), "gold", R=Fs, r=0.02)
            m.box(c + fc * 0.012, (0.022, 0.225, 0.14), "metal", R=Fs, r=0.02)
            m.box(c + fc * 0.026, (0.014, 0.19, 0.03), "glow", R=Fs, r=0.006)
            m.box(c + fc * 0.026 + V(0, 0.06, 0), (0.014, 0.03, 0.1), "glow", R=Fs, r=0.006)
    elif o in ("tome", "relic"):
        c = hl + V(0.05, 0.09, 0)
        for z in (-1, 1):
            m.box(c + V(0, 0, 0.05 * z), (0.065, 0.016, 0.05), "c2" if o == "tome" else "gold", R=rot(roll=-0.35 * z), r=0.006)
            m.box(c + V(0, 0.018, 0.048 * z), (0.055, 0.012, 0.042), "white", R=rot(roll=-0.35 * z), r=0.006)
        if o == "relic":
            m.sphere(c + V(0, 0.1, 0), 0.04, "glow")
    elif o == "orbs":
        for a in range(3):
            t = a * 2 * math.pi / 3 + J["p"]["sway"] * 2
            m.sphere(J["T"](0.38 * math.cos(t), 0.28, 0.42 * math.sin(t)), 0.05, "glow")
            m.torus(J["T"](0.38 * math.cos(t), 0.28, 0.42 * math.sin(t)), 0.066, 0.01, "gold", axis=V(math.cos(t), 1, 0))
    elif o in ("wisp", "wisps"):                          # little spirits that keep the caller company
        for q in range(1 if o == "wisp" else 3):
            t = q * 2.1 + J["p"]["sway"] * 3 + 2.3
            c = J["T"](0.36 * math.cos(t), 0.36 + 0.05 * math.sin(t * 2), 0.44 * math.sin(t))
            m.sphere(c, 0.06, "glow")
            for z in (-1, 1):
                m.capsule(c + V(0, 0.03, 0.03 * z), c + V(0, 0.11, 0.045 * z), 0.024, 0.004, "glow", k=0.01)
            m.capsule(c, c + V(-0.13, 0.04, 0.02), 0.045, 0.006, "glow", k=0.02)
    elif o == "gauntlet":
        fa = unit(hl - J["ell"])
        m.box(hl - fa * 0.03, (0.105, 0.08, 0.08), "c1", R=basis(fa), r=0.03)
        m.sphere(hl + fa * 0.075, 0.036, "glow")
        m.torus(hl - fa * 0.12, 0.066, 0.018, "metal", axis=fa)
    if not hides.weapon(m, J, L, w) and not irons.weapon(m, J, L, w):
        regalia.weapon(m, J, L, w)
    if not irons.off(m, J, L, o):
        regalia.off(m, J, L, o)


def build(L, sex, pose):
    J = solve(pose)
    m = KModel()
    body(m, J, L)
    back(m, J, L)
    head(m, J, L, sex)
    arms_items(m, J, L)
    if pose.get("dead"):                                  # lay the whole figure on its back
        Q = rot(pitch=math.pi / 2 - 0.08)
        off = V(0.55, 0.2, 0)
        for p in m.prims:
            p.a = Q @ p.a + off
            if p.kind == "box":
                pass
            if p.b is not None and p.kind in ("cap", "cyl"):
                p.b = Q @ p.b + off
            if p.R is not None:
                p.R = Q @ p.R
    return m


MATS = {
    "skin": Material("skin", gain=0.85, bias=0.3),
    "blush": Material("skin", gain=0.0, bias=0.45),
    "hair": Material("hair", gain=0.95, bias=0.04, spec=0.4, shine=14),
    "eye": Material("eye", gain=0.0, bias=0.2),
    "white": Material("white", gain=0.7, bias=0.36),
    "c1": Material("c1", gain=1.0, bias=0.04, spec=0.08),
    "c2": Material("c2", gain=1.0, bias=0.04, spec=0.05),
    "leather": Material("leather", gain=0.95, bias=0.04, spec=0.15, shine=10),
    "wood": Material("leather", gain=1.0, bias=0.18, spec=0.1),
    "metal": Material("metal", gain=0.88, bias=0.05, spec=0.9, shine=22),
    "blade": Material("metal", gain=0.6, bias=0.36, spec=1.0, shine=18),
    "gold": Material("gold", gain=0.92, bias=0.06, spec=0.9, shine=20),
    "glow": Material("glow", gain=0.6, bias=0.32, spec=0.3),
    "visor": Material("visor", gain=0.7, bias=0.0, spec=1.2, shine=20),
    "scarf": Material("scarf", gain=1.0, bias=0.06, spec=0.05),
}
SCARF = dict(hue=22, n=5, light=(0.34, 0.72), chroma=0.2, shift_dark=20)


def palette(L):
    glow = L.get("glow", 200)
    spec = {
        "skin": dict(hue=50, n=6, light=(0.52, 0.93), chroma=0.075, shift_dark=30),
        "hair": dict(hue=50, n=6, light=(0.27, 0.78), chroma=0.1, shift_dark=20),
        "eye": dict(hue=280, n=2, light=(0.2, 0.3), chroma=0.05),
        "white": dict(hue=250, n=4, light=(0.62, 0.98), chroma=0.02),
        "c1": dict(hue=L["c1"][0], n=7, light=L["c1"][1], chroma=L["c1"][2], shift_dark=25),
        "c2": dict(hue=L["c2"][0], n=6, light=L["c2"][1], chroma=L["c2"][2], shift_dark=25),
        "leather": dict(hue=50, n=5, light=(0.26, 0.62), chroma=0.07, shift_dark=20),
        "metal": dict(hue=L.get("metal", 245), n=6, light=L.get("mlight", (0.3, 0.95)), chroma=0.025),
        "gold": dict(hue=80, n=5, light=(0.42, 0.93), chroma=0.125, shift_dark=30),
        "glow": dict(hue=glow, n=4, light=(0.55, 0.96), chroma=0.17, shift_dark=10, shift_light=0),
        "visor": dict(hue=glow, n=4, light=(0.14, 0.6), chroma=0.09),
    }
    if "redscarf" in L.get("extra", ()):
        spec["scarf"] = SCARF
    pal = Palette.generated(spec)
    seen = set()                                          # every colour unique, so the client can swap ramps
    for name, cols in pal.ramps.items():
        for i, c in enumerate(cols):
            c = tuple(int(v) for v in c)
            while c in seen:
                c = (c[0], c[1], c[2] + 1) if c[2] < 255 else (c[0], c[1] - 1, c[2])
            seen.add(c)
            cols[i] = c
    pal._rebuild()
    return pal
