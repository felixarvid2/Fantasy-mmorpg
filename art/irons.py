"""What the two youngest guilds wear and carry: pistols and rifles for the Gunhand, books and pens for the Summoner.

chibi.py asks here first for every name that belongs to these eighteen looks; `hat`, `weapon`, `off`, `back` and `extra` return True when they knew the name.
"""
import math

from kit import *
from regalia import path, spark, basis, frame, cap, cowl, circlet, horns

Y = V(0, 1, 0)


# ------------------------------------------------------------------ headgear
def ranch(m, H, Rh, mat, band, r=0.36, top=0.17, h=0.17, curl=0.09, y=0.14, tilt=0.05):
    """A hat that has been sat on, rained on and thrown on to a hook across the room."""
    m.ellipsoid(H(-0.02, y, 0), (r, 0.024, r * 0.86), mat, R=Rh @ rot(pitch=tilt))
    for z in (-1, 1):
        path(m, [H(r * 0.62, y + 0.012, 0.22 * z), H(0.0, y + curl * 0.7, r * 0.93 * z), H(-r * 0.62, y + 0.012, 0.22 * z)], [0.03, 0.046, 0.03], mat, 0.04)
    m.cyl(H(-0.02, y, 0), H(-0.035, y + h, 0), 0.232, mat, k=0.03, r2=top)
    m.ellipsoid(H(-0.035, y + h, 0), (top + 0.012, 0.05, top - 0.012), mat, k=0.02, R=Rh)
    m.capsule(H(0.1, y + h + 0.05, 0), H(-0.16, y + h + 0.045, 0), 0.026, None, "leather")
    m.cyl(H(-0.021, y + 0.018, 0), H(-0.026, y + 0.06, 0), 0.236, band, r2=0.224)


