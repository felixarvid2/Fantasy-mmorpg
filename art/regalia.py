"""Headgear, weapons, backs and trinkets for the third and fourth evolutions, the second road of every class, and the Wakeling.

Every function takes the model `m`, the solved joints `J` and the look `L`; chibi.py calls them for names it does not know itself.
"""
import math

from kit import *

Y = V(0, 1, 0)


def path(m, pts, radii, mat, k=0.01):
    """A tube through several points."""
    for i in range(len(pts) - 1):
        m.capsule(pts[i], pts[i + 1], radii[i], radii[i + 1], mat, k=k)


def spark(m, c, r, mat, up, side, thin=0.018):
    """A four-pointed star."""
    for d in (up, -up, side, -side):
        m.capsule(c, c + d * r, thin, 0.003, mat)
    m.sphere(c, thin * 1.7, mat)


def basis(x, up=Y):
    return frame_from(x, up)


def frame(d):
    side = unit(np.cross(d, V(0, 0, 1)) if abs(d[2]) < 0.9 else np.cross(d, Y))
    return side, np.stack([d, side, np.cross(d, side)], 1).astype(f32)


def cap(m, H, Rh, mat, y=0.075, s=1.0):
    m.ellipsoid(H(-0.035, y, 0), (0.25 * s, 0.228 * s, 0.257 * s), mat, R=Rh)


def cowl(m, H, Rh, mat, rim, k=0.02):
    m.ellipsoid(H(-0.05, 0.045, 0), (0.262, 0.262, 0.27), mat, R=Rh)
    m.torus(H(0.08, 0.03, 0), 0.215, 0.038, rim, k=k, axis=Rh @ V(1, 0.22, 0))


def circlet(m, H, Rh, mat="gold", y=0.1, r=0.24, w=0.022, tilt=-0.15):
    m.torus(H(-0.02, y, 0), r, w, mat, axis=Rh @ V(tilt, 1, 0))


def horns(m, H, pts, r0, r1, mat):
    for z in (-1, 1):
        p = [H(x, y, w * z) for x, y, w in pts]
        path(m, p, np.linspace(r0, r1, len(p)), mat, 0.02)


def brim(m, H, Rh, mat, r=0.37, y=0.13, tilt=0.08, band="gold", h=0.2, top=0.13):
    m.ellipsoid(H(-0.02, y, 0), (r, 0.03, r), mat, R=Rh @ rot(pitch=tilt))
    m.cyl(H(-0.02, y, 0), H(-0.04, y + h, 0), 0.23, mat, k=0.03, r2=top)
    m.cyl(H(-0.02, y + 0.015, 0), H(-0.026, y + 0.062, 0), 0.234, band, r2=0.222)


