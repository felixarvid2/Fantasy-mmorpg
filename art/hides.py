"""What the Changeling wears: other people's ears, other people's faces, and gloves with something in them.

chibi.py asks here for every name that belongs to these nine looks; the functions return True when they knew the name.
"""
import math

from kit import *
from regalia import path, spark, cap, cowl, circlet

Y = V(0, 1, 0)


def ears(m, H, Rh, mat, inner, w=0.17, y=0.2, ln=0.2, r=0.085, lean=-0.05):
    for z in (-1, 1):
        m.capsule(H(-0.04, y, w * z), H(-0.04 + lean, y + ln, (w + 0.05) * z), r, 0.012, mat, k=0.02)
        m.capsule(H(0.02, y + 0.02, w * z), H(0.0 + lean, y + ln * 0.72, (w + 0.04) * z), r * 0.5, 0.01, inner)


def snout(m, H, Rh, mat, tip, x=0.16, y=0.235, ln=0.17, r=0.105, teeth=True, eye="glow"):
    """The top half of somebody's head, worn over the forehead."""
    m.ellipsoid(H(-0.02, y - 0.02, 0), (0.24, 0.13, 0.215), mat, k=0.03, R=Rh)
    m.capsule(H(x - 0.04, y, 0), H(x + ln, y - 0.035, 0), r, r * 0.62, mat, k=0.03)
    m.ellipsoid(H(x + ln + 0.05, y - 0.01, 0), (0.03, 0.03, 0.042), tip, R=Rh)
    for z in (-1, 1):
        m.ellipsoid(H(x + 0.02, y + 0.055, 0.095 * z), (0.035, 0.026, 0.026), eye, R=Rh)
        if teeth:
            for q in range(3):
                m.capsule(H(x + 0.05 + 0.05 * q, y - 0.07, (0.085 - 0.012 * q) * z), H(x + 0.055 + 0.05 * q, y - 0.135, (0.085 - 0.012 * q) * z), 0.018, 0.004, "white")


def mask(m, c, R, s, mat="white", eye="eye", look=0, trim=None):
    """A face with nobody in it. +x of R is the way it looks."""
    F = lambda *o: c + R @ (V(*o) * s)
    m.ellipsoid(c, (0.045 * s, 0.17 * s, 0.135 * s), mat, R=R)
    for z in (-1, 1):
        if look == 0:
            m.ellipsoid(F(0.04, 0.035, 0.055 * z), (0.014 * s, 0.03 * s, 0.03 * s), eye, R=R)
        elif look == 1:                                   # very pleased
            path(m, [F(0.042, 0.02, 0.088 * z), F(0.05, 0.05, 0.055 * z), F(0.046, 0.02, 0.022 * z)], [0.012 * s] * 3, eye)
        else:                                             # not pleased
            path(m, [F(0.042, 0.066, 0.088 * z), F(0.05, 0.03, 0.03 * z)], [0.014 * s] * 2, eye)
    path(m, [F(0.04, -0.06 if look != 2 else -0.085, -0.05), F(0.05, -0.09 if look != 2 else -0.06, 0), F(0.04, -0.06 if look != 2 else -0.085, 0.05)], [0.012 * s] * 3, "c1" if mat == "white" else eye)
    if trim:
        m.torus(c, 0.15 * s, 0.014 * s, trim, axis=R @ V(1, 0, 0))


def antlers(m, H, mat, tip, s=1.0, y=0.2, n=3):
    for z in (-1, 1):
        a, b, c = H(-0.06, y, 0.13 * z), H(-0.14 * s, y + 0.26 * s, 0.3 * s * z), H(-0.02 * s, y + 0.5 * s, 0.4 * s * z)
        path(m, [a, b, c], [0.036 * s, 0.03 * s, 0.01], mat)
        for q in range(n):
            f = 0.25 + 0.6 * q / max(1, n - 1)
            p = a + (b - a) * min(1, f * 2) + (c - b) * max(0, f * 2 - 1)
            e = p + (H(0.16 * s, 0.13 * s, (0.03 + 0.05 * q) * z) - H(0, 0, 0))
            m.capsule(p, e, 0.022 * s, 0.006, mat)
            m.sphere(e, 0.022 * s, tip)
        m.sphere(c, 0.026 * s, tip)


