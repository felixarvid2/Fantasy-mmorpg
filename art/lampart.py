"""Eight kinds of lamp for one street, and what stands at either end of it. Registers into props.P after hotelprops.py.
`python lampart.py sheet out.png [names]` writes a contact sheet."""
import sys

from hotelprops import *
from hotelprops import base, KModel, math, np, L_
from kit import Material

base.RAMP.update(iron2=(262, 7, (0.16, 0.58), 0.05), wax3=(80, 6, (0.66, 1.0), 0.06), flame=(68, 5, (0.72, 1.0), 0.17), copper2=(38, 7, (0.34, 0.84), 0.14), icey=(222, 6, (0.6, 1.0), 0.08), teal3=(192, 7, (0.28, 0.76), 0.1), berry=(355, 7, (0.32, 0.78), 0.18), plum3=(305, 7, (0.24, 0.66), 0.12), pitch=(285, 5, (0.03, 0.22), 0.05), beam=(100, 5, (0.8, 1.0), 0.13), mint2=(165, 6, (0.6, 0.96), 0.13))
base.MATS.update(iron2=Material("iron2", gain=0.92, bias=0.05, spec=0.5, shine=14), wax3=Material("wax3", gain=0.7, bias=0.24), flame=Material("flame", gain=0.25, bias=0.75), copper2=Material("copper2", gain=0.95, bias=0.05, spec=0.9, shine=18), icey=Material("icey", gain=0.7, bias=0.28, spec=0.6), teal3=Material("teal3", gain=0.95, bias=0.05), berry=Material("berry", gain=0.95, bias=0.05), plum3=Material("plum3", gain=0.95, bias=0.05), pitch=Material("pitch", gain=0.7, bias=0.1), beam=Material("beam", gain=0.3, bias=0.7), mint2=Material("mint2", gain=0.3, bias=0.7))


def foot(m, r=0.3, tier=0):
    m.cyl((0, 0, 0), (0, 0.09, 0), r + 0.06, "iron2"); m.cyl((0, 0.08, 0), (0, 0.15, 0), r - 0.03, "iron2", r2=r - 0.1)
    if tier: m.torus((0, 0.1, 0), r + 0.02, 0.022 + 0.008 * tier, "brassy")


def fire(m, x, y, z, s=1.0, c="flame"):
    m.ellipsoid((x, y + 0.07 * s, z), (0.062 * s, 0.1 * s, 0.062 * s), c); m.capsule((x, y + 0.1 * s, z), (x + 0.015, y + 0.25 * s, z), 0.045 * s, 0.006, c, k=0.02)


def candle(t=0, f=""):
    """Small, quick, and never in a bad mood."""
    m = KModel(); foot(m, 0.24, t); n = 1 if t == 0 else 3
    if f == "a":                                                           # a candelabra with nine arms
        m.capsule((0, 0.1, 0), (0, 1.1, 0), 0.05, 0.04, "brassy"); m.torus((0, 0.5, 0), 0.06, 0.025, "brassy")
        for q in range(8): a = T_ * q / 8; r = 0.42 if q % 2 else 0.3; y = 0.82 if q % 2 else 1.0; p = (r * math.cos(a), y, r * math.sin(a)); m.capsule((0, 0.62, 0), p, 0.022, None, "brassy"); m.cyl(p, (p[0], y + 0.16, p[2]), 0.04, "wax3"); fire(m, p[0], y + 0.16, p[2], 0.7)
        m.cyl((0, 1.1, 0), (0, 1.36, 0), 0.055, "wax3"); fire(m, 0, 1.36, 0, 1.0); return m
    if f == "b":                                                           # one candle, and it means it
        m.cyl((0, 0.1, 0), (0, 1.16, 0), 0.2, "wax3", r2=0.17)
        for q in range(7): a = T_ * q / 7; m.capsule((0.17 * math.cos(a), 1.14, 0.17 * math.sin(a)), (0.2 * math.cos(a), 0.94 - 0.13 * (q % 3), 0.2 * math.sin(a)), 0.05, 0.04, "wax3", k=0.03)
        m.capsule((0, 1.14, 0), (0, 1.25, 0), 0.016, None, "pitch"); fire(m, 0, 1.22, 0, 2.3); m.torus((0, 0.36, 0), 0.2, 0.03, "berry"); return m
    m.capsule((0, 0.1, 0), (0, 0.62, 0), 0.045, 0.035, "brassy"); m.torus((0, 0.36, 0), 0.05, 0.022, "brassy")
    for q in range(n):
        a = T_ * q / 3 + 0.5; r = 0 if n == 1 else 0.19; p = (r * math.cos(a), 0.64 + 0.05 * q * (n > 1), r * math.sin(a)); m.capsule((0, 0.5, 0), p, 0.022, None, "brassy"); m.cyl((p[0], p[1], p[2]), (p[0], p[1] + 0.03, p[2]), 0.12, "brassy"); m.cyl((p[0], p[1] + 0.02, p[2]), (p[0], p[1] + 0.26, p[2]), 0.062, "wax3"); fire(m, p[0], p[1] + 0.27, p[2], 1.0)
    return m