def hat(m, J, L, h):
    H, Rh = J["H"], J["Rh"]
    up, fw, rt = Rh @ Y, Rh @ V(1, 0, 0), Rh @ V(0, 0, 1)
    sw = J["p"]["sway"]
    if h == "ranchhat":
        ranch(m, H, Rh, "leather", "c1")
        m.capsule(H(-0.05, 0.2, 0.22), H(-0.2, 0.36, 0.27), 0.03, 0.006, "white")
    elif h == "stetson":
        ranch(m, H, Rh, "c2", "gold", 0.39, 0.165, 0.2, 0.12)
        spark(m, H(0.215, 0.2, 0), 0.062, "glow", up, rt, 0.02)
    elif h == "gaucho":                                   # flat on top, flat all round, and never once blown off
        m.ellipsoid(H(-0.02, 0.15, 0), (0.41, 0.022, 0.41), "c2", R=Rh @ rot(pitch=0.03))
        m.torus(H(-0.02, 0.152, 0), 0.4, 0.014, "gold", axis=up)
        m.cyl(H(-0.02, 0.15, 0), H(-0.025, 0.285, 0), 0.226, "c2", r2=0.206)
        m.cyl(H(-0.02, 0.165, 0), H(-0.022, 0.215, 0), 0.232, "c1", r2=0.225)
        for z in (-1, 1):
            for q in range(3):
                m.sphere(H(-0.02 + 0.09 * (q - 1), 0.1 - 0.02 * sw, 0.385 * z), 0.024, "glow")
        path(m, [H(-0.22, 0.02, 0.1), H(-0.34, -0.08, 0.14), H(-0.42, -0.26 + 0.12 * sw, 0.16)], [0.03, 0.04, 0.012], "c1", 0.02)
    elif h == "deadeye":                                  # one lens, which is enough
        ranch(m, H, Rh, "c1", "metal", 0.38, 0.16, 0.2, 0.13)
        m.cyl(H(0.17, 0.0, 0.09), H(0.275, 0.0, 0.1), 0.066, "metal", r2=0.07)
        m.cyl(H(0.2, 0.0, 0.092), H(0.285, 0.0, 0.1), 0.05, "glow", r2=0.052)
        m.torus(H(0.3, 0.0, 0.1), 0.075, 0.009, "gold", axis=fw)
        path(m, [H(0.19, 0.03, 0.14), H(0.05, 0.09, 0.25), H(-0.12, 0.09, 0.23)], [0.018, 0.018, 0.012], "leather")
        spark(m, H(0.215, 0.21, -0.02), 0.05, "gold", up, rt)
    elif h == "noonhat":                                  # the sun stands behind it, all day
        ranch(m, H, Rh, "c1", "gold", 0.41, 0.165, 0.22, 0.14)
        m.torus(H(-0.24, 0.22, 0), 0.34, 0.02, "glow", axis=Rh @ V(1, 0.06, 0))
        for a in range(12):
            t = a * math.pi / 6
            r1 = 0.52 if a % 3 == 0 else 0.44
            m.capsule(H(-0.24, 0.22 + 0.37 * math.sin(t), 0.37 * math.cos(t)), H(-0.245, 0.22 + r1 * math.sin(t), r1 * math.cos(t)), 0.026 if a % 3 == 0 else 0.018, 0.004, "gold")
        m.sphere(H(0.22, 0.2, 0), 0.042, "glow")
        for z in (-1, 1):
            m.capsule(H(-0.23, 0.22, 0), H(-0.235, 0.52 if z < 0 else 0.42, 0.015 * z), 0.018, 0.008, "gold")
    elif h == "huntcap":                                  # ear flaps, tied up on top in case of good weather
        cap(m, H, Rh, "c1", 0.08)
        m.ellipsoid(H(0.17, 0.13, 0), (0.05, 0.075, 0.16), "c2", k=0.02, R=Rh @ rot(pitch=0.2))
        for z in (-1, 1):
            m.ellipsoid(H(-0.03, 0.04, 0.25 * z), (0.095, 0.15, 0.035), "c2", k=0.02, R=Rh)
        m.torus(H(0.02, 0.16, 0), 0.228, 0.018, "leather", axis=Rh @ V(-0.3, 1, 0))
        for z in (-1, 1):
            m.cyl(H(0.19, 0.2, 0.075 * z), H(0.245, 0.205, 0.075 * z), 0.056, "metal", r2=0.05)
            m.sphere(H(0.24, 0.205, 0.075 * z), 0.04, "glow")
    elif h == "nightscope":                               # three eyes, none of which close
        cowl(m, H, Rh, "c1", "c2")
        m.box(H(0.18, 0.02, 0), (0.05, 0.055, 0.17), "metal", R=Rh, r=0.03)
        for x, y, z, r in ((0.27, 0.05, 0.07, 0.05), (0.27, 0.05, -0.07, 0.05), (0.26, 0.14, 0.0, 0.034)):
            m.cyl(H(x - 0.07, y - 0.02, z), H(x, y - 0.02, z), r, "metal", r2=r * 1.15)
            m.sphere(H(x - 0.008, y - 0.02, z), r * 0.86, "glow")
        path(m, [H(-0.1, 0.24, 0.12), H(-0.16, 0.42, 0.15)], [0.016, 0.01], "metal")
        m.sphere(H(-0.16, 0.44, 0.15), 0.024, "glow")
    elif h == "siegehelm":                                # a letter box, and behind it somebody who is not in
        m.ellipsoid(H(-0.03, 0.08, 0), (0.262, 0.24, 0.268), "metal", R=Rh)
        m.box(H(0.12, -0.03, 0), (0.13, 0.13, 0.2), "metal", k=0.02, R=Rh, r=0.05)
        m.box(H(0.235, 0.02, 0), (0.026, 0.026, 0.15), "glow", R=Rh, r=0.01)
        m.box(H(0.24, 0.07, 0), (0.03, 0.02, 0.19), "gold", R=Rh, r=0.008)
        for z in (-1, 1):
            m.cyl(H(-0.02, 0.06, 0.24 * z), H(-0.02, 0.06, 0.31 * z), 0.075, "c1", r2=0.06)
            m.sphere(H(-0.02, 0.06, 0.315 * z), 0.03, "gold")
            m.cyl(H(-0.1, 0.2, 0.14 * z), H(-0.17, 0.4, 0.17 * z), 0.036, "metal", r2=0.044)
        m.capsule(H(0.13, 0.28, 0), H(-0.2, 0.26, 0), 0.032, None, "c1")
    elif h == "lasthat":                                  # one bullet left. it goes round and round, and it is thinking
        ranch(m, H, Rh, "c1", "glow", 0.42, 0.15, 0.24, 0.1)
        m.box(H(0.2, -0.05, 0), (0.05, 0.07, 0.17), "c2", R=Rh, r=0.03)
        t = sw * 5 + 0.8
        c = H(0.44 * math.cos(t), 0.34 + 0.04 * math.sin(2 * t), 0.44 * math.sin(t))
        d = Rh @ V(-math.sin(t), 0, math.cos(t))
        m.cyl(c - d * 0.07, c + d * 0.03, 0.034, "gold")
        m.capsule(c + d * 0.03, c + d * 0.08, 0.032, 0.008, "glow")
        m.torus(H(0, 0.34, 0), 0.44, 0.008, "glow", axis=up)
        for z in (-1, 1):
            path(m, [H(-0.18, 0.12, 0.2 * z), H(-0.34, -0.08, 0.24 * z), H(-0.4 - 0.1 * sw, -0.34 + 0.1 * sw, 0.2 * z)], [0.04, 0.05, 0.01], "c2", 0.02)
    elif h == "nightcap":                                 # with a bobble, for steering
        cap(m, H, Rh, "c2", 0.085)
        m.torus(H(-0.02, 0.1, 0), 0.238, 0.036, "white", axis=Rh @ V(-0.12, 1, 0))
        path(m, [H(-0.06, 0.26, 0), H(-0.18, 0.38, 0.06), H(-0.34, 0.3 - 0.05 * sw, 0.12), H(-0.4, 0.14 - 0.06 * sw, 0.14)], [0.14, 0.1, 0.05, 0.03], "c2", 0.04)
        m.sphere(H(-0.4, 0.09 - 0.06 * sw, 0.14), 0.055, "white")
    # -- the Summoner
    elif h == "scholar":                                  # a square on a head. they have all been told it looks clever
        cap(m, H, Rh, "c1", 0.08)
        m.box(H(-0.02, 0.28, 0), (0.25, 0.016, 0.25), "c1", R=Rh @ rot(yaw=0.785, pitch=0.04), r=0.01)
        m.box(H(-0.02, 0.265, 0), (0.256, 0.008, 0.256), "gold", R=Rh @ rot(yaw=0.785, pitch=0.04), r=0.005)
        path(m, [H(-0.02, 0.3, 0), H(0.16, 0.3, 0.2), H(0.18, 0.12 - 0.03 * sw, 0.24)], [0.012, 0.012, 0.012], "gold")
        m.capsule(H(0.18, 0.12, 0.24), H(0.18 - 0.05 * sw, 0.02, 0.25), 0.02, 0.034, "glow")
    elif h == "pactband":                                 # signed, sealed, and worn in case somebody asks
        circlet(m, H, Rh, "gold", 0.11, 0.24, 0.024)
        m.cyl(H(0.215, 0.14, 0), H(0.25, 0.145, 0), 0.066, "c2", r2=0.06)
        m.sphere(H(0.245, 0.145, 0), 0.032, "glow")
        for z in (-1, 1):
            path(m, [H(-0.02, 0.17, 0.22 * z), H(-0.04, 0.32, 0.29 * z), H(0.04, 0.42, 0.24 * z)], [0.042, 0.032, 0.006], "metal", 0.02)
            for q in range(4):
                m.torus(H(-0.05, 0.06 - 0.075 * q, 0.265 * z), 0.026, 0.009, "gold", axis=fw if q % 2 else rt)
            m.sphere(H(-0.05, -0.23, 0.265 * z), 0.03, "glow")
    elif h == "drakehood":
        cowl(m, H, Rh, "c1", "gold")
        m.ellipsoid(H(0.1, 0.27, 0), (0.17, 0.07, 0.12), "c1", k=0.04, R=Rh @ rot(pitch=-0.2))
        for z in (-1, 1):
            m.sphere(H(0.15, 0.3, 0.09 * z), 0.032, "glow")
            path(m, [H(-0.02, 0.27, 0.13 * z), H(-0.16, 0.38, 0.2 * z), H(-0.34, 0.4, 0.2 * z)], [0.05, 0.036, 0.006], "gold", 0.02)
            m.capsule(H(0.24, 0.235, 0.05 * z), H(0.25, 0.17, 0.05 * z), 0.018, 0.004, "white")
        for q in range(4):
            m.capsule(H(-0.05 - 0.09 * q, 0.3 - 0.075 * q, 0), H(-0.12 - 0.1 * q, 0.38 - 0.1 * q, 0), 0.034, 0.005, "c2")
    elif h == "eidolon":                                  # somebody else's face, on loan, floating a hand above the hair
        circlet(m, H, Rh, "gold", 0.1, 0.24, 0.024)
        c = H(0.02, 0.4 + 0.015 * math.sin(sw * 20), 0)
        m.ellipsoid(c, (0.07, 0.13, 0.11), "white", R=Rh @ rot(pitch=0.12))
        for z in (-1, 1):
            m.ellipsoid(c + Rh @ V(0.062, 0.012, 0.042 * z), (0.022, 0.018, 0.026), "glow", R=Rh)
            path(m, [c + Rh @ V(-0.02, 0.08, 0.08 * z), c + Rh @ V(-0.06, 0.2, 0.17 * z), c + Rh @ V(0.02, 0.3, 0.14 * z)], [0.034, 0.028, 0.005], "gold", 0.02)
        m.capsule(c + Rh @ V(0.05, 0.09, 0), c + Rh @ V(0.0, 0.26, 0), 0.026, 0.005, "gold")
        for a in range(5):
            t = 0.8 + a * 1.16
            m.sphere(H(-0.02 + 0.3 * math.cos(t), 0.2, 0.3 * math.sin(t)), 0.024, "glow")
    elif h == "opendoor":                                 # it is always ajar, and there is always light in it
        circlet(m, H, Rh, "gold", 0.1, 0.24, 0.024)
        B = lambda x, y, z: H(x - 0.26, y + 0.16, z)
        m.box(B(0, 0.12, 0), (0.012, 0.3, 0.16), "glow", R=Rh, r=0.006)
        for z in (-1, 1):
            m.box(B(0, 0.12, 0.19 * z), (0.034, 0.33, 0.03), "gold", R=Rh, r=0.008)
        m.box(B(0, 0.45, 0), (0.04, 0.03, 0.23), "gold", R=Rh, r=0.008)
        m.box(B(0.0, 0.12, 0.33), (0.02, 0.29, 0.13), "c2", R=Rh @ rot(yaw=0.5), r=0.008)
        m.sphere(B(0.03, 0.12, 0.42), 0.026, "gold")
        spark(m, B(0.0, 0.56, 0), 0.1, "glow", up, rt, 0.026)
        m.sphere(H(0.225, 0.135, 0), 0.034, "glow")
    elif h == "beret":                                    # with a drop of ink on the top that never falls
        m.ellipsoid(H(-0.03, 0.17, 0.05), (0.27, 0.085, 0.29), "c2", R=Rh @ rot(roll=0.22))
        m.torus(H(-0.02, 0.11, 0), 0.23, 0.026, "c1", axis=Rh @ V(-0.05, 1, 0))
        path(m, [H(-0.03, 0.25, 0.04), H(-0.05, 0.33, 0.05)], [0.012, 0.016], "c2")
        m.capsule(H(0.1, 0.17, 0.27), H(-0.12, 0.4, 0.34), 0.03, 0.006, "white")
        m.sphere(H(0.1, 0.16, 0.27), 0.03, "glow")
    elif h == "paperhat":                                 # folded from the general's own orders
        for z in (-1, 1):
            m.capsule(H(0.05, 0.14, 0.18 * z), H(0.0, 0.42, 0.0), 0.05, 0.02, "white", k=0.05)
        m.ellipsoid(H(0.0, 0.2, 0), (0.09, 0.13, 0.2), "white", k=0.04, R=Rh)
        m.ellipsoid(H(0.02, 0.13, 0), (0.12, 0.05, 0.33), "white", R=Rh)
        for z in (-1, 1):
            m.capsule(H(0.02, 0.13, 0.3 * z), H(0.0, 0.2, 0.4 * z), 0.04, 0.008, "white", k=0.03)
        m.capsule(H(0.14, 0.12, -0.26), H(0.14, 0.12, 0.26), 0.014, None, "c1")
        m.sphere(H(0.13, 0.23, 0), 0.045, "glow")
        m.capsule(H(0.0, 0.38, 0.02), H(-0.16, 0.56, 0.06), 0.034, 0.006, "c1")
    elif h == "quillcrown":
        circlet(m, H, Rh, "gold", 0.1, 0.24, 0.028)
        m.sphere(H(0.23, 0.14, 0), 0.038, "glow")
        for a in range(7):
            t = 0.55 + a * 0.858
            b = H(-0.02 + 0.235 * math.cos(t), 0.12, 0.235 * math.sin(t))
            e = H(-0.06 + 0.34 * math.cos(t), 0.38 + 0.07 * (a % 2), 0.36 * math.sin(t))
            m.capsule(b, e, 0.014, 0.008, "gold")
            m.ellipsoid(b * 0.35 + e * 0.65, (0.11, 0.012, 0.034), "white" if a % 2 else "c2", R=basis(e - b, fw))
    elif h == "library":                                  # three volumes, open, and turning their own pages
        circlet(m, H, Rh, "gold", 0.1, 0.24, 0.024)
        for q, (y, r, t) in enumerate(((0.32, 0.17, 0.2), (0.45, 0.13, 1.1), (0.56, 0.1, 2.3))):
            Q = Rh @ rot(yaw=t + sw)
            c = H(-0.02, y, 0)
            for z in (-1, 1):
                m.box(c + Q @ V(0, 0.01, r * 0.55 * z), (r * 0.8, 0.014, r * 0.55), ("c1", "c2", "gold")[q], R=Q @ rot(roll=-0.3 * z), r=0.006)
                m.box(c + Q @ V(0, 0.032, r * 0.52 * z), (r * 0.7, 0.014, r * 0.48), "white", R=Q @ rot(roll=-0.3 * z), r=0.006)
        m.sphere(H(-0.02, 0.68, 0), 0.044, "glow")
        m.sphere(H(0.225, 0.135, 0), 0.034, "glow")
    else:
        return False
    return True