def hat(m, J, L, h):
    H, Rh, sw = J["H"], J["Rh"], J["p"]["sway"]
    up, fw = Rh @ Y, Rh @ V(1, 0, 0)
    if h == "foxhood":                                    # knitted by somebody who had once been told about foxes
        cowl(m, H, Rh, "c1", "c2")
        ears(m, H, Rh, "c1", "white", 0.15, 0.2, 0.19)
        for z in (-1, 1):
            m.sphere(H(0.15, 0.2, 0.09 * z), 0.026, "eye")
        m.sphere(H(0.21, 0.155, 0), 0.03, "eye")
    elif h == "wolfhood":
        cowl(m, H, Rh, "c1", "c1", 0.03)
        snout(m, H, Rh, "c1", "eye")
        ears(m, H, Rh, "c1", "c2", 0.16, 0.27, 0.2, 0.08)
        for q in range(4):
            m.capsule(H(-0.16 - 0.03 * q, 0.26 - 0.1 * q, 0), H(-0.33 - 0.02 * q, 0.3 - 0.13 * q, 0), 0.06, 0.008, "white", k=0.02)
    elif h == "bearhood":
        cowl(m, H, Rh, "c1", "c1", 0.03)
        snout(m, H, Rh, "c1", "eye", 0.15, 0.25, 0.13, 0.13)
        m.ellipsoid(H(0.27, 0.205, 0), (0.08, 0.06, 0.09), "white", R=Rh)
        m.ellipsoid(H(0.345, 0.225, 0), (0.025, 0.03, 0.045), "eye", R=Rh)
        for z in (-1, 1):
            m.sphere(H(-0.06, 0.36, 0.17 * z), 0.085, "c1", k=0.02)
            m.sphere(H(-0.015, 0.365, 0.175 * z), 0.05, "c2")
        m.torus(H(-0.02, 0.1, 0), 0.262, 0.02, "gold", axis=Rh @ V(-0.1, 1, 0))
    elif h == "staghood":
        cowl(m, H, Rh, "c1", "white", 0.03)
        antlers(m, H, "gold", "glow", 0.92)
        spark(m, H(0.215, 0.17, 0), 0.075, "glow", up, Rh @ V(0, 0, 1), 0.022)
        for z in (-1, 1):
            m.capsule(H(-0.02, 0.16, 0.23 * z), H(-0.08, 0.2, 0.37 * z), 0.05, 0.012, "c1", k=0.02)
    elif h == "oldmask":                                  # it was here before the animals. it has got a bit of each
        cowl(m, H, Rh, "c2", "c1", 0.03)
        snout(m, H, Rh, "white", "eye", 0.14, 0.24, 0.17, 0.12)
        antlers(m, H, "white", "glow", 1.1, 0.22, 4)
        for z in (-1, 1):
            for q in range(2):
                m.sphere(H(0.07 - 0.09 * q, 0.33 + 0.02 * q, (0.1 + 0.05 * q) * z), 0.026, "glow")
            m.capsule(H(-0.05, 0.22, 0.2 * z), H(-0.12, 0.36, 0.3 * z), 0.07, 0.01, "c1", k=0.02)
        for q in range(5):
            m.capsule(H(-0.12 - 0.05 * q, 0.3 - 0.11 * q, 0), H(-0.34 - 0.03 * q, 0.36 - 0.16 * q + 0.04 * sw, 0), 0.07, 0.01, "c1", k=0.02)
    elif h == "halfmask":                                 # pushed up on one side, for eating
        cap(m, H, Rh, "c1", 0.07)
        m.torus(H(-0.02, 0.09, 0), 0.246, 0.016, "c2", axis=Rh @ V(-0.12, 1, 0))
        mask(m, H(0.15, 0.205, 0.13), Rh @ rot(yaw=-0.5, pitch=0.5), 0.95, look=1)
        path(m, [H(-0.22, 0.08, 0.05), H(-0.36, 0.0, 0.1), H(-0.42, -0.14 + 0.1 * sw, 0.12)], [0.026, 0.03, 0.008], "c2", 0.02)
    elif h == "brokerhat":                                # everything must go
        m.ellipsoid(H(-0.02, 0.15, 0), (0.34, 0.022, 0.32), "c2", R=Rh)
        m.cyl(H(-0.02, 0.15, 0), H(-0.05, 0.42, 0), 0.215, "c2", r2=0.235)
        m.cyl(H(-0.02, 0.165, 0), H(-0.026, 0.215, 0), 0.224, "c1", r2=0.227)
        for q, (x, z, k) in enumerate(((0.21, 0.0, 1), (0.05, 0.225, 2), (0.05, -0.225, 0))):
            a = math.atan2(z, x)
            mask(m, H(x - 0.01, 0.31, z), Rh @ rot(yaw=-a), 0.5, look=k)
        for z in (-1, 1):
            for q in range(2):
                m.sphere(H(-0.02 + 0.1 * (q - 0.5), 0.1 - 0.02 * sw, 0.31 * z), 0.022, "gold")
    elif h == "maskcrown":                                # they take turns
        circlet(m, H, Rh)
        for q in range(6):
            a = q * math.pi / 3 + 0.5 * sw
            c = H(-0.02 + 0.36 * math.cos(a), 0.36 + 0.03 * math.sin(a * 2), 0.36 * math.sin(a))
            mask(m, c, Rh @ rot(yaw=-a), 0.62, "white" if q % 2 else "gold", look=q % 3)
        m.torus(H(-0.02, 0.36, 0), 0.34, 0.008, "glow", axis=up)
    elif h == "noface":                                   # polished. you can see who you were in it
        cowl(m, H, Rh, "c1", "gold")
        m.ellipsoid(H(0.12, 0.0, 0), (0.17, 0.215, 0.2), "blade", R=Rh)
        m.capsule(H(0.292, 0.09, 0.05), H(0.285, -0.05, 0.09), 0.012, 0.004, "white")
        for q in range(7):
            a = (q - 3) * 0.42
            m.capsule(H(-0.06, 0.2 * math.cos(a) + 0.04, 0.24 * math.sin(a)), H(-0.12, 0.47 * math.cos(a) + 0.03, 0.5 * math.sin(a)), 0.022, 0.006, "gold")
            m.sphere(H(-0.12, 0.49 * math.cos(a) + 0.03, 0.52 * math.sin(a)), 0.024, "glow")
    else:
        return False
    return True


