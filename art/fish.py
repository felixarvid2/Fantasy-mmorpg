"""Every fish in the fish book (shared/fish.js), as it looks when somebody holds it up: four for each water. One sheet, client/assets/world/fish.png."""
import sys
import kit
from headgear import RAMP2 as HR, MATS as HM
from kit import *
from webp import twin

TAU = 2 * math.pi

# coats: (hue, (light range), chroma)
C = dict(silver=(240, (0.5, 0.97), 0.02), olive=(110, (0.36, 0.78), 0.1), rust=(42, (0.34, 0.76), 0.13), tin=(255, (0.42, 0.86), 0.03), sky=(235, (0.42, 0.9), 0.11), blue=(262, (0.3, 0.78), 0.15), night=(285, (0.18, 0.52), 0.1), ink=(280, (0.12, 0.42), 0.05), plum=(320, (0.3, 0.72), 0.15), pink=(5, (0.55, 0.93), 0.12), red=(28, (0.38, 0.78), 0.19), orange=(55, (0.46, 0.88), 0.17), yellow=(95, (0.56, 0.95), 0.15), lime=(130, (0.45, 0.9), 0.17), green=(150, (0.32, 0.76), 0.13), teal=(195, (0.36, 0.84), 0.1), ice=(220, (0.6, 0.98), 0.05), white=(260, (0.62, 0.99), 0.012), cream=(90, (0.62, 0.97), 0.05), mud=(70, (0.28, 0.62), 0.06), copper=(50, (0.4, 0.84), 0.13), jade=(170, (0.4, 0.84), 0.09), violet=(305, (0.36, 0.84), 0.16), black=(290, (0.1, 0.34), 0.03), gold=(88, (0.5, 0.95), 0.15), bark=(60, (0.24, 0.56), 0.07))


def body(m, L=0.24, H=0.11, T=0.06, tail="fork", tl=0.12, dorsal=0.1, back=1, low=0.5):
    """An ordinary fish along x, with the head at +x."""
    m.ellipsoid((0.0, 0.3, 0), (L, H, T), "coat"); m.ellipsoid((0.02, 0.3 - H * 0.42, 0), (L * 0.82, H * 0.66, T * 0.86), "belly", k=0.02)
    m.capsule((-L * 0.7, 0.3, 0), (-L - 0.06, 0.3, 0), H * 0.42, H * 0.2, "coat", k=0.04); q = -L - 0.05
    if tail == "fork":
        for y in (1, -1): m.capsule((q, 0.3, 0), (q - tl, 0.3 + y * tl * 0.85, 0), 0.026, 0.01, "wing", k=0.01); m.capsule((q, 0.3, 0), (q - tl * 0.62, 0.3 + y * tl * 0.36, 0), 0.026, 0.012, "wing", k=0.02)
    elif tail == "fan": m.ellipsoid((q - tl * 0.55, 0.3, 0), (tl * 0.62, tl * 0.95, 0.016), "wing", k=0.02)
    elif tail == "veil":
        for y in (0.9, 0.1, -0.8): m.capsule((q, 0.3, 0), (q - tl * 1.5, 0.3 + y * tl - 0.03, 0), 0.03, 0.022, "wing", k=0.03)
    elif tail == "spade": m.ellipsoid((q - tl * 0.5, 0.3, 0), (tl * 0.6, tl * 0.55, 0.018), "wing", k=0.02)
    if dorsal: m.capsule((L * 0.25, 0.3 + H * 0.8, 0), (-L * 0.45 * back, 0.3 + H + dorsal * 0.6, 0), 0.03, 0.014, "wing", k=0.03); m.capsule((L * 0.1, 0.3 + H * 0.8, 0), (-L * 0.2, 0.3 + H + dorsal * 0.4, 0), 0.03, 0.02, "wing", k=0.03)
    if low: m.capsule((L * 0.1, 0.3 - H * 0.7, T * 0.6), (-L * 0.18, 0.3 - H - 0.07 * low, T * 1.4), 0.024, 0.01, "wing", k=0.01)
    m.capsule((L * 0.34, 0.29, T * 0.9), (L * 0.06, 0.26, T * 1.7), 0.024, 0.012, "wing")
    eye(m, L * 0.68, 0.3 + H * 0.22, T * 0.66)


def eye(m, x, y, z, r=0.028, c="white"):
    m.sphere((x, y, z), r, c); m.sphere((x + 0.008, y, z + r * 0.62), r * 0.6, "dark")


def bars(m, n, L=0.24, H=0.11, T=0.06, mat="mark", w=0.014):
    for i in range(n): x = L * (0.4 - 1.0 * i / max(1, n - 1)); q = (1 - (x / L) ** 2) ** 0.5; m.ellipsoid((x, 0.3, 0), (w, H * q * 1.02, T * q * 1.08), mat)


def dots(m, pts, T=0.06, mat="mark", r=0.02):
    for x, y in pts: m.sphere((x, 0.3 + y, T * (1 - min(0.9, (x / 0.3) ** 2 + (y / 0.16) ** 2)) ** 0.5), r, mat)


def eel(m, r=0.055, waves=1.6, amp=0.07, n=14, fin=True):
    P = [(0.34 - 0.68 * i / n, 0.3 + amp * math.sin(i / n * TAU * waves), 0) for i in range(n + 1)]
    for i in range(n): q = 1 - 0.7 * (i / n) ** 2; m.capsule(P[i], P[i + 1], r * q, r * q * 0.97, "coat", k=0.01)
    if fin:
        for i in range(2, n - 1): m.capsule((P[i][0], P[i][1] + r * 0.8, 0), (P[i][0] - 0.02, P[i][1] + r + 0.03, 0), 0.016, 0.01, "wing", k=0.01)
    m.ellipsoid((0.37, P[0][1], 0), (0.085, r * 1.15, r), "coat", k=0.02); m.ellipsoid((0.38, P[0][1] - r * 0.5, 0), (0.07, r * 0.6, r * 0.8), "belly", k=0.01); eye(m, 0.4, P[0][1] + r * 0.4, r * 0.7); return P