# ------------------------------------------------------------------ guns, books and pens
def pistol(m, p, d, up, ln=0.17, r=0.024, body="metal", grip="wood", trim="gold", drum=True, glow=False, fin=0):
    """p is the hand, d the way the barrel points, up the way the hammer points."""
    side = np.cross(d, up)
    F = np.stack([d, up, side], 1).astype(f32)
    ln, r = ln * 1.18, r * 1.35                           # chibi hands, chibi irons: anything smaller reads as a spoon
    c = p + up * 0.052
    m.capsule(p + d * 0.004, p - up * 0.055 - d * 0.03, 0.027, 0.03, grip)
    m.box(c + d * 0.035, (0.066, 0.034, 0.027), body, R=F, r=0.01)
    if drum:
        m.cyl(c + d * 0.012, c + d * 0.082, 0.052, trim)
    m.cyl(c + d * 0.06, c + d * ln, r, body, r2=r * 0.92)
    m.cyl(c + d * (ln - 0.02), c + d * (ln + 0.012), r * 1.22, trim)
    m.sphere(c + d * (ln + 0.012), r * 0.62, "glow" if glow else "visor")
    m.capsule(c - d * 0.03 + up * 0.015, c - d * 0.055 + up * 0.05, 0.012, 0.01, trim)
    m.capsule(c + d * ln * 0.9 + up * r, c + d * ln * 0.9 + up * (r + 0.02), 0.008, None, trim)
    if glow:
        m.box(c + d * (ln * 0.6) - up * (r + 0.004), (ln * 0.3, 0.01, 0.012), "glow", R=F, r=0.004)
    for q in range(fin):
        m.torus(c + d * (0.095 + 0.036 * q), r * 1.2, 0.009, trim if q % 2 else "glow", axis=d)