# ------------------------------------------------------------------ headgear
def hat(m, J, L, h):
    H, Rh = J["H"], J["Rh"]
    up, fw, rt = Rh @ Y, Rh @ V(1, 0, 0), Rh @ V(0, 0, 1)
    sw = J["p"]["sway"]
    gem = lambda y=0.14, r=0.034, x=0.23: m.sphere(H(x, y, 0), r, "glow")
    # -- Wakeling
    if h == "cowlick":                                    # one tuft that no comb has ever beaten
        path(m, [H(-0.02, 0.24, 0), H(-0.04, 0.37, 0.02), H(0.04, 0.44, 0.03)], [0.045, 0.035, 0.008], "hair")
        path(m, [H(-0.05, 0.24, 0.02), H(-0.12, 0.35, 0.07)], [0.04, 0.008], "hair")
        m.box(H(0.1, 0.17, 0.2), (0.03, 0.012, 0.05), "white", R=Rh @ rot(yaw=0.5), r=0.006)
        m.box(H(0.1, 0.17, 0.2), (0.012, 0.03, 0.05), "white", R=Rh @ rot(yaw=0.5), r=0.006)
    elif h in ("deerstalker", "deerstalkerm", "mothcrown"):          # two holes have been cut in it, for the antennae
        if h != "mothcrown":
            m.ellipsoid(H(-0.03, 0.12, 0), (0.258, 0.17, 0.262), "c1", R=Rh)
            for x in (-1, 1):
                m.ellipsoid(H(-0.03 + 0.2 * x, 0.1, 0), (0.12, 0.02, 0.15), "c1", R=Rh @ rot(pitch=-0.24 * x))
            m.torus(H(-0.03, 0.11, 0), 0.256, 0.014, "c2", axis=up)
            for z in (-1, 1):
                m.ellipsoid(H(-0.03, 0.2, 0.17 * z), (0.1, 0.08, 0.05), "c1", k=0.02, R=Rh)
            m.sphere(H(-0.03, 0.3, 0), 0.034, "c2")
        if h != "deerstalker":
            mat = "c2" if h == "deerstalkerm" else "white"
            for z in (-1, 1):
                a, b, c = H(0.08, 0.2, 0.09 * z), H(0.13, 0.4, 0.17 * z + 0.02 * sw), H(0.02, 0.56, 0.27 * z + 0.03 * sw)
                path(m, [a, b, c], [0.016, 0.014, 0.008], mat)
                for q in range(6):
                    f = (q + 1) / 6
                    p = a + (b - a) * f * 1.6 if f < 0.62 else b + (c - b) * (f - 0.5) * 2
                    m.capsule(p, p + rt * 0.085 * z * (1.15 - f * 0.5) + up * 0.035, 0.012, 0.004, mat)
                    m.capsule(p, p - rt * 0.05 * z + up * 0.05, 0.011, 0.004, mat)
                if h == "mothcrown":
                    m.sphere(c, 0.032, "glow")
    elif h in ("bowler", "tophat", "souwester", "tallcook"):
        if h == "souwester":
            m.ellipsoid(H(-0.03, 0.12, 0), (0.262, 0.2, 0.265), "c1", R=Rh)
            m.ellipsoid(H(-0.12, 0.08, 0), (0.33, 0.03, 0.31), "c1", k=0.03, R=Rh @ rot(pitch=0.3))
        elif h == "tallcook":
            m.cyl(H(-0.03, 0.1, 0), H(-0.04, 0.3, 0), 0.236, "white", r2=0.25)
            for q in range(6):
                t = q * math.tau / 6
                m.sphere(H(-0.04 + 0.13 * math.cos(t), 0.37, 0.13 * math.sin(t)), 0.13, "white", k=0.04)
        else:
            t = 0.46 if h == "tophat" else 0.24
            m.ellipsoid(H(-0.02, 0.12, 0), (0.33, 0.028, 0.33), "c1", R=Rh @ rot(pitch=0.05))
            m.cyl(H(-0.02, 0.12, 0), H(-0.04, t, 0), 0.222, "c1", r2=0.232 if h == "tophat" else 0.2)
            m.ellipsoid(H(-0.04, t, 0), (0.226, 0.02 if h == "tophat" else 0.12, 0.226), "c1", R=Rh)
            m.cyl(H(-0.02, 0.135, 0), H(-0.026, 0.195, 0), 0.232, "c2", r2=0.232)
    elif h == "flatcap":
        m.ellipsoid(H(-0.04, 0.15, 0), (0.262, 0.115, 0.27), "c1", R=Rh)
        m.ellipsoid(H(0.17, 0.115, 0), (0.12, 0.022, 0.17), "c2", R=Rh @ rot(pitch=-0.14))
        m.sphere(H(-0.04, 0.265, 0), 0.03, "gold")
        m.capsule(H(0.0, 0.1, 0.25), H(-0.13, 0.14, 0.27), 0.014, None, "wood")
        m.sphere(H(0.01, 0.1, 0.25), 0.022, "glow")
    elif h == "saucepan":                                 # it is a helmet if you are wearing it
        m.cyl(H(-0.03, 0.1, 0), H(-0.04, 0.29, 0), 0.248, "metal", r2=0.235)
        m.torus(H(-0.03, 0.1, 0), 0.25, 0.02, "metal", axis=up)
        m.capsule(H(-0.03, 0.2, 0.23), H(-0.1, 0.27, 0.52), 0.026, None, "leather")
        m.sphere(H(-0.1, 0.27, 0.53), 0.034, "gold")
        spark(m, H(0.22, 0.2, 0), 0.07, "gold", up, rt)
    elif h == "herocap":                                  # a mask, a feather, a great deal of confidence
        m.box(H(0.185, 0.0, 0), (0.04, 0.05, 0.19), "c1", R=Rh, r=0.03)
        circlet(m, H, Rh, "c1", 0.1, 0.236, 0.034, -0.1)
        spark(m, H(0.235, 0.13, 0), 0.085, "gold", up, rt)
        for z in (-1, 1):
            path(m, [H(-0.02, 0.12, 0.24 * z), H(-0.13, 0.26, 0.32 * z), H(-0.3, 0.34, 0.33 * z)], [0.04, 0.034, 0.008], "white")
        path(m, [H(-0.23, 0.08, 0.03), H(-0.4, 0.05 + 0.08 * sw, 0.09)], [0.03, 0.02], "c1")
    elif h == "wonder":                                   # a very small crown, worn at an angle, and a star that follows it around
        c = V(0.0, 0.25, 0.09)
        Q = Rh @ rot(roll=0.32)
        m.cyl(H(*c), H(*(c + V(0, 0.06, 0.02))), 0.115, "gold", r2=0.125)
        for a in range(5):
            t = a * 1.257 + 0.3
            m.capsule(H(*(c + V(0.115 * math.cos(t), 0.05, 0.115 * math.sin(t)))), H(*(c + V(0.14 * math.cos(t), 0.17, 0.03 + 0.14 * math.sin(t)))), 0.03, 0.008, "gold")
        m.sphere(H(0.125, 0.285, 0.1), 0.03, "glow")
        s = H(-0.05 + 0.1 * sw, 0.52, -0.16)
        spark(m, s, 0.13, "glow", up, Q @ V(0, 0, 1), 0.03)
        for z in (-1, 1):
            path(m, [H(-0.02, 0.1, 0.24 * z), H(-0.16, 0.22, 0.34 * z)], [0.04, 0.008], "white")
    # -- Vanguard
    elif h == "castlehelm":                               # battlements
        cap(m, H, Rh, "metal")
        m.cyl(H(-0.04, 0.2, 0), H(-0.04, 0.34, 0), 0.19, "metal", r2=0.205)
        for a in range(6):
            t = a * 1.047
            m.box(H(-0.04 + 0.18 * math.cos(t), 0.37, 0.18 * math.sin(t)), (0.035, 0.045, 0.05), "metal", R=Rh @ rot(yaw=-t), r=0.01)
        circlet(m, H, Rh, "gold", 0.1, 0.25, 0.026)
        m.box(H(0.215, 0.1, 0), (0.03, 0.03, 0.15), "gold", R=Rh, r=0.012)
        m.box(H(0.235, 0.1, 0), (0.022, 0.014, 0.12), "glow", R=Rh, r=0.006)
        path(m, [H(-0.04, 0.36, 0), H(-0.12, 0.54, 0), H(-0.34, 0.46 - 0.05 * sw, 0), H(-0.44, 0.2, 0)], [0.05, 0.07, 0.055, 0.015], "c1", 0.02)
    elif h == "worldhelm":                                # the last helm: a ring around a small world
        cap(m, H, Rh, "metal")
        circlet(m, H, Rh, "gold", 0.1, 0.252, 0.028)
        m.capsule(H(0.21, 0.13, 0), H(-0.02, 0.33, 0), 0.03, 0.034, "gold")
        m.box(H(0.225, 0.07, 0), (0.026, 0.02, 0.14), "glow", R=Rh, r=0.008)
        m.sphere(H(-0.03, 0.44, 0), 0.08, "c1")
        m.torus(H(-0.03, 0.44, 0), 0.15, 0.02, "glow", axis=Rh @ V(0.35, 1, 0.3))
        horns(m, H, [(0.0, 0.14, 0.25), (-0.08, 0.27, 0.36), (-0.06, 0.45, 0.34)], 0.05, 0.01, "white")
        horns(m, H, [(-0.04, 0.09, 0.26), (-0.18, 0.18, 0.37), (-0.22, 0.32, 0.38)], 0.042, 0.008, "gold")
    elif h == "cometband":
        circlet(m, H, Rh, "metal", 0.1, 0.236, 0.03, -0.12)
        gem(0.13, 0.04)
        path(m, [H(0.12, 0.17, 0.16), H(-0.02, 0.31, 0.21), H(-0.26, 0.42, 0.18)], [0.045, 0.04, 0.008], "glow")
        path(m, [H(0.12, 0.17, -0.16), H(-0.02, 0.27, -0.23), H(-0.2, 0.33, -0.24)], [0.04, 0.034, 0.008], "metal")
        path(m, [H(-0.23, 0.07, 0), H(-0.42, 0.03 + 0.1 * sw, 0.06), H(-0.6, -0.04 + 0.2 * sw, 0.03)], [0.04, 0.034, 0.014], "c1")
    elif h == "stormhelm":
        cap(m, H, Rh, "c1")
        circlet(m, H, Rh, "metal", 0.09, 0.25, 0.026)
        m.box(H(0.215, 0.08, 0), (0.026, 0.022, 0.14), "glow", R=Rh, r=0.01)
        for z in (-1, 1):                                 # a bolt over each ear
            path(m, [H(0.02, 0.08, 0.26 * z), H(-0.12, 0.24, 0.32 * z), H(-0.04, 0.27, 0.34 * z), H(-0.16, 0.5, 0.4 * z)], [0.05, 0.034, 0.034, 0.005], "glow", 0.0)
        path(m, [H(0.17, 0.2, 0), H(-0.05, 0.36, 0), H(-0.3, 0.24, 0)], [0.026, 0.05, 0.012], "metal")
    elif h == "warhorns":
        cap(m, H, Rh, "metal")
        circlet(m, H, Rh, "gold", 0.09, 0.25, 0.028)
        m.box(H(0.21, 0.08, 0), (0.03, 0.05, 0.05), "gold", R=Rh, r=0.012)
        horns(m, H, [(0.0, 0.13, 0.24), (-0.02, 0.2, 0.4), (0.06, 0.36, 0.46), (0.16, 0.5, 0.38)], 0.075, 0.008, "white")
        for i in range(5):                                # a mane, down the back
            m.capsule(H(0.08 - 0.09 * i, 0.3 - 0.035 * i, 0), H(-0.02 - 0.12 * i - 0.06 * sw, 0.44 - 0.085 * i, 0), 0.055, 0.014, "c1", k=0.03)
        path(m, [H(-0.26, 0.05, 0), H(-0.34 - 0.08 * sw, -0.2, 0), H(-0.36 - 0.16 * sw, -0.4, 0)], [0.1, 0.085, 0.02], "c1", 0.03)
    elif h == "brokencrown":                              # a crown that lost an argument with a planet, and won
        cap(m, H, Rh, "c1")
        for a, q in ((-1.3, 0.3), (-0.8, 0.44), (-0.3, 0.33), (0.25, 0.5), (0.75, 0.28), (1.3, 0.4), (2.2, 0.3), (-2.2, 0.36)):
            m.capsule(H(-0.03 + 0.23 * math.cos(a), 0.13, 0.24 * math.sin(a)), H(-0.03 + 0.27 * math.cos(a), 0.13 + q * 0.75, 0.29 * math.sin(a)), 0.045, 0.006, "metal")
        circlet(m, H, Rh, "metal", 0.11, 0.245, 0.034)
        for a in (-0.55, 0.5):
            m.sphere(H(-0.03 + 0.245 * math.cos(a), 0.12, 0.25 * math.sin(a)), 0.026, "glow")
        m.box(H(0.218, 0.07, 0), (0.022, 0.016, 0.13), "glow", R=Rh, r=0.006)
        for i in range(4):                                # and it is on fire
            path(m, [H(-0.02 - 0.07 * i, 0.28 - 0.03 * i, 0.03 * (-1) ** i), H(-0.1 - 0.09 * i, 0.46 - 0.06 * i, 0.05 * (-1) ** i), H(-0.22 - 0.1 * i - 0.05 * sw, 0.6 - 0.1 * i, 0)], [0.07, 0.05, 0.006], "glow", 0.02)
    # -- Arcanist
    elif h == "nebulahat":
        brim(m, H, Rh, "c1", 0.41, 0.13, 0.1, "gold", 0.16, 0.18)
        path(m, [H(-0.04, 0.28, 0), H(-0.12, 0.46, 0.04), H(-0.27, 0.52, 0.09), H(-0.38, 0.42, 0.1)], [0.17, 0.1, 0.055, 0.02], "c1", 0.04)
        m.torus(H(-0.38, 0.38, 0.1), 0.04, 0.014, "gold", axis=rt)
        m.torus(H(-0.06, 0.34, 0.01), 0.27, 0.016, "glow", axis=Rh @ V(0.45, 1, 0.25))
        for t in (0.4, 2.5, 4.6):
            m.sphere(H(-0.06 + 0.27 * math.cos(t + sw), 0.34 - 0.12 * math.cos(t + sw) - 0.06 * math.sin(t + sw), 0.27 * math.sin(t + sw)), 0.036, "glow")
        gem(0.175, 0.038, 0.21)
    elif h == "voidcrown":                                # it does not touch the head. nothing touches the head
        for a in range(7):
            t = a * 0.898 + 0.45
            c = V(-0.04 + 0.26 * math.cos(t), 0.27, 0.27 * math.sin(t))
            m.capsule(H(*c), H(*(c + V(0.05 * math.cos(t), 0.26 if a % 2 else 0.18, 0.06 * math.sin(t)))), 0.036, 0.005, "gold")
            m.capsule(H(*c), H(*(c - V(0, 0.08, 0))), 0.036, 0.005, "gold")
        m.sphere(H(-0.04, 0.46, 0), 0.085, "visor")
        m.torus(H(-0.04, 0.46, 0), 0.14, 0.018, "glow", axis=Rh @ V(0.5, 1, -0.3))
        circlet(m, H, Rh, "c2", 0.1, 0.236, 0.024)
        gem(0.13)
    elif h == "emberhood":
        cowl(m, H, Rh, "c1", "gold")
        path(m, [H(-0.12, 0.22, 0), H(-0.18, 0.4, 0), H(-0.12, 0.52, 0)], [0.12, 0.075, 0.02], "c1", 0.05)
        path(m, [H(-0.12, 0.5, 0), H(-0.18 - 0.04 * sw, 0.6, 0.02), H(-0.1, 0.72, 0)], [0.055, 0.05, 0.005], "glow", 0.02)
        gem(0.15)
    elif h == "stormhat":
        brim(m, H, Rh, "c1", 0.36, 0.13, 0.08, "gold", 0.18, 0.15)
        for x, y, z, r in ((-0.03, 0.4, 0, 0.13), (0.08, 0.36, 0.1, 0.09), (-0.12, 0.36, -0.12, 0.1), (-0.1, 0.38, 0.13, 0.09), (0.06, 0.37, -0.1, 0.08)):
            m.sphere(H(x, y, z), r, "white", k=0.03)
        for z in (-1, 1):
            path(m, [H(0.06, 0.33, 0.12 * z), H(0.17, 0.27, 0.2 * z), H(0.12, 0.24, 0.24 * z), H(0.25, 0.14, 0.33 * z)], [0.024, 0.022, 0.022, 0.004], "glow", 0.0)
        gem(0.175, 0.034, 0.21)
    elif h == "prismcrown":
        circlet(m, H, Rh, "gold", 0.1, 0.24, 0.026)
        for a, q, r in ((0, 0.34, 0.05), (0.6, 0.25, 0.042), (-0.6, 0.25, 0.042), (1.25, 0.19, 0.036), (-1.25, 0.19, 0.036)):
            b = V(-0.02 + 0.225 * math.cos(a), 0.12, 0.235 * math.sin(a))
            t = b + V(0.05 * math.cos(a), q, 0.1 * math.sin(a))
            m.capsule(H(*b), H(*(b * 0.45 + t * 0.55)), r * 0.6, r, "glow" if a == 0 else "c2")
            m.capsule(H(*(b * 0.45 + t * 0.55)), H(*t), r, 0.005, "glow" if a == 0 else "c2")
        m.torus(H(-0.16, 0.2, 0), 0.3, 0.014, "glow", axis=Rh @ V(1, 0.15, 0))
    elif h == "elderhat":                                 # three storeys of hat
        brim(m, H, Rh, "c1", 0.42, 0.13, 0.08, "gold", 0.14, 0.2)
        m.ellipsoid(H(-0.05, 0.29, 0), (0.27, 0.026, 0.27), "c2", R=Rh @ rot(pitch=0.12))
        m.cyl(H(-0.05, 0.29, 0), H(-0.08, 0.42, 0), 0.165, "c1", k=0.02, r2=0.12)
        m.ellipsoid(H(-0.08, 0.42, 0), (0.18, 0.022, 0.18), "c2", R=Rh @ rot(pitch=0.16))
        path(m, [H(-0.08, 0.42, 0), H(-0.14, 0.56, 0), H(-0.27, 0.62, 0.03)], [0.11, 0.06, 0.012], "c1", 0.03)
        spark(m, H(-0.28, 0.61, 0.03), 0.1, "glow", up, rt, 0.024)
        for z in (-1, 1):
            path(m, [H(0.02, 0.13, 0.4 * z), H(0.02, -0.04 - 0.02 * sw, 0.41 * z)], [0.01, 0.01], "gold")
            m.sphere(H(0.02, -0.07, 0.41 * z), 0.036, "glow")
        gem(0.175, 0.04, 0.215)
    # -- Strider
    elif h == "scope":                                    # one eye does the work of forty
        circlet(m, H, Rh, "metal", 0.1, 0.232, 0.034, -0.1)
        m.cyl(H(0.16, 0.0, 0.09), H(0.3, 0.0, 0.1), 0.07, "metal", r2=0.082)
        m.cyl(H(0.2, 0.0, 0.092), H(0.312, 0.0, 0.1), 0.055, "glow", r2=0.066)
        m.capsule(H(0.17, 0.02, 0.12), H(0.0, 0.08, 0.24), 0.026, None, "metal")
        for z, q in ((0.25, 0.32), (-0.25, 0.2)):
            m.capsule(H(-0.02, 0.1, z), H(-0.08, 0.1 + q, z * 1.15), 0.018, 0.012, "metal")
            m.sphere(H(-0.08, 0.1 + q, z * 1.15), 0.026, "glow")
            m.torus(H(-0.06, 0.1 + q * 0.6, z * 1.1), 0.045, 0.01, "gold", axis=up)
        m.ellipsoid(H(-0.05, 0.17, 0), (0.22, 0.1, 0.23), "c1", R=Rh)
    elif h == "eyehelm":
        cap(m, H, Rh, "c1", 0.085)
        circlet(m, H, Rh, "gold", 0.09, 0.245, 0.026)
        m.box(H(0.215, 0.09, 0), (0.026, 0.024, 0.13), "gold", R=Rh, r=0.012)
        c = H(-0.05, 0.44, 0)
        m.ellipsoid(c, (0.03, 0.095, 0.2), "gold", R=Rh)
        m.ellipsoid(c + fw * 0.012, (0.03, 0.072, 0.165), "white", R=Rh)
        m.sphere(c + fw * 0.022, 0.062, "glow")
        m.sphere(c + fw * 0.07, 0.024, "visor")
        horns(m, H, [(-0.04, 0.12, 0.25), (-0.14, 0.3, 0.38), (-0.12, 0.52, 0.42)], 0.045, 0.008, "white")
        horns(m, H, [(-0.08, 0.08, 0.25), (-0.24, 0.2, 0.37), (-0.3, 0.36, 0.42)], 0.04, 0.008, "c1")
    elif h == "falconcap":
        m.ellipsoid(H(-0.04, 0.13, 0), (0.255, 0.15, 0.262), "c1", R=Rh)
        m.capsule(H(0.05, 0.13, 0), H(0.31, 0.1, 0), 0.13, 0.03, "c1", k=0.03)
        circlet(m, H, Rh, "leather", 0.09, 0.244, 0.022, -0.05)
        for q, y in ((0, 0.0), (1, 0.06)):
            path(m, [H(-0.02, 0.17, 0.23), H(-0.2, 0.28 + y, 0.3), H(-0.42 - 0.04 * sw, 0.28 + y * 2.4, 0.3)], [0.02, 0.045, 0.006], "white" if q else "c2", 0.02)
        m.sphere(H(0.0, 0.16, 0.245), 0.032, "glow")
    elif h == "galehood":
        cowl(m, H, Rh, "c1", "white")
        for i in range(4):
            path(m, [H(-0.02 - 0.08 * i, 0.27 - 0.02 * i, 0), H(-0.16 - 0.1 * i, 0.44 - 0.07 * i, 0)], [0.045, 0.008], "white" if i % 2 else "c2", 0.01)
        gem(0.15)
        m.torus(J["T"](0, 0.3, 0), 0.1, 0.045, "c2", k=0.03, axis=J["R"] @ Y)
    elif h == "beakhelm":
        cap(m, H, Rh, "c1", 0.085, 1.02)
        path(m, [H(0.12, 0.16, 0), H(0.31, 0.13, 0), H(0.36, 0.0, 0)], [0.1, 0.055, 0.008], "gold", 0.02)
        for z in (-1, 1):
            m.sphere(H(0.17, 0.15, 0.14 * z), 0.038, "glow")
            for q in range(3):
                path(m, [H(-0.03 - 0.05 * q, 0.16, 0.22 * z), H(-0.22 - 0.05 * q, 0.4 - 0.12 * q, (0.29 + 0.03 * q) * z)], [0.045, 0.008], ("c2", "white", "c1")[q])
    elif h == "skycrown":
        cap(m, H, Rh, "white", 0.085, 1.0)
        path(m, [H(0.13, 0.15, 0), H(0.29, 0.13, 0), H(0.33, 0.03, 0)], [0.09, 0.05, 0.008], "gold", 0.02)
        circlet(m, H, Rh, "gold", 0.1, 0.25, 0.026)
        for a in (-1.5, -1.0, -0.5, 0, 0.5, 1.0, 1.5):
            q = 0.36 - 0.05 * abs(a)
            m.capsule(H(-0.08, 0.24, 0.12 * a), H(-0.18, 0.24 + q, 0.24 * a), 0.034, 0.01, "c1" if abs(a) in (0.5, 1.5) else "gold")
            m.sphere(H(-0.18, 0.24 + q, 0.24 * a), 0.024, "glow")
        for z in (-1, 1):
            m.sphere(H(0.175, 0.15, 0.13 * z), 0.036, "glow")
    # -- Shade
    elif h == "moonhood":
        cowl(m, H, Rh, "c1", "c2")
        c, r = V(-0.06, 0.52, 0), 0.19
        pts = [H(*(c + V(0, r * math.sin(t), r * math.cos(t)))) for t in np.linspace(0.9, 5.4, 10)]
        path(m, pts, [0.004, 0.03, 0.05, 0.064, 0.07, 0.07, 0.064, 0.05, 0.03, 0.004], "glow")
        m.sphere(H(-0.06, 0.52, 0.1), 0.034, "gold")
        path(m, [H(-0.2, 0.15, 0), H(-0.38, 0.06 - 0.03 * sw, 0)], [0.13, 0.03], "c1", 0.05)
    elif h == "midnight":                                 # twelve strokes, and both hands point up
        cowl(m, H, Rh, "c1", "gold")
        c = V(-0.2, 0.14, 0)
        m.torus(H(*c), 0.4, 0.02, "gold", axis=Rh @ V(1, 0.1, 0))
        for a in range(12):
            t = a * math.pi / 6
            d = V(0, math.sin(t), math.cos(t))
            m.capsule(H(*(c + d * 0.36)), H(*(c + d * (0.48 if a % 3 == 0 else 0.42))), 0.022 if a % 3 == 0 else 0.013, 0.006, "glow" if a % 3 == 0 else "gold")
        m.capsule(H(-0.16, 0.28, 0), H(-0.18, 0.5, 0.012), 0.022, 0.006, "glow")
        gem(0.16, 0.03, 0.215)
        horns(m, H, [(0.0, 0.22, 0.14), (-0.05, 0.38, 0.19)], 0.06, 0.01, "c1")
    elif h == "gambler":                                  # brim over one eye, card in the band
        Q = Rh @ rot(roll=0.14, pitch=-0.06)
        m.ellipsoid(H(0.0, 0.14, 0), (0.35, 0.026, 0.33), "c1", R=Q)
        m.cyl(H(-0.02, 0.14, 0), H(-0.03, 0.3, 0.03), 0.225, "c1", k=0.02, r2=0.18)
        m.ellipsoid(H(-0.03, 0.3, 0.03), (0.17, 0.04, 0.17), "c1", R=Q, k=0.02)
        m.cyl(H(-0.02, 0.155, 0), H(-0.025, 0.2, 0.01), 0.23, "c2", r2=0.216)
        m.box(H(0.06, 0.25, 0.22), (0.05, 0.075, 0.01), "white", R=Q @ rot(roll=0.2, yaw=0.3), r=0.008)
        m.sphere(H(0.065, 0.25, 0.235), 0.018, "glow")
    elif h == "opera":                                    # a top hat and half a smile
        Q = Rh @ rot(roll=-0.12)
        m.ellipsoid(H(-0.02, 0.15, 0), (0.31, 0.024, 0.31), "c1", R=Q)
        m.cyl(H(-0.02, 0.15, 0), H(-0.03, 0.46, -0.04), 0.19, "c1", r2=0.215)
        m.cyl(H(-0.02, 0.165, 0), H(-0.023, 0.225, -0.007), 0.196, "c2", r2=0.198)
        m.sphere(H(0.17, 0.2, 0.06), 0.03, "glow")
        m.box(H(0.2, 0.005, -0.09), (0.03, 0.065, 0.085), "white", R=Rh @ rot(yaw=0.36), r=0.03)
        m.sphere(H(0.232, -0.01, -0.09), 0.026, "visor")
    elif h == "phantom":
        Q = Rh @ rot(pitch=-0.05, roll=0.08)
        m.ellipsoid(H(-0.02, 0.14, 0), (0.42, 0.024, 0.42), "c1", R=Q)
        m.ellipsoid(H(-0.03, 0.18, 0), (0.22, 0.13, 0.23), "c1", R=Q, k=0.02)
        m.torus(H(-0.02, 0.165, 0), 0.225, 0.022, "gold", axis=Q @ Y)
        prev = H(0.0, 0.2, -0.24)
        for q in range(1, 7):
            f = q / 6
            e = H(-0.55 * f - 0.08 * sw * f, 0.2 + 0.24 * math.sin(f * 2.4), -0.26 - 0.1 * f)
            m.capsule(prev, e, 0.03 + 0.03 * math.sin(f * 3), 0.03 + 0.03 * math.sin(min(1, f + 0.16) * 3), "c2", k=0.01)
            prev = e
        m.box(H(0.2, -0.0, 0), (0.035, 0.058, 0.18), "white", R=Rh, r=0.03)
        for z in (-1, 1):
            m.ellipsoid(H(0.238, 0.0, 0.085 * z), (0.012, 0.03, 0.036), "glow", R=Rh)
    elif h == "noface":                                   # a hood, a white mask, and nothing you will remember
        cowl(m, H, Rh, "c1", "c2")
        m.ellipsoid(H(0.12, -0.02, 0), (0.125, 0.19, 0.17), "white", R=Rh)
        m.ellipsoid(H(0.232, 0.0, 0.07), (0.016, 0.014, 0.036), "eye", R=Rh)
        m.ellipsoid(H(0.232, 0.0, -0.07), (0.016, 0.014, 0.036), "eye", R=Rh)
        path(m, [H(-0.16, 0.2, 0), H(-0.3, 0.27, 0), H(-0.38, 0.2, 0), H(-0.33, 0.13, 0)], [0.13, 0.07, 0.04, 0.015], "c1", 0.05)
        for a in range(3):
            t = a * 2.094 + sw
            m.torus(H(-0.05 + 0.02 * a, 0.33 + 0.075 * a, 0), 0.15 - 0.035 * a, 0.012, "glow", axis=Rh @ V(0.3 * math.cos(t), 1, 0.3 * math.sin(t)))
    # -- Acolyte
    elif h == "sunmitre":
        m.cyl(H(-0.03, 0.1, 0), H(-0.03, 0.26, 0), 0.246, "c1", r2=0.23)
        m.ellipsoid(H(-0.03, 0.28, 0), (0.17, 0.24, 0.23), "c1", k=0.03, R=Rh)
        m.cyl(H(-0.03, 0.1, 0), H(-0.03, 0.15, 0), 0.252, "gold", r2=0.249)
        c = H(0.12, 0.33, 0)
        m.sphere(c, 0.062, "glow")
        for a in range(9):
            t = math.pi * a / 8
            d = up * math.sin(t) + rt * math.cos(t)
            m.capsule(c + d * 0.08, c + d * (0.2 if a % 2 == 0 else 0.15), 0.02, 0.005, "gold")
        for z in (-1, 1):
            path(m, [H(-0.18, 0.1, 0.1 * z), H(-0.26 - 0.05 * sw, -0.3, 0.13 * z)], [0.05, 0.055], "c2", 0.02)
    elif h == "trihalo":                                  # three rings, none of which are held up by anything
        circlet(m, H, Rh, "gold", 0.1, 0.236, 0.02)
        gem(0.135, 0.036)
        for r, x, y, tl, w in ((0.2, -0.02, 0.36, 0.0, 0.022), (0.36, -0.2, 0.16, 1.0, 0.02), (0.46, -0.24, 0.16, 1.0, 0.012)):
            m.torus(H(x, y, 0), r, w, "glow", axis=Rh @ (V(-0.2, 1, 0) if not tl else V(1, 0.1, 0)))
        for a in range(12):
            t = a * math.pi / 6
            d = V(0, math.sin(t), math.cos(t))
            m.capsule(H(*(V(-0.24, 0.16, 0) + d * 0.47)), H(*(V(-0.25, 0.16, 0) + d * (0.6 if a % 2 == 0 else 0.53))), 0.018, 0.004, "gold")
    elif h == "strawhat":                                 # a wide cone, walked under for a thousand miles
        m.cyl(H(-0.02, 0.1, 0), H(-0.02, 0.33, 0), 0.42, "gold", r2=0.02, k=0.01)
        m.torus(H(-0.02, 0.1, 0), 0.42, 0.016, "leather", axis=up)
        m.torus(H(-0.02, 0.2, 0), 0.245, 0.012, "leather", axis=up)
        for z in (-1, 1):
            path(m, [H(0.04, 0.08, 0.24 * z), H(0.08, -0.2, 0.17 * z)], [0.014, 0.014], "c1")
    elif h == "sunburst":
        circlet(m, H, Rh, "c1", 0.1, 0.236, 0.034, -0.12)
        gem(0.13, 0.04)
        for a in range(11):
            t = -0.35 + a * (math.pi + 0.7) / 10
            d = V(0, math.sin(t), math.cos(t))
            m.capsule(H(*(V(-0.2, 0.1, 0) + d * 0.27)), H(*(V(-0.24, 0.1, 0) + d * (0.52 if a % 2 == 0 else 0.4))), 0.038, 0.006, "gold" if a % 2 == 0 else "glow")
        m.torus(H(-0.2, 0.1, 0), 0.28, 0.022, "gold", axis=Rh @ V(1, 0.1, 0))
    elif h == "sunmane":                                  # hair that caught the sunrise
        circlet(m, H, Rh, "gold", 0.1, 0.24, 0.03, -0.12)
        gem(0.13, 0.044)
        for a, y, q in ((0.0, 0.25, 0.3), (0.9, 0.22, 0.28), (-0.9, 0.22, 0.28), (1.8, 0.2, 0.32), (-1.8, 0.2, 0.32), (2.6, 0.16, 0.36), (-2.6, 0.16, 0.36), (3.14, 0.25, 0.4)):
            b = V(-0.06 + 0.13 * math.cos(a), y, 0.17 * math.sin(a))
            e = b + V(0.06 * math.cos(a) - 0.12 - 0.05 * sw, q, 0.16 * math.sin(a))
            path(m, [H(*b), H(*((b + e) / 2 + V(0.03, 0, 0))), H(*e)], [0.085, 0.06, 0.006], "glow", 0.03)
    # -- Tinker
    elif h == "cranehelm":
        m.ellipsoid(H(-0.03, 0.085, 0), (0.262, 0.235, 0.268), "c1", R=Rh)
        m.box(H(0.2, 0.12, 0), (0.05, 0.036, 0.17), "metal", R=Rh, r=0.02)
        for z in (-0.09, 0, 0.09):
            m.sphere(H(0.245, 0.12, z), 0.03, "glow")
        for z in (-1, 1):
            m.cyl(H(0, 0.03, 0.235 * z), H(0, 0.03, 0.32 * z), 0.09, "metal")
        path(m, [H(-0.1, 0.27, 0), H(-0.12, 0.5, 0), H(0.16, 0.56, 0)], [0.04, 0.034, 0.026], "metal")
        m.sphere(H(-0.12, 0.5, 0), 0.044, "gold")
        path(m, [H(0.16, 0.56, 0), H(0.17, 0.42, 0)], [0.01, 0.01], "gold")
        m.sphere(H(0.17, 0.4, 0), 0.036, "glow")
    elif h == "keep":                                     # somebody lives up there
        m.ellipsoid(H(-0.03, 0.08, 0), (0.266, 0.235, 0.27), "metal", R=Rh)
        m.box(H(0.21, 0.1, 0), (0.05, 0.03, 0.17), "c1", R=Rh, r=0.015)
        m.box(H(0.25, 0.1, 0), (0.018, 0.014, 0.13), "glow", R=Rh, r=0.006)
        m.cyl(H(-0.03, 0.24, 0), H(-0.03, 0.46, 0), 0.15, "c1", r2=0.14)
        m.cyl(H(-0.03, 0.44, 0), H(-0.03, 0.5, 0), 0.175, "metal", r2=0.18)
        for a in range(6):
            t = a * 1.047 + 0.3
            m.box(H(-0.03 + 0.155 * math.cos(t), 0.53, 0.155 * math.sin(t)), (0.026, 0.036, 0.042), "metal", R=Rh @ rot(yaw=-t), r=0.008)
        for a in (-0.7, 0.0, 0.7):
            m.box(H(-0.03 + 0.142 * math.cos(a), 0.36, 0.142 * math.sin(a)), (0.02, 0.042, 0.022), "glow", R=Rh @ rot(yaw=-a), r=0.006)
        for z in (-1, 1):
            m.cyl(H(-0.02, 0.02, 0.235 * z), H(-0.02, 0.02, 0.32 * z), 0.085, "gold")
    elif h == "brewcap":
        m.ellipsoid(H(-0.03, 0.1, 0), (0.25, 0.2, 0.256), "leather", R=Rh)
        circlet(m, H, Rh, "c1", 0.09, 0.246, 0.024)
        for z in (-1, 1):
            m.cyl(H(0.16, 0.14, 0.075 * z), H(0.236, 0.155, 0.08 * z), 0.06, "gold")
            m.cyl(H(0.19, 0.146, 0.076 * z), H(0.243, 0.157, 0.08 * z), 0.042, "glow")
        m.sphere(H(-0.04, 0.38, 0), 0.085, "glow")
        m.cyl(H(-0.04, 0.44, 0), H(-0.04, 0.55, 0), 0.03, "white", r2=0.038)
        m.torus(H(-0.04, 0.3, 0), 0.07, 0.018, "gold", axis=up)
    elif h == "beakmask":                                 # the doctor will see you, from a distance
        m.ellipsoid(H(-0.03, 0.13, 0), (0.36, 0.026, 0.36), "c1", R=Rh)
        m.cyl(H(-0.03, 0.13, 0), H(-0.03, 0.3, 0), 0.21, "c1", r2=0.19)
        m.cyl(H(-0.03, 0.145, 0), H(-0.03, 0.19, 0), 0.216, "gold", r2=0.212)
        path(m, [H(0.14, -0.05, 0), H(0.3, -0.08, 0), H(0.42, -0.17, 0)], [0.12, 0.065, 0.014], "white", 0.03)
        for z in (-1, 1):
            m.cyl(H(0.17, 0.005, 0.09 * z), H(0.235, 0.005, 0.105 * z), 0.056, "gold")
            m.cyl(H(0.19, 0.005, 0.094 * z), H(0.243, 0.005, 0.107 * z), 0.04, "glow")
    elif h == "stillhat":                                 # a top hat that is also, legally, a distillery
        m.ellipsoid(H(-0.02, 0.15, 0), (0.33, 0.026, 0.33), "c1", R=Rh)
        m.cyl(H(-0.02, 0.15, 0), H(-0.03, 0.42, 0), 0.19, "gold", r2=0.2)
        m.ellipsoid(H(-0.03, 0.42, 0), (0.2, 0.1, 0.2), "gold", R=Rh)
        m.cyl(H(-0.02, 0.17, 0), H(-0.022, 0.23, 0), 0.2, "c2", r2=0.2)
        m.sphere(H(0.16, 0.31, 0), 0.05, "glow")
        path(m, [H(-0.03, 0.5, 0), H(-0.03, 0.6, 0.06), H(-0.04, 0.56, 0.26), H(-0.04, 0.3, 0.3)], [0.034, 0.03, 0.028, 0.026], "gold")
        m.sphere(H(-0.04, 0.24, 0.3), 0.055, "glow")
    elif h == "catalyst":
        circlet(m, H, Rh, "gold", 0.1, 0.24, 0.03)
        gem(0.13, 0.04)
        for a in range(6):
            t = a * 1.047 + sw
            c = V(-0.04 + 0.27 * math.cos(t), 0.34 + 0.05 * math.sin(2 * t), 0.28 * math.sin(t))
            m.sphere(H(*c), 0.05, "glow" if a % 2 else "c1")
            m.capsule(H(*c), H(*(c + V(0, 0.12, 0))), 0.034, 0.004, "glow" if a % 2 else "c1", k=0.01)
        m.torus(H(-0.04, 0.33, 0), 0.27, 0.01, "gold", axis=up)
    # -- Minstrel
    elif h == "novacrest":
        m.box(H(0.21, 0.02, 0), (0.03, 0.045, 0.2), "visor", R=Rh, r=0.02)
        m.box(H(0.235, 0.03, 0), (0.014, 0.012, 0.17), "glow", R=Rh, r=0.005)
        circlet(m, H, Rh, "gold", 0.1, 0.236, 0.024)
        for a, q in ((0.5, 0.22), (1.0, 0.32), (1.57, 0.42), (2.14, 0.32), (2.64, 0.22)):
            m.capsule(H(-0.04, 0.2, 0.05 * math.cos(a)), H(-0.12, 0.2 + q * math.sin(a), q * 1.05 * math.cos(a)), 0.07, 0.008, "c1" if q in (0.32,) else "glow", k=0.02)
    elif h == "spheres":                                  # a small, well-tuned solar system
        circlet(m, H, Rh, "gold", 0.1, 0.24, 0.024)
        gem(0.135)
        c = V(-0.05, 0.42, 0)
        m.sphere(H(*c), 0.07, "glow")
        for r, tl, p, s in ((0.19, V(0.3, 1, 0.2), 0.6, 0.04), (0.29, V(0.45, 1, -0.25), 2.8, 0.05), (0.39, V(0.2, 1, 0.1), 4.6, 0.044)):
            m.torus(H(*c), r, 0.01, "gold", axis=Rh @ tl)
            a = unit(np.cross(tl, V(0, 0, 1)))
            b = unit(np.cross(tl, a))
            t = p + sw * 1.6
            m.sphere(H(*(c + a * r * math.cos(t) + b * r * math.sin(t))), s, ("c1", "white", "c2")[int(p) % 3])
    elif h == "veilband":
        circlet(m, H, Rh, "gold", 0.1, 0.24, 0.018)
        for a in np.linspace(-1.0, 1.0, 5):
            m.sphere(H(-0.02 + 0.245 * math.cos(a), 0.075, 0.25 * math.sin(a)), 0.02, "glow")
        gem(0.13, 0.03)
        m.ellipsoid(H(-0.09, 0.1, 0), (0.235, 0.2, 0.262), "c1", R=Rh)
        path(m, [H(-0.24, 0.08, 0), H(-0.34 - 0.12 * sw, -0.16, 0), H(-0.36 - 0.3 * sw, -0.44, 0)], [0.15, 0.13, 0.09], "c1", 0.05)
        m.box(H(0.2, -0.1, 0), (0.035, 0.06, 0.15), "c2", R=Rh, r=0.03)
    elif h == "moontiara":
        circlet(m, H, Rh, "gold", 0.11, 0.24, 0.02)
        c, r = V(0.16, 0.34, 0), 0.17
        pts = [H(*(c + V(0, r * math.sin(t), r * math.cos(t)))) for t in np.linspace(2.75, 6.67, 9)]
        path(m, pts, [0.005, 0.02, 0.032, 0.042, 0.046, 0.042, 0.032, 0.02, 0.005], "gold")
        m.sphere(H(0.17, 0.34, 0), 0.04, "glow")
        for z in (-1, 1):
            path(m, [H(-0.05, 0.13, 0.24 * z), H(-0.18, 0.12, 0.34 * z), H(-0.22 - 0.1 * sw, -0.12, 0.38 * z), H(-0.2 - 0.25 * sw, -0.34, 0.33 * z)], [0.04, 0.05, 0.05, 0.02], "c2", 0.02)
    elif h == "harlequin":                                # three points, three bells
        m.ellipsoid(H(-0.04, 0.09, 0), (0.252, 0.21, 0.262), "c1", R=Rh)
        circlet(m, H, Rh, "gold", 0.08, 0.246, 0.024)
        for x, z, mat in ((-0.05, 1, "c1"), (-0.05, -1, "c2"), (-1, 0, "c1")):
            if z:
                p = [H(-0.04, 0.2, 0.1 * z), H(-0.04, 0.42, 0.27 * z), H(0.02, 0.36 - 0.03 * sw, 0.46 * z), H(0.04, 0.22, 0.49 * z)]
            else:
                p = [H(-0.12, 0.22, 0), H(-0.3, 0.42, 0), H(-0.48, 0.3 - 0.05 * sw, 0), H(-0.5, 0.17, 0)]
            path(m, p, [0.13, 0.09, 0.05, 0.02], mat, 0.03)
            m.sphere(p[-1] - V(0, 0.03, 0), 0.042, "gold")
        m.box(H(0.2, 0.0, 0), (0.034, 0.06, 0.185), "white", R=Rh, r=0.03)
        for z in (-1, 1):
            m.ellipsoid(H(0.236, 0.0, 0.085 * z), (0.012, 0.034, 0.034), "glow", R=Rh)
    elif h == "peacock":
        circlet(m, H, Rh, "gold", 0.1, 0.24, 0.024)
        gem(0.13, 0.038)
        for a in np.linspace(-1.15, 1.15, 7):
            d = V(-0.12, math.cos(a), math.sin(a))
            b, e = V(-0.04, 0.17, 0) + d * 0.06, V(-0.06, 0.17, 0) + d * 0.43
            m.capsule(H(*b), H(*e), 0.02, 0.014, "gold")
            m.ellipsoid(H(*e), (0.02, 0.078, 0.05), "c1", R=Rh @ rot(roll=-a))
            m.sphere(H(*(e + V(0.016, 0, 0))), 0.026, "glow")
    # -- Wildcaller
    elif h == "elkcrown":
        m.ellipsoid(H(-0.05, 0.06, 0), (0.262, 0.25, 0.272), "c1", R=Rh)
        m.torus(H(0.07, 0.03, 0), 0.22, 0.05, "white", k=0.03, axis=Rh @ V(1, 0.22, 0))
        for z in (-1, 1):
            b = [H(-0.02, 0.2, 0.13 * z), H(-0.1, 0.34, 0.3 * z), H(-0.04, 0.48, 0.44 * z), H(0.06, 0.62, 0.42 * z)]
            path(m, b, [0.045, 0.038, 0.03, 0.008], "leather")
            for i, dx, dy in ((1, 0.17, 0.1), (2, -0.15, 0.13), (2, 0.16, 0.02)):
                m.capsule(b[i], b[i] + Rh @ V(dx, dy, 0.02 * z), 0.024, 0.006, "leather")
            m.capsule(b[2], b[2] - V(0, 0.13, 0), 0.008, None, "gold")
            m.sphere(b[2] - V(0, 0.15, 0), 0.036, "glow")
        gem(0.16, 0.032)
    elif h == "constellation":                            # antlers drawn between the stars
        m.ellipsoid(H(-0.05, 0.07, 0), (0.252, 0.24, 0.262), "c1", R=Rh)
        circlet(m, H, Rh, "gold", 0.1, 0.246, 0.024, -0.18)
        path(m, [H(-0.17, 0.02, 0), H(-0.24 - 0.1 * sw, -0.32, 0)], [0.17, 0.16], "c1", 0.05)
        for z in (-1, 1):
            p = [V(0.0, 0.2, 0.13), V(-0.08, 0.36, 0.3), V(0.08, 0.46, 0.38), V(-0.12, 0.54, 0.44), V(0.0, 0.68, 0.36)]
            q = [H(v[0], v[1], v[2] * z) for v in p]
            path(m, q, [0.014] * 5, "white", 0.0)
            path(m, [q[1], H(-0.22, 0.42, 0.34 * z)], [0.012, 0.012], "white", 0.0)
            for i, c in enumerate(q[1:] + [H(-0.22, 0.42, 0.34 * z)]):
                spark(m, c, 0.085 if i in (1, 3) else 0.06, "glow", up, rt, 0.022)
        gem(0.15, 0.036)
    elif h == "skullhood":
        cowl(m, H, Rh, "c1", "c2")
        m.ellipsoid(H(0.12, 0.2, 0), (0.13, 0.1, 0.13), "white", R=Rh)
        m.box(H(0.22, 0.13, 0), (0.035, 0.035, 0.07), "white", R=Rh, r=0.015)
        for z in (-1, 1):
            m.sphere(H(0.235, 0.2, 0.055 * z), 0.032, "glow")
        horns(m, H, [(0.05, 0.26, 0.1), (-0.02, 0.4, 0.22), (0.06, 0.48, 0.25)], 0.04, 0.008, "white")
    elif h == "bonecrown":
        m.ellipsoid(H(-0.05, 0.07, 0), (0.252, 0.24, 0.262), "c1", R=Rh)
        path(m, [H(-0.17, 0.02, 0), H(-0.23 - 0.1 * sw, -0.33, 0)], [0.17, 0.14], "c1", 0.05)
        circlet(m, H, Rh, "white", 0.1, 0.246, 0.03)
        for a in range(9):
            t = -1.9 + a * 0.475
            q = 0.3 if a % 2 == 0 else 0.18
            m.capsule(H(-0.02 + 0.24 * math.cos(t), 0.12, 0.25 * math.sin(t)), H(-0.04 + 0.27 * math.cos(t), 0.12 + q, 0.31 * math.sin(t)), 0.032, 0.008, "white")
        gem(0.14, 0.042)
    elif h == "paperlantern":                             # the light is on, and somebody is home
        c = V(-0.03, 0.36, 0)
        m.ellipsoid(H(*c), (0.24, 0.19, 0.25), "glow", R=Rh)
        for y, r in ((0.17, 0.2), (0.36, 0.252), (0.54, 0.14)):
            m.torus(H(-0.03, y, 0), r, 0.018, "c2", axis=up)
        for a in range(8):
            t = a * 0.785
            path(m, [H(-0.03 + r * math.cos(t), y, r * math.sin(t) * 1.03) for y, r in ((0.17, 0.2), (0.27, 0.24), (0.36, 0.25), (0.46, 0.22), (0.54, 0.14))], [0.011] * 5, "c2", 0.0)
        m.cyl(H(-0.03, 0.54, 0), H(-0.03, 0.6, 0), 0.11, "gold", r2=0.08)
        m.ellipsoid(H(-0.04, 0.12, 0), (0.262, 0.08, 0.27), "c1", R=Rh)
        for z in (-1, 1):
            path(m, [H(0.0, 0.14, 0.27 * z), H(0.0 - 0.05 * sw, -0.14, 0.29 * z)], [0.018, 0.024], "gold")
    elif h == "ferry":                                    # wide as a boat, with a curtain of coins
        m.cyl(H(-0.02, 0.12, 0), H(-0.02, 0.34, 0), 0.47, "c1", r2=0.05, k=0.02)
        m.torus(H(-0.02, 0.12, 0), 0.47, 0.018, "gold", axis=up)
        m.sphere(H(-0.02, 0.37, 0), 0.055, "glow")
        m.torus(H(-0.02, 0.24, 0), 0.24, 0.012, "gold", axis=up)
        for a in range(9):
            t = 1.0 + a * 0.535
            x, z = -0.02 + 0.44 * math.cos(t), 0.44 * math.sin(t)
            e = H(x - 0.05 * sw, -0.12 - 0.04 * (a % 2), z)
            m.capsule(H(x, 0.11, z), e, 0.009, None, "gold")
            m.sphere(e, 0.028, "gold" if a % 2 else "glow")


