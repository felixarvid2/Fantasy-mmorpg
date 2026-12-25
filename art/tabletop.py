"""The pieces of the Kitchen Table War (shared/tabletop.js): lead soldiers with their paint worn off, the other side, the good china, what has been spilled, and a paw. One sheet, client/assets/world/table.png."""
import sys
import kit
from fish import C, MATS, TAU
from headgear import RAMP2 as HR
from kit import *
from webp import twin


def base(m, c="belly", r=0.2): m.ellipsoid((0, 0.035, 0), (r, 0.05, r), c); m.ellipsoid((0, 0.075, 0), (r * 0.82, 0.03, r * 0.82), "dark")


def man(m, y=0.08, h=1.0, hat="", coat="coat", skin="skin", arms=1):
    """A lead soldier, looking along +x."""
    for z in (-0.045, 0.045): m.capsule((0, y, z), (0, y + 0.17 * h, z), 0.036, 0.034, "white"); m.ellipsoid((0.025, y + 0.015, z), (0.055, 0.03, 0.036), "dark")
    m.ellipsoid((0, y + 0.27 * h, 0), (0.078, 0.12 * h, 0.092), coat, k=0.02); m.sphere((0.012, y + 0.46 * h, 0), 0.088, skin)
    for z in (-0.034, 0.034): m.sphere((0.092, y + 0.475 * h, z), 0.015, "dark")
    m.capsule((0.04, y + 0.36 * h, -0.05), (0.04, y + 0.2 * h, 0.05), 0.022, 0.022, "white")
    if arms:
        for z in (-1, 1): m.capsule((0, y + 0.34 * h, 0.09 * z), (0.03, y + 0.2 * h, 0.12 * z), 0.032, 0.028, coat)
    t = y + 0.52 * h
    if hat == "bear": m.ellipsoid((0, t + 0.07, 0), (0.09, 0.12, 0.09), "dark"); m.sphere((0.08, t + 0.06, 0), 0.024, "gold")
    if hat == "shako": m.capsule((0, t, 0), (0, t + 0.12, 0), 0.08, 0.09, coat); m.ellipsoid((0.05, t - 0.005, 0), (0.085, 0.016, 0.075), "dark"); m.capsule((0.05, t + 0.12, 0), (0.05, t + 0.24, 0), 0.024, 0.016, "mark"); m.sphere((0.09, t + 0.06, 0), 0.028, "gold")
    if hat == "tri": m.ellipsoid((0, t, 0), (0.15, 0.028, 0.13), "wing"); m.ellipsoid((0, t + 0.04, 0), (0.085, 0.07, 0.085), "wing"); m.capsule((0.05, t + 0.03, 0.08), (-0.1, t + 0.15, 0.1), 0.018, 0.026, "white")
    return t


def knight(m): base(m); man(m, hat="", coat="steel", arms=0); m.ellipsoid((0, 0.57, 0), (0.1, 0.1, 0.1), "steel"); m.box((0.085, 0.56, 0), (0.02, 0.016, 0.07), "dark", r=0.01); m.capsule((-0.01, 0.66, 0), (-0.1, 0.76, 0), 0.03, 0.05, "mark"); m.ellipsoid((0.13, 0.32, 0.03), (0.035, 0.15, 0.12), "coat"); m.sphere((0.165, 0.32, 0.03), 0.034, "gold"); m.capsule((0, 0.42, -0.1), (0.08, 0.34, -0.14), 0.03, 0.03, "steel")
def cannon(m):
    base(m, r=0.25); m.capsule((-0.13, 0.2, 0.05), (0.2, 0.34, 0.05), 0.09, 0.068, "steel"); m.capsule((0.19, 0.335, 0.05), (0.225, 0.35, 0.05), 0.085, 0.085, "gold"); m.sphere((0.235, 0.354, 0.05), 0.054, "dark"); m.sphere((-0.21, 0.17, 0.05), 0.04, "gold")
    for z in (-0.06, 0.16): m.ellipsoid((-0.01, 0.17, z), (0.12, 0.12, 0.022), "wood"); m.sphere((-0.01, 0.17, z + 0.02), 0.03, "gold")
    m.sphere((-0.14, 0.5, -0.09), 0.085, "skin"); m.ellipsoid((-0.15, 0.32, -0.09), (0.085, 0.14, 0.085), "coat"); m.ellipsoid((-0.16, 0.56, -0.09), (0.09, 0.055, 0.09), "white"); m.sphere((-0.2, 0.63, -0.09), 0.045, "white")
    for z in (-0.12, -0.06): m.sphere((-0.06, 0.51, z), 0.014, "dark")