def rifle(m, J, w):
    hr, hl = J["hnr"], J["hnl"]
    d = unit(hl - hr)
    up = unit(Y - d * d[1]) if abs(d[1]) < 0.95 else unit(V(-1, 0, 0) - d * -d[0])
    side = np.cross(d, up)
    F = np.stack([d, up, side], 1).astype(f32)
    c = hr + up * 0.035
    if w == "carbine":
        m.capsule(c - d * 0.02, c - d * 0.2 - up * 0.045, 0.028, 0.044, "wood", k=0.01)
        m.box(c + d * 0.06, (0.09, 0.034, 0.024), "metal", R=F, r=0.01)
        m.capsule(c + d * 0.13 - up * 0.008, c + d * 0.31 - up * 0.008, 0.028, 0.024, "wood")
        m.cyl(c + d * 0.1 + up * 0.014, c + d * 0.47 + up * 0.014, 0.019, "metal")
        m.torus(c + d * 0.3, 0.032, 0.01, "gold", axis=d)
        m.capsule(c + d * 0.05 - up * 0.04, c - d * 0.04 - up * 0.06, 0.01, None, "gold")
        m.sphere(c + d * 0.47 + up * 0.014, 0.014, "visor")
    elif w == "nightrifle":
        m.box(c - d * 0.15 - up * 0.02, (0.085, 0.038, 0.02), "metal", R=F, r=0.012)
        m.box(c + d * 0.08, (0.12, 0.038, 0.026), "c1", R=F, r=0.012)
        m.cyl(c + d * 0.18 + up * 0.008, c + d * 0.62 + up * 0.008, 0.02, "metal", r2=0.017)
        m.cyl(c + d * 0.56 + up * 0.008, c + d * 0.67 + up * 0.008, 0.03, "metal")
        m.cyl(c - d * 0.0 + up * 0.075, c + d * 0.19 + up * 0.075, 0.03, "metal", r2=0.036)
        m.sphere(c + d * 0.19 + up * 0.075, 0.031, "glow")
        for q in (0.03, 0.14):
            m.capsule(c + d * q + up * 0.03, c + d * q + up * 0.07, 0.012, None, "metal")
        m.box(c + d * 0.3 + up * 0.008, (0.09, 0.008, 0.025), "glow", R=F, r=0.004)
        m.box(c + d * 0.07 - up * 0.065, (0.03, 0.04, 0.018), "gold", R=F, r=0.008)
    elif w == "siegecannon":                              # the sort of rifle that has to be asked nicely
        m.box(c - d * 0.13 - up * 0.02, (0.075, 0.052, 0.034), "metal", R=F, r=0.014)
        m.box(c + d * 0.08, (0.14, 0.06, 0.05), "c1", R=F, r=0.02)
        m.cyl(c + d * 0.2, c + d * 0.52, 0.048, "metal", r2=0.054)
        m.cyl(c + d * 0.48, c + d * 0.6, 0.074, "gold", r2=0.084)
        m.cyl(c + d * 0.55, c + d * 0.607, 0.056, "glow", r2=0.062)
        for q in range(3):
            m.torus(c + d * (0.27 + 0.08 * q), 0.056, 0.014, "gold" if q == 1 else "glow", axis=d)
        m.cyl(c + d * 0.04 + side * 0.05 - up * 0.02, c + d * 0.04 + side * 0.12 - up * 0.02, 0.07, "metal")
        m.capsule(c + d * 0.0 + up * 0.06, c + d * 0.17 + up * 0.09, 0.016, None, "gold")
    elif w == "lastrifle":                                # long, black, and only ever loaded once
        path(m, [c - d * 0.02, c - d * 0.13 - up * 0.03, c - d * 0.24 - up * 0.02], [0.03, 0.036, 0.05], "c2")
        m.box(c + d * 0.09, (0.13, 0.036, 0.026), "gold", R=F, r=0.012)
        m.cyl(c + d * 0.2 + up * 0.006, c + d * 0.74 + up * 0.006, 0.023, "metal", r2=0.018)
        m.capsule(c + d * 0.2 - up * 0.03, c + d * 0.5 - up * 0.022, 0.018, 0.01, "c2")
        for q in range(5):
            m.torus(c + d * (0.26 + 0.095 * q) + up * 0.006, 0.031, 0.009, "glow" if q % 2 == 0 else "gold", axis=d)
        spark(m, c + d * 0.76 + up * 0.006, 0.08, "glow", up, side, 0.02)
        m.torus(c + d * 0.1 + up * 0.085, 0.05, 0.012, "gold", axis=d)
        m.sphere(c + d * 0.1 + up * 0.085, 0.024, "glow")
        m.capsule(c + d * 0.1 + up * 0.03, c + d * 0.1 + up * 0.045, 0.012, None, "gold")