# ------------------------------------------------------------------ weapons
def weapon(m, J, L, w):
    hn, d = J["hnr"], J["wd"]
    side, F = frame(d)
    flat = np.cross(d, side)
    if w == "stick":                                      # a good stick
        path(m, [hn - d * 0.1, hn + d * 0.2, hn + d * 0.42 + side * 0.02], [0.024, 0.024, 0.018], "wood")
        m.capsule(hn + d * 0.26, hn + d * 0.34 + side * 0.07, 0.016, 0.01, "wood")
        m.capsule(hn - d * 0.03, hn + d * 0.04, 0.03, None, "c1")
    elif w == "wonderstick":                              # still the same stick
        path(m, [hn - d * 0.1, hn + d * 0.2, hn + d * 0.44], [0.026, 0.026, 0.022], "wood")
        m.capsule(hn + d * 0.26, hn + d * 0.34 + side * 0.08, 0.016, 0.01, "wood")
        m.torus(hn + d * 0.4, 0.032, 0.014, "gold", axis=d)
        spark(m, hn + d * 0.56, 0.17, "glow", d, side, 0.042)
        spark(m, hn + d * 0.56, 0.1, "gold", unit(d + side), unit(d - side), 0.024)
    elif w == "broom":
        m.capsule(hn - d * 0.3, hn + d * 0.26, 0.02, None, "wood")
        m.cyl(hn + d * 0.24, hn + d * 0.48, 0.04, "gold", r2=0.105)
        m.torus(hn + d * 0.27, 0.05, 0.014, "c1", axis=d)
    elif w == "ladle":                                    # sword on the way in, ladle on the way out
        m.capsule(hn - d * 0.08, hn + d * 0.05, 0.024, None, "leather")
        m.box(hn + d * 0.065, (0.018, 0.09, 0.024), "gold", R=F, r=0.008)
        m.capsule(hn + d * 0.05, hn + d * 0.38, 0.022, 0.018, "blade")
        m.sphere(hn + d * 0.46, 0.092, "blade")
        m.sphere(hn + d * 0.49 + flat * 0.04, 0.068, "glow")
    elif w == "herosword":
        m.capsule(hn - d * 0.08, hn + d * 0.05, 0.022, None, "c1")
        m.sphere(hn - d * 0.09, 0.032, "gold")
        for z in (-1, 1):
            m.capsule(hn + d * 0.06, hn + d * 0.11 + side * 0.13 * z, 0.026, 0.01, "gold")
        m.sphere(hn + d * 0.07, 0.034, "glow")
        m.box(hn + d * 0.31, (0.24, 0.05, 0.013), "blade", R=F, r=0.006)
        m.ellipsoid(hn + d * 0.55, (0.09, 0.05, 0.013), "blade", R=F)
    elif w == "sunblade":
        m.capsule(hn - d * 0.09, hn + d * 0.05, 0.023, None, "c1")
        m.sphere(hn - d * 0.1, 0.036, "gold")
        c = hn + d * 0.09
        m.torus(c, 0.07, 0.018, "gold", axis=flat)
        m.sphere(c, 0.044, "glow")
        for z in (-1, 1):
            m.capsule(c + side * 0.07 * z, c + side * 0.17 * z + d * 0.06, 0.024, 0.005, "gold")
        m.box(hn + d * 0.42, (0.28, 0.058, 0.014), "blade", R=F, r=0.006)
        m.box(hn + d * 0.41, (0.27, 0.024, 0.022), "glow", R=F, r=0.006)
        m.ellipsoid(hn + d * 0.69, (0.11, 0.058, 0.014), "blade", R=F)
    elif w in ("greatsword", "boltsword", "slab", "worldsplitter"):
        m.capsule(hn - d * 0.16, hn + d * 0.12, 0.024, None, "leather")
        m.sphere(hn - d * 0.18, 0.038, "gold")
        if w == "greatsword":
            m.box(hn + d * 0.13, (0.024, 0.13, 0.034), "gold", R=F, r=0.01)
            m.box(hn + d * 0.42, (0.29, 0.066, 0.017), "blade", R=F, r=0.008)
            m.ellipsoid(hn + d * 0.71, (0.13, 0.066, 0.017), "blade", R=F)
            m.box(hn + d * 0.4, (0.24, 0.018, 0.026), "glow", R=F, r=0.006)
        elif w == "boltsword":
            m.sphere(hn + d * 0.13, 0.05, "glow")
            m.capsule(hn + d * 0.13 - side * 0.14, hn + d * 0.13 + side * 0.14, 0.026, None, "metal")
            for i, s in enumerate((1, -1, 1)):            # a blade the shape of its own weather
                c = hn + d * (0.27 + 0.17 * i) + side * 0.03 * s
                m.box(c, (0.12, 0.06, 0.016), "glow" if i == 1 else "blade", R=F @ rot(roll=0.42 * s), r=0.008)
            m.capsule(hn + d * 0.66, hn + d * 0.88, 0.05, 0.004, "glow")
        elif w == "slab":
            m.box(hn + d * 0.14, (0.03, 0.12, 0.045), "gold", R=F, r=0.012)
            m.box(hn + d * 0.47, (0.3, 0.125, 0.028), "metal", R=F, r=0.014)
            m.box(hn + d * 0.47 + side * 0.115, (0.29, 0.028, 0.02), "blade", R=F, r=0.008)
            for q in (0.32, 0.47, 0.62):
                m.sphere(hn + d * q - side * 0.045 + flat * 0.02, 0.03, "glow")
                m.sphere(hn + d * q - side * 0.045 - flat * 0.02, 0.03, "glow")
        else:                                             # the pieces only stay together because they are told to
            for i, (q, wd_) in enumerate(((0.2, 0.09), (0.38, 0.105), (0.56, 0.095), (0.73, 0.07))):
                m.box(hn + d * q + side * (0.02 if i % 2 else -0.02), (0.072, wd_, 0.032), "c1", R=F @ rot(roll=0.14 * (-1) ** i), r=0.014)
            m.capsule(hn + d * 0.12, hn + d * 0.82, 0.046, 0.014, "glow")
            m.capsule(hn + d * 0.8, hn + d * 0.94, 0.05, 0.004, "metal")
            m.box(hn + d * 0.12, (0.028, 0.13, 0.04), "metal", R=F, r=0.01)
    elif w in ("nebulastaff", "blackstar", "emberstaff", "tempeststaff", "prismstaff", "elderstaff"):
        m.capsule(hn - d * 0.33, hn + d * 0.38, 0.02, 0.025, {"emberstaff": "wood", "prismstaff": "white", "blackstar": "c2"}.get(w, "metal"))
        m.torus(hn + d * 0.2, 0.027, 0.014, "gold", axis=d)
        c = hn + d * 0.54
        if w == "nebulastaff":
            for i in range(14):                           # a spiral galaxy on a stick
                t = i * 0.52
                r = 0.03 + 0.011 * i
                for s in (0, math.pi):
                    e = c + (d * math.cos(t + s) + side * math.sin(t + s)) * r
                    m.sphere(e, 0.032 - 0.0014 * i, "glow" if i < 9 else "c2", k=0.01)
            m.torus(c, 0.17, 0.012, "gold", axis=flat)
        elif w == "blackstar":
            m.sphere(c, 0.1, "visor")
            m.torus(c, 0.15, 0.02, "glow", axis=unit(d + side * 0.6))
            m.torus(c, 0.19, 0.011, "gold", axis=unit(d - side * 0.5 + flat * 0.3))
            for s in (-1, 1):
                path(m, [hn + d * 0.36, c - d * 0.08 + side * 0.15 * s, c + d * 0.12 + side * 0.17 * s], [0.026, 0.024, 0.005], "gold")
        elif w == "emberstaff":
            m.cyl(hn + d * 0.36, hn + d * 0.46, 0.04, "gold", r2=0.095)
            path(m, [hn + d * 0.47, hn + d * 0.56 + side * 0.02, hn + d * 0.72 - side * 0.03], [0.08, 0.065, 0.006], "glow", 0.02)
            for s in (-1, 1):
                path(m, [hn + d * 0.47 + side * 0.04 * s, hn + d * 0.6 + side * 0.08 * s], [0.045, 0.005], "glow", 0.02)
        elif w == "tempeststaff":
            for s in (-1, 1):
                path(m, [hn + d * 0.36, hn + d * 0.45 + side * 0.11 * s, hn + d * 0.68 + side * 0.09 * s], [0.028, 0.028, 0.012], "metal")
                m.sphere(hn + d * 0.68 + side * 0.09 * s, 0.03, "gold")
            path(m, [hn + d * 0.68 - side * 0.09, hn + d * 0.62 - side * 0.02, hn + d * 0.66 + side * 0.02, hn + d * 0.6 + side * 0.09], [0.016] * 4, "glow", 0.0)
            m.sphere(hn + d * 0.5, 0.045, "glow")
        elif w == "prismstaff":
            for a, q in ((0, 0.27), (0.7, 0.16), (-0.7, 0.16)):
                e = d * math.cos(a) + side * math.sin(a)
                m.capsule(hn + d * 0.38, hn + d * 0.4 + e * q * 0.55, 0.026, 0.05, "glow" if a == 0 else "c2")
                m.capsule(hn + d * 0.4 + e * q * 0.55, hn + d * 0.4 + e * q, 0.05, 0.004, "glow" if a == 0 else "c2")
            m.torus(hn + d * 0.4, 0.05, 0.016, "gold", axis=d)
        else:
            m.torus(c, 0.13, 0.02, "gold", axis=flat)
            for a in range(4):
                t = a * 1.571 + 0.785
                m.sphere(c + (d * math.cos(t) + side * math.sin(t)) * 0.13, 0.042, ("glow", "c2", "white", "c1")[a])
            spark(m, c, 0.1, "glow", d, side, 0.03)
            m.capsule(c + d * 0.13, c + d * 0.26, 0.024, 0.004, "gold")
    elif w in ("dawnstaff", "halostaff"):
        m.capsule(hn - d * 0.32, hn + d * 0.42, 0.021, None, "white")
        c = hn + d * (0.46 if w == "dawnstaff" else 0.56)
        if w == "dawnstaff":                              # half a sun, coming up over a gold horizon
            m.capsule(c - side * 0.15, c + side * 0.15, 0.024, None, "gold")
            m.sphere(c + d * 0.03, 0.082, "glow")
            for a in range(7):
                t = -1.3 + a * 0.433
                e = d * math.cos(t) + side * math.sin(t)
                m.capsule(c + e * 0.12, c + e * (0.25 if a % 2 else 0.2), 0.02, 0.004, "gold")
        else:
            for r, ax in ((0.14, flat), (0.1, unit(d + flat * 0.4)), (0.17, unit(side + d * 0.3))):
                m.torus(c, r, 0.014, "gold" if r == 0.14 else "glow", axis=ax)
            spark(m, c, 0.1, "glow", d, side, 0.034)
            for s in (-1, 1):
                path(m, [hn + d * 0.42, hn + d * 0.5 + side * 0.18 * s, hn + d * 0.68 + side * 0.24 * s], [0.026, 0.03, 0.006], "white")
    elif w in ("rockethammer", "worldhammer"):
        big = w == "worldhammer"
        m.capsule(hn - d * 0.14, hn + d * 0.34, 0.023, None, "c2")
        c = hn + d * 0.42
        m.box(c, (0.12, 0.17 + 0.03 * big, 0.115), "metal", R=F, r=0.03)
        m.box(c + side * (0.18 + 0.03 * big), (0.14, 0.04, 0.135), "gold" if big else "c1", R=F, r=0.02)
        m.cyl(c - side * 0.15, c - side * 0.28, 0.07, "c1", r2=0.1)
        path(m, [c - side * 0.27, c - side * 0.36, c - side * 0.47], [0.075, 0.05, 0.005], "glow", 0.02)
        m.box(c, (0.127, 0.032, 0.122), "glow", R=F, r=0.01)
        if big:
            m.torus(c + d * 0.13, 0.07, 0.02, "gold", axis=d)
            m.sphere(c + d * 0.15, 0.05, "glow")
            for q in (-0.1, 0.1):
                m.box(c + side * q, (0.13, 0.014, 0.126), "gold", R=F, r=0.006)
    elif w in ("flaskmace", "canestill", "catalysthammer"):
        m.capsule(hn - d * 0.14, hn + d * 0.3, 0.021, None, "wood" if w == "flaskmace" else "gold")
        c = hn + d * 0.42
        m.sphere(c, 0.1 if w != "canestill" else 0.085, "glow")
        m.torus(c, 0.1 if w != "canestill" else 0.088, 0.016, "gold", axis=flat)
        m.cyl(hn + d * 0.28, hn + d * 0.35, 0.034, "gold", r2=0.055)
        if w == "canestill":
            m.capsule(c + d * 0.08, c + d * 0.17, 0.03, 0.02, "gold")
            m.sphere(c + d * 0.19, 0.034, "c1")
        if w == "catalysthammer":
            for s in (-1, 1):
                m.sphere(c + side * 0.17 * s, 0.07, "c1")
                m.torus(c + side * 0.17 * s, 0.07, 0.014, "gold", axis=side)
            m.capsule(c + d * 0.09, c + d * 0.24, 0.036, 0.005, "glow")
    elif w in ("novaguitar", "sphereharp"):
        hl = J["hnl"]
        n = unit(hl - hn)
        fw = unit(J["R"] @ V(1, 0.1, 0) - n * float(np.dot(J["R"] @ V(1, 0.1, 0), n)))
        sd = np.cross(n, fw)
        B = np.stack([n, fw, sd], 1).astype(f32)
        c = hn - n * 0.03 - fw * 0.035
        top = hl + n * 0.17
        if w == "novaguitar":                             # five points and no volume control
            for a in range(5):
                t = a * 1.257 + 0.0
                e = n * math.cos(t) + sd * math.sin(t)
                m.capsule(c, c + e * (0.2 if a else 0.12), 0.07, 0.012, "c1", k=0.02)
            m.torus(c + fw * 0.055, 0.05, 0.014, "gold", axis=fw)
            m.sphere(c + fw * 0.05, 0.036, "glow")
            m.capsule(c + n * 0.08, top, 0.024, None, "metal")
            spark(m, top + n * 0.03, 0.1, "glow", n, sd, 0.03)
        else:
            pts = []
            for q in range(13):
                a = 0.6 + q * 0.42
                pts.append(c + n * 0.22 * math.cos(a) + sd * 0.24 * math.sin(a))
            path(m, pts, [0.015 + 0.03 * math.sin(q / 12 * 3.14) for q in range(13)], "gold")
            m.capsule(c - n * 0.18, top + n * 0.05, 0.022, 0.016, "white")
            for z in (-0.1, -0.05, 0, 0.05, 0.1):
                m.capsule(c - n * 0.17 + sd * z + fw * 0.02, top + sd * z * 0.3 + fw * 0.02, 0.009, None, "glow")
            m.sphere(top + n * 0.08, 0.05, "glow")
            m.torus(top + n * 0.08, 0.09, 0.012, "gold", axis=unit(n + fw * 0.5))
    elif w in ("herdcrook", "starcrook", "gravelantern", "soulcage", "oar"):
        mat = {"herdcrook": "leather", "starcrook": "white", "gravelantern": "wood", "soulcage": "metal", "oar": "wood"}[w]
        fwd = unit(J["R"] @ V(0.25, 0, 1) - d * float(np.dot(J["R"] @ V(0.25, 0, 1), d)))
        if w == "oar":                                    # for a river nobody rows back over
            m.capsule(hn - d * 0.34, hn + d * 0.42, 0.022, None, "wood")
            m.ellipsoid(hn + d * 0.58, (0.19, 0.075, 0.018), "wood", R=np.stack([d, fwd, np.cross(d, fwd)], 1).astype(f32))
            m.torus(hn + d * 0.4, 0.03, 0.014, "gold", axis=d)
            b = hn + d * 0.36 + fwd * 0.13
            m.capsule(hn + d * 0.36, b, 0.014, None, "gold")
        else:
            big = w in ("starcrook", "soulcage")
            ln, r = 0.42, 0.1 if not big else 0.12
            m.capsule(hn - d * 0.33, hn + d * ln, 0.022, None, mat)
            o_ = hn + d * ln + fwd * r
            prev = hn + d * ln
            for q in range(1, 9):
                a = math.pi - q * 0.44
                e = o_ + fwd * r * math.cos(a) + d * r * 1.2 * math.sin(a)
                m.capsule(prev, e, 0.022, 0.018, mat, k=0.004)
                prev = e
            b = prev
        if w == "herdcrook":
            for q in range(2):
                p = b - V(0, 0.06 + 0.11 * q, 0)
                m.cyl(p, p - V(0, 0.075, 0), 0.02, "gold", r2=0.056)
                m.sphere(p - V(0, 0.09, 0), 0.022, "glow")
            m.capsule(hn + d * 0.3, hn + d * 0.18 - fwd * 0.09, 0.03, 0.006, "c2")
        elif w == "starcrook":
            spark(m, o_, 0.13, "glow", d, fwd, 0.036)
            for q in range(3):
                spark(m, hn + d * (0.1 + 0.12 * q) + fwd * (0.07 if q % 2 else -0.07), 0.05, "glow", d, fwd, 0.014)
        else:
            k = {"gravelantern": 1.0, "soulcage": 1.35, "oar": 0.9}[w]
            m.capsule(b, b - V(0, 0.05, 0), 0.009, None, "gold")
            t = b - V(0, 0.05, 0)
            m.cyl(t, t - V(0, 0.035 * k, 0), 0.02, "gold", r2=0.066 * k)
            m.sphere(t - V(0, 0.095 * k, 0), 0.056 * k, "glow")
            for a in range(4):
                q = a * 1.571 + 0.4
                g = V(math.cos(q) * 0.062 * k, 0, math.sin(q) * 0.062 * k)
                m.capsule(t - V(0, 0.03 * k, 0) + g, t - V(0, 0.165 * k, 0) + g, 0.009, None, "metal")
            m.cyl(t - V(0, 0.16 * k, 0), t - V(0, 0.185 * k, 0), 0.07 * k, "gold", r2=0.05 * k)
    elif w in ("orbitbow", "horizonbow", "galebow", "talonbow", "skybow"):
        hb, db = J["hnl"], J["ld"]
        fw = unit(V(1, 0, 0) - db * db[0])
        ln = {"orbitbow": 0.4, "horizonbow": 0.47, "galebow": 0.35, "talonbow": 0.4, "skybow": 0.46}[w]
        mat = {"orbitbow": "metal", "horizonbow": "gold", "galebow": "wood", "talonbow": "metal", "skybow": "gold"}[w]
        draw, n, tips = J["p"]["draw"], 5, []
        for z in (-1, 1):
            prev = hb + fw * 0.04
            for i in range(1, n + 1):
                f = i / n
                q = hb + db * ln * f * z + fw * (0.04 - (0.13 + 0.05 * draw) * f * f)
                m.capsule(prev, q, 0.026 - 0.008 * f, None, mat)
                prev = q
            tips.append(prev)
            mid = hb + db * ln * 0.55 * z + fw * 0.03
            if w == "orbitbow":
                m.torus(mid, 0.075, 0.014, "glow", axis=db)
                m.box(hb + db * ln * 0.3 * z + fw * 0.05, (0.07, 0.034, 0.03), "c1", R=basis(db, fw), r=0.012)
            elif w == "horizonbow":
                m.torus(mid, 0.09, 0.012, "glow", axis=unit(db + fw * 0.4))
                m.capsule(prev, prev + db * 0.14 * z + fw * 0.11, 0.026, 0.005, "white")
                m.sphere(mid, 0.034, "glow")
            else:                                         # feathers along the limbs
                fm = {"galebow": ("white", "c2"), "talonbow": ("c1", "c2"), "skybow": ("white", "gold")}[w]
                for q in range(3):
                    b = hb + db * ln * (0.3 + 0.27 * q) * z + fw * 0.03
                    m.capsule(b, b + fw * (0.14 - 0.02 * q) + db * 0.12 * z, 0.026, 0.005, fm[q % 2])
                if w != "galebow":
                    m.capsule(prev, prev + db * 0.12 * z + fw * 0.1, 0.028, 0.004, "gold")
        if w in ("horizonbow", "skybow"):
            m.sphere(hb + fw * 0.07, 0.045, "glow")
        nock = (tips[0] + tips[1]) / 2 if draw <= 0 else J["hnr"]
        for t in tips:
            m.capsule(t, nock, 0.009, None, "glow")
        if draw > 0:
            tip = hb + fw * 0.22
            m.capsule(nock, tip, 0.013, None, "glow")
            spark(m, tip, 0.06, "glow", fw, db)
    elif w in ("harvest", "clockhands", "stilettos", "mirrors", "sunfists", "starfists", "cometfists", "morningfists", "fans", "moonfans", "chakrams", "starfans"):
        for z, (hn, d, el) in enumerate(((J["hnr"], J["wd"], J["elr"]), (J["hnl"], J["ld"], J["ell"]))):
            side, F = frame(d)
            flat = np.cross(d, side)
            fa = unit(hn - el)
            if w == "harvest":
                m.capsule(hn - d * 0.12, hn + d * 0.2, 0.02, None, "metal")
                pts = [hn + d * (0.2 + 0.2 * math.sin(f * 1.6)) + side * (0.34 * f * f - 0.03) for f in np.linspace(0, 1, 8)]
                path(m, pts, np.linspace(0.052, 0.006, 8), "glow")
                path(m, [p - d * 0.03 for p in pts[:6]], np.linspace(0.035, 0.01, 6), "metal")
            elif w == "clockhands":
                m.capsule(hn - d * 0.06, hn + d * 0.05, 0.021, None, "leather")
                m.torus(hn + d * 0.1, 0.05, 0.015, "gold", axis=flat)
                q = 0.46 if z == 0 else 0.34
                m.box(hn + d * (0.13 + q / 2), (q / 2, 0.02, 0.012), "blade", R=F, r=0.005)
                m.ellipsoid(hn + d * (0.1 + q * 0.72), (0.09, 0.05, 0.014), "glow", R=F)
                m.capsule(hn + d * (0.1 + q * 0.8), hn + d * (0.2 + q), 0.03, 0.003, "gold")
            elif w == "stilettos":
                m.capsule(hn - d * 0.05, hn + d * 0.04, 0.02, None, "leather")
                m.torus(hn + d * 0.03, 0.055, 0.013, "gold", axis=d)
                m.capsule(hn + d * 0.05, hn + d * 0.48, 0.022, 0.004, "blade")
            elif w == "mirrors":
                m.capsule(hn - d * 0.05, hn + d * 0.04, 0.02, None, "c2")
                for q, s, r in ((0.16, 0.0, 0.07), (0.28, 0.03, 0.06), (0.38, -0.02, 0.045)):
                    m.box(hn + d * q + side * s, (0.062, r, 0.012), "blade", R=F @ rot(roll=0.5 + q * 3), r=0.004)
                m.capsule(hn + d * 0.05, hn + d * 0.48, 0.014, 0.004, "glow")
            elif w in ("sunfists", "starfists", "cometfists", "morningfists"):
                k = {"sunfists": 1.0, "starfists": 1.15, "cometfists": 1.25, "morningfists": 1.4}[w]
                m.sphere(hn, 0.072 * k, "gold" if w != "sunfists" else "leather")
                m.cyl(hn - fa * 0.05, hn - fa * 0.15, 0.062 * k, "gold", r2=0.055 * k)
                m.sphere(hn + fa * 0.045, 0.046 * k, "glow")
                if w == "starfists":
                    spark(m, hn + fa * 0.06, 0.13, "gold", side, flat, 0.026)
                if w in ("cometfists", "morningfists"):
                    path(m, [hn - fa * 0.02 + Y * 0.05, hn - fa * 0.16 + Y * 0.1, hn - fa * 0.34 + Y * 0.12], [0.06, 0.045, 0.005], "glow", 0.02)
                    m.torus(hn - fa * 0.1, 0.085 * k, 0.014, "gold", axis=fa)
            elif w in ("fans", "moonfans", "starfans"):
                r = {"fans": 0.25, "moonfans": 0.29, "starfans": 0.33}[w]
                n = 7
                for q in range(n):
                    a = -0.95 + q * 1.9 / (n - 1)
                    e = d * math.cos(a) + side * math.sin(a)
                    m.capsule(hn, hn + e * r, 0.012, 0.026, "c1" if q % 2 else "c2", k=0.012)
                    if w != "fans":
                        m.sphere(hn + e * r, 0.026, "glow" if w == "starfans" or q % 2 == 0 else "gold")
                m.sphere(hn, 0.034, "gold")
            else:
                c = hn + d * 0.15
                m.torus(c, 0.13, 0.024, "metal", axis=flat)
                m.torus(c, 0.13, 0.012, "glow", axis=unit(flat + d * 0.2))
                for q in range(4):
                    t = q * 1.571 + 0.4
                    e = d * math.cos(t) + side * math.sin(t)
                    m.capsule(c + e * 0.13, c + unit(e + (side * math.cos(t) - d * math.sin(t)) * 0.8) * 0.23, 0.026, 0.004, "gold")