def hook(m): base(m); man(m, coat="wing", arms=1); m.ellipsoid((0, 0.2, 0), (0.12, 0.13, 0.13), "coat", k=0.03); m.ellipsoid((-0.02, 0.6, 0), (0.105, 0.07, 0.105), "mark"); m.capsule((0.05, 0.3, 0.12), (0.18, 0.86, 0.12), 0.016, 0.012, "wood"); m.capsule((0.18, 0.86, 0.12), (0.29, 0.8, 0.12), 0.012, 0.01, "steel"); m.capsule((0.29, 0.8, 0.12), (0.27, 0.7, 0.12), 0.011, 0.011, "steel"); m.ellipsoid((0.02, 0.24, -0.16), (0.03, 0.09, 0.045), "steel")
def pepper(m): m.capsule((0, 0.1, 0), (0, 0.34, 0), 0.16, 0.1, "wood"); m.ellipsoid((0, 0.04, 0), (0.19, 0.045, 0.19), "belly"); m.sphere((0, 0.44, 0), 0.11, "wood"); m.ellipsoid((0, 0.54, 0), (0.125, 0.06, 0.125), "wood"); m.sphere((0, 0.63, 0), 0.05, "steel"); [m.sphere((0.1, 0.45, z), 0.024, "white") for z in (-0.045, 0.045)]; [m.sphere((0.12, 0.45, z), 0.013, "dark") for z in (-0.045, 0.045)]; m.ellipsoid((0.12, 0.385, 0), (0.02, 0.02, 0.05), "dark"); [m.capsule((0.05, 0.2, 0.12 * q), (0.12, 0.26, 0.2 * q), 0.022, 0.02, "wood") for q in (-1, 1)]
def horse(m, y, c): m.ellipsoid((0, y + 0.2, 0), (0.17, 0.085, 0.075), c); m.capsule((0.12, y + 0.24, 0), (0.2, y + 0.38, 0), 0.055, 0.045, c, k=0.03); m.ellipsoid((0.25, y + 0.39, 0), (0.08, 0.042, 0.042), c, k=0.02); [m.capsule((0.19, y + 0.42, z), (0.18, y + 0.47, z), 0.018, 0.008, c) for z in (-0.03, 0.03)]; [m.capsule((x, y + 0.16, z), (x + 0.03, y, z), 0.028, 0.022, c) for x in (-0.12, 0.11) for z in (-0.05, 0.05)]; m.capsule((-0.16, y + 0.23, 0), (-0.24, y + 0.1, 0), 0.03, 0.014, "dark"); m.capsule((0.1, y + 0.32, 0), (0.18, y + 0.45, 0), 0.026, 0.018, "dark"); m.sphere((0.25, y + 0.41, 0.038), 0.012, "dark")
def rider(m): base(m, r=0.23); horse(m, 0.08, "belly2"); m.ellipsoid((-0.02, 0.42, 0), (0.065, 0.11, 0.075), "coat"); m.sphere((-0.01, 0.58, 0), 0.075, "skin"); m.capsule((-0.02, 0.63, 0), (-0.02, 0.71, 0), 0.07, 0.076, "coat"); m.capsule((-0.02, 0.7, 0), (-0.09, 0.8, 0), 0.02, 0.03, "mark"); m.capsule((0, 0.44, 0.09), (0.32, 0.6, 0.12), 0.014, 0.01, "wood"); m.capsule((0.32, 0.6, 0.12), (0.39, 0.63, 0.13), 0.018, 0.004, "steel"); m.capsule((-0.01, 0.32, 0.08), (0.03, 0.22, 0.09), 0.03, 0.026, "white"); m.sphere((0.055, 0.59, 0.03), 0.012, "dark")
def drum(m): base(m); man(m, hat="shako"); m.capsule((0.12, 0.24, 0), (0.12, 0.34, 0), 0.1, 0.1, "mark"); m.ellipsoid((0.12, 0.36, 0), (0.105, 0.075, 0.105), "white"); [m.capsule((0.05, 0.38, 0.13 * q), (0.15, 0.46, 0.05 * q), 0.012, 0.012, "wood") for q in (-1, 1)]; [m.sphere((0.15, 0.46, 0.05 * q), 0.018, "wood") for q in (-1, 1)]
def nurse(m): base(m); man(m, coat="white"); m.ellipsoid((0, 0.2, 0), (0.115, 0.14, 0.125), "white", k=0.03); m.ellipsoid((-0.01, 0.6, 0), (0.1, 0.06, 0.1), "white"); m.box((0.085, 0.62, 0), (0.012, 0.03, 0.01), "red", r=0.004); m.box((0.085, 0.62, 0), (0.012, 0.01, 0.03), "red", r=0.004); m.box((0.14, 0.24, 0.1), (0.06, 0.05, 0.04), "red", r=0.015); m.box((0.14, 0.24, 0.142), (0.032, 0.01, 0.006), "white"); m.box((0.14, 0.24, 0.142), (0.01, 0.03, 0.006), "white"); m.ellipsoid((-0.05, 0.53, 0), (0.07, 0.08, 0.1), "mark")
def thimble(m): m.capsule((0, 0.1, 0), (0, 0.34, 0), 0.165, 0.12, "steel"); m.ellipsoid((0, 0.06, 0), (0.19, 0.045, 0.19), "gold"); [m.sphere((0.165 * math.cos(a) * (1 - y * 0.42), y + 0.12, 0.165 * math.sin(a) * (1 - y * 0.42)), 0.016, "dark") for y in (0.05, 0.13, 0.21) for a in [i / 10 * TAU + y * 5 for i in range(10)]]; m.sphere((0.13, 0.4, -0.04), 0.02, "dark"); m.sphere((0.13, 0.4, 0.045), 0.02, "dark"); m.capsule((0.12, 0.34, -0.02), (0.13, 0.335, 0.03), 0.009, 0.009, "dark")
def corp(m): base(m); m.capsule((0, 0.12, 0), (0, 0.42, 0), 0.105, 0.125, "wood2"); [m.sphere((0.115, 0.38, z), 0.02, "white") for z in (-0.045, 0.045)]; [m.sphere((0.13, 0.38, z), 0.011, "dark") for z in (-0.045, 0.045)]; m.ellipsoid((0.125, 0.32, 0), (0.025, 0.018, 0.075), "dark"); m.ellipsoid((0, 0.55, 0), (0.145, 0.04, 0.145), "coat"); m.ellipsoid((0, 0.59, 0), (0.11, 0.05, 0.11), "coat"); m.sphere((0.1, 0.59, 0), 0.026, "gold"); [m.capsule((0.0, 0.3, 0.12 * q), (0.1, 0.24, 0.17 * q), 0.022, 0.02, "wood2") for q in (-1, 1)]; m.capsule((0.1, 0.18, 0.17), (0.12, 0.36, 0.17), 0.02, 0.03, "steel")
def cork(m): m.capsule((0, 0.09, 0), (0, 0.2, 0), 0.1, 0.125, "wood2"); m.ellipsoid((0, 0.29, 0), (0.12, 0.035, 0.12), "wood2"); [m.sphere(p, 0.016, "wood") for p in ((0.12, 0.16, 0.03), (0.08, 0.22, 0.1), (0.1, 0.1, -0.05), (0.02, 0.32, 0.04))]
def ginger(m): base(m); m.ellipsoid((0, 0.29, 0), (0.05, 0.12, 0.1), "wood2"); m.sphere((0, 0.5, 0), 0.105, "wood2"); [m.capsule((0, 0.35, 0.07 * q), (0.03, 0.42 if q > 0 else 0.3, 0.2 * q), 0.042, 0.04, "wood2", k=0.02) for q in (-1, 1)]; [m.capsule((0, 0.2, 0.05 * q), (0, 0.11, 0.08 * q), 0.05, 0.045, "wood2", k=0.02) for q in (-1, 1)]; [m.sphere((0.1, 0.52, z), 0.016, "white") for z in (-0.04, 0.04)]; m.capsule((0.1, 0.45, -0.035), (0.1, 0.45, 0.035), 0.01, 0.01, "white"); [m.sphere((0.05, y, 0), 0.018, "mark") for y in (0.25, 0.33)]; m.capsule((0.04, 0.2, 0.22), (0.04, 0.72, 0.22), 0.018, 0.016, "white"); [m.sphere((0.045, y, 0.225), 0.022, "red") for y in (0.28, 0.4, 0.52, 0.64)]
def nut(m): base(m); t = man(m, hat="bear", coat="red", skin="white"); m.box((0.085, 0.49, 0), (0.03, 0.035, 0.05), "white", r=0.01); m.box((0.1, 0.49, 0), (0.025, 0.012, 0.04), "dark", r=0.004); m.ellipsoid((0.07, 0.42, 0), (0.05, 0.05, 0.05), "white"); m.capsule((0.09, 0.535, -0.05), (0.09, 0.535, 0.05), 0.015, 0.015, "dark")
def pop(m): base(m); man(m, hat="shako", coat="coat"); m.capsule((-0.05, 0.33, 0.12), (0.34, 0.4, 0.1), 0.026, 0.024, "wood"); m.capsule((0.18, 0.37, 0.11), (0.33, 0.4, 0.1), 0.034, 0.036, "steel"); m.sphere((0.37, 0.405, 0.1), 0.045, "wood2")
def frog(m): base(m, r=0.22); m.ellipsoid((-0.02, 0.2, 0), (0.15, 0.11, 0.14), "coat"); m.ellipsoid((0.07, 0.29, 0), (0.115, 0.08, 0.12), "coat", k=0.03); [m.sphere((0.06, 0.39, z), 0.05, "coat", ) for z in (-0.07, 0.07)]; [m.sphere((0.1, 0.4, z), 0.026, "white") for z in (-0.07, 0.07)]; [m.sphere((0.122, 0.4, z), 0.014, "dark") for z in (-0.07, 0.07)]; m.capsule((0.16, 0.27, -0.08), (0.16, 0.27, 0.08), 0.012, 0.012, "dark"); [m.capsule((-0.08, 0.16, 0.13 * q), (0.06, 0.1, 0.18 * q), 0.05, 0.035, "coat") for q in (-1, 1)]; m.capsule((-0.12, 0.3, 0), (-0.05, 0.48, 0), 0.07, 0.085, "steel"); m.sphere((-0.045, 0.53, 0), 0.07, "red")
def mouse(m): m.ellipsoid((-0.02, 0.17, 0), (0.2, 0.13, 0.13), "steel"); m.ellipsoid((0.16, 0.15, 0), (0.09, 0.07, 0.07), "steel", k=0.04); m.sphere((0.25, 0.15, 0), 0.026, "red"); [m.ellipsoid((0.07, 0.31, 0.09 * q), (0.022, 0.07, 0.06), "steel") for q in (-1, 1)]; [m.ellipsoid((0.085, 0.31, 0.09 * q), (0.015, 0.045, 0.04), "pink") for q in (-1, 1)]; m.sphere((0.19, 0.2, 0.05), 0.018, "dark"); m.capsule((-0.2, 0.16, 0), (-0.38, 0.28, 0), 0.016, 0.01, "pink"); m.capsule((-0.05, 0.28, 0), (-0.05, 0.4, 0), 0.02, 0.02, "gold"); [m.ellipsoid((-0.05, 0.44, 0.06 * q), (0.02, 0.05, 0.055), "gold") for q in (-1, 1)]; [m.ellipsoid((x, 0.05, 0.1 * q), (0.05, 0.05, 0.018), "dark") for x in (-0.1, 0.09) for q in (-1, 1)]
def blanc(m): m.ellipsoid((0, 0.04, 0), (0.26, 0.03, 0.26), "white"); m.capsule((0, 0.12, 0), (0, 0.3, 0), 0.19, 0.12, "pink"); [m.sphere((0.14 * math.cos(a), 0.16, 0.14 * math.sin(a)), 0.085, "pink", k=0.03) for a in [i / 7 * TAU for i in range(7)]]; m.ellipsoid((0, 0.4, 0), (0.1, 0.05, 0.1), "white"); m.sphere((0, 0.48, 0), 0.05, "red"); [m.sphere((0.16, 0.29, z), 0.02, "dark") for z in (-0.055, 0.055)]; m.ellipsoid((0.19, 0.21, 0), (0.02, 0.025, 0.035), "dark")
def moth(m): m.ellipsoid((0, 0.44, 0), (0.12, 0.055, 0.055), "wood2"); m.sphere((0.13, 0.46, 0), 0.055, "white"); [m.sphere((0.165, 0.48, 0.03 * q), 0.018, "dark") for q in (-1, 1)]; [m.capsule((0.02, 0.48, 0.03 * q), (0.03, 0.6, 0.26 * q), 0.05, 0.075, "coat", k=0.03) for q in (-1, 1)]; [m.capsule((-0.05, 0.46, 0.03 * q), (-0.12, 0.46, 0.2 * q), 0.04, 0.055, "wing", k=0.03) for q in (-1, 1)]; [m.sphere((0.06, 0.64, 0.26 * q), 0.034, "mark") for q in (-1, 1)]; [m.capsule((0.15, 0.5, 0.02 * q), (0.22, 0.6, 0.07 * q), 0.012, 0.018, "wood2") for q in (-1, 1)]; m.ellipsoid((0, 0.02, 0), (0.12, 0.015, 0.1), "dark")
def major(m): base(m); t = man(m, hat="", coat="plum", h=1.12); m.ellipsoid((0, 0.74, 0), (0.085, 0.13, 0.085), "white"); m.sphere((0.08, 0.7, 0), 0.026, "gold"); m.capsule((0.02, 0.36, 0.12), (0.14, 0.52, 0.17), 0.03, 0.028, "plum"); m.capsule((0.13, 0.3, 0.17), (0.17, 0.86, 0.17), 0.015, 0.015, "wood"); m.sphere((0.175, 0.9, 0.17), 0.05, "gold"); [m.ellipsoid((0, 0.46, 0.11 * q), (0.05, 0.022, 0.05), "gold") for q in (-1, 1)]; m.capsule((0.1, 0.565, -0.05), (0.1, 0.565, 0.05), 0.016, 0.016, "dark")
def king(m): m.ellipsoid((0, 0.05, 0), (0.25, 0.055, 0.25), "red"); m.ellipsoid((0, 0.1, 0), (0.21, 0.03, 0.21), "gold"); [m.capsule((0, 0.1, 0.075 * q), (0, 0.5, 0.055 * q), 0.055, 0.06, "wood2") for q in (-1, 1)]; m.capsule((0, 0.48, 0), (0, 0.62, 0), 0.105, 0.115, "wood2"); m.sphere((0, 0.76, 0), 0.12, "wood2"); [m.sphere((0.11, 0.78, z), 0.02, "dark") for z in (-0.045, 0.045)]; m.ellipsoid((0.11, 0.7, 0), (0.03, 0.02, 0.07), "white"); m.capsule((0, 0.85, 0), (0, 0.89, 0), 0.105, 0.115, "gold"); [m.capsule((0.1 * math.cos(a), 0.9, 0.1 * math.sin(a)), (0.115 * math.cos(a), 0.99, 0.115 * math.sin(a)), 0.03, 0.008, "gold") for a in [i / 6 * TAU for i in range(6)]]; m.capsule((-0.06, 0.62, 0), (-0.13, 0.12, 0), 0.12, 0.19, "red", k=0.02); m.capsule((0.05, 0.5, 0.15), (0.12, 0.44, 0.2), 0.035, 0.03, "wood2"); m.capsule((0.13, 0.12, 0.2), (0.13, 0.7, 0.2), 0.018, 0.018, "steel"); m.ellipsoid((0.13, 0.76, 0.2), (0.03, 0.08, 0.06), "steel")
def cup(m):
    m.ellipsoid((0, 0.035, 0), (0.29, 0.028, 0.29), "white"); m.ellipsoid((0, 0.05, 0), (0.2, 0.024, 0.2), "mark"); m.capsule((0, 0.15, 0), (0, 0.29, 0), 0.115, 0.175, "white"); m.cyl((0, 0.4, 0), (0, 0.475, 0), 0.175, "white"); m.cyl((0, 0.47, 0), (0, 0.482, 0), 0.15, "tea"); [m.sphere((0.18 * math.cos(a), 0.33, 0.18 * math.sin(a)), 0.034, "coat") for a in [i / 9 * TAU for i in range(9)]]
    for a, b in (((0, 0.4, -0.17), (0, 0.38, -0.28)), ((0, 0.38, -0.28), (0, 0.26, -0.27)), ((0, 0.26, -0.27), (0, 0.2, -0.15))): m.capsule(a, b, 0.024, 0.024, "white")