def book(m, c, Q, s, cover, trim="gold", glow=False, flip=0.0):
    """An open book. Q's x points away from whoever is reading."""
    for z in (-1, 1):
        m.box(c + Q @ V(0, 0, 0.058 * z) * s, (0.086 * s, 0.013 * s, 0.062 * s), cover, R=Q @ rot(roll=-0.3 * z), r=0.006)
        m.box(c + Q @ V(0, 0.022, 0.055 * z) * s, (0.074 * s, 0.015 * s, 0.052 * s), "white", R=Q @ rot(roll=-0.3 * z), r=0.006)
        m.sphere(c + Q @ V(0.085, 0.012, 0.115 * z) * s, 0.017 * s, trim)
        m.sphere(c + Q @ V(-0.085, 0.012, 0.115 * z) * s, 0.017 * s, trim)
    if glow:
        m.box(c + Q @ V(0, 0.042, 0) * s, (0.05 * s, 0.007 * s, 0.05 * s), "glow", R=Q, r=0.004)
    if flip:
        m.box(c + Q @ V(0, 0.06, 0.02 * flip) * s, (0.07 * s, 0.052 * s, 0.006), "white", R=Q @ rot(roll=0.5 * flip), r=0.004)


def weapon(m, J, L, w):
    hr, hl, d, e = J["hnr"], J["hnl"], J["wd"], J["ld"]
    if w in ("sixgun", "longirons", "dancers", "deadirons", "noonirons"):
        o = {"sixgun": dict(ln=0.2, r=0.025), "longirons": dict(ln=0.25, r=0.024, trim="gold"), "dancers": dict(ln=0.2, r=0.027, body="c1", trim="gold", glow=True),
             "deadirons": dict(ln=0.3, r=0.026, body="metal", glow=True, fin=3), "noonirons": dict(ln=0.31, r=0.031, body="gold", trim="white", grip="c1", glow=True, fin=4)}[w]
        for p, v in ((hr, d),) if w == "sixgun" else ((hr, d), (hl, e)):
            up = unit(Y - v * v[1]) if abs(v[1]) < 0.95 else unit(V(-1, 0, 0) - v * -v[0])
            pistol(m, p, v, up, **o)
            if w == "dancers":
                path(m, [p - up * 0.06 - v * 0.03, p - up * 0.13 - v * 0.08, p - up * 0.2 - v * 0.02], [0.014, 0.018, 0.005], "c2")
            if w == "noonirons":
                spark(m, p + up * 0.045 + v * 0.36, 0.06, "glow", up, np.cross(v, up), 0.016)
    elif w in ("carbine", "nightrifle", "siegecannon", "lastrifle"):
        rifle(m, J, w)
    elif w in ("quill", "warquill", "grandquill", "seal", "drakeseal", "eidolonkey", "doorkey"):
        side, F = frame(d)
        if w in ("quill", "warquill", "grandquill"):
            ln = {"quill": 0.3, "warquill": 0.46, "grandquill": 0.58}[w]
            m.capsule(hr - d * 0.1, hr + d * ln, 0.013, 0.007, "gold" if w != "quill" else "white")
            m.capsule(hr - d * 0.1, hr - d * 0.19, 0.022, 0.003, "glow")
            for q in range(5):
                f = q / 4
                for z in (-1, 1):
                    b = hr + d * (0.07 + (ln - 0.08) * f)
                    m.ellipsoid(b + side * 0.036 * z * (1.2 - 0.6 * f), (0.075, 0.034 * (1.3 - 0.6 * f), 0.01), "white" if w == "quill" or q % 2 else "c2", R=F @ rot(roll=0) @ rot(yaw=0))
            if w == "grandquill":
                spark(m, hr + d * (ln + 0.05), 0.09, "glow", d, side, 0.022)
        elif w in ("seal", "drakeseal"):                  # a stamp with a long handle: press here
            m.capsule(hr - d * 0.08, hr + d * 0.18, 0.02, 0.024, "wood" if w == "seal" else "gold")
            m.cyl(hr + d * 0.18, hr + d * 0.23, 0.066, "gold", r2=0.074)
            m.cyl(hr + d * 0.225, hr + d * 0.245, 0.058, "glow")
            m.sphere(hr - d * 0.1, 0.03, "c2")
            if w == "drakeseal":
                path(m, [hr + d * 0.02 + side * 0.03, hr + d * 0.1 - side * 0.045, hr + d * 0.18 + side * 0.06, hr + d * 0.3 + side * 0.09], [0.012, 0.022, 0.026, 0.006], "c2", 0.01)
        else:                                             # a key as long as an arm
            big = w == "doorkey"
            m.capsule(hr - d * 0.14, hr + d * (0.42 if big else 0.32), 0.02, None, "gold")
            t = hr - d * 0.2
            m.torus(t, 0.07, 0.018, "gold", axis=np.cross(d, side))
            m.sphere(t, 0.036, "glow")
            for q in range(3 if big else 2):
                m.box(hr + d * (0.4 - 0.075 * q - (0 if big else 0.09)) + side * 0.05, (0.018, 0.05 + 0.02 * (q == 0), 0.018), "gold", R=F, r=0.006)
            if big:
                spark(m, hr + d * 0.49, 0.09, "glow", d, side, 0.022)
    else:
        return False
    return True