# ------------------------------------------------------------------ what hangs on the other hand
def off(m, J, L, o):
    hl, R, T, sw = J["hnl"], J["R"], J["T"], J["p"]["sway"]
    if o in ("potlid", "goldlid", "gate", "worldshield"):
        fc = unit(J["ld"] + V(0, 0.1, 0))
        c, Fs = hl + fc * 0.06, basis(fc)
        if o in ("potlid", "goldlid"):
            a, b = ("metal", "metal") if o == "potlid" else ("gold", "c1")
            m.ellipsoid(c - fc * 0.006, (0.018, 0.16, 0.16), a, R=Fs)
            m.ellipsoid(c + fc * 0.008, (0.024, 0.125, 0.125), b, R=Fs)
            m.capsule(c + fc * 0.02, c + fc * 0.055, 0.02, 0.03, "leather" if o == "potlid" else "glow")
        elif o == "gate":                                 # a door, with a handle on the wrong side for everyone else
            m.box(c, (0.026, 0.29, 0.2), "gold", R=Fs, r=0.02)
            m.box(c + fc * 0.012, (0.026, 0.265, 0.175), "metal", R=Fs, r=0.015)
            for y in (-0.16, 0.0, 0.16):
                m.box(c + fc * 0.034 + V(0, y, 0), (0.012, 0.018, 0.17), "gold", R=Fs, r=0.004)
            for z in (-0.1, 0.1):
                m.box(c + fc * 0.034 + Fs @ V(0, 0, z), (0.014, 0.255, 0.014), "c1", R=Fs, r=0.004)
            m.sphere(c + fc * 0.05, 0.055, "glow")
        else:
            m.ellipsoid(c, (0.03, 0.27, 0.27), "gold", R=Fs)
            m.ellipsoid(c + fc * 0.014, (0.034, 0.235, 0.235), "metal", R=Fs)
            m.ellipsoid(c + fc * 0.03, (0.045, 0.14, 0.14), "c1", R=Fs)
            m.torus(c + fc * 0.05, 0.18, 0.016, "glow", axis=fc)
            for a in range(8):
                t = a * 0.785
                e = Fs @ V(0, math.sin(t), math.cos(t))
                m.capsule(c + e * 0.26, c + e * 0.34, 0.03, 0.006, "gold")
            m.sphere(c + fc * 0.075, 0.05, "glow")
    elif o == "prisms":
        for a in range(3):
            t = a * 2.094 + sw * 2 + 0.5
            c = T(0.36 * math.cos(t), 0.3 + 0.06 * math.sin(2 * t), 0.44 * math.sin(t))
            mat = ("glow", "c2", "white")[a]
            m.capsule(c, c + V(0, 0.09, 0), 0.042, 0.004, mat)
            m.capsule(c, c - V(0, 0.09, 0), 0.042, 0.004, mat)
    elif o == "flask":
        c = hl + V(0.05, 0.06, 0)
        m.sphere(c, 0.068, "glow")
        m.cyl(c + V(0, 0.05, 0), c + V(0, 0.13, 0), 0.024, "white", r2=0.032)
        m.sphere(c + V(0, 0.14, 0), 0.026, "leather")