def kettle(t=0, f=""):
    """It has been about to boil for years. Now it does."""
    m = KModel(); foot(m, 0.3, t); y = 0.66; r = 0.27 + 0.03 * t; c = "berry" if f == "a" else "teal3" if f == "b" else "copper2"
    for q in range(3): a = T_ * q / 3; m.capsule((0.26 * math.cos(a), 0.06, 0.26 * math.sin(a)), (0.17 * math.cos(a), 0.44, 0.17 * math.sin(a)), 0.03, None, "iron2")
    for q in range(5): a = T_ * q / 5; fire(m, 0.1 * math.cos(a), 0.18, 0.1 * math.sin(a), 0.8, "mint2" if f == "b" else "flame")
    m.ellipsoid((0, y, 0), (r, r * 0.86, r), c); m.cyl((0, y - 0.22, 0), (0, y - 0.18, 0), r * 0.8, c); m.torus((0, y + r * 0.62, 0), r * 0.5, 0.026, "brassy"); m.ellipsoid((0, y + r * 0.72, 0), (r * 0.46, 0.05, r * 0.46), c); m.sphere((0, y + r * 0.72 + 0.07, 0), 0.045, "brassy")
    for z in ((0,) if f != "a" else (-0.5, 0.5)):
        m.capsule((r * 0.7, y - 0.03, z * r), (r + 0.17, y + 0.1, z * r * 2), 0.07, 0.045, c, k=0.02); m.capsule((r + 0.17, y + 0.1, z * r * 2), (r + 0.23, y + 0.24, z * r * 2), 0.045, 0.036, c)
    p = None
    for q in range(8): a = 0.3 + 2.55 * q / 7; e = (-0.02 + r * 0.95 * math.cos(a), y + 0.12 + 0.3 * math.sin(a), 0); (m.capsule(p, e, 0.026, None, "walnut") if p else None); p = e
    if t: m.torus((0, y - 0.02, 0), r + 0.005, 0.024, "brassy")
    if f == "b":
        for q in range(4): a = T_ * q / 4 + 0.6; m.capsule((0.2 * math.cos(a), y + 0.1, 0.2 * math.sin(a)), (0.36 * math.cos(a), y - 0.06, 0.36 * math.sin(a)), 0.012, None, "linen"); m.box((0.37 * math.cos(a), y - 0.13, 0.37 * math.sin(a)), (0.045, 0.06, 0.045), "leaf2", r=0.012)
    return m