def off(m, J, L, o):
    hl, R, T, sw = J["hnl"], J["R"], J["T"], J["p"]["sway"]
    if o in ("bigbook", "pactbook", "drakebook", "eidolonbook", "doorbook", "inkbook", "warbook", "grandbook", "lastbook"):
        s = {"bigbook": 1.15, "pactbook": 1.25, "drakebook": 1.3, "eidolonbook": 1.4, "doorbook": 1.5, "inkbook": 1.2, "warbook": 1.3, "grandbook": 1.45, "lastbook": 1.6}[o]
        lift = 0.07 if s < 1.38 else 0.13                 # the bigger ones have stopped being carried
        c = hl + V(0.06, lift, 0) + R @ V(0, 0, -0.03)
        Q = R @ rot(pitch=0.35)
        book(m, c, Q, s, "c2" if o in ("bigbook", "warbook", "inkbook") else "c1", glow=s > 1.27, flip=1 if J["p"].get("draw") else 0.0 if s < 1.2 else 0.6)
        if o == "drakebook":
            path(m, [c + Q @ V(-0.05, 0.05, 0), c + Q @ V(0.0, 0.14, 0.05), c + Q @ V(0.06, 0.2, -0.02)], [0.03, 0.026, 0.02], "glow")
            m.sphere(c + Q @ V(0.09, 0.22, -0.02), 0.036, "glow")
        if o in ("inkbook", "grandbook"):
            path(m, [c + Q @ V(0.02, 0.04, 0), c + Q @ V(0.05, 0.15, -0.04), c + Q @ V(0.0, 0.24, 0.02)], [0.04, 0.026, 0.006], "eye", 0.02)
        if o in ("eidolonbook", "doorbook", "lastbook"):
            for a in range(4):
                t = a * 1.571 + sw * 3
                m.box(c + V(0.17 * math.cos(t), 0.15 + 0.03 * math.sin(2 * t), 0.17 * math.sin(t)), (0.006, 0.042, 0.032), "white", R=rot(yaw=-t, roll=0.3), r=0.003)
    elif o == "shellbox":
        m.box(hl - V(0, 0.05, 0), (0.05, 0.06, 0.05), "c2", r=0.012)
    else:
        return False
    return True