PAWS = {"mitts": (0.95, 3, 0.09, "leather", "white"), "wolfclaws": (1.05, 3, 0.15, "c1", "white"), "bearclaws": (1.4, 4, 0.15, "c1", "white"), "stormclaws": (1.15, 3, 0.2, "metal", "glow"),
        "oldclaws": (1.5, 4, 0.2, "white", "glow"), "sleevepins": (0.9, 3, 0.13, "c2", "metal"), "brokerhooks": (1.0, 2, 0.2, "leather", "gold"), "manyhands": (1.05, 4, 0.14, "gold", "glow"), "mirrorclaws": (1.15, 3, 0.24, "blade", "gold")}


def weapon(m, J, L, w):
    if w not in PAWS:
        return False
    s, n, ln, mat, nail = PAWS[w]
    for z, hn, el in ((1, J["hnr"], J["elr"]), (-1, J["hnl"], J["ell"])):
        fa = unit(hn - el)
        side = unit(np.cross(fa, Y) if abs(fa[1]) < 0.92 else V(0, 0, 1))
        d = unit(fa + V(0.5, -0.12, 0))
        m.sphere(hn, 0.074 * s, mat)
        m.cyl(hn - fa * 0.04, hn - fa * 0.14, 0.066 * s, mat, r2=0.054 * s)
        m.torus(hn - fa * 0.14, 0.056 * s, 0.018, "gold" if mat != "gold" else "c1", axis=fa)
        for q in range(n):
            o = side * ((q - (n - 1) / 2) * 0.044 * s)
            a = hn + d * 0.05 * s + o
            b = a + d * ln * 0.6 + o * 0.35
            path(m, [a, b, b + d * ln * 0.45 - Y * ln * 0.26], [0.022 * s, 0.017 * s, 0.003], nail)
    return True