def icelamp(t=0, f=""):
    """Somebody hung it up wet, in January."""
    m = KModel(); foot(m, 0.26, t); m.capsule((0, 0.1, 0), (0, 1.12, 0), 0.045, 0.035, "iron2"); m.capsule((0, 1.12, 0), (0.24, 1.22, 0), 0.035, 0.025, "iron2"); X = 0.26 if f != "a" else 0
    y = 0.96 if f != "a" else 1.1; m.cyl((X, y + 0.16, 0), (X, y + 0.26, 0), 0.2, "iron2", r2=0.05); m.sphere((X, y, 0), 0.15 + 0.02 * t, "icey"); m.sphere((X + 0.03, y, 0), 0.08, "lamp2")
    n = 5 + 3 * t
    for q in range(n): a = T_ * q / n; ln = 0.16 + 0.1 * ((q * 5) % 3) / 2 + 0.06 * t; m.capsule((X + 0.17 * math.cos(a), y + 0.16, 0.17 * math.sin(a)), (X + 0.18 * math.cos(a), y + 0.14 - ln, 0.18 * math.sin(a)), 0.036, 0.004, "icey")
    if f == "a":                                                           # a snow globe
        m.sphere((0, y, 0), 0.34, "icey"); m.cyl((0, y - 0.38, 0), (0, y - 0.26, 0), 0.28, "berry", r2=0.24)
        for q in range(9): a = q * 2.4; m.sphere((0.3 * math.cos(a), y - 0.2 + 0.06 * q, 0.3 * math.sin(a)), 0.03, "linen")
        m.cyl((0.24, y - 0.16, 0), (0.24, y + 0.14, 0), 0.12, "leaf2", r2=0.01)
    if f == "b":                                                           # the big freeze
        for q in range(6): a = T_ * q / 6; m.capsule((0.2 * math.cos(a), 0.02, 0.2 * math.sin(a)), (0.44 * math.cos(a), 0.5 + 0.12 * (q % 2), 0.44 * math.sin(a)), 0.1, 0.008, "icey")
    return m


def lighthouse(t=0, f=""):
    """It is a long way from the sea. It has not been told."""
    m = KModel(); foot(m, 0.32, t); h = 0.95 + 0.14 * t; n = 5; a_, b_ = ("berry", "linen") if f != "b" else ("plum3", "wax3")
    for q in range(n): m.cyl((0, 0.1 + h * q / n, 0), (0, 0.1 + h * (q + 1) / n, 0), 0.27 - 0.025 * q, a_ if q % 2 == 0 else b_, r2=0.245 - 0.025 * q)
    y = 0.1 + h; m.cyl((0, y, 0), (0, y + 0.05, 0), 0.25, "iron2")
    for q in range(8): a = T_ * q / 8; m.capsule((0.22 * math.cos(a), y + 0.03, 0.22 * math.sin(a)), (0.22 * math.cos(a), y + 0.15, 0.22 * math.sin(a)), 0.012, None, "iron2")
    m.torus((0, y + 0.15, 0), 0.22, 0.014, "iron2"); m.cyl((0, y + 0.04, 0), (0, y + 0.3, 0), 0.14, "beam"); m.sphere((0, y + 0.17, 0), 0.16, "beam"); m.cyl((0, y + 0.3, 0), (0, y + 0.46, 0), 0.21, a_, r2=0.03); m.sphere((0, y + 0.49, 0), 0.04, "brassy"); m.box((0.25, 0.3, 0), (0.03, 0.14, 0.08), "walnut", r=0.03)
    if f == "a":
        for z in (-1, 1): m.cyl((0.0, y + 0.17, 0.14 * z), (0.0, y + 0.17, 0.34 * z), 0.1, "brassy", r2=0.15); m.sphere((0, y + 0.17, 0.33 * z), 0.12, "beam")
    if f == "b": m.ellipsoid((0.18, y + 0.18, 0), (0.08, 0.17, 0.17), "beam"); m.sphere((0.25, y + 0.18, 0), 0.06, "pitch")
    return m


def mirrorball(t=0, f=""):
    """It has not stopped since the seventies, and it does not know which."""
    m = KModel(); foot(m, 0.26, t); y = 1.02; r = 0.27 + 0.03 * t
    for z in (-1, 1): m.capsule((0, 0.1, 0.1 * z), (0, y, (r + 0.08) * z), 0.03, None, "iron2")
    m.capsule((0, y, -r - 0.08), (0, y, r + 0.08), 0.02, None, "iron2"); m.sphere((0, y, 0), r - 0.02, "iron2")
    cs = ["linen", "icey", "beam", "linen", "mint2"] if f != "a" else ["berry", "beam", "mint2", "icey", "flame"]
    for i in range(7):
        ph = -1.3 + 2.6 * i / 6; k = max(4, int(13 * math.cos(ph)))
        for q in range(k): a = T_ * q / k + i * 0.3; d = (math.cos(ph) * math.cos(a), math.sin(ph), math.cos(ph) * math.sin(a)); m.sphere((r * d[0], y + r * d[1], r * d[2]), 0.062, cs[(q * 3 + i * 2) % 5])
    if f == "b":
        for q in range(10): a = T_ * q / 10; m.capsule((0, y, 0), (0.52 * math.cos(a) * 0.4, y + 0.55 * math.sin(a), 0.52 * math.cos(a)), 0.05, 0.004, "beam")
    if f == "a": m.torus((0, y, 0), r + 0.12, 0.026, "brassy", axis=(0.5, 1, 0.2))
    return m