# ------------------------------------------------------------------ backs and trinkets
def back(m, J, L, b):
    R, T, sw = J["R"], J["T"], J["p"]["sway"]
    ax = lambda x, y, z: R @ V(x, y, z)
    if b == "gunbelt":                                    # one coat tail, tied back out of the way
        path(m, [T(-0.09, 0.28, 0), T(-0.18, 0.12, 0.05), T(-0.28 - 0.1 * sw, -0.1 + 0.08 * sw, 0.09)], [0.07, 0.085, 0.03], "c2", 0.03)
    elif b == "sundial":                                  # it says twelve. it has never said anything else
        c = T(-0.2, 0.34, 0)
        n = ax(1, 0.05, 0)
        m.torus(c, 0.27, 0.026, "gold", axis=n)
        m.torus(c, 0.2, 0.01, "glow", axis=n)
        for a in range(12):
            t = a * math.pi / 6
            m.sphere(c + ax(0, 0.27 * math.sin(t), 0.27 * math.cos(t)), 0.034 if a == 3 else 0.022, "glow" if a % 3 == 0 else "white")
        m.capsule(c, c + ax(0, 0.23, 0.008), 0.016, 0.006, "gold")
        for z in (-1, 1):
            path(m, [T(-0.1, 0.26, 0.09 * z), T(-0.2, 0.02, 0.17 * z), T(-0.3 - 0.16 * sw, -0.22 + 0.14 * sw, 0.23 * z)], [0.07, 0.09, 0.05], "c1", 0.03)
    elif b == "rolled":                                   # a rifle case, a blanket and somebody's lunch
        m.capsule(T(-0.17, 0.02, -0.14), T(-0.2, 0.44, 0.15), 0.05, 0.042, "leather")
        m.torus(T(-0.185, 0.2, 0), 0.052, 0.012, "gold", axis=ax(-0.06, 0.82, 0.56))
        m.capsule(T(-0.16, 0.05, -0.12), T(-0.16, 0.05, 0.12), 0.056, None, "c2")
    elif b == "battery":                                  # a drum of shells, a belt of shells, and two short chimneys
        m.cyl(T(-0.19, 0.2, -0.13), T(-0.19, 0.2, 0.13), 0.13, "metal")
        for z in (-1, 1):
            m.cyl(T(-0.19, 0.2, 0.13 * z), T(-0.19, 0.2, 0.155 * z), 0.105, "gold", r2=0.09)
            m.sphere(T(-0.19, 0.2, 0.16 * z), 0.045, "glow")
            m.cyl(T(-0.22, 0.32, 0.07 * z), T(-0.27, 0.54, 0.1 * z), 0.032, "metal", r2=0.04)
        for q in range(5):
            f = q / 4
            m.capsule(T(-0.1 + 0.2 * f, 0.33 - 0.02 * abs(q - 2), 0.17), T(-0.1 + 0.2 * f, 0.29 - 0.02 * abs(q - 2), 0.21), 0.02, 0.012, "gold")
    elif b == "scrolls":
        for q, z in enumerate((-0.09, 0.0, 0.09)):
            a, e = T(-0.16, 0.06, z), T(-0.24, 0.44 + 0.06 * (q == 1), z * 1.7)
            m.cyl(a, e, 0.036, "white")
            m.sphere(e, 0.03, "gold")
            m.torus((a + e) / 2, 0.038, 0.012, "c2" if q != 1 else "glow", axis=e - a)
        m.box(T(-0.15, 0.13, 0), (0.05, 0.08, 0.12), "leather", R=R, r=0.02)
    elif b in ("drakewings", "paperwings"):
        flap = 0.12 * math.sin(2 * math.pi * sw) + 0.25 * sw
        dr = b == "drakewings"
        for z in (-1, 1):
            root, el, tip = T(-0.12, 0.27, 0.05 * z), T(-0.24, 0.56 + flap * 0.4, 0.27 * z), T(-0.34, 0.44 + flap * 0.7, 0.52 * z)
            path(m, [root, el, tip], [0.036, 0.03, 0.008], "gold" if dr else "c2")
            for q in range(5):
                f = q / 4
                s0 = root + (el - root) * min(1, f * 2) if f <= 0.5 else el + (tip - el) * (f * 2 - 1)
                e = s0 + ax(-0.12, -0.34 + 0.16 * f + flap * 0.2, (0.02 + 0.08 * f) * z)
                if dr:
                    m.capsule(s0, e, 0.016, 0.005, "gold")
                m.ellipsoid((s0 + e) / 2, (np.linalg.norm(e - s0) / 2 + 0.01, 0.012, 0.068), "c2" if dr else ("white" if q % 2 == 0 else "c1"), R=basis(e - s0, ax(1, 0, 0)))
            m.sphere(el, 0.036, "glow")
    elif b == "eidolonhands":                             # two hands, much too large, waiting to be asked
        for z in (-1, 1):
            c = T(-0.22, 0.4 + 0.03 * math.sin(sw * 9 + z), 0.44 * z)
            m.ellipsoid(c, (0.045, 0.09, 0.08), "glow", R=R)
            for q in range(4):
                a = c + ax(0.01, 0.07, (-0.055 + 0.037 * q))
                path(m, [a, a + ax(0.02, 0.09, (-0.02 + 0.014 * q)), a + ax(0.07, 0.15, (-0.03 + 0.02 * q))], [0.024, 0.021, 0.012], "glow")
            path(m, [c + ax(0.02, 0.0, -0.075 * z), c + ax(0.05, 0.06, -0.13 * z)], [0.026, 0.014], "glow")
            m.torus(c + ax(0, -0.1, 0), 0.065, 0.018, "gold", axis=R @ Y)
            path(m, [T(-0.1, 0.26, 0.08 * z), T(-0.2, 0.02, 0.16 * z), T(-0.28 - 0.16 * sw, -0.2 + 0.14 * sw, 0.2 * z)], [0.07, 0.09, 0.04], "c2", 0.03)
    elif b == "inkpots":
        for z in (-1, 1):
            c = T(-0.17, 0.12, 0.09 * z)
            m.cyl(c - V(0, 0.07, 0), c + V(0, 0.06, 0), 0.075, "visor", r2=0.06)
            m.cyl(c + V(0, 0.06, 0), c + V(0, 0.1, 0), 0.035, "gold", r2=0.045)
            m.sphere(c + ax(-0.062, 0, 0), 0.028, "glow")
        m.capsule(T(-0.17, 0.2, 0.09), T(-0.3, 0.46, 0.16), 0.03, 0.006, "white")
    elif b == "standard":                                 # the regiment's colours. there is a blot on them, and nobody mentions it
        a, e = T(-0.14, 0.1, 0.04), T(-0.22, 0.86, 0.1)
        m.capsule(a, e, 0.017, None, "gold")
        m.sphere(e, 0.034, "glow")
        m.box(e + ax(-0.03 - 0.04 * sw, -0.17, 0.12), (0.012, 0.15, 0.12), "white", R=R @ rot(yaw=0.2 + 0.2 * sw), r=0.006)
        m.ellipsoid(e + ax(-0.012 - 0.04 * sw, -0.17, 0.12), (0.014, 0.075, 0.06), "c1", R=R @ rot(yaw=0.2 + 0.2 * sw))
        m.capsule(e + ax(0, -0.02, -0.02), e + ax(0, -0.02, 0.24), 0.012, None, "gold")
    elif b == "bookwheel":                                # the whole of it, going round. do not ask what comes after Z
        c = T(-0.24, 0.36, 0)
        for a in range(8):
            t = a * math.pi / 4 + sw * 0.6
            q = c + ax(0, 0.42 * math.sin(t), 0.42 * math.cos(t))
            Q = R @ rot(roll=0.0) @ frame_from(V(0, math.sin(t), math.cos(t)), V(1, 0, 0))
            m.box(q, (0.085, 0.06, 0.03), ("c1", "c2", "gold", "metal")[a % 4], R=Q, r=0.008)
            m.box(q + Q @ V(0.012, 0.0, 0), (0.08, 0.052, 0.022), "white", R=Q, r=0.004)
        m.torus(c, 0.33, 0.012, "glow", axis=ax(1, 0, 0))
        m.torus(c, 0.24, 0.018, "gold", axis=ax(1, 0, 0))
        spark(m, c, 0.2, "glow", ax(0, 1, 0), ax(0, 0, 1), 0.022)
    else:
        return False
    return True