def pot(m): m.ellipsoid((0, 0.04, 0), (0.15, 0.03, 0.15), "white"); m.ellipsoid((0, 0.24, 0), (0.21, 0.19, 0.21), "white"); m.ellipsoid((0, 0.43, 0), (0.1, 0.035, 0.1), "white"); m.sphere((0, 0.49, 0), 0.04, "coat"); m.capsule((0.17, 0.2, 0), (0.33, 0.4, 0), 0.055, 0.026, "white", k=0.03); m.capsule((-0.18, 0.34, 0), (-0.32, 0.3, 0), 0.022, 0.022, "white"); m.capsule((-0.32, 0.3, 0), (-0.29, 0.16, 0), 0.022, 0.022, "white"); m.capsule((-0.29, 0.16, 0), (-0.18, 0.14, 0), 0.022, 0.022, "white"); [m.sphere((0.2 * math.cos(a), 0.25, 0.2 * math.sin(a)), 0.034, "coat") for a in [i / 9 * TAU for i in range(9)]]; [m.sphere((0.17 * math.cos(a), 0.36, 0.17 * math.sin(a)), 0.018, "mark") for a in [(i + 0.5) / 9 * TAU for i in range(9)]]
def clock(m): m.capsule((0, 0.12, 0), (0, 0.24, 0), 0.17, 0.16, "coat"); m.ellipsoid((0, 0.36, 0), (0.15, 0.11, 0.15), "white"); m.sphere((0, 0.48, 0), 0.04, "red"); m.ellipsoid((0, 0.05, 0), (0.18, 0.04, 0.18), "gold"); m.ellipsoid((0.13, 0.2, 0.06), (0.06, 0.085, 0.085), "white"); m.capsule((0.19, 0.2, 0.07), (0.185, 0.26, 0.08), 0.01, 0.01, "dark"); m.capsule((0.19, 0.2, 0.07), (0.18, 0.2, 0.12), 0.01, 0.01, "red")
def books(m):
    for y, a, c, s in ((0.06, 0.1, "coat", 0.31), (0.17, -0.2, "red", 0.27), (0.275, 0.3, "wing", 0.24)): m.box((0, y, 0), (s * 0.82, 0.05, s), c, r=0.02); m.box((0.012, y, 0.012), (s * 0.82, 0.034, s), "white", r=0.01); m.box((0, y + 0.045, 0), (s * 0.82, 0.01, s), c, r=0.005)
    m.box((0.02, 0.33, 0.02), (0.08, 0.004, 0.12), "gold", r=0.002)