# ------------------------------------------------------------------ backs
def back(m, J, L, b):
    R, T, sw = J["R"], J["T"], J["p"]["sway"]
    ax = lambda x, y, z: R @ V(x, y, z)
    if b == "bedroll":
        m.capsule(T(-0.16, 0.26, -0.13), T(-0.16, 0.26, 0.13), 0.062, None, "c2")
        for z in (-0.07, 0.07):
            m.torus(T(-0.16, 0.26, z), 0.064, 0.012, "leather", axis=ax(0, 0, 1))
        m.box(T(-0.15, 0.12, 0), (0.055, 0.085, 0.09), "leather", R=R, r=0.03)
    elif b == "everything":                               # one of each, just in case
        m.box(T(-0.18, 0.16, 0), (0.085, 0.13, 0.13), "leather", R=R, r=0.03)
        m.box(T(-0.18, 0.27, 0), (0.092, 0.03, 0.137), "c1", R=R, r=0.02)
        m.capsule(T(-0.2, 0.1, -0.12), T(-0.24, 0.62, -0.2), 0.016, None, "wood")
        m.sphere(T(-0.243, 0.65, -0.203), 0.042, "glow")
        m.capsule(T(-0.2, 0.2, 0.05), T(-0.22, 0.52, 0.13), 0.02, None, "blade")
        m.box(T(-0.21, 0.36, 0.09), (0.02, 0.012, 0.06), "gold", R=R, r=0.005)
        path(m, [T(-0.25, 0.62, 0.3), T(-0.3, 0.45, 0.32), T(-0.3, 0.2, 0.3), T(-0.25, 0.02, 0.22)], [0.012, 0.02, 0.02, 0.012], "wood")
        m.capsule(T(-0.19, 0.0, -0.1), T(-0.19, 0.0, 0.1), 0.045, None, "c2")
    elif b in ("scarf", "twinscarf"):
        m.torus(T(0, 0.29, 0), 0.1, 0.045, "c1" if b == "scarf" else "c2", k=0.03, axis=R @ Y)
        for z in ((1,) if b == "scarf" else (-1, 1)):
            path(m, [T(-0.1, 0.28, 0.05 * z), T(-0.26, 0.24 + 0.05 * sw, 0.1 * z), T(-0.42 - 0.06 * sw, 0.12 + 0.12 * sw, 0.09 * z), T(-0.52 - 0.14 * sw, -0.05 + 0.22 * sw, 0.15 * z)], [0.05, 0.055, 0.06, 0.03], "c1" if b == "scarf" else "c2", 0.02)
    elif b in ("starcape", "feathercape", "furmantle", "herocape"):
        n = 6
        ln = {"starcape": 0.54, "feathercape": 0.42, "furmantle": 0.4, "herocape": 0.5}[b]
        prev = T(-0.1, 0.3, 0)
        for i in range(1, n + 1):
            f = i / n
            y = max(0.06, prev[1] - ln / n)
            q = V(T(-0.12, 0.3, 0)[0] - 0.06 * f - (0.42 if b == "herocape" else 0.3) * sw * f ** 1.5 - (0.14 * f if J["p"].get("sit") else 0), y, T(0, 0.3, 0)[2])
            dv = unit(q - prev)
            z = ax(0, 0, 1)
            F = np.stack([dv, unit(np.cross(z, dv)), z], 1).astype(f32)
            m.ellipsoid((prev + q) / 2, (ln / n * 0.95, 0.035, 0.14 + 0.09 * f), L.get("cape", "c1"), k=0.03, R=F)
            if b == "starcape":
                for s in ((-0.1, 0.03) if i % 2 else (0.09, -0.02)):
                    m.sphere((prev + q) / 2 - F[:, 1] * 0.036 + z * s * (1 + f), 0.017, "glow")
            if b == "feathercape" and i > 1:
                for s in (-1, 0, 1):
                    m.ellipsoid(q + z * s * (0.09 + 0.05 * f) - V(0.02, 0, 0), (0.07, 0.02, 0.045), "white" if (i + s) % 2 else L.get("cape", "c1"), R=F)
            prev = q
        if b == "furmantle":
            for a in range(9):
                t = 1.0 + a * 0.535
                m.sphere(T(0.13 * math.cos(t) - 0.02, 0.31, 0.19 * math.sin(t)), 0.066, "white", k=0.03)
        if b in ("starcape", "herocape"):
            for z in (-1, 1):
                m.sphere(T(0.06, 0.31, 0.1 * z), 0.034, "gold")
        if b == "starcape":
            m.ellipsoid(prev + V(0, 0.012, 0), (0.03, 0.022, 0.23), "gold", R=R)
    elif b == "banners":
        for z in (-1, 1):
            a, e = T(-0.13, 0.12, 0.08 * z), T(-0.2, 0.74, 0.22 * z)
            m.capsule(a, e, 0.018, None, "gold")
            m.sphere(e, 0.03, "glow")
            m.box(e + ax(-0.08 - 0.04 * sw, -0.12, 0.02 * z), (0.09, 0.11, 0.012), "c1", R=R @ rot(yaw=0.15 * z), r=0.006)
            m.box(e + ax(-0.08 - 0.04 * sw, -0.12, 0.02 * z), (0.02, 0.08, 0.016), "gold", R=R @ rot(yaw=0.15 * z), r=0.004)
    elif b == "hexwall":                                  # panels of light that arrive before the blow does
        for z, y, x in ((-0.34, 0.42, -0.2), (0.34, 0.42, -0.2), (-0.42, 0.1, -0.16), (0.42, 0.1, -0.16), (0, 0.6, -0.26)):
            c = T(x, y + 0.02 * math.sin(sw * 6 + z * 9), z)
            m.cyl(c - ax(0.014, 0, 0), c + ax(0.014, 0, 0), 0.12, "metal")
            m.torus(c, 0.12, 0.016, "gold", axis=ax(1, 0, 0))
            m.sphere(c, 0.045, "glow")
    elif b == "shards":                                   # it walked off with a few pieces of what it broke
        for i, (x, y, z, r) in enumerate(((-0.26, 0.46, -0.32, 0.075), (-0.3, 0.2, 0.36, 0.09), (-0.34, 0.6, 0.18, 0.06), (-0.3, 0.02, -0.34, 0.06), (-0.36, 0.34, 0.0, 0.08))):
            c = T(x, y + 0.03 * math.sin(sw * 5 + i * 2), z)
            m.box(c, (r, r * 0.8, r * 0.7), "c1", R=R @ rot(yaw=i * 1.3, pitch=i * 0.7), r=0.012)
            m.sphere(c, r * 0.86, "glow")
        path(m, [T(-0.1, 0.3, 0), T(-0.24 - 0.1 * sw, 0.05, 0), T(-0.3 - 0.3 * sw, -0.2, 0)], [0.12, 0.14, 0.04], "c2", 0.04)
    elif b == "riftwings":
        for z in (-1, 1):
            for q, (a, l_) in enumerate(((1.0, 0.5), (0.55, 0.46), (0.1, 0.38))):
                r0 = T(-0.17, 0.26 - 0.04 * q, 0.1 * z)
                e = r0 + ax(-0.1, math.sin(a) * l_, math.cos(a) * l_ * z)
                mid = (r0 + e) / 2 + ax(0, 0.03, 0)
                m.capsule(r0 * 0.7 + e * 0.3, mid, 0.01, 0.05, "visor")
                m.capsule(mid, e, 0.05, 0.005, "visor")
                m.capsule(r0 * 0.7 + e * 0.3 + ax(0.03, 0, 0), e, 0.018, 0.004, "glow")
    elif b == "elementwheel":
        c = T(-0.24, 0.34, 0)
        m.torus(c, 0.34, 0.018, "gold", axis=ax(1, 0.1, 0))
        for a in range(6):
            t = a * 1.047 + sw * 1.5
            e = ax(0, math.sin(t), math.cos(t))
            m.sphere(c + e * 0.34, 0.055, ("glow", "c2", "white")[a % 3])
            m.capsule(c + e * 0.1, c + e * 0.3, 0.012, None, "gold")
    elif b == "satellite":
        m.box(T(-0.17, 0.2, 0), (0.06, 0.1, 0.09), "metal", R=R, r=0.02)
        for z in (-1, 1):
            m.capsule(T(-0.18, 0.24, 0.08 * z), T(-0.22, 0.3, 0.2 * z), 0.016, None, "metal")
            m.box(T(-0.23, 0.32, 0.33 * z), (0.016, 0.08, 0.14), "visor", R=R @ rot(roll=-0.2 * z), r=0.006)
            for q in (-0.07, 0.07):
                m.box(T(-0.225, 0.32 - q * 0.2 * z, (0.33 + q) * z), (0.02, 0.08, 0.007), "gold", R=R @ rot(roll=-0.2 * z), r=0.003)
        m.capsule(T(-0.18, 0.3, 0), T(-0.24, 0.5, 0), 0.016, None, "metal")
        m.ellipsoid(T(-0.24, 0.54, 0), (0.03, 0.1, 0.1), "white", R=R @ rot(pitch=0.5))
        m.sphere(T(-0.19, 0.57, 0), 0.026, "glow")
    elif b in ("paperwings", "moonwings"):                            # the first pair is made of paper and wire
        real, flap = b == "moonwings", 0.1 * sw
        for z in (-1, 1):
            root = T(-0.14, 0.27, 0.05 * z)
            for q, (a, l_, w) in enumerate(((0.75, 0.62, 0.17), (0.1, 0.5, 0.19), (-0.75, 0.42, 0.15)) if real else ((-0.5, 0.42, 0.13), (-1.0, 0.46, 0.13))):
                d = ax(-0.5, math.sin(a + flap), math.cos(a) * z)
                d = unit(d)
                c = root + d * l_ * 0.56
                m.ellipsoid(c, (l_ * 0.52, 0.016, w), "white" if real and q != 1 else "c2" if q else "white", R=basis(d, ax(1, 0, 0.2 * z)), k=0.02)
                m.ellipsoid(c + ax(0.016, 0, 0) + d * 0.05, (0.075 if real else 0.05, 0.016, 0.07 if real else 0.045), "glow" if real else "c1", R=basis(d, ax(1, 0, 0.2 * z)))
                m.ellipsoid(c + ax(0.03, 0, 0) + d * 0.05, (0.034, 0.014, 0.032), "c1" if real else "c2", R=basis(d, ax(1, 0, 0.2 * z)))
                if not real:
                    m.capsule(root, root + d * l_ * 1.05, 0.009, None, "metal")
        for q in range(9):                                                                               # a collar of fur
            t = q * math.tau / 9
            m.sphere(T(0.02 + 0.13 * math.cos(t), 0.33 + 0.012 * (q % 2), 0.15 * math.sin(t)), 0.062, "white", k=0.03)
    elif b == "solarwings":
        for z in (-1, 1):
            root = T(-0.12, 0.28, 0.06 * z)
            for q, (a, l_) in enumerate(((1.0, 0.56), (0.5, 0.52), (0.0, 0.42))):
                d = ax(-0.22, math.sin(a + 0.12 * sw), math.cos(a) * z)
                m.capsule(root, root + d * l_ * 0.35, 0.02, None, "gold")
                for s in range(3):
                    c = root + d * l_ * (0.45 + 0.25 * s)
                    m.box(c, (l_ * 0.11, 0.045 - 0.008 * s, 0.012), "visor" if s % 2 else "c1", R=basis(unit(d), ax(1, 0, 0)), r=0.006)
                m.sphere(root + d * l_ * 1.08, 0.026, "glow")
    elif b in ("featherwings", "grandwings", "sixwings", "tinywings"):
        flap = 0.12 * math.sin(2 * math.pi * sw) + 0.25 * sw
        sets = {"featherwings": [(0.0, 0.92)], "grandwings": [(0.0, 1.28)], "tinywings": [(0.0, 0.5)], "sixwings": [(0.34, 1.08), (-0.1, 0.98), (-0.62, 0.74)]}[b]
        for tilt, k in sets:
            for z in (-1, 1):
                root = T(-0.12, 0.26 + 0.05 * tilt, 0.05 * z)
                a = 0.75 + tilt + flap * 0.5
                elbow = root + ax(-0.12, math.sin(a) * 0.27, math.cos(a) * 0.27 * z) * k
                m.capsule(root, elbow, 0.034 * k, 0.03 * k, "gold")
                for q in range(6):
                    f = q / 5
                    s0 = root + (elbow - root) * (0.3 + 0.7 * f)
                    t = a - 1.7 + 1.55 * f
                    tip = s0 + ax(-0.08, math.sin(t), math.cos(t) * z) * (0.3 + 0.1 * f) * k
                    m.ellipsoid((s0 + tip) / 2, (np.linalg.norm(tip - s0) / 2 + 0.02, 0.018, 0.045 * k + 0.008), ("white", "c1")[q % 2] if b == "featherwings" else ("white" if q < 5 or b != "grandwings" else "gold"), R=basis(tip - s0, ax(1, 0, 0)))
                    if q % 2 and b != "featherwings":
                        m.sphere(tip, 0.02, "glow")
    elif b == "sunhands":                                 # a thousand arms, of which eight fit in the picture
        c = T(-0.2, 0.3, 0)
        m.torus(c, 0.2, 0.02, "glow", axis=ax(1, 0.1, 0))
        for a in range(8):
            t = -0.55 + a * (math.pi + 1.1) / 7
            e = ax(-0.02, math.sin(t), math.cos(t))
            p = c + e * (0.46 + 0.02 * math.sin(sw * 6 + a))
            m.capsule(c + e * 0.22, p, 0.028, 0.034, "gold")
            m.sphere(p, 0.06, "gold")
            for q in (-0.03, 0.0, 0.03):
                m.capsule(p, p + e * 0.085 + ax(0, 0, 0) + unit(np.cross(e, ax(1, 0, 0))) * q, 0.018, 0.012, "gold")
            m.sphere(p + ax(0.045, 0, 0), 0.024, "glow")
    elif b in ("cannons", "fortress"):
        big = b == "fortress"
        m.box(T(-0.2, 0.2, 0), (0.1, 0.17, 0.16), "c1", R=R, r=0.04)
        m.sphere(T(-0.3, 0.2, 0), 0.06, "glow")
        m.torus(T(-0.3, 0.2, 0), 0.068, 0.018, "metal", axis=ax(1, 0, 0))
        for z in (-1, 1):
            a = T(-0.12, 0.45, 0.2 * z)
            m.capsule(T(-0.2, 0.3, 0.12 * z), a, 0.05, None, "metal")
            m.cyl(a - ax(0.1, 0, 0), a + ax(0.2, 0.05, 0), 0.066, "metal", r2=0.056)
            m.torus(a + ax(0.2, 0.05, 0), 0.056, 0.018, "gold", axis=ax(1, 0.25, 0))
            m.sphere(a + ax(0.205, 0.05, 0), 0.04, "glow")
            if big:
                m.cyl(T(-0.28, 0.3, 0.13 * z), T(-0.32, 0.66, 0.16 * z), 0.044, "metal", r2=0.052)
                m.sphere(T(-0.322, 0.67, 0.16 * z), 0.042, "glow")
                m.box(T(-0.16, 0.1, 0.27 * z), (0.12, 0.15, 0.035), "metal", R=R, r=0.015)
                m.box(T(-0.16, 0.1, 0.305 * z), (0.09, 0.03, 0.012), "gold", R=R, r=0.005)
                m.capsule(a - ax(0.02, -0.1, 0), a + ax(0.16, 0.13, 0), 0.034, 0.03, "metal")
                m.sphere(a + ax(0.165, 0.13, 0), 0.026, "glow")
    elif b in ("flasks", "alembic"):
        m.box(T(-0.16, 0.16, 0), (0.05, 0.12, 0.12), "leather", R=R, r=0.02)
        if b == "flasks":
            for i, (y, z) in enumerate(((0.3, -0.12), (0.34, 0.0), (0.3, 0.12), (0.12, -0.08), (0.12, 0.08))):
                c = T(-0.24, y, z)
                m.sphere(c, 0.058, "glow" if i % 2 else "c2")
                m.cyl(c + V(0, 0.045, 0), c + V(0, 0.1, 0), 0.02, "white", r2=0.026)
        else:
            c = T(-0.22, 0.26, 0)
            for a in range(7):
                t = 0.1 + a * (math.pi - 0.2) / 6
                e = ax(-0.02, math.sin(t), math.cos(t))
                q = c + e * 0.42
                m.capsule(c, q, 0.014, None, "gold")
                m.sphere(q, 0.07, ("glow", "c1", "white")[a % 3])
                m.torus(q, 0.07, 0.012, "gold", axis=ax(1, 0, 0))
                m.capsule(q + e * 0.06, q + e * 0.13, 0.024, 0.014, "gold")
            m.sphere(c, 0.075, "glow")
    elif b == "tank":                                     # it waves, if you wave first
        m.cyl(T(-0.2, 0.04, 0), T(-0.2, 0.4, 0), 0.12, "glow")
        for y in (0.04, 0.4):
            m.cyl(T(-0.2, y - 0.02, 0), T(-0.2, y + 0.02, 0), 0.132, "metal")
        m.sphere(T(-0.22, 0.44, 0), 0.05, "gold")
        for z in (-1, 1):
            m.sphere(T(-0.312, 0.24, 0.045 * z), 0.024, "eye")
            m.capsule(T(-0.2, 0.42, 0.1 * z), T(-0.12, 0.3, 0.15 * z), 0.02, None, "leather")
        for a in (-1.2, 0, 1.2):
            m.capsule(T(-0.2 - 0.12 * math.cos(a), 0.04, 0.12 * math.sin(a)), T(-0.2 - 0.12 * math.cos(a), 0.4, 0.12 * math.sin(a)), 0.012, None, "metal")
    elif b == "speakers":
        for z in (-1, 1):
            c = T(-0.18, 0.4 + 0.02 * math.sin(sw * 6), 0.36 * z)
            m.box(c, (0.07, 0.14, 0.1), "c2", R=R @ rot(yaw=0.25 * z), r=0.02)
            for y, r in ((0.05, 0.056), (-0.065, 0.042)):
                m.cyl(c + ax(0.05, y, 0), c + ax(0.085, y, 0), r + 0.014, "metal")
                m.cyl(c + ax(0.06, y, 0), c + ax(0.095, y, 0), r, "glow")
        path(m, [T(-0.1, 0.3, 0), T(-0.24 - 0.1 * sw, 0.05, 0), T(-0.3 - 0.3 * sw, -0.16, 0)], [0.12, 0.15, 0.1], "c1", 0.04)
    elif b == "organ":
        for z in (-1, 1):
            for q in range(5):
                a = T(-0.18, 0.16, (0.08 + 0.055 * q) * z)
                e = T(-0.26, 0.72 - 0.09 * q, (0.12 + 0.085 * q) * z)
                m.capsule(a, e, 0.026, 0.034, "gold" if q % 2 == 0 else "white")
                m.sphere(e, 0.026, "glow")
        m.capsule(T(-0.2, 0.2, -0.3), T(-0.2, 0.2, 0.3), 0.03, None, "metal")
        path(m, [T(-0.1, 0.26, 0), T(-0.22 - 0.1 * sw, 0.02, 0), T(-0.28 - 0.3 * sw, -0.22, 0)], [0.12, 0.15, 0.11], "c2", 0.04)
    elif b in ("ribbons", "tail"):
        if b == "ribbons":
            for z, w_ in ((-1, "c2"), (1, "c1")):
                pts = [T(-0.1, 0.14, 0.05 * z)]
                for q in range(1, 7):
                    f = q / 6
                    pts.append(T(-0.12 - 0.42 * f - 0.1 * sw * f, 0.14 - 0.3 * f + 0.16 * math.sin(f * 5 + 2 * sw + z), (0.1 + 0.3 * f + 0.07 * math.sin(f * 6)) * z))
                pts = [V(p[0], max(p[1], 0.07), p[2]) for p in pts]
                path(m, pts, np.linspace(0.05, 0.018, 7), w_, 0.02)
            m.sphere(T(-0.13, 0.13, 0), 0.05, "gold")
        else:                                             # the peacock
            c = T(-0.14, 0.08, 0)
            for row, (n, r, s) in enumerate(((9, 0.62, 0.075), (7, 0.42, 0.06))):
                for a in range(n):
                    t = 0.15 + a * (math.pi - 0.3) / (n - 1)
                    e = ax(-0.28 + 0.1 * row, math.sin(t), math.cos(t))
                    p = c + e * r
                    m.capsule(c, p, 0.014, 0.02, "c1" if row else "c2")
                    m.ellipsoid(p, (s * 1.25, 0.02, s * 0.8), "c1", R=basis(unit(e), ax(1, 0, 0)))
                    m.sphere(p + ax(0.024, 0, 0), s * 0.5, "gold")
                    m.sphere(p + ax(0.045, 0, 0), s * 0.32, "glow")
    elif b == "lanterns":
        m.capsule(T(-0.12, 0.4, -0.42), T(-0.12, 0.4, 0.42), 0.022, None, "wood")
        m.capsule(T(-0.14, 0.1, 0), T(-0.12, 0.42, 0), 0.03, None, "wood")
        for i, z in enumerate((-0.42, -0.2, 0.2, 0.42)):
            y = 0.24 - 0.08 * (abs(z) < 0.3)
            p = T(-0.12, 0.4, z)
            c = V(p[0] - 0.04 * sw, p[1] - (0.4 - y), p[2])
            m.capsule(p, c, 0.008, None, "gold")
            m.sphere(c - V(0, 0.05, 0), 0.062, "glow")
            m.cyl(c, c - V(0, 0.02, 0), 0.034, "gold")
            m.cyl(c - V(0, 0.1, 0), c - V(0, 0.12, 0), 0.034, "gold")