def extra(m, J, L, e):
    R, T, sw = J["R"], J["T"], J["p"]["sway"]
    if e == "bandolier":
        for q in range(7):
            f = q / 6
            c = T(0.112 + 0.02 * math.sin(f * 3.14), 0.27 - 0.2 * f, -0.09 + 0.18 * f)
            m.capsule(c, c + R @ V(0.006, 0.05, 0.02), 0.016, 0.01, "gold")
    elif e == "holsters":
        for z in (-1, 1):
            c = T(0.02, -0.03, 0.155 * z)
            m.capsule(c + V(0, 0.03, 0), c - V(0.02, 0.09, 0), 0.036, 0.024, "leather")
            m.sphere(c + R @ V(0.0, 0.015, 0.03 * z), 0.016, "gold")
    elif e == "drake":                                    # it would like to be bigger than it is
        t = sw * 4 + 0.7
        c = T(0.32 * math.cos(t), 0.52 + 0.04 * math.sin(t * 3), 0.42 * math.sin(t))
        m.ellipsoid(c, (0.06, 0.045, 0.045), "glow", R=R)
        path(m, [c, c + R @ V(-0.1, 0.02, 0), c + R @ V(-0.17, 0.09, 0.02)], [0.035, 0.022, 0.004], "glow", 0.02)
        m.sphere(c + R @ V(0.07, 0.04, 0), 0.042, "glow")
        for z in (-1, 1):
            m.sphere(c + R @ V(0.1, 0.05, 0.02 * z), 0.013, "eye")
            m.ellipsoid(c + R @ V(-0.02, 0.06, 0.07 * z), (0.05, 0.012, 0.055), "gold", R=R @ rot(roll=-0.5 * z))
    elif e == "paperbirds":
        for a in range(3):
            t = a * 2.094 + sw * 3
            c = T(0.38 * math.cos(t), 0.42 + 0.06 * math.sin(2 * t), 0.46 * math.sin(t))
            Q = R @ rot(yaw=-t - 1.57)
            m.capsule(c - Q @ V(0.07, 0, 0), c + Q @ V(0.08, 0.02, 0), 0.02, 0.006, "white")
            for z in (-1, 1):
                m.ellipsoid(c + Q @ V(-0.01, 0.04, 0.045 * z), (0.045, 0.008, 0.052), "white", R=Q @ rot(roll=-0.7 * z))
    elif e == "seals":
        for a in range(3):
            t = a * 2.094 + sw * 2 + 0.4
            c = T(0.38 * math.cos(t), 0.28 + 0.06 * math.sin(2 * t), 0.45 * math.sin(t))
            n = R @ V(math.cos(t), 0.2, math.sin(t))
            m.torus(c, 0.062, 0.012, "gold", axis=n)
            m.sphere(c, 0.028, "glow")
    else:
        return False
    return True