def paw(m): m.capsule((-0.62, 0.72, 0), (0, 0.17, 0), 0.16, 0.15, "coat"); m.ellipsoid((0.06, 0.13, 0), (0.2, 0.13, 0.19), "white", k=0.03); [m.ellipsoid((0.2, 0.11, z), (0.075, 0.085, 0.05), "white", k=0.01) for z in (-0.12, -0.04, 0.04, 0.12)]; [m.capsule((-0.12 - i * 0.14, 0.28 + i * 0.122, -0.13), (-0.12 - i * 0.14, 0.28 + i * 0.122, 0.13), 0.075, 0.075, "mark", k=0.01) for i in (1, 2, 3)]; [m.capsule((0.25, 0.06, z), (0.3, 0.03, z), 0.014, 0.005, "dark") for z in (-0.12, -0.04, 0.04, 0.12)]
def flag(m): m.capsule((0, 0.1, 0), (0, 0.3, 0), 0.15, 0.12, "glassy"); m.ellipsoid((0, 0.36, 0), (0.12, 0.07, 0.12), "steel"); m.ellipsoid((0, 0.05, 0), (0.17, 0.03, 0.17), "steel"); m.capsule((0, 0.4, 0), (0, 0.86, 0), 0.014, 0.012, "wood"); m.box((0, 0.76, 0.11), (0.012, 0.075, 0.11), "red", r=0.01); m.sphere((0, 0.88, 0), 0.022, "gold")
def crumbs(m): r = np.random.default_rng(3); [m.ellipsoid((x, 0.025, z), (s, s * 0.6, s * 0.9), "wood2") for x, z, s in ((*(r.uniform(-0.2, 0.2, 2)), r.uniform(0.02, 0.05)) for _ in range(16))]
def spill(c, seed, bits=""):
    def f(m):
        r = np.random.default_rng(seed); m.ellipsoid((0, 0.0, 0), (0.33, 0.028, 0.33), c)
        for _ in range(7): a = r.uniform(0, TAU); m.ellipsoid((0.24 * math.cos(a), 0, 0.24 * math.sin(a)), (0.13, 0.024, 0.13), c, k=0.02)
        for _ in range(9 if bits else 0): x, z = r.uniform(-0.25, 0.25, 2); m.sphere((x, 0.025, z), 0.026, bits)
    return f