def readinglamp(t=0, f=""):
    """Whoever sits near it gets clever."""
    m = KModel(); foot(m, 0.24, t); m.capsule((0, 0.1, 0), (0, 1.1, 0), 0.03, None, "brassy"); y = 1.02; c = "leaf2" if not f else "plush2" if f == "a" else "teal3"
    m.cyl((0, y, 0), (0, y + 0.32, 0), 0.32 + 0.02 * t, c, r2=0.17); m.torus((0, y, 0), 0.32 + 0.02 * t, 0.024, "brassy"); m.torus((0, y + 0.32, 0), 0.17, 0.02, "brassy"); m.ellipsoid((0, y - 0.01, 0), (0.28, 0.05, 0.28), "lamp2"); m.capsule((0.16, y, 0.16), (0.16, y - 0.18, 0.16), 0.01, None, "brassy"); m.sphere((0.16, y - 0.2, 0.16), 0.03, "brassy")
    for q in range(1 + t + (2 if f == "a" else 0)): m.box((0.3 + 0.02 * (q % 2), 0.13 + 0.09 * q, -0.24), (0.13, 0.04, 0.17), ("plush2", "leaf2", "copper2", "plum3", "teal3")[q % 5], R=base.rot(yaw=0.4 * q), r=0.012)
    if f == "b":
        for q in range(9): a = q * 2.4; m.cyl((0.3 + 0.1 * math.cos(a), 0.06 + 0.03 * q, 0.24 + 0.1 * math.sin(a)), (0.3 + 0.1 * math.cos(a), 0.09 + 0.03 * q, 0.24 + 0.1 * math.sin(a)), 0.09, "brassy")
    return m


def jack(t=0, f=""):
    """You turn the handle. You know what is going to happen. It happens."""
    m = KModel(); b = 0.27 + 0.02 * t; m.box((0, b, 0), (b, b, b), "berry" if f != "b" else "plum3", r=0.03)
    for a in (-1, 1):
        for c in (-1, 1): m.box((b * a, b, b * c), (0.035, b, 0.035), "brassy", r=0.01)
    m.box((b, b, 0), (0.02, 0.12, 0.12), "beam", R=base.rot(roll=0.78), r=0.01); m.capsule((0, b, b), (0, b, b + 0.12), 0.025, None, "iron2"); m.capsule((0, b, b + 0.12), (0.12, b + 0.06, b + 0.12), 0.022, None, "iron2"); m.sphere((0.12, b + 0.06, b + 0.13), 0.04, "beam"); m.box((-b, 2 * b + 0.17, 0), (0.03, 0.2, b), "berry" if f != "b" else "plum3", R=base.rot(pitch=0.25), r=0.02)
    p = (0, 2 * b, 0); n = 22; top = 2 * b + 0.34 + 0.05 * t
    for q in range(n): u = (q + 1) / n; a = u * T_ * 4; e = (0.09 * math.cos(a), 2 * b - 0.04 + (top - 2 * b) * u, 0.09 * math.sin(a)); m.capsule(p, e, 0.018, None, "iron2"); p = e
    if f == "a":                                                           # a boxing glove
        m.ellipsoid((0.04, top + 0.16, 0), (0.2, 0.18, 0.17), "berry"); m.capsule((0.1, top + 0.18, -0.13), (0.2, top + 0.12, -0.11), 0.07, 0.06, "berry"); m.cyl((0, top - 0.02, 0), (0, top + 0.06, 0), 0.13, "linen"); return m
    m.sphere((0, top + 0.14, 0), 0.16, "wax3"); m.sphere((0.15, top + 0.13, 0), 0.045, "berry")
    for z in (-1, 1): m.sphere((0.13, top + 0.2, 0.06 * z), 0.024, "pitch"); m.capsule((0, top + 0.24, 0.06 * z), (-0.04, top + 0.36, 0.23 * z), 0.09, 0.03, ("plum3", "beam")[z > 0], k=0.02); m.sphere((-0.04, top + 0.36, 0.25 * z), 0.05, "brassy")
    m.torus((0, top, 0), 0.13, 0.05, "beam")
    if f == "b":
        for q in range(6): a = T_ * q / 6; m.sphere((0.42 * math.cos(a), 0.06, 0.42 * math.sin(a)), 0.055, ("mint2", "berry", "beam")[q % 3])
    return m