# ------------------------------------------------------------------ small things that make a silhouette
def extra(m, J, L, e):
    R, T, sw = J["R"], J["T"], J["p"]["sway"]
    ax = lambda x, y, z: R @ V(x, y, z)
    if e == "beads":
        for a in range(12):
            t = a * math.pi / 6
            m.sphere(T(0.0 + 0.15 * math.cos(t), 0.25 - 0.06 * math.cos(t), 0.16 * math.sin(t)), 0.036, "leather" if a % 3 else "gold")
    elif e == "falcon":                                   # a good bird. it knows
        c = J["shr"] + ax(0.03, 0.15, 0.2)
        m.ellipsoid(c, (0.075, 0.1, 0.062), "c2", R=R @ rot(pitch=0.25))
        m.ellipsoid(c + ax(0.035, -0.02, 0), (0.05, 0.075, 0.046), "white", R=R)
        h_ = c + ax(0.03, 0.11, 0)
        m.sphere(h_, 0.052, "white")
        m.capsule(h_ + ax(0.04, 0, 0), h_ + ax(0.085, -0.025, 0), 0.02, 0.005, "gold")
        for z in (-1, 1):
            m.sphere(h_ + ax(0.034, 0.012, 0.03 * z), 0.014, "eye")
            m.capsule(c + ax(-0.01, 0.05, 0.06 * z), c + ax(-0.12, -0.11, 0.05 * z), 0.036, 0.008, "c2")
        m.capsule(c + ax(-0.04, -0.06, 0), c + ax(-0.13, -0.18, 0), 0.034, 0.02, "c1")
    elif e == "cards":
        for a in range(5):
            t = a * 1.257 + sw * 2
            c = T(0.36 * math.cos(t), 0.22 + 0.07 * math.sin(2 * t), 0.44 * math.sin(t))
            F = R @ rot(yaw=-t + 0.4, roll=0.3 * math.sin(t))
            m.box(c, (0.012, 0.075, 0.05), "white", R=F, r=0.006)
            m.sphere(c + F @ V(0.012, 0, 0), 0.02, "glow")
    elif e == "masks":
        for a in range(3):
            t = a * 2.094 + sw * 1.5 + 1.1
            c = T(0.38 * math.cos(t), 0.36 + 0.05 * math.sin(2 * t), 0.46 * math.sin(t))
            F = R @ rot(yaw=-t)
            m.ellipsoid(c, (0.03, 0.085, 0.065), "white", R=F)
            for z in (-1, 1):
                m.sphere(c + F @ V(0.026, 0.012, 0.026 * z), 0.015, "eye")
            m.capsule(c + F @ V(0.026, -0.04, -0.022), c + F @ V(0.026, -0.04 + 0.01 * (a - 1), 0.022), 0.008, None, "c2")
    elif e == "wraiths":                                  # they are not following you. they are with you
        for z in (-1, 1):
            c = T(-0.16, 0.46 + 0.03 * math.sin(sw * 6 + z), 0.36 * z)
            m.sphere(c, 0.075, "glow")
            path(m, [c, c + ax(-0.08, -0.13, 0.03 * z), c + ax(-0.2, -0.24, 0.0)], [0.07, 0.05, 0.006], "glow", 0.03)
            for q in (-1, 1):
                m.sphere(c + ax(0.062, 0.012, 0.028 * q), 0.018, "eye")
    elif e == "toolbelt":
        for t in (-1.9, -1.2, 1.2, 1.9):
            c = T(0.13 * math.cos(t), 0.0, 0.16 * math.sin(t))
            m.box(c, (0.04, 0.05, 0.035), "leather", R=R @ rot(yaw=-t), r=0.012)
            m.capsule(c + V(0, 0.03, 0), c + V(0, 0.1, 0), 0.013, None, "metal" if t > 0 else "gold")
    elif e == "stars":
        for a in range(5):
            t = a * 1.257 + sw
            spark(m, T(0.4 * math.cos(t), 0.12 + 0.12 * math.sin(3 * t), 0.44 * math.sin(t)), 0.06, "glow", ax(0, 1, 0), ax(0, 0, 1), 0.017)