def ray(m):
    m.ellipsoid((0.02, 0.3, 0), (0.2, 0.05, 0.14), "coat")
    for z in (1, -1): m.capsule((0.05, 0.31, 0.08 * z), (-0.05, 0.38 if z < 0 else 0.26, 0.36 * z), 0.05, 0.014, "coat", k=0.06); m.capsule((0.16, 0.31, 0.05 * z), (0.23, 0.32, 0.06 * z), 0.018, 0.01, "wing", k=0.01); eye(m, 0.13, 0.345, 0.05 * z, 0.022)
    m.capsule((-0.14, 0.3, 0), (-0.42, 0.34, 0), 0.022, 0.008, "wing", k=0.02)


def squid(m):
    m.capsule((-0.3, 0.36, 0), (0.02, 0.3, 0), 0.03, 0.09, "coat"); m.ellipsoid((-0.24, 0.35, 0), (0.09, 0.1, 0.02), "wing", k=0.02); m.ellipsoid((0.08, 0.29, 0), (0.09, 0.08, 0.075), "belly", k=0.03); eye(m, 0.1, 0.31, 0.066, 0.03)
    for i in range(5): y = 0.35 - i * 0.034; m.capsule((0.14, 0.29 + (0.01 * (2 - i)), 0), (0.27, y, 0.02), 0.018, 0.013, "belly", k=0.01); m.capsule((0.27, y, 0.02), (0.38, y + 0.05 * math.sin(i * 2), 0), 0.013, 0.007, "belly", k=0.01)


def flat(m, r=0.2, mat="coat"):
    m.ellipsoid((0, 0.3, 0), (r, r, 0.05), mat); m.ellipsoid((0.02, 0.27, 0), (r * 0.8, r * 0.76, 0.048), "belly", k=0.02); eye(m, r * 0.62, 0.34, 0.036); m.capsule((-r * 0.9, 0.3, 0), (-r - 0.05, 0.3, 0), 0.04, 0.03, mat, k=0.03)
    m.ellipsoid((-r - 0.09, 0.3, 0), (0.05, 0.11, 0.016), "wing", k=0.02); m.capsule((0.02, 0.3 + r * 0.9, 0), (-0.12, 0.3 + r + 0.08, 0), 0.03, 0.012, "wing", k=0.03); m.capsule((0.02, 0.3 - r * 0.9, 0), (-0.12, 0.3 - r - 0.08, 0), 0.03, 0.012, "wing", k=0.03); m.capsule((0.04, 0.28, 0.045), (-0.05, 0.25, 0.085), 0.024, 0.012, "wing")


def puff(m, r=0.16, spikes=True):
    m.sphere((0, 0.3, 0), r, "coat"); m.ellipsoid((0.02, 0.24, 0), (r * 0.86, r * 0.7, r * 0.86), "belly", k=0.02); eye(m, r * 0.6, 0.35, r * 0.64, 0.034); m.capsule((-r * 0.8, 0.3, 0), (-r - 0.06, 0.3, 0), 0.04, 0.02, "coat", k=0.03); m.ellipsoid((-r - 0.1, 0.3, 0), (0.05, 0.08, 0.016), "wing", k=0.02); m.capsule((0.0, 0.29, r * 0.9), (-0.07, 0.27, r * 1.3), 0.026, 0.016, "wing"); m.capsule((r * 0.94, 0.28, 0), (r + 0.02, 0.28, 0), 0.03, 0.028, "rose", k=0.01)
    if spikes:
        for i in range(16): a, b = i * 2.4, math.acos(1 - 2 * (i + 0.5) / 16); v = V(math.sin(b) * math.cos(a), math.cos(b), math.sin(b) * math.sin(a)); m.capsule(tuple(V(0, 0.3, 0) + v * r * 0.95), tuple(V(0, 0.3, 0) + v * (r + 0.045)), 0.014, 0.004, "wing")


def crown(m, x, y, mat="gold", r=0.05):
    m.cyl((x, y, 0), (x, y + 0.04, 0), r, mat)
    for i in range(6): a = i * TAU / 6; m.capsule((x + math.cos(a) * r, y + 0.03, math.sin(a) * r), (x + math.cos(a) * r, y + 0.075, math.sin(a) * r), 0.012, 0.006, mat)


def tophat(m, x, y, mat="dark"):
    m.cyl((x, y, 0), (x, y + 0.014, 0), 0.085, mat); m.cyl((x, y, 0), (x, y + 0.11, 0), 0.055, mat, r2=0.058); m.cyl((x, y + 0.016, 0), (x, y + 0.036, 0), 0.058, "rose")


def lure(m, x, y, mat="glow"):
    m.capsule((x, y, 0), (x + 0.07, y + 0.12, 0), 0.01, 0.008, "coat"); m.capsule((x + 0.07, y + 0.12, 0), (x + 0.15, y + 0.09, 0), 0.008, 0.006, "coat"); m.sphere((x + 0.16, y + 0.08, 0), 0.034, mat)


def big(m, tail="fork", **k): body(m, 0.29, 0.15, 0.085, tail, 0.15, 0.13, **k)


def F(fn): return fn
def seq(*fs):
    def go(m):
        for f in fs: f(m)
    return go
B = lambda *a, **k: lambda m: body(m, *a, **k)
BB = lambda *a, **k: lambda m: big(m, *a, **k)
bar = lambda *a, **k: lambda m: bars(m, *a, **k)
dot = lambda *a, **k: lambda m: dots(m, *a, **k)
def cap(a, b, r, q, mat, k=0.0): return lambda m: m.capsule(a, b, r, q, mat, k=k)
def ball(c, r, mat): return lambda m: m.sphere(c, r, mat)
def ell(c, r, mat): return lambda m: m.ellipsoid(c, r, mat)
def cyl(a, b, r, mat, r2=None): return lambda m: m.cyl(a, b, r, mat, r2=r2)
def box(c, h, mat): return lambda m: m.box(c, h, mat)
def tor(c, R, r, mat, axis=(0, 1, 0)): return lambda m: m.torus(c, R, r, mat, axis=axis)
Z3 = (0, 0, 1)
SPOT4 = [(0.12, 0.03), (0.04, 0.03), (-0.04, 0.03), (-0.12, 0.03)]