def pepperheap(m): r = np.random.default_rng(9); [m.sphere((*(lambda a, d: (d * math.cos(a), 0.012, d * math.sin(a)))(r.uniform(0, TAU), abs(r.normal(0, 0.17)) % 0.36),), r.uniform(0.012, 0.024), "dark" if r.random() < 0.6 else "wood") for _ in range(90)]


C["skin"] = (58, (0.52, 0.94), 0.07)
BLUE, RED = ("blue", "sky", "blue", "gold"), ("red", "orange", "red", "yellow")
K = {
    "knight": (knight, *BLUE), "cannon": (cannon, *BLUE), "hook": (hook, "teal", "olive", "blue", "orange"), "pepper": (pepper, *BLUE), "rider": (rider, "blue", "sky", "blue", "red"), "drum": (drum, "blue", "sky", "blue", "red"), "nurse": (nurse, "white", "sky", "blue", "copper"), "thimble": (thimble, *BLUE), "corp": (corp, "blue", "sky", "blue", "gold"), "cork": (cork, *BLUE),
    "ginger": (ginger, *RED), "nut": (nut, *RED), "pop": (pop, "green", "orange", "red", "yellow"), "frog": (frog, "lime", "green", "red", "yellow"), "mouse": (mouse, *RED), "blanc": (blanc, *RED), "moth": (moth, "cream", "rust", "red", "night"), "major": (major, *RED), "king": (king, *RED),
    "cup": (cup, "blue", "sky", "white", "sky"), "pot": (pot, "blue", "sky", "white", "gold"), "clock": (clock, "teal", "sky", "white", "red"), "books": (books, "blue", "green", "cream", "gold"), "paw": (paw, "orange", "orange", "white", "rust"), "flag": (flag, *BLUE), "crumbs": (crumbs, *BLUE),
    "tea": (spill("tea", 2), *BLUE), "jam": (spill("red", 5, "plum"), *BLUE), "butter": (spill("butter", 8), *BLUE), "peppers": (pepperheap, *BLUE),
}
MAT2 = {**MATS, **{k: Material(k, gain=0.9, bias=0.14, spec=0.35, shine=14) for k in ("skin", "wood2", "belly2", "red", "plum", "pink")}, "tea": Material("tea", gain=0.5, bias=0.42, spec=0.9, shine=26), "butter": Material("butter", gain=0.5, bias=0.45, spec=0.8, shine=20), "glassy": Material("glassy", gain=0.6, bias=0.38, spec=0.9, shine=24)}
SIZE, PPU, YAW = (176, 176), 104, 58.0