def pads(m, J, kind):
    R = J["R"]
    for s, z in (("l", -1), ("r", 1)):
        sh = J["sh" + s]
        if kind == "wall":                                # a piece of rampart on each shoulder
            m.box(sh + R @ V(0, 0.06, 0.07 * z), (0.12, 0.075, 0.09), "metal", R=R @ rot(roll=-0.22 * z), r=0.02)
            m.box(sh + R @ V(0, 0.125, 0.085 * z), (0.13, 0.018, 0.1), "gold", R=R @ rot(roll=-0.22 * z), r=0.008)
            for x in (-0.08, 0.0, 0.08):
                m.box(sh + R @ V(x, 0.16, 0.095 * z), (0.024, 0.026, 0.08), "metal", R=R @ rot(roll=-0.22 * z), r=0.006)
            m.sphere(sh + R @ V(0.115, 0.06, 0.09 * z), 0.032, "glow")
        elif kind == "spike":
            m.ellipsoid(sh + R @ V(0, 0.04, 0.04 * z), (0.11, 0.07, 0.095), "metal", R=R @ rot(roll=-0.3 * z))
            for x, y, w in ((0.05, 0.17, 0.12), (-0.05, 0.19, 0.16), (0.0, 0.09, 0.25)):
                m.capsule(sh + R @ V(x * 0.6, 0.07, 0.06 * z), sh + R @ V(x, y, w * z), 0.034, 0.004, "gold")
        elif kind == "talon":
            m.ellipsoid(sh + R @ V(0, 0.035, 0.03 * z), (0.1, 0.06, 0.09), "c1", R=R @ rot(roll=-0.3 * z))
            for x in (-0.06, 0.0, 0.06):
                path(m, [sh + R @ V(x, 0.07, 0.05 * z), sh + R @ V(x, 0.08, 0.15 * z), sh + R @ V(x, 0.0, 0.18 * z)], [0.026, 0.02, 0.003], "gold")