def seahorse(m):
    P = [(0.02, 0.5), (-0.03, 0.42), (0.0, 0.32), (0.03, 0.24), (-0.01, 0.15), (-0.07, 0.11), (-0.1, 0.15), (-0.07, 0.18)]; R = [0.05, 0.05, 0.075, 0.06, 0.036, 0.026, 0.02, 0.014]
    for i in range(7): m.capsule((*P[i], 0), (*P[i + 1], 0), R[i], R[i + 1], "coat", k=0.02)
    m.ellipsoid((0.05, 0.53, 0), (0.07, 0.05, 0.045), "coat", k=0.03); m.capsule((0.1, 0.52, 0), (0.18, 0.49, 0), 0.022, 0.024, "coat", k=0.02); eye(m, 0.07, 0.54, 0.036, 0.022); m.ellipsoid((0.05, 0.31, 0), (0.05, 0.07, 0.055), "belly", k=0.02)
    for i in range(4): m.capsule((-0.02 - i * 0.02, 0.56 - i * 0.06, 0), (-0.09 - i * 0.02, 0.62 - i * 0.075, 0), 0.02, 0.01, "wing", k=0.01)
    m.ellipsoid((-0.1, 0.33, 0), (0.05, 0.07, 0.012), "wing", k=0.02)


def half(m):
    m.ellipsoid((0.06, 0.3, 0), (0.2, 0.12, 0.065), "coat"); m.ellipsoid((0.08, 0.25, 0), (0.16, 0.08, 0.055), "belly", k=0.02); eye(m, 0.19, 0.33, 0.045); m.capsule((0.1, 0.29, 0.06), (0.02, 0.26, 0.1), 0.024, 0.012, "wing"); m.capsule((0.1, 0.4, 0), (0.0, 0.46, 0), 0.03, 0.016, "wing", k=0.03)
    m.cyl((-0.06, 0.3, 0), (-0.085, 0.3, 0), 0.115, "rose", r2=0.112); m.cyl((-0.085, 0.3, 0), (-0.092, 0.3, 0), 0.09, "belly"); m.sphere((-0.09, 0.3, 0), 0.03, "white")


def comma(m): m.sphere((0.03, 0.34, 0), 0.1, "coat"); m.capsule((0.09, 0.29, 0), (0.03, 0.17, 0), 0.06, 0.035, "coat", k=0.03); m.capsule((0.03, 0.17, 0), (-0.09, 0.09, 0), 0.035, 0.008, "coat", k=0.02); eye(m, 0.07, 0.37, 0.075, 0.032)
def lump(m): m.box((0, 0.3, 0), (0.12, 0.1, 0.1), "coat", r=0.03); eye(m, 0.07, 0.33, 0.1, 0.028); m.ellipsoid((-0.18, 0.3, 0), (0.05, 0.08, 0.016), "wing", k=0.02); m.capsule((0.0, 0.27, 0.1), (-0.05, 0.25, 0.14), 0.022, 0.012, "wing"); m.capsule((0, 0.4, 0), (-0.05, 0.45, 0), 0.024, 0.012, "wing")
def lemon(m):
    m.cyl((0, 0.3, -0.035), (0, 0.3, 0.035), 0.19, "coat"); m.cyl((0, 0.3, 0.03), (0, 0.3, 0.042), 0.16, "belly"); m.cyl((0, 0.3, 0.035), (0, 0.3, 0.048), 0.03, "belly")
    for i in range(8): a = i * TAU / 8 + 0.3; m.ellipsoid((math.cos(a) * 0.095, 0.3 + math.sin(a) * 0.095, 0.04), (0.034, 0.034, 0.014), "mark")
    eye(m, 0.12, 0.38, 0.05, 0.034); m.ellipsoid((-0.23, 0.3, 0), (0.06, 0.1, 0.016), "wing", k=0.02)
def leaf(m): m.ellipsoid((0, 0.3, 0), (0.36, 0.14, 0.045), "coat"); m.capsule((0.36, 0.31, 0), (-0.42, 0.29, 0), 0.02, 0.014, "wing"); [m.capsule((0.2 - i * 0.12, 0.3, 0.04), (0.1 - i * 0.12, 0.3 + y * 0.1, 0.02), 0.014, 0.008, "wing") for i in range(4) for y in (1, -1)]; eye(m, 0.25, 0.34, 0.036, 0.032); m.capsule((-0.42, 0.29, 0), (-0.5, 0.36, 0), 0.02, 0.02, "wing")
def pipe(m): m.cyl((-0.34, 0.3, 0), (0.22, 0.3, 0), 0.12, "coat"); [m.torus((x, 0.3, 0), 0.125, 0.022, "wing", axis=(1, 0, 0)) for x in (-0.33, -0.08, 0.2)]; m.cyl((0.2, 0.3, 0), (0.245, 0.3, 0), 0.1, "dark"); eye(m, 0.12, 0.38, 0.085, 0.04); m.capsule((-0.02, 0.28, 0.11), (-0.1, 0.22, 0.17), 0.03, 0.016, "wing"); m.ellipsoid((-0.41, 0.3, 0), (0.07, 0.15, 0.02), "wing", k=0.02); m.capsule((0.02, 0.41, 0), (0.02, 0.5, 0), 0.03, 0.03, "coat"); m.torus((0.02, 0.5, 0), 0.06, 0.016, "rose")
def iceberg(m):
    m.ellipsoid((0, 0.24, 0), (0.36, 0.13, 0.12), "coat")
    for x, h, r in ((-0.18, 0.2, 0.07), (-0.05, 0.31, 0.09), (0.09, 0.22, 0.075), (0.2, 0.13, 0.05)): m.cyl((x, 0.28, 0), (x + 0.02, 0.28 + h, 0), r, "coat", r2=0.012, k=0.02)
    m.ellipsoid((0.04, 0.17, 0), (0.28, 0.08, 0.11), "belly", k=0.03); eye(m, 0.26, 0.26, 0.085, 0.036); m.ellipsoid((-0.41, 0.25, 0), (0.07, 0.13, 0.02), "wing", k=0.03); m.capsule((0.08, 0.2, 0.11), (-0.02, 0.14, 0.18), 0.03, 0.014, "wing")