def foghorn(t=0, f=""):
    """You can hear it in your knees."""
    m = KModel(); foot(m, 0.3, t); m.cyl((0, 0.1, 0), (0, 0.5, 0), 0.13, "iron2", r2=0.1); y = 0.66; c = "brassy" if not f else "copper2" if f == "a" else "teal3"
    m.box((-0.12, y, 0), (0.17, 0.13, 0.15), "iron2", r=0.04)
    for z in ((0,) if f != "a" else (-1, 1)):
        k = 0.16 * z; m.cyl((0.02, y, k), (0.34, y + 0.12, k * 1.5), 0.065, c, r2=0.12); m.cyl((0.34, y + 0.12, k * 1.5), (0.5 + 0.03 * t, y + 0.19, k * 1.8), 0.12, c, r2=0.25 + 0.02 * t); m.ellipsoid((0.49 + 0.03 * t, y + 0.185, k * 1.8), (0.05, 0.2, 0.2), "pitch", R=base.rot(pitch=0.4))
    for q in range(2 + t): m.torus((0.08 + 0.09 * q, y + 0.03 + 0.03 * q, 0), 0.09 + 0.01 * q, 0.018, "iron2", axis=(1, 0.35, 0))
    m.sphere((-0.12, y + 0.22, 0), 0.085, "beam"); m.torus((-0.12, y + 0.15, 0), 0.08, 0.02, "brassy")
    if f == "b":
        for q in range(3): m.capsule((-0.2, y + 0.1, -0.12 + 0.12 * q), (-0.3, y + 0.62 - 0.1 * abs(q - 1), -0.2 + 0.2 * q), 0.05, 0.06, "brassy")
    return m


def putout():
    """Somebody has been here with a thimble."""
    m = KModel(); foot(m, 0.26, 0); m.capsule((0, 0.1, 0), (0, 0.6, 0), 0.05, 0.04, "iron2"); m.cyl((0, 0.55, 0), (0, 1.02, 0), 0.3, "iron2", r2=0.05); m.torus((0, 0.55, 0), 0.3, 0.03, "brassy"); m.torus((0, 1.07, 0), 0.05, 0.02, "brassy", axis=(0, 0, 1))
    for q in range(4): m.ellipsoid((0.04 * (-1) ** q, 1.2 + 0.11 * q, 0.02), (0.05 + 0.012 * q, 0.05, 0.05 + 0.012 * q), "shaft")
    return m


def plot():
    m = KModel()
    for q in range(10): a = T_ * q / 10; m.box((0.36 * math.cos(a), 0.03, 0.36 * math.sin(a)), (0.1, 0.05, 0.12), "iron2" if q % 2 else "stone", R=base.rot(yaw=-a), r=0.03)
    m.cyl((0, 0, 0), (0, 0.04, 0), 0.27, "shaft"); m.capsule((0, 0.02, 0), (0, 0.12, 0), 0.07, 0.05, "iron2"); m.sphere((0, 0.14, 0), 0.035, "brassy"); return m