def one(k):
    fn, *cs = K[k]; m = KModel(); fn(m); kit.PPU = PPU
    base = {q: dict(hue=h, n=n, light=l, chroma=ch, shift_dark=25) for q, (h, n, l, ch) in HR.items() if q in ("steel", "dark", "gold", "wood", "white")}
    more = dict(wood2="copper", belly2="white", red="red", plum="plum", pink="pink", tea="rust", butter="yellow", glassy="ice", skin="skin"); base.update({q: dict(hue=C[c][0], n=6, light=C[c][1], chroma=C[c][2], shift_dark=25) for q, c in more.items()})
    base.update({q: dict(hue=C[c][0], n=6, light=C[c][1], chroma=C[c][2], shift_dark=25) for q, c in zip(("coat", "wing", "belly", "mark"), cs)})
    used = {q.mat for q in m.prims}
    p = Palette.generated({q: base[q] for q in base if q in used}); return k, to_rgba(sprite(m, MAT2, p, SIZE, 40, yaw=YAW, ss=4), p)


if __name__ == "__main__":
    from PIL import Image
    want = [k for k in K if not sys.argv[2:] or k in sys.argv[2:]]; ims = list(parallel(one, want)); out, items = {}, []
    for k, im in ims:
        yy, xx = np.nonzero(np.asarray(im)[..., 3]); x0, x1, y0, y1 = xx.min(), xx.max() + 1, yy.min(), yy.max() + 1; assert x0 > 0 and y0 > 0 and x1 < SIZE[0] and y1 < SIZE[1], f"{k} clipped"; items.append((k, im.crop((x0, y0, x1, y1)), int(x0) - SIZE[0] // 2, int(y0) - (SIZE[1] - 40)))
    if sys.argv[1:2] == ["preview"]:
        q = Image.new("RGBA", (1100, 150 * ((len(items) + 9) // 10)), (206, 190, 170, 255))
        for i, (k, im, *_) in enumerate(items): q.alpha_composite(im, (i % 10 * 110 + max(0, (110 - im.width) // 2), i // 10 * 150 + 140 - im.height))
        q.save("preview.png"); sys.exit()
    items.sort(key=lambda t: -t[1].height); W, x, y, row = 768, 0, 0, 0
    for k, im, ox, oy in items:
        if x + im.width + 1 > W: x, y, row = 0, y + row + 1, 0
        out[k] = [int(x), int(y), im.width, im.height, ox, oy]; x += im.width + 1; row = max(row, im.height)
    sheet = Image.new("RGBA", (W, y + row)); [sheet.paste(im, tuple(out[k][:2])) for k, im, *_ in items]
    sheet.save(OUT / "world" / "table.png", optimize=True); write_json(OUT / "world" / "table.json", out); twin("table"); print("table", len(items), sheet.size)