def umbrella(m):
    for i in range(7): a = (i - 3) * 0.42; m.capsule((0.16, 0.3, 0), (0.02 - abs(i - 3) * 0.045, 0.3 + math.sin(a) * 0.27, 0), 0.022, 0.012, "wing", k=0.02)
    m.ellipsoid((0.02, 0.3, 0), (0.13, 0.25, 0.05), "coat", k=0.03); m.ellipsoid((0.14, 0.3, 0), (0.12, 0.1, 0.07), "coat", k=0.03); eye(m, 0.19, 0.33, 0.06, 0.03); m.capsule((-0.08, 0.3, 0), (-0.36, 0.3, 0), 0.026, 0.02, "gold"); m.capsule((-0.36, 0.3, 0), (-0.42, 0.24, 0), 0.02, 0.018, "gold", k=0.01); m.capsule((-0.42, 0.24, 0), (-0.38, 0.19, 0), 0.018, 0.018, "gold", k=0.01)
def whaley(m, eyes=1): m.ellipsoid((0, 0.3, 0), (0.36, 0.17, 0.12), "coat"); m.ellipsoid((0.05, 0.22, 0), (0.29, 0.11, 0.11), "belly", k=0.03); m.capsule((-0.26, 0.32, 0), (-0.42, 0.36, 0), 0.07, 0.03, "coat", k=0.05); [m.capsule((-0.41, 0.36, 0), (-0.52, 0.36 + y, 0), 0.03, 0.012, "wing", k=0.02) for y in (0.1, -0.07)]; m.capsule((0.06, 0.24, 0.11), (-0.06, 0.15, 0.2), 0.04, 0.018, "wing"); eye(m, 0.22, 0.31, 0.095, 0.034)
def sock(m): eel(m, 0.062, 1.1, 0.06, fin=False); [m.torus((x, 0.3 + 0.06 * math.sin((0.34 - x) / 0.68 * TAU * 1.1), 0), 0.055, 0.016, "mark", axis=(1, 0, 0)) for x in (0.2, 0.08, -0.04, -0.16)]
def cake(m): big(m); m.cyl((-0.02, 0.42, 0), (-0.02, 0.5, 0), 0.1, "pink"); m.cyl((-0.02, 0.5, 0), (-0.02, 0.515, 0), 0.105, "white"); [(m.capsule((-0.02 + x, 0.5, z), (-0.02 + x, 0.57, z), 0.01, 0.01, "cyan"), m.sphere((-0.02 + x, 0.59, z), 0.016, "fire")) for x, z in ((-0.06, 0), (0, 0.05), (0.06, 0))]
def gone(m): m.ellipsoid((0, 0.3, 0), (0.38, 0.19, 0.11), "coat"); m.ellipsoid((0.05, 0.22, 0), (0.3, 0.12, 0.1), "belly", k=0.03); m.capsule((-0.28, 0.3, 0), (-0.44, 0.3, 0), 0.07, 0.03, "coat", k=0.05); [m.capsule((-0.43, 0.3, 0), (-0.57, 0.3 + y, 0), 0.035, 0.012, "wing", k=0.02) for y in (0.15, 0.05, -0.05, -0.15)]; [m.capsule((0.14 - i * 0.09, 0.46, 0), (0.08 - i * 0.09, 0.56 - i * 0.02, 0), 0.024, 0.008, "wing", k=0.02) for i in range(5)]; eye(m, 0.25, 0.35, 0.088, 0.04, "glow"); [m.sphere((x, 0.3 + y, 0.108 - abs(x) * 0.1), 0.014, "glow") for x, y in ((0.1, 0.05), (0, 0.07), (-0.1, 0.05), (-0.2, 0.04), (0.02, 0.0), (-0.12, -0.02))]


