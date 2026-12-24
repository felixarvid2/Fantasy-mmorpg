"""Musical instruments for the icon sheet (and for the hands of whoever plays them). z = right, y = up, x = towards the viewer."""
import math

import numpy as np


def _roll(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[1, 0, 0], [0, c, s], [0, -s, c]], np.float32)


def _along(a, b, t, x=0.0):
    return (x, a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def whistle(m):
    a, b = (-0.7, -0.7), (0.72, 0.72)
    m.cyl(_along(a, b, 0), _along(a, b, 1), 0.13, "steel")
    m.cyl(_along(a, b, 0.8), _along(a, b, 1.04), 0.17, "rose")
    for t in (0.18, 0.28, 0.38, 0.5, 0.6, 0.7):
        m.sphere(_along(a, b, t, 0.13), 0.05, "dark")


def flute(m):
    a, b = (-0.6, -0.8), (0.6, 0.8)
    m.cyl(_along(a, b, 0), _along(a, b, 1), 0.11, "white")
    for t in (0.02, 0.3, 0.74, 0.98):
        m.cyl(_along(a, b, t - 0.02), _along(a, b, t + 0.03), 0.15, "gold")
    for t in (0.12, 0.2, 0.38, 0.46, 0.54, 0.62):
        m.sphere(_along(a, b, t, 0.12), 0.075, "gold")
    m.box(_along(a, b, 0.86, 0.12), (0.06, 0.1, 0.16), "gold", R=_roll(-0.92), r=0.03)


def _strings(m, body, lip, hole=True, bow=False, long=1.0):
    R = _roll(-0.72)
    for y, r in ((-0.44, 0.4), (-0.12, 0.3)):
        m.cyl((-0.12, y, y * 0.88), (0.12, y, y * 0.88), r, body)
        m.cyl((-0.02, y, y * 0.88), (0.05, y, y * 0.88), r + 0.035, lip)
    m.capsule((0.12, -0.15, -0.13), (0.12, 0.66 * long, 0.58 * long), 0.075, None, "dark")
    m.box((0.12, 0.76 * long, 0.67 * long), (0.08, 0.17, 0.11), body, R=R, r=0.04)
    for s in (-1, 1):
        for t in (0.0, 0.12):
            m.sphere((0.14, 0.7 * long + t - 0.1 * s, 0.6 * long + t + 0.12 * s), 0.045, "gold")
    if hole:
        m.cyl((0.12, -0.2, -0.18), (0.15, -0.2, -0.18), 0.13, "dark")
    m.box((0.16, -0.52, -0.46), (0.05, 0.05, 0.17), "dark", R=R)
    if bow:
        m.capsule((0.36, 0.42, -0.78), (0.36, -0.72, 0.5), 0.04, None, "wood")
        m.capsule((0.36, 0.34, -0.84), (0.36, -0.78, 0.42), 0.022, None, "white")


def guitar(m):
    _strings(m, "amber", "white")


def violin(m):
    _strings(m, "wood", "dark", hole=False, bow=True, long=0.86)


def harp(m):
    m.capsule((0, -0.75, -0.42), (0, 0.72, -0.5), 0.1, 0.09, "gold")
    m.capsule((0, -0.75, -0.42), (0, 0.42, 0.6), 0.16, 0.09, "gold")
    m.capsule((0, 0.72, -0.5), (0, 0.5, 0.0), 0.09, 0.08, "gold", k=0.05)
    m.capsule((0, 0.5, 0.0), (0, 0.44, 0.6), 0.08, 0.09, "gold", k=0.05)
    m.sphere((0, 0.8, -0.52), 0.14, "rose")
    for i, t in enumerate((0.2, 0.36, 0.52, 0.68, 0.84)):
        z = -0.42 + 1.02 * t
        m.capsule((0.02, -0.75 + 1.17 * t, z), (0.02, 0.56 - 0.1 * t, z), 0.022, None, "cyan" if i % 2 else "white")


def marimba(m):
    for i in range(6):
        z = -0.68 + i * 0.27
        h = 0.5 - i * 0.055
        m.cyl((-0.1, 0.0, z), (-0.1, -0.2 - h * 0.9, z), 0.09, "gold")
        m.box((0.05, 0.08, z), (0.42 - i * 0.03, 0.06, 0.115), "wood" if i % 2 else "amber", r=0.03)
    m.capsule((0.5, 0.18, -0.15), (0.2, 0.72, 0.3), 0.035, None, "white")
    m.sphere((0.5, 0.16, -0.17), 0.13, "rose")
    m.capsule((0.45, 0.2, 0.3), (0.2, 0.8, 0.66), 0.035, None, "white")
    m.sphere((0.45, 0.18, 0.28), 0.13, "cyan")


def musicbox(m):
    m.box((0, -0.35, 0), (0.42, 0.3, 0.62), "rose", r=0.06)
    m.box((0, -0.1, 0), (0.44, 0.05, 0.65), "gold", r=0.02)
    m.box((-0.36, 0.32, 0), (0.05, 0.36, 0.62), "rose", r=0.05)
    m.cyl((0, -0.02, -0.4), (0, -0.02, 0.4), 0.15, "gold")
    m.capsule((0.05, 0.05, 0.02), (0.05, 0.3, 0.02), 0.13, 0.04, "white")
    m.sphere((0.05, 0.4, 0.02), 0.11, "skin")
    m.capsule((0.0, -0.3, 0.66), (0.0, -0.3, 0.84), 0.04, None, "gold")
    m.capsule((0.0, -0.3, 0.84), (0.0, -0.08, 0.84), 0.04, None, "gold")


def accordion(m):
    for i in range(6):
        z = -0.32 + i * 0.13
        m.box((0, -0.02 + 0.03 * (i % 2), z), (0.3, 0.52, 0.055), "white" if i % 2 else "rose", r=0.02)
    m.box((0, 0, -0.55), (0.34, 0.6, 0.17), "rose", r=0.06)
    m.box((0, 0, 0.6), (0.34, 0.6, 0.18), "rose", r=0.06)
    for i in range(5):
        m.box((0.34, 0.4 - i * 0.2, 0.62), (0.03, 0.08, 0.13), "white", r=0.01)
    for i in range(3):
        for j in range(2):
            m.sphere((0.35, 0.3 - i * 0.28, -0.62 + j * 0.15), 0.055, "gold")


def trumpet(m):
    m.capsule((0, 0.32, -0.8), (0, 0.32, 0.4), 0.075, None, "gold")
    m.cyl((0, 0.32, 0.38), (0, 0.32, 0.86), 0.1, "gold", r2=0.4)
    m.cyl((0, 0.32, -0.78), (0, 0.32, -0.9), 0.08, "steel", r2=0.13)
    m.torus((0, 0.06, -0.12), 0.26, 0.065, "gold", axis=(1, 0, 0))
    m.torus((0, 0.06, 0.12), 0.26, 0.065, "gold", axis=(1, 0, 0))
    for z in (-0.2, 0.0, 0.2):
        m.cyl((0.1, -0.12, z), (0.1, 0.46, z), 0.075, "steel")
        m.sphere((0.1, 0.56, z), 0.075, "white")


def piano(m):
    m.box((-0.12, 0.05, 0), (0.24, 0.62, 0.72), "dark", r=0.05)
    m.box((-0.12, 0.68, 0), (0.28, 0.05, 0.76), "wood", r=0.02)
    m.box((0.28, -0.16, 0), (0.26, 0.08, 0.7), "dark", r=0.03)
    m.box((0.32, -0.06, 0), (0.2, 0.035, 0.64), "white", r=0.01)
    for z in (-0.46, -0.28, 0.0, 0.18, 0.36, 0.54):
        m.box((0.24, 0.0, z), (0.12, 0.04, 0.05), "dark")
    for z in (-0.6, 0.6):
        m.box((0.4, -0.5, z), (0.07, 0.3, 0.07), "dark", r=0.02)
    m.box((0.16, 0.34, 0), (0.04, 0.17, 0.26), "white", r=0.01)
    for z in (-0.55, 0.55):
        m.sphere((0.2, 0.36, z), 0.09, "amber")


def theremin(m):
    m.box((0, -0.28, 0), (0.34, 0.2, 0.6), "wood", r=0.05)
    m.box((0.34, -0.28, 0), (0.02, 0.12, 0.44), "dark")
    for z, c in ((-0.28, "rose"), (0.0, "amber"), (0.28, "cyan")):
        m.sphere((0.37, -0.28, z), 0.075, c)
    m.capsule((0, -0.1, 0.45), (0, 0.8, 0.45), 0.045, None, "steel")
    m.sphere((0, 0.84, 0.45), 0.075, "cyan")
    m.torus((0, -0.05, -0.66), 0.22, 0.045, "steel", axis=(1, 0, 0))
    m.capsule((0, -0.48, 0), (0, -0.88, 0), 0.06, None, "steel")
    for z in (-0.3, 0.3):
        m.capsule((0, -0.7, 0), (0.1, -0.92, z), 0.045, None, "steel")


def glass(m):
    for i, (z, h, c) in enumerate(((-0.62, 0.62, "cyan"), (-0.2, 0.46, "violet"), (0.22, 0.34, "lime"), (0.62, 0.22, "amber"))):
        m.cyl((0, -0.62, z), (0, -0.62 + h, z), 0.17, c, r2=0.19)
        m.torus((0, 0.16, z), 0.18, 0.03, "white")
        m.cyl((0, -0.62 + h, z), (0, 0.16, z), 0.185, "white")
    m.box((0, -0.72, 0), (0.3, 0.08, 0.84), "wood", r=0.03)
    m.capsule((0.3, 0.3, -0.3), (0.2, 0.84, 0.24), 0.04, None, "gold")
    m.sphere((0.3, 0.28, -0.32), 0.1, "gold")


def upright(m):
    for y, r in ((-0.42, 0.42), (0.0, 0.31)):
        m.cyl((-0.14, y, 0), (0.12, y, 0), r, "wood")
        m.cyl((-0.02, y, 0), (0.05, y, 0), r + 0.03, "dark")
    m.capsule((0.12, 0.1, 0), (0.12, 0.76, 0), 0.07, None, "dark")
    m.sphere((0.1, 0.86, 0), 0.12, "wood")
    m.box((0.16, -0.46, 0), (0.05, 0.05, 0.19), "gold")
    for z in (-0.045, 0.045):
        m.capsule((0.19, -0.46, z), (0.19, 0.74, z), 0.018, None, "white")
    for s in (-1, 1):
        m.capsule((0.14, -0.28, 0.24 * s), (0.14, -0.08, 0.2 * s), 0.03, None, "dark")


def drums(m):
    m.cyl((-0.2, -0.32, 0), (0.24, -0.32, 0), 0.46, "rose")
    m.cyl((0.24, -0.32, 0), (0.28, -0.32, 0), 0.4, "white")
    for z in (-0.32, 0.32):
        m.cyl((0.05, 0.12, z), (0.1, 0.36, z), 0.25, "rose")
        m.cyl((0.1, 0.36, z), (0.108, 0.4, z), 0.23, "white")
    for z, y in ((-0.72, 0.5), (0.72, 0.6)):
        m.capsule((-0.1, -0.7, z), (-0.1, y, z), 0.035, None, "steel")
        m.cyl((-0.1, y, z), (-0.1, y + 0.05, z), 0.3, "gold", r2=0.06)


ALL = {k: v for k, v in list(globals().items()) if callable(v) and not k.startswith("_")}
NAMES = list(ALL)


def make(m, name):
    ALL[name](m)