def lastlamp(on=2):
    """The one at the end. Somebody said that they would leave it on."""
    m = KModel(); m.cyl((0, 0, 0), (0, 0.16, 0), 0.42, "stone"); m.cyl((0, 0.15, 0), (0, 0.3, 0), 0.32, "iron2", r2=0.2); m.capsule((0, 0.25, 0), (0, 1.95, 0), 0.09, 0.06, "iron2")
    for y in (0.5, 1.2): m.torus((0, y, 0), 0.1, 0.035, "brassy")
    for z in (-1, 1): m.capsule((0, 1.62, 0), (0, 1.76, 0.4 * z), 0.03, 0.02, "iron2"); m.sphere((0, 1.76, 0.42 * z), 0.045, "brassy")
    y = 2.0; m.cyl((0, y, 0), (0, y + 0.06, 0), 0.2, "iron2"); c = ("pitch", "copper2", "beam")[on]
    m.cyl((0, y + 0.05, 0), (0, y + 0.52, 0), 0.19, c, r2=0.3)
    for q in range(6): a = T_ * q / 6; m.capsule((0.2 * math.cos(a), y + 0.04, 0.2 * math.sin(a)), (0.31 * math.cos(a), y + 0.54, 0.31 * math.sin(a)), 0.022, None, "iron2")
    m.cyl((0, y + 0.53, 0), (0, y + 0.76, 0), 0.38, "iron2", r2=0.08); m.sphere((0, y + 0.82, 0), 0.07, "brassy")
    if on: fire(m, 0.1, y + 0.13, 0, 1.4)
    return m


def mouth():
    """Where the street stops, and the evening starts."""
    m = KModel()
    for q in (-1, 1):
        for k in range(5): m.box((0.03 * (k % 2), 0.2 + 0.4 * k, 0.95 * q), (0.3, 0.19, 0.26), "stone" if (k + q) % 2 else "stone_d", r=0.05)
    n = 9
    for q in range(n): a = math.pi * (q + 0.5) / n; m.box((0, 1.98 + 0.95 * math.sin(a) * 0.75, 0.95 * math.cos(a)), (0.3, 0.19, 0.2), "stone" if q % 2 else "stone_d", R=base.rot(roll=a - math.pi / 2), r=0.05)
    m.box((-0.06, 1.0, 0), (0.1, 1.0, 0.72), "pitch", r=0.02); m.cyl((-0.14, 1.98, 0), (0.04, 1.98, 0), 0.7, "pitch")
    for z, y in ((-0.3, 1.3), (0.24, 1.72), (0.36, 0.8)):
        for e in (-1, 1): m.ellipsoid((0.07, y, z + 0.07 * e), (0.02, 0.05, 0.035), "beam")
    for q in range(6): m.capsule((0.05, 0.08, -0.6 + 0.24 * q), (0.5 - 0.12 * (q % 2), 0.03, -0.66 + 0.26 * q), 0.12, 0.02, "pitch")
    return m


K = {"candle": (candle, 70, 100, 26), "kettle": (kettle, 90, 100, 28), "ice": (icelamp, 80, 110, 28), "house": (lighthouse, 80, 130, 28), "ball": (mirrorball, 90, 120, 26), "read": (readinglamp, 80, 110, 28), "jack": (jack, 80, 110, 28), "horn": (foghorn, 100, 100, 28)}
H = {"lm_out": (putout, 80, 110, 28), "lm_plot": (plot, 60, 40, 20), "lm_last2": (L_(lastlamp, 2), 100, 190, 34), "lm_last1": (L_(lastlamp, 1), 100, 190, 34), "lm_last0": (L_(lastlamp, 0), 100, 190, 34), "lm_mouth": (mouth, 160, 190, 48)}
for k_, (f_, w_, h_, y_) in K.items():
    H[f"lm_{k_}1"] = (L_(f_, 0), w_, h_, y_); H[f"lm_{k_}2"] = (L_(f_, 1), w_ + 10, h_ + 10, y_ + 2)
    for q_ in "ab": H[f"lm_{k_}{q_}"] = (L_(f_, 2, q_), w_ + 30, h_ + 24, y_ + 8)
base.P.update(H)

if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["sheet"]:
        from PIL import Image
        L = a[2:] or [*H]; I = Image.new("RGB", (8 * 130, 190 * -(-len(L) // 8)), (86, 118, 84))
        for i, n in enumerate(L):
            r = base.job(n); im = r[1]; I.paste(im, (i % 8 * 130 + 65 - im.width // 2, i // 8 * 190 + 186 - im.height), im.convert("RGBA"))
        I.save(a[1])
    else: base.main(a)