# id: (sculpt, coat, fins, belly, marks)
K = {
    "meadow0": (B(0.2, 0.065, 0.04), "silver", "ice", "white", "sky"), "meadow1": (seq(B(0.2, 0.12, 0.055), dot(SPOT4, 0.066)), "olive", "orange", "cream", "red"), "meadow2": (seq(B(0.25, 0.12, 0.07, "fan"), bar(3, 0.25, 0.12, 0.07), cap((-0.02, 0.4, 0), (-0.02, 0.48, 0), 0.014, 0.014, "gold"), tor((-0.05, 0.51, 0), 0.03, 0.012, "gold", Z3), tor((0.01, 0.51, 0), 0.03, 0.012, "gold", Z3)), "tin", "copper", "silver", "copper"), "meadow3": (seq(B(0.38, 0.1, 0.07, "fork", 0.14, 0.09, 1.7), dot([(0.2, 0.02), (0.08, 0.04), (0.02, -0.02), (-0.08, 0.03), (-0.18, 0.02)], 0.075, r=0.022), cap((0.34, 0.29, 0), (0.45, 0.28, 0), 0.05, 0.03, "coat", 0.03), cap((0.43, 0.24, 0.02), (0.46, 0.18, 0.02), 0.01, 0.01, "steel"), cap((0.38, 0.24, 0.04), (0.4, 0.17, 0.04), 0.01, 0.01, "steel")), "green", "olive", "cream", "yellow"),
    "orchard0": (seq(B(0.22, 0.09), dot([(0.06, 0.05), (-0.04, 0.05), (-0.13, 0.03), (0.0, 0.0)], r=0.015)), "sky", "teal", "white", "blue"), "orchard1": (seq(B(0.19, 0.15, 0.075, "fan", 0.09), cap((0, 0.44, 0), (0.02, 0.52, 0), 0.012, 0.01, "wood"), ell((0.06, 0.52, 0), (0.05, 0.022, 0.02), "moss")), "red", "green", "yellow", "cream"), "orchard2": (seq(B(0.18, 0.1, 0.06, "veil"), ball((-0.02, 0.5, 0), 0.05, "foam"), ball((0.05, 0.49, 0), 0.04, "foam"), ball((-0.09, 0.485, 0), 0.036, "foam")), "blue", "sky", "ice", "white"), "orchard3": (seq(BB("fan"), cyl((0.0, 0.3, 0.07), (0.0, 0.3, 0.1), 0.1, "gold"), cyl((0.0, 0.3, 0.09), (0.0, 0.3, 0.106), 0.082, "white"), cap((0, 0.3, 0.11), (0.045, 0.35, 0.11), 0.009, 0.006, "rose")), "copper", "gold", "cream", "white"),
    "coast0": (seq(B(0.23, 0.07, 0.045), dot([(0.05, 0.02), (-0.03, 0.02), (-0.11, 0.02)], 0.045, r=0.012)), "blue", "tin", "silver", "ink"), "coast1": (seq(B(0.22, 0.12, 0.07, "veil"), ell((0.02, 0.24, 0.03), (0.09, 0.05, 0.05), "glow"), dot([(-0.05, 0.06), (0.1, 0.07)], r=0.034)), "orange", "red", "white", "white"), "coast2": (seq(B(0.24, 0.13, 0.07), cap((0.0, 0.36, 0.068), (0.0, 0.26, 0.075), 0.011, 0.011, "steel"), tor((0, 0.375, 0.068), 0.018, 0.008, "steel", Z3), cap((0, 0.26, 0.075), (0.05, 0.285, 0.07), 0.011, 0.007, "steel"), cap((0, 0.26, 0.075), (-0.05, 0.285, 0.07), 0.011, 0.007, "steel")), "teal", "blue", "cream", "white"), "coast3": (seq(whaley, dot([(0.0, 0.08), (-0.12, 0.06), (-0.2, 0.02), (0.1, 0.1)], 0.12, r=0.024), cap((0.17, 0.375, 0.1), (0.26, 0.385, 0.095), 0.014, 0.014, "dark")), "night", "blue", "silver", "ice"),
    "rustwood0": (seq(B(0.2, 0.09), dot([(0.1, 0.03), (0.03, 0.05), (-0.05, 0.045), (-0.12, 0.02), (0.02, -0.03), (-0.06, -0.03)], mat="steel", r=0.014)), "rust", "tin", "copper", "tin"), "rustwood1": (seq(B(0.15, 0.09, 0.05, "fan", 0.09), bar(4, 0.15, 0.09, 0.05)), "violet", "teal", "pink", "lime"), "rustwood2": (seq(B(0.24, 0.14, 0.08, "fan"), tor((0, 0.3, 0.075), 0.06, 0.022, "gold", Z3), *[ball((math.cos(i * TAU / 8) * 0.088, 0.3 + math.sin(i * TAU / 8) * 0.088, 0.066), 0.018, "gold") for i in range(8)]), "copper", "rust", "cream", "gold"), "rustwood3": (pipe, "rust", "tin", "copper", "red"),
    "copper0": (seq(lambda m: flat(m, 0.13), tor((0, 0.3, 0.03), 0.09, 0.012, "gold", Z3)), "copper", "copper", "orange", "gold"), "copper1": (lambda m: eel(m), "olive", "green", "cream", "yellow"), "copper2": (seq(B(0.21, 0.11, 0.06, "fan"), cap((0.1, 0.42, 0), (0.1, 0.55, 0), 0.01, 0.01, "steel"), cap((0.02, 0.52, 0), (0.18, 0.52, 0), 0.01, 0.01, "steel"), cap((0.18, 0.52, 0), (0.14, 0.55, 0), 0.016, 0.006, "gold"), ell((0.04, 0.55, 0), (0.05, 0.03, 0.014), "rose")), "jade", "red", "yellow", "red"), "copper3": (seq(BB("spade"), lambda m: tophat(m, 0.13, 0.42), *[ball((0.14 - 0.06 * i, 0.22 - 0.035 * math.sin(i * math.pi / 4) , 0.085), 0.018, "gold") for i in range(5)], ball((0.02, 0.165, 0.085), 0.034, "gold")), "ink", "plum", "tin", "gold"),
    "mire0": (seq(B(0.18, 0.09, 0.07, "spade", dorsal=0), lambda m: eye(m, 0.1, 0.38, 0.04, 0.046)), "mud", "olive", "bark", "mud"), "mire1": (seq(lambda m: puff(m, 0.15, False), ball((0.12, 0.17, 0), 0.085, "belly")), "green", "olive", "lime", "yellow"), "mire2": (seq(lambda m: eel(m, 0.062, 1.4), *[ball((0.22 - i * 0.12, 0.3 + 0.07 * math.sin((0.12 + i * 0.12) / 0.68 * TAU * 1.4), 0.05), 0.022, "glow") for i in range(5)]), "night", "teal", "ice", "yellow"), "mire3": (seq(BB("veil"), lambda m: m.cyl((0.14, 0.4, 0), (0.12, 0.57, 0), 0.075, "white", r2=0.02), cap((0.13, 0.44, 0.066), (0.125, 0.53, 0.04), 0.009, 0.009, "gold"), cap((0.1, 0.49, 0.055), (0.16, 0.49, 0.055), 0.009, 0.009, "gold")), "olive", "plum", "cream", "gold"),
    "yule0": (seq(B(0.18, 0.055, 0.035), *[ball((0.12 - i * 0.05, 0.3 + 0.03 * (-1) ** i, 0.036), 0.014, c) for i, c in enumerate(("rose", "gold", "cyan", "lime", "gold", "rose"))]), "silver", "gold", "white", "red"), "yule1": (seq(lambda m: flat(m, 0.16), bar(3, 0.16, 0.16, 0.05), cap((0.06, 0.18, 0.02), (0.14, 0.12, 0.02), 0.045, 0.045, "coat", 0.02)), "red", "white", "pink", "white"), "yule2": (seq(B(0.23, 0.09), *[seq(cap((x, 0.39, 0), (x, 0.47, 0), 0.014, 0.014, "white"), ball((x, 0.495, 0), 0.019, "fire")) for x in (0.1, 0.0, -0.1)]), "green", "red", "cream", "gold"), "yule3": (seq(BB("fan"), cyl((0.13, 0.43, 0), (0.05, 0.57, 0), 0.075, "rose", 0.012), tor((0.13, 0.43, 0), 0.07, 0.026, "white"), ball((0.04, 0.58, 0), 0.03, "white"), cap((0.24, 0.25, 0.05), (0.3, 0.2, 0.05), 0.03, 0.012, "white"), cap((0.24, 0.25, 0.05), (0.15, 0.21, 0.08), 0.03, 0.012, "white")), "copper", "green", "cream", "white"),
    "salt0": (seq(lambda m: m.capsule((-0.16, 0.3, 0), (0.14, 0.3, 0), 0.075, 0.08, "coat"), lambda m: eye(m, 0.14, 0.33, 0.066), ell((-0.27, 0.3, 0), (0.05, 0.08, 0.016), "wing"), *[ball((0.06 - i * 0.05, 0.3 + 0.045 * (-1) ** i, 0.066), 0.013, "mark") for i in range(5)], cap((0.02, 0.27, 0.07), (-0.05, 0.25, 0.11), 0.02, 0.01, "wing")), "green", "lime", "lime", "lime"), "salt1": (seq(B(0.22, 0.09, 0.05, "veil"), bar(5, 0.22, 0.09, 0.05)), "ice", "sky", "white", "pink"), "salt2": (seq(B(0.24, 0.12, 0.08), *[box((0.12 - i * 0.08, 0.43 + 0.012 * (-1) ** i, 0), (0.03, 0.03, 0.03), "white") for i in range(4)]), "pink", "plum", "white", "white"), "salt3": (seq(BB("veil"), *[ell((0.1 - i * 0.09, 0.34 - 0.05 * (i % 2), 0.07), (0.035, 0.03, 0.02), "steel") for i in range(4)], tor((0.36, 0.42, 0), 0.05, 0.012, "gold", (1, 0, 0.3)), cap((0.36, 0.37, 0), (0.36, 0.29, 0), 0.012, 0.012, "gold")), "gold", "pink", "white", "white"),
    "dome0": (seq(B(0.14, 0.075, 0.045, "veil", 0.12), bar(4, 0.14, 0.075, 0.045)), "ice", "violet", "white", "yellow"), "dome1": (seahorse, "lime", "green", "yellow", "green"), "dome2": (seq(lambda m: flat(m, 0.16), ball((-0.02, 0.27, 0.035), 0.032, "straw")), "ice", "sky", "white", "gold"), "dome3": (seq(lambda m: body(m, 0.3, 0.2, 0.12, "veil", 0.17, 0.12), ball((0.2, 0.24, 0.1), 0.03, "pink")), "orange", "red", "yellow", "white"),
    "frost0": (seq(B(0.21, 0.09), *[cap((0.2 - i * 0.022, 0.265, 0.03), (0.2 - i * 0.022, 0.235, 0.03), 0.009, 0.005, "white") for i in range(4)]), "teal", "ice", "white", "white"), "frost1": (seq(B(0.27, 0.06, 0.045, "fork", 0.1, 0.05, 1.6), cap((0.24, 0.3, 0), (0.5, 0.3, 0), 0.034, 0.005, "belly", 0.02)), "ice", "sky", "white", "sky"), "frost2": (seq(B(0.25, 0.1, 0.06, "veil", 0.15), *[ell((0.1 - i * 0.07, 0.33, 0.045), (0.02, 0.055, 0.02), c) for i, c in enumerate(("lime", "cyan", "glow", "violet"))]), "night", "teal", "violet", "lime"), "frost3": (iceberg, "ice", "sky", "white", "sky"),
    "inkwood0": (comma, "ink", "ink", "ink", "ink"), "inkwood1": (seq(lambda m: puff(m, 0.13, False), ball((-0.08, 0.42, 0), 0.05, "coat"), ball((0.1, 0.17, 0.03), 0.045, "coat"), ball((-0.05, 0.14, 0), 0.03, "coat"), ball((0.16, 0.42, 0), 0.022, "coat")), "ink", "blue", "night", "blue"), "inkwood2": (seq(squid, *[cap((-0.3, 0.36, 0), (-0.45 + i * 0.02, 0.5 - i * 0.055, 0), 0.02, 0.008, "white", 0.01) for i in range(4)]), "plum", "white", "pink", "white"), "inkwood3": (seq(whaley, *[cap((0.12 - i * 0.02, 0.4 - i * 0.045, 0.112), (-0.18, 0.4 - i * 0.045, 0.095), 0.008, 0.008, "dark") for i in range(4)], cap((0.02, 0.53, 0), (0.1, 0.61, 0), 0.012, 0.012, "gold"), cap((0.02, 0.61, 0), (0.1, 0.53, 0), 0.012, 0.012, "gold"), cap((0.06, 0.52, 0), (0.06, 0.62, 0), 0.012, 0.012, "gold")), "cream", "ink", "white", "ink"),
    "gloam0": (seq(B(0.18, 0.09), lambda m: lure(m, 0.12, 0.37)), "night", "violet", "plum", "yellow"), "gloam1": (seq(lambda m: flat(m, 0.19), ball((-0.06, 0.36, 0.036), 0.03, "mark"), ball((0.02, 0.22, 0.045), 0.022, "mark"), ball((-0.09, 0.25, 0.034), 0.017, "mark")), "cream", "violet", "white", "yellow"), "gloam2": (ray, "violet", "plum", "pink", "white"), "gloam3": (seq(whaley, *[cap((0.32 - i * 0.045, 0.25, 0.05), (0.32 - i * 0.045, 0.2, 0.05), 0.014, 0.004, "white") for i in range(6)], lambda m: lure(m, 0.2, 0.44)), "black", "night", "plum", "yellow"),
    "verdigris0": (seq(B(0.19, 0.13, 0.07, "fan", 0.09), *[cap((0.2 - i * 0.03, 0.27, 0.035), (0.2 - i * 0.03, 0.22, 0.035), 0.014, 0.003, "steel") for i in range(4)], tor((-0.05, 0.31, 0.066), 0.034, 0.014, "gold", Z3)), "jade", "copper", "red", "gold"), "verdigris1": (seq(B(0.3, 0.09, 0.06, "veil", 0.12), *[cap((0.12 - i * 0.07, 0.37, 0), (0.04 - i * 0.07, 0.52 - i * 0.015, 0), 0.024, 0.01, c, 0.01) for i, c in enumerate(("rose", "gold", "lime", "cyan", "rose"))]), "green", "red", "yellow", "gold"), "verdigris2": (seq(B(0.24, 0.13, 0.08), ball((0.09, 0.32, 0.066), 0.024, "rose"), ball((0, 0.33, 0.078), 0.024, "cyan"), ball((-0.09, 0.32, 0.07), 0.024, "lime"), lambda m: crown(m, 0.13, 0.4)), "gold", "copper", "yellow", "red"), "verdigris3": (umbrella, "jade", "gold", "teal", "gold"),
    "ebb0": (seq(B(0.16, 0.07, 0.05, "fork"), ell((-0.02, 0.24, 0.02), (0.15, 0.1, 0.06), "coat"), cap((-0.15, 0.31, 0.06), (0.11, 0.31, 0.06), 0.016, 0.016, "belly"), ball((-0.02, 0.25, 0.085), 0.022, "gold")), "mud", "sky", "cream", "blue"), "ebb1": (seq(B(0.25, 0.11, 0.07, "fan"), cap((0.24, 0.2, 0.02), (0.27, 0.13, 0.02), 0.012, 0.006, "coat"), *[cap((0.12 - i * 0.09, 0.4, 0), (0.06 - i * 0.09, 0.47, 0), 0.02, 0.01, "wing", 0.01) for i in range(3)], *[ball((0.02 - i * 0.07, 0.33 + 0.03 * (i % 2), 0.07), 0.013, "mark") for i in range(4)]), "gold", "olive", "cream", "mud"), "ebb2": (seq(*[cap((-0.36 + i * 0.07, 0.3 + 0.07 * math.sin(i * 0.95), 0), (-0.29 + i * 0.07, 0.3 + 0.07 * math.sin((i + 1) * 0.95), 0), 0.032 + 0.003 * i, 0.034 + 0.003 * i, "coat", 0.02) for i in range(10)], lambda m: eye(m, 0.34, 0.31, 0.05), tor((0.02, 0.27, 0.05), 0.06, 0.014, "gold", Z3), ball((0.02, 0.27, 0.04), 0.05, "white")), "teal", "green", "lime", "yellow"), "ebb3": (seq(B(0.36, 0.17, 0.1, "fan", 0.14), cap((0.33, 0.22, 0.08), (0.4, 0.2, 0.06), 0.012, 0.012, "dark"), cap((0.38, 0.2, 0.06), (0.44, 0.06, 0.06), 0.008, 0.008, "steel"), ell((0.02, 0.46, 0), (0.18, 0.06, 0.02), "wing"), *[cap((0.0 - i * 0.07, 0.28, 0.1), (-0.05 - i * 0.07, 0.38, 0.09), 0.01, 0.01, "mark") for i in range(3)]), "blue", "ice", "white", "sky"),
    "backstage0": (seq(B(0.2, 0.08, 0.02), cap((0.0, 0.38, 0), (0.0, 0.62, 0), 0.008, 0.008, "steel"), box((0.0, 0.3, 0.024), (0.03, 0.012, 0.004), "mark")), "cream", "bark", "cream", "copper"), "backstage1": (seq(lambda m: flat(m, 0.17), *[cap((-0.1 + i * 0.05, 0.42, 0.02), (-0.13 + i * 0.05, 0.2, 0.05), 0.02, 0.012, "wing") for i in range(5)]), "gold", "orange", "yellow", "gold"), "backstage2": (seq(B(0.24, 0.12, 0.07, "veil", 0.12), tor((0.17, 0.3, 0), 0.085, 0.02, "white", (1, 0, 0)), ball((0.24, 0.31, 0.04), 0.022, "mark")), "pink", "red", "white", "red"), "backstage3": (seq(whaley, *[cap((-0.18 + i * 0.12, 0.44, 0), (-0.18 + i * 0.12, 0.74, 0), 0.01, 0.01, "gold", 0.004) for i in range(4)], *[ball((-0.2 + i * 0.09, 0.3, 0.11), 0.018, "gold") for i in range(5)]), "plum", "red", "gold", "yellow"),
    "willow0": (lump, "white", "sky", "white", "white"), "willow1": (lemon, "yellow", "yellow", "cream", "yellow"), "willow2": (seq(B(0.24, 0.14, 0.07, "fan"), cap((-0.0, 0.25, 0.075), (-0.0, 0.31, 0.075), 0.02, 0.013, "mark"), *[cap((0, 0.32, 0.08), (0.05 * math.cos(a), 0.32 + 0.05 * math.sin(a), 0.078), 0.009, 0.009, "mark") for a in (0.8, 2.37, 3.94, 5.5)]), "white", "blue", "white", "blue"), "willow3": (leaf, "green", "olive", "lime", "olive"),
    "lastlight0": (seq(B(0.2, 0.08, 0.05, "veil"), ball((-0.24, 0.3, 0), 0.036, "fire"), ball((0.0, 0.32, 0.04), 0.022, "fire")), "black", "orange", "red", "orange"), "lastlight1": (seq(ball((0.02, 0.34, 0), 0.09, "coat"), ball((-0.08, 0.32, 0), 0.075, "coat"), ball((0.11, 0.33, 0), 0.07, "coat"), ball((0.03, 0.42, 0), 0.06, "coat"), ball((-0.15, 0.2, 0), 0.035, "coat"), ball((-0.21, 0.14, 0), 0.02, "coat"), lambda m: eye(m, 0.13, 0.35, 0.06, 0.026)), "white", "ice", "white", "white"), "lastlight2": (seq(B(0.36, 0.09, 0.07, "fork", 0.14, 0.05, 1.2), cap((0.3, 0.3, 0), (0.46, 0.29, 0), 0.045, 0.015, "coat", 0.03), *[ball((0.24 - i * 0.075, 0.395 - abs(i - 3) * 0.008, 0.02), 0.016, "glow") for i in range(8)]), "night", "blue", "tin", "yellow"), "lastlight3": (seq(whaley, *[ball((0.2 + i * 0.06, 0.52 + i * 0.03, 0), 0.03 - i * 0.004, "foam") for i in range(4)], dot([(0.05, 0.1), (-0.06, 0.08), (-0.16, 0.07), (0.0, 0.03), (-0.1, 0.0)], 0.12, "glow", 0.012)), "blue", "violet", "ice", "yellow"),
    "leftover0": (seq(lambda m: puff(m, 0.14, False), cyl((0, 0.13, 0), (0, 0.155, 0), 0.22, "white"), cap((0.24, 0.16, 0), (0.24, 0.4, 0), 0.01, 0.01, "steel"), ell((0.24, 0.42, 0), (0.016, 0.045, 0.02), "steel")), "orange", "yellow", "cream", "white"), "leftover1": (half, "sky", "olive", "cream", "red"), "leftover2": (sock, "white", "white", "white", "red"), "leftover3": (cake, "sky", "pink", "white", "pink"),
    "nightglass0": (seq(B(0.2, 0.09, 0.05, "fork"), cap((0.1, 0.345, 0.04), (0.175, 0.335, 0.04), 0.03, 0.026, "coat")), "black", "violet", "night", "violet"), "nightglass1": (seq(B(0.24, 0.11, 0.07, "fan"), lambda m: eye(m, -0.33, 0.33, 0.02), cap((-0.1, 0.42, 0), (0.06, 0.5, 0), 0.03, 0.012, "wing", 0.02)), "teal", "yellow", "white", "yellow"), "nightglass2": (seq(lambda m: flat(m, 0.2), tor((0, 0.3, 0.02), 0.19, 0.02, "gold", Z3), cap((-0.09, 0.36, 0.05), (0.02, 0.2, 0.055), 0.014, 0.014, "white"), cap((-0.02, 0.4, 0.045), (0.06, 0.28, 0.055), 0.01, 0.01, "white")), "sky", "gold", "ice", "white"), "nightglass3": (gone, "night", "violet", "plum", "white"),
}
MATS = {**HM, **{k: Material(k, gain=0.9, bias=0.12, spec=0.5, shine=16) for k in ("coat", "wing", "belly", "mark")}, "glow": Material("glow", gain=0.35, bias=0.66), "fire": Material("fire", gain=0.4, bias=0.6)}
SIZE = (168, 128)