def tail(m, T, sw, mat, tip, s=1.0, z0=0.0, curl=0.0):
    a = T(-0.12, 0.02, z0)
    pts = [a, a + V(-0.16 * s, -0.06 + 0.08 * sw, 0.05 * sw + z0), a + V(-0.32 * s, 0.03 + 0.16 * sw + curl, 0.12 * sw + z0 * 2), a + V(-0.4 * s, 0.17 * s + 0.2 * sw + curl, 0.18 * sw + z0 * 2)]
    path(m, pts, [0.04 * s, 0.078 * s, 0.09 * s, 0.05 * s], mat, 0.03)
    m.capsule(pts[3], pts[3] + V(-0.03, 0.11 * s, 0.02), 0.052 * s, 0.006, tip, k=0.03)


def back(m, J, L, b):
    R, T, sw = J["R"], J["T"], J["p"]["sway"]
    if b == "pelt":                                       # it is only borrowed
        for q in range(6):
            f = q / 5
            m.ellipsoid(T(-0.13 - 0.05 * f - 0.24 * sw * f, 0.27 - 0.42 * f, 0), (0.08, 0.1, 0.19 - 0.03 * f), "c1", R=R, k=0.05)
        for z in (-1, 1):
            m.capsule(T(-0.08, 0.3, 0.13 * z), T(0.1, 0.24, 0.09 * z), 0.055, 0.045, "c1", k=0.03)
            m.ellipsoid(T(0.12, 0.2, 0.075 * z), (0.045, 0.05, 0.04), "white")
        tail(m, T, sw, "c1", "white", 1.05)
    elif b == "coatrack":                                 # three other people, neatly folded
        m.capsule(T(-0.16, -0.05, 0), T(-0.2, 0.52, 0), 0.02, None, "wood")
        m.capsule(T(-0.2, 0.46, -0.3), T(-0.2, 0.46, 0.3), 0.018, None, "wood")
        for q, (z, mat, k) in enumerate(((-0.24, "c1", 1), (0.0, "leather", 2), (0.24, "c2", 0))):
            c = T(-0.25, 0.27, z)
            m.ellipsoid(c + V(-0.03 * sw, -0.05, 0.04 * sw), (0.055, 0.2, 0.1), mat, R=R)
            mask(m, T(-0.29, 0.45, z), R @ rot(yaw=math.pi), 0.62, look=k)
    elif b == "facecape":
        for q in range(7):
            f = q / 6
            m.ellipsoid(T(-0.13 - 0.06 * f - 0.3 * sw * f, 0.27 - 0.5 * f, 0), (0.05, 0.1, 0.2 + 0.05 * f), "c1", R=R, k=0.05)
        for q, (y, z, k) in enumerate(((0.12, 0.0, 1), (-0.05, 0.12, 0), (-0.08, -0.12, 2))):
            f = (0.27 - y) / 0.5
            mask(m, T(-0.19 - 0.06 * f - 0.3 * sw * f, y, z), R @ rot(yaw=math.pi), 0.66, look=k, trim="gold")
    elif b == "stormmane":
        for q in range(7):
            a = (q - 3) * 0.5
            m.capsule(T(-0.1, 0.26, 0.12 * math.sin(a)), T(-0.26 - 0.06 * sw, 0.26 + 0.3 * math.cos(a), 0.36 * math.sin(a)), 0.055, 0.008, "glow" if q % 2 else "white", k=0.01)
        tail(m, T, sw, "white", "glow", 1.0)
    elif b == "oldtails":                                 # nobody has ever been able to agree on the number
        for z in (-0.09, 0, 0.09):
            tail(m, T, sw + (0.2 if z else 0), "c1" if z else "white", "glow", 1.15, z, 0.1 if not z else 0)
    else:
        return False
    return True


def extra(m, J, L, e):
    T, R, sw = J["T"], J["R"], J["p"]["sway"]
    if e == "foxtail":
        tail(m, T, sw, "c1", "white", 0.95)
    elif e == "redscarf":                                 # it stays on, whatever else does not
        m.torus(T(0.0, 0.3, 0), 0.125, 0.05, "scarf", axis=R @ Y)
        path(m, [T(-0.1, 0.3, 0.07), T(-0.24, 0.24 + 0.05 * sw, 0.12), T(-0.38, 0.14 + 0.2 * sw, 0.15)], [0.04, 0.045, 0.03], "scarf", 0.01)
    else:
        return False
    return True