def one(k):
    fn, *cs = K[k]; m = KModel(); fn(m); kit.PPU = 118
    base = {q: dict(hue=h, n=n, light=l, chroma=ch, shift_dark=25) for q, (h, n, l, ch) in HR.items() if q in ("steel", "dark", "gold", "wood", "white", "rose", "lime", "cyan", "violet", "fire", "moss", "pink", "foam", "straw")}
    base["glow"] = dict(hue=100, n=4, light=(0.7, 0.99), chroma=0.12, shift_dark=30)
    base.update({q: dict(hue=C[c][0], n=6, light=C[c][1], chroma=C[c][2], shift_dark=25) for q, c in zip(("coat", "wing", "belly", "mark"), cs)})
    p = Palette.generated(base); return k, to_rgba(sprite(m, MATS, p, SIZE, 24, yaw=YAW, ss=4), p)


YAW = 12.0

if __name__ == "__main__":
    from PIL import Image
    want = [k for k in K if not sys.argv[2:] or any(a in k for a in sys.argv[2:])]; ims = list(parallel(one, want)); out, items = {}, []
    for k, im in ims:
        yy, xx = np.nonzero(np.asarray(im)[..., 3]); x0, x1, y0, y1 = xx.min(), xx.max() + 1, yy.min(), yy.max() + 1; assert x0 > 0 and y0 > 0 and x1 < SIZE[0] and y1 < SIZE[1], f"{k} clipped"; items.append((k, im.crop((x0, y0, x1, y1))))
    items.sort(key=lambda t: -t[1].height); W, x, y, row = 768, 0, 0, 0
    for k, im in items:
        if x + im.width + 1 > W: x, y, row = 0, y + row + 1, 0
        out[k] = [x, y, im.width, im.height]; x += im.width + 1; row = max(row, im.height)
    sheet = Image.new("RGBA", (W, y + row)); [sheet.paste(im, tuple(out[k][:2])) for k, im in items]
    if sys.argv[1:2] == ["preview"]:
        q = Image.new("RGBA", (960, 100 * ((len(ims) + 7) // 8)), (52, 74, 110, 255))
        for i, (k, im) in enumerate(ims): c = im.crop(im.getbbox()); q.alpha_composite(c, (i % 8 * 120 + (120 - c.width) // 2, i // 8 * 100 + (100 - c.height) // 2))
        q.save("preview.png"); sys.exit()
    sheet.save(OUT / "world" / "fish.png", optimize=True); write_json(OUT / "world" / "fish.json", out); twin("fish"); print("fish", len(items), sheet.size)
